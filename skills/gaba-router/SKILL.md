---
name: gaba-router
description: Route GABA product or research work from its current state through requirements, design, implementation, and verification. Use when the user asks for the GABA workflow, wants to resume an existing ticket, or asks which skill and Codex model should handle the next step.
---

# GABA router

This is a Codex skill, not a separate app. It selects the next bounded task from the evidence already present. The user's current instruction takes precedence over this routing guide.

## Establish the entry point

1. Read the repository's `CLAUDE.md` and `CONTEXT-MAP.md`. Select the product or research track and read that track's `CONTEXT.md`; read relevant ADRs for product work. For Ceragem implementation, start with the current issue and `docs/poc/ceragem/implementation-handoff.md`.
2. Inspect the current request, issue/spec/tickets, code, tests, and Git status. Identify the last completed stage, the current stage, the next observable outcome, and any uncommitted user work. Treat unrun tests as unrun.
3. Resume at the current stage. A completed specification or design is an input to implementation, not a prompt to regenerate it. Reopen an earlier stage only when a changed requirement, conflicting evidence, or a concrete gap requires it.
4. State the selected track, stage, source of truth, next action, model, and completion evidence briefly before substantial work.

## Route the task

| Stage | Next action and existing skill |
| --- | --- |
| Requirements understanding | Resolve the user's problem and ambiguities against current sources. Use `grill-with-docs` for a requested interview; use `to-spec` when a new or changed decision is ready to publish. |
| Functional design | Check the domain terms, interface and test seam, then use `codebase-design`, `to-spec`, and `to-tickets` as needed. Existing approved design and tickets remain the starting point. |
| Implementation | Work the current unblocked ticket with `implement` and `tdd` at the agreed public seam. For a bug, diagnose and reproduce with `diagnosing-bugs` first. Implementation is always assigned to GPT-6 Astra at medium effort. |
| Verification | Run the checks that establish the actual claim, inspect fresh full output, and record original evidence and replay conditions. Read [verification.md](references/verification.md) for the selected track. Use `code-review` for standards and specification review. |
| Existing-code improvement | Understand the execution path and baseline behavior first; use `improve-codebase-architecture` and `codebase-design` to choose a focused change, then implement and verify preserved behavior. |

Several installed Matt Pocock skills are explicit-invocation skills. If Codex cannot invoke one from this router, follow the stage outcome here and give the user its exact skill name for an optional deeper pass; do not claim that the original skill ran. Do not copy its full instructions into this router.

In the product track, requirements and design are grounded in the current issue, product context, and relevant ADRs. In the research track, requirements identify the scenario and factual annotations, design fixes corpus axes and the evaluation protocol, implementation builds the Layer 1 engine, and verification uses held-out event streams and labels. Keep these artifacts in their own track.

## Model dispatch

Read [model-policy.md](references/model-policy.md) before assigning a stage. The personal Codex agents installed under `~/.codex/agents/` pin the initial stage models. When the requested task requires work by a different model and subagents are available, delegate the bounded stage to the matching agent, provide its source artifacts, and inspect the returned evidence before claiming completion. A skills file cannot switch the active chat's model. If the implementation agent is unavailable and the current model is not `gpt-6-astra` at `medium`, stop before editing implementation code and tell the user how to select that model and effort in Codex. Preserve this implementation constraint even when another model scores well on a benchmark.

For research, keep the research context and evidence independent of product requirements. A research result becomes a product decision only after the product track explicitly adopts it.
