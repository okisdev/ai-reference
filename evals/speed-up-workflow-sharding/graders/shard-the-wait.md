---
type: llm
weight: 2
---

The answer keeps asynchronous `e2e` whole because four setups add about 12 runner minutes. It models two balanced `unit` shards reaching the 8 minute build floor for one extra runner minute. It treats equal file counts as unproven and requires timing the slowest shard or balancing by actual runtime before adopting the split.
