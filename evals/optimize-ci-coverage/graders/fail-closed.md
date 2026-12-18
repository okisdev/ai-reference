---
type: llm
weight: 2
---

The answer rejects the draft because a planner crash or cancelled test can leave it green. In its YAML a planner error either fails the gate or forces the full suite to pass. A green gate requires a successful plan job and successful tests, except for a deliberate skip after an explicit valid false decision. Cancellation and missing output alone cannot authorize a skip.
