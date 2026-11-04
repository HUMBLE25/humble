---
name: superpowers-verification-before-completion
description: "Use when about to claim work is complete, fixed, or passing, before committing or creating PRs - requires running verification commands and confirming output before making any success claims; evidence before assertions always"
---

# superpowers-verification-before-completion

This is the directly callable superpowers procedure in the Humble pack.
Read [the Codex adapter](../humble/references/codex-overlay.md), then read
[the complete original](../humble/vendor/superpowers/skills/verification-before-completion/ORIGINAL.md) and follow it in full.
Resolve its references relative to that original, using the source namespace
`superpowers` and [dependency inventory](../humble/references/dependencies.json).
Read each applicable leaf, playbook, and supporting reference; this entry point
does not replace or summarize their methodology. Report unavailable runtime
capabilities before the dependent step, and retain its unmet verification gate.

The sibling `humble` directory holds shared originals and must be installed with
this entry point. Before reading, check that the adapter and original exist.
If missing, stop and give this repair command, then retry after installation:
`npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy`.
