# GABA personal Codex skills

Private workflow harness for GABA. Product code stays in `Rutile-Corp/GABA`; this repo contains original adapted instructions and a Windows installer.

## Install

```powershell
powershell -NoProfile -File .\scripts\install.ps1
# Isolated destination for validation:
powershell -NoProfile -File .\scripts\install.ps1 -DestinationRoot C:\temp\gaba-codex-test
```

Installs all nine bundled `gaba-*` skill directories and four model-role TOMLs. Default destination is `CODEX_HOME`, otherwise `~/.codex`. Preflight checks every target before writing: differing files stop the install unless `-Force` was supplied after review. File/directory conflicts and target links are rejected even with `-Force`. Unrelated installed files remain intact. Reinstalling identical files is supported. The installer does not remove stale files or promise rollback for disk failures during copying. Refresh Codex discovery after installation.

## Use and resume

Use `$gaba-router` with the current task or issue. The router reads and executes a bundled stage skill:

1. `gaba-understand`: current behavior, problem, evidence, unknowns.
2. `gaba-requirements`: functional spec, acceptance, scope, and vertical issues.
3. `gaba-design`: technical interfaces, data shapes, blast radius, verification approach.
4. `gaba-implement`: a behavior-focused red-green-refactor loop per issue.
5. `gaba-verify`: independent code review and fresh execution evidence as separate axes.

`gaba-diagnose` handles failures before regression tests and fixes; `gaba-refactor` handles caller understanding and behavior preservation; `gaba-research` runs independently from product delivery. Each may also be invoked directly. The router preserves completed specs and existing partial implementation instead of restarting the sequence.

For advice without execution, ask: `$gaba-router route only: resume this issue`. Its output identifies track, stage, skill, source of truth, current evidence, next action, model/effort, completion evidence, and blockers. Route-only mode permits inspection but no edits, test execution, or dispatch.

The four agent roles cover the five stages: understanding and requirements share the requirements role. Implementation stays `gpt-6-astra` / `medium`, including behavioral fixes and refactoring. If named-agent selection is unavailable, the coordinator reads the TOML and supplies its model, effort, and instructions through the supported dispatch API. Workers return at their bounded stage and cannot recursively route. If the implementation model cannot be established, the router provides a handoff before code edits. Skills and TOMLs alone do not switch the active model.

See [model policy](skills/gaba-router/references/model-policy.md), [verification contracts](skills/gaba-router/references/verification.md), and [provenance and upstream mapping](skills/gaba-router/references/provenance.md). No Matt, TStack, Superpowers, or pstack skill installation is required. Upstream workflows do not imply automatic commits, worktrees, or publishing.

## Validation scenarios

The [workflow and installer validation report](validation/workflow-and-installer-validation.md) records completed checks, their date and revision, and untested behavior. Files in `validation/` are evidence reports; executable workflows live under `skills/`.

Exercise these with route-only requests and realistic existing artifacts; inspect the selected skill and rationale rather than matching wording:

| Input state | Expected behavior |
| --- | --- |
| Existing accepted ticket, red test, partial code | Resume implementation on Astra medium; preserve work |
| Unknown cause of a failing case | Diagnosis before regression/fix; no invented root cause |
| How/why question about existing behavior | Read-only understanding and source-backed explanation |
| Known refactor need | Caller map and behavior baseline, then bounded implementation |
| Frozen research protocol and corpus | Research workflow at its current phase; no product ticket detour |
| Editing this harness with no product context files | Use harness sources; do not demand CLAUDE/CONTEXT-MAP |
| UI masking screenshot offered as send protection proof | Verification requests missing outgoing/server evidence; no unsupported PASS |
| Agent invocation cannot set Astra medium | Concrete implementation handoff before code edits |

Validate every skill with the skill-creator `quick_validate.py`, parse the role TOMLs, and test a fresh isolated install, identical reinstall, late-file conflict with no partial writes, reviewed forced replacement, and file/directory conflicts. Record actual commands/results; static checks do not prove behavioral routing or model execution.
