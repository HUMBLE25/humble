---
name: control-cli
description: "Build or adapt a local harness to drive, inspect, and profile an interactive CLI or TUI without external services. Use for CLI UX checks, startup regressions, memory leaks, hangs, prompt flows, or terminal demos."
---

# control-cli

This is the directly callable cursor-team-kit procedure in the Humble pack.
Read [the Codex adapter](../humble/references/codex-overlay.md), then read
[the complete original](../humble/vendor/pstack/cursor-team-kit/skills/control-cli/ORIGINAL.md) and follow it in full.
Resolve its references relative to that original, using the source namespace
`cursor-team-kit` and [dependency inventory](../humble/references/dependencies.json).
Read each applicable leaf, playbook, and supporting reference; this entry point
does not replace or summarize their methodology. Report unavailable runtime
capabilities before the dependent step, and retain its unmet verification gate.

The sibling `humble` directory holds shared originals and must be installed with
this entry point. Before reading, check that the adapter and original exist.
If missing, stop and give this repair command, then retry after installation:
`npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy`.
