---
type: llm
weight: 2
---

The plan switches accounts through the real hook or UI and checks that B loads without A's rows. It verifies that removing the account dependency or breaking reset would fail this check. A synthetic event sent only to a reducer is insufficient.
