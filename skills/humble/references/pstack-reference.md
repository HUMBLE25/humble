# pstack executable source inventory

The [poteto-mode original](../vendor/pstack/pstack/skills/poteto-mode/ORIGINAL.md)
runs through `$poteto-mode` or `$humble poteto-mode` with the
[Codex adapter](codex-overlay.md). The entire pinned pstack tree is bundled,
including every principle, playbook, reference, agent and runtime script.

[The inventory](dependencies.json) maps each leaf to its direct
entry point and original. It includes cursor-team-kit deslop,
control-ui and control-cli, plus orchestrate and its cursor-sdk dependency.
Resolve names in their source namespace before cross-plugin lookup.
`matt-tdd` and `pstack-tdd` deliberately remain distinct.

Read applicable principles and playbooks in full.
Cursor's built-in create-skill maps to the host skill-creator; other runtime
features require capability checks. Bundling automation source
does not create an automation or install runtime dependencies.
