# Verification contracts

Use the relevant contract to make a completion claim. Apply the repository's current QA and E2E guides; this reference states what the router needs to ask for, not a replacement runbook.

## Product implementation

1. Pin the issue and acceptance criterion, source revision including any uncommitted patch, candidate executable/DLL hashes, machine and app version, policy bundle/ETag, input fixture, and expected allow/mask/block outcome.
2. Run the smallest meaningful automated check and inspect its fresh full output. For an end-to-end Classic claim, drive the normal user-facing app with `computer-use-no-limit` when available and follow `docs/poc/ceragem/e2e/README.md` and `docs/product/qa-guide.md`.
3. Preserve the original UI observation, local enforcement record, server/audit event, and approved outgoing-copy evidence where the claim requires proof of what actually left the app. Join observations by time, PID, request/correlation ID, and policy version. A masked screen alone does not establish a protected send.
4. Report each criterion as PASS, FAIL, BLOCKED, or NOT RUN with evidence paths and a replay command/procedure. Record baseline restoration after live testing. Distinguish functional success from compatibility, failure-mode, installation, and update evidence.

`computer-use-no-limit` is the UI driver and observer. The case definition and verdict belong to the GABA verification procedure. Follow the UI skill's own instructions before controlling the computer.

## Detection research

Pin the corpus revision, event-stream inputs, factual annotations, axis coverage, engine revision/configuration, command, seed, and environment. Retain raw predictions and compare them with independent Layer 1 labels on held-out items. Report counts and errors by axis, including false positives and false negatives, with the exact replay procedure. Keep policy-derived Layer 2 judgments outside the Layer 1 engine score. A product E2E result does not substitute for research evidence.

## Completion language

Run the check immediately before making its claim, inspect the output, and state what was actually observed. If a required surface could not be observed, mark it unavailable or NOT RUN. This adopts the fresh-evidence gate in [Superpowers verification-before-completion](https://github.com/obra/superpowers/blob/main/skills/verification-before-completion/SKILL.md).
