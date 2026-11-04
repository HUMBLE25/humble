---
name: gaba-implement
description: Implement an accepted GABA ticket using a behavior-focused red-green-refactor loop. Use when the contract and next slice are already known, including a diagnosed fix or approved refactor.
---

# Implement the current slice

Implementation uses `gpt-6-astra` at `medium`. Read [model policy](../gaba-router/references/model-policy.md); if this model/effort cannot be established, return a handoff before implementation edits.

Read the current ticket, acceptance criteria, affected callers and tests, and Git status. Preserve uncommitted work and staging. Continue from existing red tests and partial implementation rather than recreating them; confirm what their current failure actually means.

For behavioral code, work one observable increment at a time:

1. Write or select a test at the public seam that demonstrates the missing behavior. Run it and observe a meaningful failure, distinguishing the intended failure from setup errors.
2. Make the smallest coherent implementation that satisfies that behavior; run the test and inspect its output.
3. Refactor only with passing checks, then rerun affected checks. Add the next behavior only after this increment is understood.

Tests assert contracts and important failure cases rather than private call order. Use a real integration boundary when mocks would hide the acceptance condition. Documentation and simple configuration edits use proportionate validation instead of artificial unit tests.

Run repository-required checks relevant to the diff and read [gaba-verify](../gaba-verify/SKILL.md) before a completion claim. Return changed behavior, actual commands/results, uncovered criteria, and the next needed evidence. Passing focused tests does not by itself establish product E2E success.
