---
name: gaba-research
description: Run an independent GABA research workflow from question and evidence design through reproducible analysis. Use for literature investigation, detection hypotheses, corpus design, or experiments; product adoption is a separate decision.
---

# Research independently

Start from the research question and research context, not product acceptance criteria. Identify the hypothesis, competing explanations, measurable outcome, and what result would change the conclusion. For a literature-only question, search primary sources, track provenance and limitations, distinguish facts from inference, and deliver a sourced answer without inventing an experiment.

For experiments, define the protocol before inspecting held-out results: corpus and sampling axes, independent factual annotations, splits, metrics, baselines, configuration, seeds, and stopping condition. Keep policy-derived Layer 2 judgments outside Layer 1 factual labels and engine scores. Prevent evaluation examples or labels from leaking into tuning.

Read [gaba-implement](../gaba-implement/SKILL.md) before engine or experiment-code edits; Astra medium applies to implementation. Preserve raw inputs, outputs, and environment so another run can reproduce the result. Read [gaba-verify](../gaba-verify/SKILL.md) and its research contract before concluding; report errors by axis, limitations, and hypotheses rejected as well as supported.

Return the answer or experiment result with source/corpus revision, protocol, original evidence, replay steps, and uncertainty. A research conclusion enters the product track only through an explicit adoption decision. Resume from an existing frozen protocol or experiment rather than generating product tickets by default.
