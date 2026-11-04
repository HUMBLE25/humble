---
name: gaba-requirements
description: Define GABA requirements and functional behavior, then decompose them into independently verifiable issues. Use after understanding the problem, for a specification, acceptance criteria, scope, or ticket triage.
---

# Define the function and acceptance

Use the current understanding, source evidence, and accepted decisions. Specify the user-visible behavior, scope and exclusions, success and failure examples, and constraints. Resolve uncertainties that change acceptance; keep assumptions visible. Preserve an accepted specification when resuming implementation.

Create or update the requested specification, then decompose it into vertical issues. Each issue has one demonstrable outcome, acceptance criteria, a test seam, dependencies, and evidence needed for completion. Triage existing issues before creating duplicates. Publish only when authorized; a local draft is sufficient for a planning request.

Exit with agreed acceptance, bounded scope, test seams, and independently verifiable issues. Where interface or data decisions prevent a useful split, mark the unresolved design question and use [gaba-design](../gaba-design/SKILL.md); refine the same issue set after design rather than generating a second plan. A bounded next issue may proceed while unrelated future decisions remain open.
