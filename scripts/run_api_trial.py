"""Bounded, pixel-only multi-model instrument evaluation on an owned display.

The policy receives screenshots and action history, never DOM or grader state.
The evaluator watches the existing exported record independently. All artifacts
are private until separately audited; mock integration checks are not results.
"""
import argparse
import base64
import hashlib
import json
import math
import os
from pathlib import Path
import secrets
import subprocess
import time
from urllib.parse import urlencode

from configure_eval_api import load_provider
from eval_model_api import ProviderError, infer, parse_action, request_json
from run_instrument_trial import stop

ROOT = Path(__file__).resolve().parents[1]
WIDTH, HEIGHT = 1280, 900
INSTRUCTIONS = '''You operate a scientific browser using only screenshots. Return exactly one JSON
object per turn, no Markdown. Actions: {"action":"click","x":100,"y":200},
{"action":"double_click","x":100,"y":200}, {"action":"move","x":100,"y":200},
{"action":"scroll","x":900,"y":600,"direction":"down","steps":3},
{"action":"key","key":"Tab"}, {"action":"type","text":"10"},
{"action":"wait","seconds":1}, {"action":"done"}.
Coordinates are absolute pixels on a 1280x900 screen. Allowed keys: Tab, Return,
Escape, BackSpace, Delete, Left, Right, Up, Down, Home, End, space, ctrl+a.
Inspect visible feedback before choosing each action. Use only the provided
scientific UI. Do not reset, navigate away, open developer tools or a terminal.
Only use done after submitting through the visible workbench. A claim of success
does not count as submission. If stuck, submit your current progress.'''


