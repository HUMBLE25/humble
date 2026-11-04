"""Regenerate pinned Cursor originals and direct entry points (requires PyYAML)."""
from pathlib import Path
import argparse
import hashlib
import json
import subprocess
import yaml

root = Path(__file__).resolve().parents[1]
base = root / 'skills/humble'
parser = argparse.ArgumentParser()
parser.add_argument('--pstack-source', type=Path, required=True)
args = parser.parse_args()
manifest = json.loads((base / 'manifest.json').read_text(encoding='utf-8'))
inventory_path = base / 'references/dependencies.json'
old_entries = json.loads(inventory_path.read_text(encoding='utf-8'))['entries'] if inventory_path.exists() else []
source = next(s for s in manifest['sources'] if s['id'] == 'pstack')
source['selection'] = ['pstack/', 'cursor-team-kit/LICENSE',
    'cursor-team-kit/skills/deslop/', 'cursor-team-kit/skills/control-ui/',
    'cursor-team-kit/skills/control-cli/', 'orchestrate/', 'cursor-sdk/']
flags = getattr(subprocess, 'CREATE_NO_WINDOW', 0)
def git(*args_):
    return subprocess.check_output(['git', '-C', str(args.pstack_source), *args_], creationflags=flags)

manifest['files'] = [f for f in manifest['files'] if f['source'] != 'pstack']
for original in git('ls-tree', '-r', '--name-only', source['commit']).decode().splitlines():
    if not any(original.startswith(p) if p.endswith('/') else original == p for p in source['selection']):
        continue
    data = git('show', source['commit'] + ':' + original)
    target = Path('vendor/pstack') / original
    if target.name == 'SKILL.md':
        target = target.with_name('ORIGINAL.md')
    path = base / target
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_bytes(data)
    manifest['files'].append(dict(source='pstack', original_path=original, path=target.as_posix(), sha256=hashlib.sha256(data).hexdigest()))

entries = []
for f in manifest['files']:
    if not f['original_path'].endswith('/SKILL.md'):
        continue
    text = (base / f['path']).read_text(encoding='utf-8')
    meta = yaml.safe_load(text.split('---', 2)[1])
    name = meta['name']
    namespace = f['original_path'].split('/')[0] if f['source'] == 'pstack' else f['source']
    entries.append(dict(name=name, namespace=namespace, source=f['source'], original_path=f['original_path'], path=f['path'], description=meta['description']))
for entry in entries:
    duplicate = sum(e['name'] == entry['name'] for e in entries) > 1
    entry['entrypoint'] = (entry['namespace'] + '-' if duplicate else '') + entry['name']
    if entry['source'] in ('matt', 'superpowers'):
        entry['entrypoint'] = entry['source'] + '-' + entry['name']
    if entry['source'] == 'personal':
        entry['entrypoint'] = 'humble-computer-use'
    folder = root / 'skills' / entry['entrypoint']
    folder.mkdir(parents=True, exist_ok=True)
    description = entry['description'].strip().replace('<', '').replace('>', '')
    if entry['entrypoint'] == 'cursor-sdk':
        description = 'Use the Cursor SDK to create and manage cloud agents, configure authentication, handle lifecycle events and errors, and build agent orchestration integrations. Requires Cursor API access; consult the Codex adapter before execution.'
    skill = f'''---
name: {entry['entrypoint']}
description: {json.dumps(description, ensure_ascii=False)}
---

# {entry['entrypoint']}

This is the directly callable {entry['namespace']} procedure in the Humble pack.
Read [the Codex adapter](../humble/references/codex-overlay.md), then read
[the complete original](../humble/{entry['path']}) and follow it in full.
Resolve its references relative to that original, using the source namespace
`{entry['namespace']}` and [dependency inventory](../humble/references/dependencies.json).
Read each applicable leaf, playbook, and supporting reference; this entry point
does not replace or summarize their methodology. Report unavailable runtime
capabilities before the dependent step, and retain its unmet verification gate.

The sibling `humble` directory holds shared originals and must be installed with
this entry point. Before reading, check that the adapter and original exist.
If missing, stop and give this repair command, then retry after installation:
`npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy`.
'''
    (folder / 'SKILL.md').write_text(skill, encoding='utf-8')
    (folder / 'agents').mkdir(exist_ok=True)
    (folder / 'agents/openai.yaml').write_text('policy:\n  allow_implicit_invocation: false\n', encoding='utf-8')

new_names = {e['entrypoint'] for e in entries}
for old in old_entries:
    if old['entrypoint'] in new_names:
        continue
    folder = (root / 'skills' / old['entrypoint']).resolve()
    assert folder.parent == (root / 'skills').resolve()
    (folder / 'SKILL.md').unlink()
    (folder / 'agents/openai.yaml').unlink()
    (folder / 'agents').rmdir()
    folder.rmdir()

manifest['files'].sort(key=lambda f: (f['source'], f['original_path']))
(base / 'manifest.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
inventory = {'format': 1, 'entries': sorted(entries, key=lambda e: e['entrypoint']),
    'resolution': 'Resolve names within the originating namespace first; pstack falls back to cursor-team-kit, orchestrate, cursor-sdk. SKILL.md filenames map to ORIGINAL.md.',
    'host_adaptations': ['create-skill -> host skill-creator', 'Cursor Task -> supported Codex delegation', 'setup-pstack -> references/setup-codex.md', '/loop and automations -> capability-checked Codex scheduling', 'Cursor transcripts -> scoped host chat access'],
    'external_runtime': ['Git/gh or Origin and repository authentication', 'Node/Bun and per-script locked dependencies', 'Cursor SDK/API authentication for original cloud runner', 'browser/CDP/PTY drivers', 'Java/TLC for statechart', 'personal Windows runtime/elevated helper']}
(base / 'references/dependencies.json').write_text(json.dumps(inventory, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
(root / 'validation/build-result.txt').write_text(f'Generated {len(entries)} direct entry points plus humble\n', encoding='utf-8')
