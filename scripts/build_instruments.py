"""Prepare installed instrument frontends for static website hosting.

Generated third-party assets stay out of Git and the portable source ZIP.
Run setup_labosbench.py first to reproduce them from the pinned upstream.
"""
import argparse
import json
import pathlib
import shutil

ROOT = pathlib.Path(__file__).resolve().parents[1]
SOURCE = ROOT / '.local/labosbench/simulator-master/static'
DEST = ROOT / 'dist/static'
FOLDERS = {'sem':'sem', 'xrd':'xrd', 'eds':'eds', 'spm':'spm'}

if __name__ == '__main__':
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('--instruments', nargs='+', choices=list(FOLDERS), default=['xrd','eds'])
    args = p.parse_args()
    for instrument in args.instruments:
        folder = FOLDERS[instrument] + '_simulator'
        source = SOURCE / 'simulator' / folder
        if not source.is_dir():
            p.error('Install %s first with setup_labosbench.py' % instrument)
        target = DEST / 'simulator' / folder
        shutil.copytree(source, target, dirs_exist_ok=True)
        for html in target.glob('*.html'):
            text = html.read_text()
            addition = '<script type="module" src="/modules/labos-frame.mjs"></script>'
            if addition not in text:
                html.write_text(text.replace('</body>', addition + '</body>'))
        shutil.copy2(SOURCE / ('benchmark_' + instrument + '.js'), DEST / ('benchmark_' + instrument + '.js'))
        if instrument == 'sem':
            shutil.copy2(SOURCE / 'sem_single_step_api.js', DEST / 'sem_single_step_api.js')
    runtime = {'schema':'skydive-lab.instrument-runtime.v1',
               'upstream_commit':'1ce7e1bf49f8947d2b91142e573ce6ca653aea63',
               'instruments':args.instruments}
    (ROOT / 'dist/instrument-runtime.json').write_text(json.dumps(runtime, indent=2) + '\n')
    print('Static instrument bundle ready:', ', '.join(args.instruments))
