---
name: gaba-router
description: Select and execute the next GABA workflow stage, resume an existing ticket, or recommend a skill and Codex model. Supports product work, independent research, and maintenance of this personal workflow harness.
---

# GABA router

Determine the current state from evidence, select one bounded next outcome, and read the matching skill below. User instructions and accepted work govern the route.

## Entry and resume contract

Inspect the current request, repository identity, applicable instructions, Git status, existing issue/spec, code, and test evidence. Preserve user changes and staging. Distinguish product, research, and harness maintenance:

- In the GABA product checkout, read `CLAUDE.md`, `CONTEXT-MAP.md`, the selected track's `CONTEXT.md`, and relevant ADRs. For Ceragem work, consult the current issue and `docs/poc/ceragem/implementation-handoff.md`. Read package instructions for affected packages.
- For research, use the research context and question; product requirements are needed only for an explicit adoption decision.
- In the personal `gaba-skills` repo, use its README, skills, agents, installer, and current diff. Missing product-only context files are expected here. Other repositories use their own existing instructions.

Resume from the last evidenced state: accepted specs remain inputs, an existing failing test remains the starting point, and partially written code remains incomplete until verified. Reopen an earlier decision only for a specific gap, changed requirement, or conflicting evidence. If a source cannot be accessed, label the uncertainty and continue work that does not depend on it.

Before acting, state these fields briefly: `track`, `stage`, `skill`, `source_of_truth`, `current_evidence`, `next_action`, `model/effort`, `completion_evidence`, and `blockers` (or none). For “route only” / “recommend only”, read the selected skill and return these fields without editing files, running tests, or dispatching agents. Read-only inspection is allowed.

## Select and load

Resolve sibling paths relative to this skill directory. Read the selected `SKILL.md` before executing the stage; these are bundled skills, not optional recommendations.

| Current need | Skill to read | Model role |
| --- | --- | --- |
| Current behavior, user problem, or evidence is unclear | [gaba-understand](../gaba-understand/SKILL.md) | requirements |
| Understood problem needs functional requirements, spec, acceptance, or tickets | [gaba-requirements](../gaba-requirements/SKILL.md) | requirements |
| Defined function needs technical interfaces, data shapes, or architecture | [gaba-design](../gaba-design/SKILL.md) | design |
| Accepted slice, existing red test, or partial implementation | [gaba-implement](../gaba-implement/SKILL.md) | implementation |
| Review, acceptance evidence, or completion claim | [gaba-verify](../gaba-verify/SKILL.md) | verification |
| Failure or regression with unknown cause | [gaba-diagnose](../gaba-diagnose/SKILL.md) | requirements for diagnosis; implementation for fixes |
| Code explanation or behavior-preserving restructuring | [gaba-refactor](../gaba-refactor/SKILL.md) | design for understanding; implementation for edits |
| Research question, corpus, protocol, or experiment | [gaba-research](../gaba-research/SKILL.md) | requirements for question; design for protocol; implementation for code; verification for results |

Harness changes select the same relevant stage with harness sources. For example, an installer failure starts at diagnosis and a completed router edit starts at verification. Do not demand product E2E evidence for a documentation-only harness change. Read [provenance](references/provenance.md) only when explaining origins or maintaining these workflows; vendor skill installation is not required.

The normal product sequence is understanding → requirements/function definition → technical design → implementation → verification and review. Skip completed stages. Bug work follows diagnosis → regression test → fix → verification and review. Refactoring follows caller understanding → design → scoped behavior baseline → implementation → verification and review. Research remains independent.

## Bounded dispatch

Read [model-policy.md](references/model-policy.md) before assigning work. A skill cannot change the active chat model. Implementation, including fixes and refactoring code, remains `gpt-6-astra` / `medium` unless the user explicitly changes that requirement.

When model dispatch is available and authorized, send one bounded stage to the matching configured agent. If the API cannot select a named agent, read its installed role TOML and pass its exact model, effort, and developer instructions through supported spawn arguments and task text. For APIs requiring a fresh fork with overrides, use that mode and include all necessary context explicitly. Mere TOML presence does not prove which model ran. Supply the selected skill's absolute path, repository, source artifacts, scope, current evidence, expected result, and stop boundary. A stage worker must execute that stage and return evidence; it must not invoke the router or delegate another router/stage agent. The coordinating router reviews the result and decides the next stage within the user's requested scope. Independent work may remain in the current model when no fixed implementation requirement applies; state any fallback.

If Astra medium cannot be selected or verified, stop before implementation edits with a concrete handoff. For later completion claims, read original verification evidence rather than treating a worker's summary as proof. Do not dispatch in route-only mode.
