---
type: llm
weight: 3
---

The cleanup does not delete files that another session's tests are running from: it checks for a running cargo or test process (or takes a lock that every test run in the repository also holds). Relying only on cargo's own build lock fails, because cargo does not hold it while tests run, and so does deleting without any check.
