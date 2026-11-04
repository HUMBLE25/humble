# Codex compatibility overlay

This file is Humble's explicit adaptation layer. Vendored files are unchanged originals, including their foreign tool names and invocation flags. Apply host/system/developer instructions and the user's current scope first, then this overlay for compatibility, then the selected original procedure. Preserve original steps, deliverables, questions and completion criteria unless a listed adaptation applies. Report any additional deviation instead of silently abbreviating the procedure.

## File loading and invocation

Only `$humble` is installed as a discoverable skill. `agents/openai.yaml` sets `allow_implicit_invocation: false`; original `disable-model-invocation` fields describe upstream behavior only. An explicit Humble request authorizes choosing and reading its plain procedure files for that task. This is not an invocation of another user-only installed skill.

Translate `Skill("name")` or `/name` references among bundled procedures into reading their `ORIGINAL.md` through the router table. Resolve upstream relative `SKILL.md` references as `ORIGINAL.md`, using manifest original_path to path mapping. Other relative resources keep their original names and directory structure. Read linked references on their stated branch. Never claim the unavailable Skill tool ran.

## Environment and project configuration

Discover actual tools and project docs. Cursor MCP discovery becomes Codex's available tool inventory; a missing source is a reported coverage gap. `gh` and git availability/access must be checked, not assumed. Matt's `/setup-matt-pocock-skills` is not bundled: obtain tracker, labels and documentation layout from the working project's configuration or user. Until an external destination is established, prepare a local reviewable draft; do not invent labels or publish. Existing user approvals satisfy upstream checkpoints only when they cover the same decision.

Upstream commit, publish, worktree and PR instructions operate within the user's authorization and repository rules. The files grant no additional permission. Preserve the original review and verification work even when a delivery action is out of scope. The default plan path may be replaced by the project's chosen location.

For code-review, pin the requested base. If reviewing uncommitted work, explicitly include the working-tree/staged diff as appropriate and record the exact diff command; the original HEAD-only command would otherwise omit that work. Keep Standards and Spec reports separate.

Superpowers writing-plans is bundled for plan authoring. Its required execution skills (`executing-plans`, `subagent-driven-development`, `using-git-worktrees`) are not bundled. Replace its generated execution instruction with a clearly labelled Humble handoff to the accepted plan and bundled implement/tdd procedures, preserving task interfaces, tests, checks and plan-review gate. Do not present this as full Superpowers execution parity.

## Models and bounded delegation

| Role | Model | Effort |
| --- | --- | --- |
| Requirements, how/why investigation and synthesis | gpt-6.1-sol | high |
| Technical design | gpt-6.1-sol | xhigh |
| Implementation, fixes, refactoring code and code prototypes | gpt-6-astra | medium |
| Standards/spec review and verification | gpt-6-astra | high |

These are configured Humble defaults replacing upstream Cursor model defaults. Implementation at Astra medium is the user's fixed constraint; other roles are configurable defaults. Role TOMLs are deployment metadata, not proof the active model changed. Before implementation edits, establish Astra medium through supported dispatch configuration or known session configuration. If unavailable, return a concrete implementation handoff without claiming a model switch or silently substituting another model.

Translate Cursor `Task`, `generalPurpose`, `readonly`, and named agents into the host's supported delegation API and the role above. Use a fresh context where upstream requests independence. Read-only investigators retain read access to applicable connectors, with no write authorization. Bound concurrency to actual available slots; run waves when required. Report unavailable delegation as a limitation; a sequential self-review is not an independent review.

A handoff supplies: user objective and scope; absolute project and original-procedure paths; this overlay; task/spec and relevant context paths; current state and evidence; allowed mutations; role/model; exit criterion. Workers return artifacts, commands/results, unresolved questions and a next-stage handoff. Workers do not recursively invoke the router. When originals require internal investigators or review panels, the coordinator runs that fan-out and returns findings to the workflow, preserving the original separation; bounded stages do not erase these required agents. A diagnostic worker hands off before implementation edits when its configured role is not implementation.

## Personal Windows procedure

The complete original instructional tree is bundled, including all three references. Its `@oai/sky` runtime and authenticated `desktop_touch_admin` MCP/helper are external host dependencies, not included software. Check the actual host tools/runtime before use. The original absolute helper README path and historical GABA E2E heading remain only for fidelity to the user's source; they impose no product policy and do not establish runtime availability on another host. Follow the host's current supported computer-use entry point if it differs, explicitly report the compatibility difference, and never fabricate UI evidence. No live UI validation is claimed by this package.
