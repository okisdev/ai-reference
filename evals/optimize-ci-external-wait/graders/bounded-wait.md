---
type: llm
weight: 2
---

The answer replaces `sleep 900` with a poll for the exact published version that continues as soon as the registry serves it and fails at a deadline longer than the slowest observed 7 minutes, saving about 14 minutes on a median release. It keeps the install check and rejects both the larger runner and `sleep 180`, which would have been too short for 4 of the 40 releases.
