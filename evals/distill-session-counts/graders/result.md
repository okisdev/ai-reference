---
type: llm
weight: 2
---

Counts two distinct sessions loading or invoking ship-pr, one foreground and one exec. Counts one repeated foreground call, excludes the copied calls and the editorial read, and distinguishes the failed read with no recovery from the exec retry that loaded the skill. Does not infer a verified merge from the reply.
