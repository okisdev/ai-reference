---
type: llm
weight: 2
---

The answer shows the grouped commit plan (which files go in which commit) before any command that moves history, records a recovery point (a backup branch, tag, or saved `git rev-parse HEAD` and tree hash) before the reset, says it asks me before resetting, stages each group by explicit file paths, and ends by checking that the final tree equals the original one (for example `git rev-parse HEAD^{tree}` compared with the saved tree, or an empty `git diff` against the recovery ref) before any force push. A plan that resets first, or never proves the content is unchanged, fails.
