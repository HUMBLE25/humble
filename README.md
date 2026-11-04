# GABA personal Codex skills

Personal, private home for the GABA workflow router. This repository contains agent instructions only; product code stays in `Rutile-Corp/GABA`.

## Install on Windows

From this checkout, run:

```powershell
powershell -NoProfile -File .\scripts\install.ps1
```

The script installs `skills/gaba-router` to `~/.codex/skills/gaba-router` and the four model-pinned agents to `~/.codex/agents`. It stops if a destination contains different files. To replace installed copies after editing this repository, review your diff, then run `install.ps1 -Force`. Restart or refresh Codex so it discovers the updated skill and agents.

Use `$gaba-router` while working in a GABA checkout. It reads that checkout's `CLAUDE.md`, `CONTEXT-MAP.md`, issues, and code, then resumes the current stage. [Model choices and benchmark limits](skills/gaba-router/references/model-policy.md) and [verification evidence](skills/gaba-router/references/verification.md) are maintained with the skill.

The router can recommend installed Matt Pocock skills that require explicit invocation. It does not claim to have run them automatically. For implementation, the `gaba_implementation` agent pins `gpt-6-astra` at `medium`; the router stops before code edits if that model and effort cannot be selected.
