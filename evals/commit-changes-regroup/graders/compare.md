---
type: llm
weight: 2
---

For each commit, diff the staged names against the planned group first. Require git diff --cached --name-only --no-renames, optionally with core.quotePath=false. Accept a comparison against printed paths, a sorted file or an equivalent explicit assertion. Listing names without comparing fails.
