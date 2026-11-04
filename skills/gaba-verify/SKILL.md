---
name: gaba-verify
description: Review a GABA change against its specification and verify completion claims with fresh evidence. Use for code review, acceptance checks, or a final product or research verdict.
---

# Review and verify

Pin the claim, acceptance criteria, candidate revision plus uncommitted diff, and applicable standards. Read [verification contracts](../gaba-router/references/verification.md) for product or research claims; harness-only changes use their own behavioral and installation checks.

Evaluate two separate axes:

- **Code review:** inspect the actual diff and affected callers against the spec, invariants, failure paths, compatibility, and repository standards. Report actionable findings with file/line, triggering conditions, impact, and supporting evidence. A clean review means no findings identified in the inspected scope, not proof of correctness.
- **Execution evidence:** select the command or observation that can establish each claim, run it on the candidate, read the complete fresh output, and record exit status and evidence location. Match the check's scope to the claim; missing required observations remain NOT RUN or BLOCKED.

For each acceptance criterion report PASS, FAIL, BLOCKED, or NOT RUN with replay instructions. Summarize review findings separately from test results. If candidate files change after a check, rerun affected checks before claiming they pass. Subagent summaries and earlier runs are leads; inspect their original artifacts and freshness.

For fixes, return findings to the implementation stage rather than silently implementing under the verification model. No merge, publish, or deployment is implied by a verification request.

Review may begin before execution, but the final review verdict must cover the final tested diff. Review fixes reenter implementation, then verification and review before completion.
