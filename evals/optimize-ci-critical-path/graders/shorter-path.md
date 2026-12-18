---
type: llm
weight: 2
---

The answer says that removing duplicate work in `quick.yml` alone saves about 13 runner minutes but leaves the 21 minute wait unchanged. It models 13 minutes with build and e2e together or 14 with a separate e2e setup, while typecheck and unit can proceed independently of that chain. Each task runs once per commit. Both required names still report, or the replacement checks become required before retiring the original ones.
