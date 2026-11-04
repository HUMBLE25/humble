"""Test the standard CLI in an isolated home, including copied shared dependencies."""
from pathlib import Path
import argparse
import hashlib
import json
import os
import re
import shutil
import subprocess
import tempfile

parser = argparse.ArgumentParser()
parser.add_argument('--report', type=Path, required=True)
args = parser.parse_args()
root = Path(__file__).resolve().parents[1]
fixture = Path(tempfile.mkdtemp(prefix='humble-skills-cli-'))
env = dict(os.environ, USERPROFILE=str(fixture), HOME=str(fixture),
           CODEX_HOME=str(fixture / '.codex'), DISABLE_TELEMETRY='1', DO_NOT_TRACK='1')
npx = shutil.which('npx.cmd') or shutil.which('npx')
assert npx, 'npx unavailable'
command = [npx, '--yes', 'skills@1.7.6', 'add', str(root), '--skill', '*',
           '-a', 'codex', '-g', '-y', '--copy', '--json']
result = subprocess.run(command, env=env, cwd=fixture, capture_output=True,
                        creationflags=getattr(subprocess, 'CREATE_NO_WINDOW', 0))
(fixture / 'stdout.txt').write_bytes(result.stdout)
(fixture / 'stderr.txt').write_bytes(result.stderr)
assert result.returncode == 0, f'CLI exit {result.returncode}; logs: {fixture}'
installed = fixture / '.agents/skills'
assert installed.is_dir(), f'Unexpected global destination; inspect {fixture}'
def snapshot(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest()
            for p in folder.rglob('*') if p.is_file()}
expected = snapshot(root / 'skills')
actual = snapshot(installed)
missing = {p for p, digest in expected.items() if actual.get(p) != digest}
assert not missing, f'Missing or changed installed files: {missing}'
assert not any(p.is_symlink() for p in installed.rglob('*')), 'Copy install contains links'
entrypoints = sorted(installed.glob('*/SKILL.md'))
assert len(entrypoints) == len(list((root / 'skills').glob('*/SKILL.md')))
links = 0
for path in entrypoints:
    for target in re.findall(r'\[[^\]]*\]\(([^)]+)\)', path.read_text(encoding='utf-8')):
        if '://' not in target and not target.startswith('#'):
            assert (path.parent / target.split('#')[0]).exists(), f'Broken installed reference: {path}: {target}'
            links += 1
assert not (fixture / '.codex/agents').exists(), 'Standard CLI unexpectedly installed role TOMLs'
args.report.write_text(f'PASS: skills@1.7.6 local global --copy install; {len(entrypoints)} entries, '
    f'{len(expected)} source files byte-matched, {links} installed entrypoint links; no role TOMLs required\n'
    f'Destination: {installed}\nLogs: {fixture}\n', encoding='utf-8')
