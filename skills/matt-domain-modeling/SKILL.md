---
name: matt-domain-modeling
description: "Build and sharpen a project's domain model. Use when discussing codebase terminology, writing or editing a GLOSSARY.md, or recording or editing an ADR."
---

# matt-domain-modeling

This is the directly callable matt procedure in the Humble pack.
Read [the Codex adapter](../humble/references/codex-overlay.md), then read
[the complete original](../humble/vendor/matt/skills/engineering/domain-modeling/ORIGINAL.md) and follow it in full.
Resolve its references relative to that original, using the source namespace
`matt` and [dependency inventory](../humble/references/dependencies.json).
Read each applicable leaf, playbook, and supporting reference; this entry point
does not replace or summarize their methodology. Report unavailable runtime
capabilities before the dependent step, and retain its unmet verification gate.

The sibling `humble` directory holds shared originals and must be installed with
this entry point. Before reading, check that the adapter and original exist.
If missing, stop and give this repair command, then retry after installation:
`npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy`.
