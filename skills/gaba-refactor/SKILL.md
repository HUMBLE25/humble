---
name: gaba-refactor
description: Understand existing GABA code and plan or perform a focused behavior-preserving refactor. Use for code walkthroughs, architectural friction, or simplifying an established execution path.
---

# Understand before restructuring

Trace the requested entry point through state changes, external boundaries, and consumers. Describe responsibilities, contracts, dependencies, and failure behavior with source references. For an explanation-only request, answer from this map and stop.

For a refactor, identify a concrete cost such as duplicated rules, leaked implementation details, or coupling that obstructs a requested change. Propose the smallest boundary improvement and list behavior that must remain invariant. Preserve public interfaces unless a migration is explicitly in scope.

Establish baseline checks and add characterization coverage at observable seams where existing tests cannot protect the invariant. Read [gaba-implement](../gaba-implement/SKILL.md) before code edits; its Astra-medium constraint applies. Make small reversible steps, preserving behavior after each. Read [gaba-verify](../gaba-verify/SKILL.md) for caller review and fresh checks.

Done means the stated friction is reduced and preserved contracts are supported by evidence. Report residual uncertainty when characterization cannot observe a relevant boundary; an aesthetic rewrite alone is not a reason to expand scope.
