---
name: gaba-design
description: Design GABA technical interfaces, data shapes, and architecture from defined functional requirements. Use for technical tradeoffs, blast-radius analysis, or a decision-focused prototype.
---

# Design an implementable slice

Read the accepted requirements and current code at the affected boundary. Identify domain terms, invariants, caller contracts, data ownership, failure paths, and the test seam before proposing an interface. Use existing design and ADRs as inputs; revise only a concrete gap or conflict.

Compare meaningful alternatives by complexity, compatibility, observability, and migration cost. Record the selected behavior and the reason. Describe inputs, outputs, errors, permissions, and state transitions only where they affect acceptance.

Specify concrete interfaces and data shapes and trace the blast radius through callers, storage, and integration boundaries. If uncertainty warrants a prototype, give it a decision question and an explicit throwaway boundary. Refine the existing vertical issues only where this design changes their seams or dependencies; keep a runnable first slice. Write decisions so an implementer unfamiliar with the discussion can proceed.

Exit with interfaces, data shapes, blast radius, tradeoff rationale, and a verification approach for the next issue; open design decisions have an explicit owner or blocking effect. Writing a local plan does not authorize publishing an issue or changing product scope.
