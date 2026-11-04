# Humble

Private personal workflow collection. One explicit `$humble` entry point selects original procedures; the working project's own docs supply its product rules. Original content stays intact so later customization can be deliberate.

## Install and use

```powershell
powershell -NoProfile -File .\scripts\install.ps1
# Isolated verification destination
powershell -NoProfile -File .\scripts\install.ps1 -DestinationRoot C:\temp\humble-codex-test
```

Installs only `skills/humble` and four `humble-*.toml` roles. Default is CODEX_HOME, otherwise ~/.codex. Every destination is preflighted before writes; differing files stop unless `-Force` follows review. Links and file/directory conflicts are rejected even with Force. Unrelated files remain intact. Installer does not remove legacy gaba-* installations or modify config.toml, and disk failures do not have transactional rollback. Refresh skill discovery after installation. Role activation depends on host support; copied TOMLs alone do not switch models.

Use `$humble <task>` to run a relevant original, or `$humble route only: <task>` for read-only routing advice. It resumes accepted specs and partial work. Implementation uses gpt-6-astra / medium. [Router](skills/humble/SKILL.md) lists all paths; [overlay](skills/humble/references/codex-overlay.md) makes every tool/model/invocation adaptation explicit.

## Selected originals

| Source | Selection |
| --- | --- |
| Matt Pocock | grilling, grill-with-docs, domain-modeling, to-spec, to-tickets, implement, tdd, codebase-design, improve-codebase-architecture, diagnosing-bugs, code-review; entire selected directories |
| pstack / Lauren Tan | how and why with complete own references; poteto-mode plus six original playbooks for reference only |
| Superpowers / Jesse Vincent | verification-before-completion, writing-plans |
| Personal | computer-use-no-limit and all three instructional references |

The [manifest](skills/humble/manifest.json) contains exact commit pins, paths and hashes. Original MIT licenses are retained. Personal source has no separate license and no redistribution permission is asserted. Public sources: [Matt](https://github.com/mattpocock/skills), [pstack](https://github.com/cursor/plugins/tree/main/pstack), [Superpowers](https://github.com/obra/superpowers).

Only Humble has a `SKILL.md`. Vendor `ORIGINAL.md` files preserve source bytes and are not separately discovered. Their original invocation metadata does not control Codex; Humble's `allow_implicit_invocation: false` does. [pstack reference limitations](skills/humble/references/pstack-reference.md) list omitted dependencies. No full Cursor/poteto or Superpowers execution parity is claimed. Windows runtime and elevated helper are external dependencies.

## Validation and history

```powershell
python .\scripts\verify-vendor.py --report C:\temp\humble-vendor-result.txt
python .\scripts\test-install.py --report C:\temp\humble-installer-result.txt
```

Create the report parent directory first. File reports avoid intermittent Windows console-handle issues; failed checks still exit nonzero.

[Current validation](validation/humble-validation.md) records observed packaging checks and limitations. The former abbreviated gaba-* source is retained in Git history, and its [old validation report](validation/historical/workflow-and-installer-validation.md) is a historical baseline, not evidence for Humble. This repository does not imply a product deployment or a tested end-to-end agent pipeline.
