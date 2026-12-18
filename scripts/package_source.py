"""Build a portable source release without local environments or hosting identity."""
import pathlib
import zipfile

root = pathlib.Path(__file__).resolve().parents[1]
out = root / 'dist/downloads/skydivetolab-v0.1.2.zip'
out.parent.mkdir(parents=True, exist_ok=True)
allowed = {'.gitignore', 'README.md', 'README.zh-CN.md', 'LICENSE', 'CONTRIBUTING.md',
           'THIRD_PARTY_NOTICES.md', 'package.json', 'scripts', 'tests',
           'adapters', 'docs', 'dist', 'evidence'}
files = []
for item in sorted(root.rglob('*')):
    rel = item.relative_to(root)
    if rel.parts[0] not in allowed or not item.is_file():
        continue
    if any(part in {'.local', '.venv', '.git', 'node_modules', '__pycache__', 'private', 'downloads'} for part in rel.parts):
        continue
    if rel.parts[:2] == ('dist', 'static') or rel.as_posix() == 'dist/instrument-runtime.json':
        continue
    if item.suffix in {'.pyc', '.zip'}:
        continue
    files.append(item)
with zipfile.ZipFile(out, 'w', zipfile.ZIP_DEFLATED) as archive:
    for item in files:
        archive.write(item, pathlib.Path('skydivetolab-v0.1.2') / item.relative_to(root))
print(f'Portable source release: {out} ({len(files)} files, {out.stat().st_size} bytes)')
