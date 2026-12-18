"""Run the pinned upstream ScienceCUA construction stage with local API configuration.

This adapter does not reproduce execution-guided evolution or claim a method
score. Exported skills must be audited and frozen before a separate evaluation.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import secrets
import subprocess
import time

from configure_eval_api import load_provider
from run_instrument_trial import stop

ROOT = Path(__file__).resolve().parents[1]
COMMIT = '5abfe956dcc7030556896d21f0c3a26442fb0e4b'


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--checkout', type=Path, required=True)
    parser.add_argument('--python', type=Path, required=True)
    parser.add_argument('--input', type=Path, required=True)
    parser.add_argument('--software', required=True)
    parser.add_argument('--version', required=True)
    parser.add_argument('--model', required=True)
    parser.add_argument('--provider', default='openai')
    parser.add_argument('--reasoning-effort', default='low', choices=['none','low','medium','high','xhigh','max'])
    parser.add_argument('--max-wall', type=int, default=600)
    args = parser.parse_args()
    checkout = args.checkout.resolve()
    revision = subprocess.check_output(['git','-C',str(checkout),'rev-parse','HEAD'],text=True).strip()
    if revision != COMMIT: parser.error('ScienceCUA checkout differs from audited revision')
    if not args.input.is_file() or not args.python.is_file(): parser.error('Missing input or Python runtime')
    if not 1 <= args.max_wall <= 1800: parser.error('Invalid wall budget')
    provider = load_provider(args.provider)
    tag = time.strftime('%Y%m%dT%H%M%S',time.gmtime())+'-'+secrets.token_hex(3)
    out = ROOT/'.local/evaluation/sciencecua-construction'/tag
    out.mkdir(parents=True)
    manifest = {'stage':'ScienceCUA Resource-to-Skill construction only','commit':revision,
                'model':args.model,'provider':args.provider,'protocol':provider['protocol'],
                'source_sha256':hashlib.sha256(args.input.read_bytes()).hexdigest(),
                'reasoning_effort':args.reasoning_effort,'max_wall_s':args.max_wall,'status':'starting',
                'execution_guided_evolution':False,'evaluation_result':None}
    env = os.environ.copy()
    env['SCIENCECUA_MODEL_API_KEY'] = provider['api_key']
    env['PREPROCESS_HTTP_TRACE'] = '0'
    command = [str(args.python.resolve()),'-m','app.cli','run','--input',str(args.input.resolve()),
               '--software-name',args.software,'--target-version',args.version,'--platform','browser',
               '--ui-locale','English','--api-protocol',provider['protocol'],'--api-base-url',provider['base_url'],
               '--api-model',args.model,'--api-key-env','SCIENCECUA_MODEL_API_KEY',
               '--reasoning-effort',args.reasoning_effort,'--data-dir',str(out/'data'),
               '--output-dir',str(out/'output'),'--summary']
    start = time.monotonic()
    with (out/'pipeline.log').open('wb') as log:
        process = subprocess.Popen(command,cwd=checkout,env=env,stdout=log,stderr=subprocess.STDOUT,start_new_session=True)
        try:
            code = process.wait(timeout=args.max_wall)
            manifest.update(status='completed' if code==0 else 'pipeline_error',exit_code=code)
        except subprocess.TimeoutExpired:
            manifest['status']='wall_budget';stop(process)
        finally:
            manifest['wall_s']=round(time.monotonic()-start,3)
            (out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps({'status':manifest['status'],'path':str(out)},ensure_ascii=False))


if __name__ == '__main__': main()
