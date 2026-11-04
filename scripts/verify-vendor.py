"""Validate bundled integrity and optional equality to pinned source repositories."""
from pathlib import Path
import argparse, hashlib, json, re, subprocess, tomllib
parser = argparse.ArgumentParser()
parser.add_argument('--upstream-root', type=Path)
parser.add_argument('--personal-source', type=Path)
parser.add_argument('--report', type=Path)
args = parser.parse_args()
PROCESS_FLAGS = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
root = Path(__file__).resolve().parents[1]
base = root / 'skills/humble'
manifest = json.loads((base / 'manifest.json').read_text(encoding='utf-8'))
sources = {s['id']: s for s in manifest['sources']}
if args.upstream_root:
    for source in sources.values():
        if source['id'] == 'personal':
            continue
        paths = subprocess.check_output(['git', '-C', str(args.upstream_root / source['id']), 'ls-tree', '-r', '--name-only', source['commit']], text=True, creationflags=PROCESS_FLAGS).splitlines()
        selected = {p for p in paths if any(p.startswith(x) if x.endswith('/') else p == x for x in source['selection'])}
        recorded = {f['original_path'] for f in manifest['files'] if f['source'] == source['id']}
        assert selected == recorded, f"Incomplete source selection: {source['id']}: {selected ^ recorded}"
expected = set()
for entry in manifest['files']:
    path = (base / entry['path']).resolve()
    assert path.is_relative_to(base / 'vendor'), entry['path']
    assert path not in expected, f'Duplicate: {path}'
    expected.add(path)
    data = path.read_bytes()
    assert hashlib.sha256(data).hexdigest() == entry['sha256'], f'Hash mismatch: {path}'
    if entry['source'] != 'personal' and args.upstream_root:
        source = sources[entry['source']]
        original = subprocess.check_output(['git', '-C', str(args.upstream_root / entry['source']), 'show', source['commit'] + ':' + entry['original_path']], creationflags=PROCESS_FLAGS)
        assert data == original, f'Upstream mismatch: {path}'
    if entry['source'] == 'personal' and args.personal_source:
        original = args.personal_source / Path(entry['original_path']).relative_to('computer-use-no-limit')
        assert data == original.read_bytes(), f'Personal snapshot mismatch: {path}'
actual = {p.resolve() for p in (base / 'vendor').rglob('*') if p.is_file()}
assert expected == actual, f'Unrecorded/missing vendor files: {expected ^ actual}'
inventory = json.loads((base / 'references/dependencies.json').read_text(encoding='utf-8'))
entries = inventory['entries']
entrypaths = {root / 'skills' / e['entrypoint'] / 'SKILL.md' for e in entries}
assert len(entrypaths) == len(entries), 'Duplicate entrypoint name'
assert set((root / 'skills').rglob('SKILL.md')) == entrypaths | {base / 'SKILL.md'}, 'Unexpected/missing discoverable skill'
originals = {(f['source'], f['original_path']) for f in manifest['files'] if f['original_path'].endswith('/SKILL.md')}
assert {(e['source'], e['original_path']) for e in entries} == originals, 'Every original must have a direct entrypoint'
for entry in entries:
    assert (base / entry['path']).is_file(), entry
    assert re.search(r'^name: ' + re.escape(entry['entrypoint']) + r'$', (root/'skills'/entry['entrypoint']/'SKILL.md').read_text(encoding='utf-8'), re.M)
links = 0
for path in [base / 'SKILL.md', *entrypaths, *(base / 'references').glob('*.md'), root / 'README.md']:
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        if '://' in target or target.startswith('#'):
            continue
        assert (path.parent / target.split('#')[0]).exists(), f'Broken local link: {path}: {target}'
        links += 1
roles = list((root / 'agents').glob('*.toml'))
assert len(roles) == 4
for path in roles:
    role = tomllib.loads(path.read_text(encoding='utf-8'))
    assert role['name'].startswith('humble_')
    if role['name'] == 'humble_implementation':
        assert (role['model'], role['model_reasoning_effort']) == ('gpt-6-astra', 'medium')
lines = [f'PASS: {len(expected)} vendor files, {links} maintained links, {len(entries) + 1} skill entry points, 4 role TOMLs']
if args.upstream_root:
    lines.append('PASS: public bytes equal pinned git blobs; selected source inventory complete')
if args.personal_source:
    lines.append('PASS: personal bytes equal source snapshot')
report = '\n'.join(lines) + '\n'
if args.report:
    args.report.write_text(report, encoding='utf-8')
else:
    print(report, end='')
