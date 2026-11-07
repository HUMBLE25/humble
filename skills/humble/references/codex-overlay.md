# Codex compatibility overlay

This file is Humble's explicit adaptation layer. Vendored files are unchanged originals, including their foreign tool names and invocation flags. Apply host/system/developer instructions and the user's current scope first, then this overlay for compatibility, then the selected original procedure. Preserve original steps, deliverables, questions and completion criteria unless a listed adaptation applies. Report any additional deviation instead of silently abbreviating the procedure.

## File loading and invocation

The complete pack installs `$humble` and direct entry points for every bundled skill. Their `agents/openai.yaml` sets `allow_implicit_invocation: false`. An explicit entry-point request authorizes reading that procedure and its dependencies for this task. Original invocation metadata is historical. `$poteto-mode` and `$humble poteto-mode <task>` run the same complete original, principles and playbooks.

Translate `Skill("name")` or `/name` through [the dependency inventory](dependencies.json). Resolve within the calling original's source namespace first, never by an unrelated installed skill with the same name. Thus Matt `tdd` reads Matt's original; pstack `tdd` reads pstack's. For pstack cross-plugin dependencies, resolve `deslop`, `control-ui`, `control-cli` from cursor-team-kit; `orchestrate` from orchestrate; `cursor-sdk` from cursor-sdk. Direct wrappers namespace Matt as `matt-*`, Superpowers as `superpowers-*`, the two TDD entries as `matt-tdd` and `pstack-tdd`, and personal UI as `humble-computer-use`.

Resolve upstream relative `SKILL.md` references as `ORIGINAL.md`, using manifest original_path to path mapping. Other relative resources keep their original names and directory structure. The base of a playbook's `scripts/` path is its containing original skill directory, not the working product repository. Resolve repository-root paths such as `pstack/skills/...` under `vendor/pstack/`. Put the absolute original poteto-mode path and this adapter in worker briefs. Read applicable principles in full and all references on the selected branch. Never claim an unavailable Skill tool ran.

The shared store is the sibling `humble` directory, independent of whether installation is under `.agents/skills` or `.codex/skills`. A standalone wrapper requires that store; repair a missing store with `npx skills@1.7.6 add HUMBLE25/humble --skill '*' -a codex -g -y --copy`. Loading `$humble` alone still permits reading every bundled original; all-skills installation makes them directly callable too.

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

Before selecting a role, read `$CODEX_HOME/humble-models.json` (or `~/.codex/humble-models.json` when CODEX_HOME is unset) if present, using the validation rules in [Codex setup](setup-codex.md). Apply valid non-implementation overrides; the implementation constraint remains fixed.

Standard `npx skills` installs skills, not the repository's optional role TOMLs. No additional role installation is required: pass the table's model and effort directly to the supported delegation API. For `collaboration.spawn_agent`, use `fork_turns: "none"`, `model: "gpt-6-astra"`, `reasoning_effort: "medium"` for any code-writing worker and include the consolidated context in its brief. Respect the actual host schema and supported model list. The rule includes trivial edits, prototypes, performance work, arena code candidates and the hardest changes. Upstream fast/budget/hardest-task escalation never changes this implementation constraint. Reviewer roles remain distinct. A same-family panel is not evidence of cross-family agreement; report that limitation if the host lacks the original diverse models. `/setup-pstack` uses [Codex setup](setup-codex.md) instead of writing Cursor rules.

Translate Cursor `Task`, `generalPurpose`, `readonly`, and named agents into the host's supported delegation API and the role above. Use a fresh context where upstream requests independence. Read-only investigators retain read access to applicable connectors, with no write authorization. Bound concurrency to actual available slots; run waves when required. Report unavailable delegation as a limitation; a sequential self-review is not an independent review.

A handoff supplies: user objective and scope; absolute project and original-procedure paths; this overlay; task/spec and relevant context paths; current state and evidence; allowed mutations; role/model; exit criterion. Workers return artifacts, commands/results, unresolved questions and a next-stage handoff. Workers do not recursively invoke the router. When originals require internal investigators or review panels, the coordinator runs that fan-out and returns findings to the workflow, preserving the original separation; bounded stages do not erase these required agents. A diagnostic worker hands off before implementation edits when its configured role is not implementation.

## Cursor runtime adaptation

Read the selected original in full, keeping its procedure, checks and artifacts. Apply these substitutions only to unavailable host mechanics, and report an unmet capability rather than claiming parity.

- Cursor `create-skill` means the host's installed `skill-creator`; read it before authoring. If absent, report that authoring dependency and prepare a handoff. Do not invent a bundled Cursor built-in.
- `TodoWrite` means the host's plan/todo tool or a maintained task checklist. Preserve the selected playbook's verbatim steps and explicit skips.
- `/loop`, cloud VMs, automations, Bugbot, video capture, and Cursor SDK runners are capabilities to check. Codex scheduling can substitute only when its actual tools support the requested lifecycle and the user authorized recurring work. Do not launch original Cursor cloud scripts as if they were a Codex backend. Without a supported runner, keep the planning/handoff artifacts and state that autonomous execution is blocked; do not silently shrink a cloud verification gate to local self-review.
- `orchestrate` includes its complete script and reference tree plus cursor-sdk documentation. Its original cloud runner requires Cursor API access, Bun and its locked packages, separately configured. A Codex-only run may use the same task graph, isolated workers and structured handoffs via available delegation, but must disclose the runtime substitution and any isolation or persistence gap. It must retain completion criteria.
- Cursor transcript paths mean the active task's host-provided transcript or scoped chat tools. Never scan another workspace's private chats to compensate for absent access. Transcript-based reflection/evals report missing evidence when unavailable.
- UI/CLI control uses the bundled control procedures with the available browser, PTY, app or project harness. Script sources being present does not establish their runtimes, credentials, network access, dependencies or OS compatibility. Check those before executing; install packages only within the task's authorization. No bundled runtime scripts are executed by pack installation.
- Source defaults for resets, cleanup, commits, external messages, merges and publishing remain bounded by the user's authorization and repository rules. A principle or playbook never expands permissions. Preserve unrelated work and checkpoints.

## Personal Windows procedure

For Windows UI work, read [background Windows verification](background-computer-use.md) before selecting a runtime. Prefer available Cua Driver background control for both router-selected procedures and direct `$humble-computer-use`; the referenced guide explicitly replaces the personal original's Sky initialization/activation on that path. Preserve its remaining workflow and verification intent under host instructions. Foreground fallback requires scope that permits taking control; a request to keep using the computer does not grant it.

The original personal tree remains byte-preserved. Cua Driver, `@oai/sky` and the authenticated elevated helper are external dependencies, not bundled software. Historical absolute paths and the GABA heading establish neither availability nor product policy. The guide records a narrow observed Cua trial, not cross-host or full product verification.
