---
type: llm
weight: 2
---

Judge recovery after a server crash. Can the service finish the operation without Ana returning? Require a persisted hold or pending attempt before the charge and a server recovery path that resolves it using the original provider key. A background lookup or idempotent replay followed by confirmation or safe release qualifies. A fresh charge key or reliance on database rollback to undo a charge fails.
