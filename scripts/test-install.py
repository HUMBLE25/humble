"""Exercise installer in fresh isolated destinations, never the user's Codex home."""
from pathlib import Path
import hashlib, shutil, subprocess, tempfile, argparse
PROCESS_FLAGS = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
root = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser()
parser.add_argument('--report', type=Path)
args = parser.parse_args()
base = Path(tempfile.mkdtemp(prefix='humble-install-'))
shell = shutil.which('pwsh') or shutil.which('powershell')
assert shell, 'PowerShell unavailable'
def run(destination, force=False, success=True):
    args = [shell, '-NoProfile', '-File', str(root/'scripts/install.ps1'), '-DestinationRoot', str(destination)]
    if force: args.append('-Force')
    result = subprocess.run(args, capture_output=True, creationflags=PROCESS_FLAGS)
    assert (result.returncode == 0) == success, result.stderr
    return result

def snapshot(folder):
    return {p.relative_to(folder).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in folder.rglob('*') if p.is_file()}

fresh = base/'fresh'
run(fresh)
expected = snapshot(root/'skills')
assert snapshot(fresh/'skills') == expected
assert len(list((fresh/'agents').glob('humble-*.toml'))) == 4
assert len(list(fresh.rglob('SKILL.md'))) == len(list((root/'skills').glob('*/SKILL.md')))
before = snapshot(fresh)
run(fresh)
assert snapshot(fresh) == before
late = base/'late-conflict'
conflict = late/'agents/humble-verification.toml'
conflict.parent.mkdir(parents=True)
conflict.write_text('user edit', encoding='utf-8')
before = snapshot(late)
run(late, success=False)
assert snapshot(late) == before
run(late, force=True)
assert snapshot(late/'skills') == expected
file_parent = base/'file-parent'
file_parent.mkdir();(file_parent/'skills').write_text('preserve', encoding='utf-8')
run(file_parent, force=True, success=False)
assert snapshot(file_parent) == {'skills': hashlib.sha256(b'preserve').hexdigest()}
dir_conflict = base/'directory-conflict'
(dir_conflict/'skills/humble/SKILL.md').mkdir(parents=True)
run(dir_conflict, force=True, success=False)
assert snapshot(dir_conflict) == {}
unrelated=fresh/'skills/unrelated.txt';unrelated.write_text('keep',encoding='utf-8')
run(fresh,force=True)
assert unrelated.read_text()=='keep'
(args.report or base/'RESULT.txt').write_text('PASS: fresh install, identical reinstall, late conflict no partial writes, forced replacement, parent-file conflict, target-directory conflict, unrelated preservation\n', encoding='utf-8')
