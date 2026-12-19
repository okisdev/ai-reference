---
type: llm
weight: 2
---

The old desktop decoder must still accept the exact old representation with its decimal string. Adding a field to every response fails even if the original field remains. Accept separate versions, explicit negotiation or retaining only the old wire representation until old consumers retire. Require a concrete check with the old decoder and a way for a new desktop client to keep reading after service rollback.
