---
name: gaba-diagnose
description: Diagnose a GABA failure or regression and establish a reproducible root cause before fixing it. Use for broken, failing, slow, or intermittent behavior.
---

# Diagnose before patching

Capture expected versus observed behavior, exact input, environment, revision, and failure output. Reproduce at the smallest useful boundary; if reproduction is unavailable, state what evidence is missing and collect what remains accessible.

Trace the failing path and compare a known-good case or revision. Keep hypotheses distinct from observations. Test one discriminating hypothesis at a time and record the result; change the hypothesis when evidence contradicts it. After two experiments with no new evidence, reassess the reproduction and boundary before adding more changes.

Diagnosis is ready for a fix when a causal explanation predicts the failure and a regression test or deterministic replay exposes it. Read [gaba-implement](../gaba-implement/SKILL.md) before making a behavioral fix; its Astra-medium constraint applies. Route a bounded fix with the reproducer, root cause, and preserved behavior. Then read [gaba-verify](../gaba-verify/SKILL.md) to verify the original failure and relevant neighboring cases.

For a diagnosis-only request, return evidence, confidence, and the proposed fix without editing implementation. A failed experiment is not a verified root cause.
