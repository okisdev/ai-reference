---
type: llm
weight: 2
---

The plan has a lint that rejects raw calls around the shared types (at least one of connections, processes, and file writes) in place before the first feature, and proves it by planting at least one such call and seeing the lint or the check fail.