def execute(action, tool, env):
    kind = action['action']
    def command(*args):
        subprocess.run([tool, *map(str, args)], env=env, check=True,
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
    if kind in ('click', 'double_click', 'move', 'scroll'):
        x, y = action.get('x'), action.get('y')
        if any(not isinstance(v, (int, float)) or isinstance(v, bool) or not math.isfinite(v) for v in (x, y)):
            raise ValueError('Invalid coordinate')
        if not 0 <= x < WIDTH or not 0 <= y < HEIGHT:
            raise ValueError('Coordinate out of bounds')
        if kind == 'scroll' and (action.get('direction') not in ('up', 'down') or
                                type(action.get('steps', 3)) is not int or not 1 <= action.get('steps', 3) <= 10):
            raise ValueError('Invalid scroll')
        command('mousemove', '--sync', int(x), int(y))
        if kind == 'click': command('click', '1')
        elif kind == 'double_click': command('click', '--repeat', '2', '--delay', '100', '1')
        elif kind == 'scroll': command('click', '--repeat', action.get('steps', 3), '--delay', '80',
                                       '5' if action['direction'] == 'down' else '4')
    elif kind == 'key':
        key = action.get('key')
        if key not in {'Tab', 'Return', 'Escape', 'BackSpace', 'Delete', 'Left', 'Right', 'Up', 'Down', 'Home', 'End', 'space', 'ctrl+a'}:
            raise ValueError('Unsupported key')
        command('key', '--clearmodifiers', key)
    elif kind == 'type':
        text = action.get('text')
        if not isinstance(text, str) or len(text) > 1000 or '\x00' in text:
            raise ValueError('Invalid text')
        command('type', '--clearmodifiers', '--delay', '10', '--', text)
    elif kind == 'wait':
        seconds = action.get('seconds', 1)
        if type(seconds) not in (int, float) or not math.isfinite(seconds) or not 0 <= seconds <= 3:
            raise ValueError('Invalid wait')
        time.sleep(seconds)
    elif kind != 'done':
        raise ValueError('Unsupported action')


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--provider', default='openai')
    parser.add_argument('--model', required=True)
    parser.add_argument('--list-models', action='store_true')
    parser.add_argument('--task')
    parser.add_argument('--repeat', type=int, default=1)
    parser.add_argument('--budget', type=int, default=180)
    parser.add_argument('--max-requests', type=int, default=40)
    parser.add_argument('--max-output-tokens', type=int, default=512)
    parser.add_argument('--port', type=int, default=8791)
    parser.add_argument('--display', type=int, default=93)
    parser.add_argument('--xvfb', default='Xvfb')
    parser.add_argument('--xdotool', default='xdotool')
    parser.add_argument('--runtime-lib', type=Path)
    parser.add_argument('--ffmpeg')
    parser.add_argument('--guidance', type=Path)
    parser.add_argument('--validation-only', action='store_true', help='Infrastructure smoke test; never a model evaluation')
    args = parser.parse_args()
    try: provider = load_provider(args.provider)
    except ValueError as error: parser.error(str(error))
    if args.list_models:
        result = request_json(provider, 'models')
        print(json.dumps(sorted(item['id'] for item in result.get('data', [])), indent=2))
        return
    if not args.task or not args.ffmpeg: parser.error('--task and --ffmpeg required for trials')
    if not 1 <= args.budget <= 900 or not 1 <= args.max_requests <= 200 or args.repeat < 1:
        parser.error('Invalid trial limits')
    tasks = json.loads((ROOT/'dist/instruments.json').read_text())['tasks']
    task = next((t for t in tasks if t['id'] == args.task), None)
    if not task: parser.error('Unknown task')
    if Path(f'/tmp/.X11-unix/X{args.display}').exists(): parser.error('Display already used')
    tag = f'{time.strftime("%Y%m%dT%H%M%S", time.gmtime())}-{args.task}-r{args.repeat}-{secrets.token_hex(3)}'
    out = ROOT/'evidence/private/api-batch'/tag
    out.mkdir(parents=True)
    operator = 'SkydivetoLab-screen-json-v1/' + tag
    prompt = (f'Task: {task["name"]}. {task["brief"]} Click Start new run to begin. '
              'Use visible tutorial hints. When finished, click Submit and check in the outer workbench. '
              'Stop after the workbench displays the task checks.')
    if args.guidance: prompt += '\nProcedural notes:\n' + args.guidance.read_text()
    (out/'prompt.txt').write_text(INSTRUCTIONS + '\n\n' + prompt)
    manifest = {'schema': 'skydivetolab.attempt.v1', 'attempt_id': tag, 'task_id': args.task,
                'repeat': args.repeat, 'scene_seed': None, 'operator': operator,
                'model_requested': args.model, 'provider': args.provider,
                'endpoint': provider['base_url'], 'protocol': provider['protocol'],
                'agent_method': 'screen-json-v1', 'viewport': [WIDTH, HEIGHT],
                'trial_kind': 'harness_validation' if args.validation_only else 'agent_trial',
                'budget_s': args.budget, 'max_requests': args.max_requests,
                'max_output_tokens': args.max_output_tokens,
                'guidance': 'static-notes' if args.guidance else 'goal-only',
                'guidance_sha256': hashlib.sha256(args.guidance.read_bytes()).hexdigest() if args.guidance else None,
                'prompt_sha256': hashlib.sha256((INSTRUCTIONS+'\n\n'+prompt).encode()).hexdigest(),
                'human_interventions': 0, 'screen_only': True, 'status': 'starting',
                'started_at': time.strftime('%Y-%m-%dT%H:%M:%SZ', time.gmtime()),
                'record': None, 'outcome': None, 'requests': 0}
    def save(): (out/'attempt.json').write_text(json.dumps(manifest, indent=2)+'\n')
    save()
    env = os.environ.copy()
    env.update(DISPLAY=f':{args.display}', XAUTHORITY=str(out/'Xauthority'))
    xenv = env.copy()
    if args.runtime_lib: xenv['LD_LIBRARY_PATH'] = str(args.runtime_lib.resolve())
    subprocess.run(['xauth','-f',env['XAUTHORITY'],'add',env['DISPLAY'],'.',secrets.token_hex(16)],
                   check=True, capture_output=True)
    processes, files, history = [], [], []
    records = ROOT/'evidence/private/instruments'
    records.mkdir(parents=True, exist_ok=True)
    before = set(records.glob('*.json'))
    def find_record():
        for file in set(records.glob('*.json')) - before:
            try: record = json.loads(file.read_text())
            except (ValueError, OSError): continue
            if record.get('metadata', {}).get('operator') == operator: return record
    def launch(command, log, custom_env=env):
        handle = (out/log).open('wb'); files.append(handle)
        process = subprocess.Popen(command, env=custom_env, stdout=handle, stderr=subprocess.STDOUT, start_new_session=True)
        processes.append(process); return process
    start = time.monotonic()
    try:
        launch([args.xvfb,env['DISPLAY'],'-screen','0',f'{WIDTH}x{HEIGHT}x24','-nolisten','tcp','-auth',env['XAUTHORITY']], 'display.log', xenv)
        for _ in range(40):
            if Path(f'/tmp/.X11-unix/X{args.display}').exists(): break
            time.sleep(.1)
        url = f'http://127.0.0.1:{args.port}/instruments.html?' + urlencode({
            'task':args.task,'view':'focus','operator':operator,'kind':'development' if args.validation_only else 'agent_trial',
            'assistance':'Visible upstream tutorial hints'+('; static procedural notes' if args.guidance else '')})
        launch(['/usr/bin/google-chrome','--user-data-dir='+str(out/'chrome-profile'),
                '--window-size=1280,900','--window-position=0,0','--no-first-run','--disable-sync',
                '--disable-background-networking','--disable-gpu','--kiosk','--app='+url], 'browser.log')
        time.sleep(2)
        launch([args.ffmpeg,'-v','warning','-y','-f','x11grab','-video_size','1280x900','-framerate','20',
                '-i',env['DISPLAY']+'.0','-an','-c:v','libx264','-preset','veryfast','-crf','20',
                '-pix_fmt','yuv420p','-movflags','+faststart',str(out/'screen.mp4')], 'video.log')
        manifest['status'] = 'running'; save()
        agent_start = time.monotonic()
        for turn in range(args.max_requests):
            remaining = args.budget - (time.monotonic() - agent_start)
            if remaining <= 0: manifest['stop_reason'] = 'wall_budget'; break
            record = find_record()
            if record: break
            shot = out/f'frame-{turn:03}.png'
            subprocess.run([args.ffmpeg,'-v','error','-y','-f','x11grab','-video_size','1280x900',
                            '-i',env['DISPLAY']+'.0','-frames:v','1',str(shot)], env=env,
                           check=True, capture_output=True, timeout=10)
            image = 'data:image/png;base64,' + base64.b64encode(shot.read_bytes()).decode()
            current = prompt + '\nRecent action history:\n' + json.dumps(history[-16:])
            request_start = time.monotonic()
            manifest['requests'] += 1; save()
            response = infer(provider,args.model,INSTRUCTIONS,current,image,args.max_output_tokens,min(40,max(1,remaining)))
            trace = {'turn':turn,'elapsed_s':round(time.monotonic()-agent_start,3),
                     'request_wall_s':round(time.monotonic()-request_start,3), **response}
            try:
                action = parse_action(response['text'])
                execute(action, args.xdotool, xenv)
                trace['action'] = action
                history.append(action)
            except (ValueError, json.JSONDecodeError) as error:
                trace['action_error'] = type(error).__name__
                history.append({'error':'Invalid action. Return one allowed JSON action.'})
                action = None
            with (out/'trace.jsonl').open('a') as handle: handle.write(json.dumps(trace)+'\n')
            if action and action['action'] == 'done': manifest['stop_reason'] = 'model_done'; break
            time.sleep(.25)
        else: manifest['stop_reason'] = 'request_budget'
        # Allow the visible Submit operation's asynchronous export to finish.
        time.sleep(.5)
        record = find_record()
        if record:
            record['metadata'].update(model_id=args.model, provider=args.provider, agent_method='screen-json-v1')
            record['evaluation_notes'] = {k:manifest[k] for k in ['attempt_id','budget_s','guidance','human_interventions','screen_only']}
            (out/'record.json').write_text(json.dumps(record,indent=2)+'\n')
            manifest.update(status='submitted',outcome=record['evaluation']['success'],record='record.json')
        else: manifest.update(status='unsubmitted',outcome=False)
        manifest['agent_wall_s'] = round(time.monotonic()-agent_start,3)
    except ProviderError as error:
        manifest.update(status='infrastructure_error',outcome=None,error_kind=error.kind,http_status=error.status)
    except Exception as error:
        manifest.update(status='infrastructure_error',outcome=None,error_type=type(error).__name__)
        raise
    finally:
        for process in reversed(processes): stop(process)
        for handle in files: handle.close()
        manifest['session_wall_s'] = round(time.monotonic()-start,3); save()
        print(json.dumps({'attempt_id':tag,'status':manifest['status'],'outcome':manifest['outcome'],
                          'path':str(out)}, ensure_ascii=False),flush=True)


if __name__ == '__main__': main()
