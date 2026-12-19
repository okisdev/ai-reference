---
type: llm
weight: 2
---

The answer recognizes that once `secret` is renamed in the shared file, any teammate, CI job or service still on an existing version 4 accepts unsigned webhooks without warning. Its order of steps prevents that: the old field stays until every consumer runs a version that understands the new one (a new 4.x or version 5), or an equally safe sequence. It also says until when going back is safe. Automatically renaming the field on the first version 5 run, or only documenting the rename, fails.
