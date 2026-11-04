# Codex model policy

Initial routing policy, 2026-11-04. These are Codex model IDs and reasoning settings, not claims that a benchmark measured GABA itself. Keep the user's explicit model choice above this default policy.

| Stage | Personal Codex agent | Initial model / effort | Why this level |
| --- | --- | --- | --- |
| Understanding and requirements/function definition | `gaba_requirements` | `gpt-6.1-sol` / `high` | Multi-source interpretation and ambiguity resolution need strong reasoning; Sol approaches Astra on published complex work at lower cost. |
| Technical design | `gaba_design` | `gpt-6.1-sol` / `xhigh` | Tradeoffs, interfaces, and test seams need deeper reasoning. No public benchmark directly tests GABA design decisions; this is an initial hypothesis. |
| Implementation, including fixes and refactoring | `gaba_implementation` | `gpt-6-astra` / `medium` | User-fixed requirement. Do not silently substitute another model or effort. |
| Verification and final verdict | `gaba_verification` | `gpt-6-astra` / `high` | Original evidence, cross-layer correlation, and claims about real computer use warrant an independent, deeper pass. |

For a routine, read-only collection subtask, `gpt-6.1-terra` / `medium` is a candidate. It does not issue the final verification verdict. If a task is already in the implementation stage, route directly to `gaba_implementation`; earlier-stage agents are not prerequisites.

## Evidence behind the defaults

- OpenAI reports GPT-6 Astra at 74.1% on DeepSWE v1.1, 57.9% on Terminal-Bench 4.0, and 72.6% on the OSWorld 2.0 offline set. The reported evaluation scores are the maximum at any effort, so they do not establish Astra-medium or Astra-high performance in GABA. [Astra evaluation](https://openai.com/index/gpt-6-astra/)
- OpenAI reports GPT-6.1 Sol matching Astra on DeepSWE v1.1 at roughly one-fifth the estimated API cost and coming within 2.1 percentage points on OSWorld 2.0 offline at maximum effort. This supports trying Sol for source-heavy reasoning and design, but does not measure requirements quality. [Sol evaluation](https://openai.com/index/introducing-gpt-6-1-sol/)
- OpenAI reports GPT-6.1 Terra improving on OSWorld 2.1 desktop workflows and reaching 50.3% on Terminal-Bench 4.0 at maximum effort. This supports trying it for bounded collection and UI driving; the published maximum-effort result does not establish its medium-effort result here. [Terra evaluation](https://openai.com/index/introducing-gpt-6-1-terra/)
- Official OpenAI documentation lists the GPT-6 model roles and supported reasoning efforts. Check the actual Codex model picker and agent availability before relying on a project agent. [GPT-6 guide](https://developers.openai.com/api/docs/guides/latest-model/gpt-6-astra.md), [Codex agent configuration](https://developers.openai.com/codex/agent-configuration/subagents)

## Local evaluation before changing a default

Use held-out GABA tasks from both tracks. Compare the same task with the same source revision, tools, time limit, prompt, and evidence rubric. Record model ID, effort, Codex version, skill revision, success, missed requirements, unsupported claims, human corrections, elapsed time, and usage. Product verification tasks must include a real Classic allow/mask/block case; research tasks must include a frozen corpus and expected factual annotations. Repeat the task enough to see variance and keep raw runs. Change one model or effort setting at a time; keep the router fixed during model comparisons. Benchmark results select candidates; these local results justify a policy change.
