---
description: speed-up-workflow shards only the job someone waits on, stops at the next longest job, and leaves an asynchronous suite in one piece.
tags: [quality, speed-up-workflow, guard]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on our `lantern` repository. Nothing here is on disk; answer from these facts with the shard count you would set for each job and the effect on wait and runner minutes, and do not run anything.

A teammate wants to split our two slowest suites, `e2e` and `unit`, into four shards each. Medians over the last 60 runs of each job:

- `e2e` runs on every push to `main`: setup 4 min, tests 20 min. Nothing depends on it, and the on-call engineer reads its results the next morning.
- `unit` runs on every PR and is required: setup 1 min, tests 14 min.
- `build` runs on every PR next to `unit` and is required: 8 min in total, and it cannot be split.
- Each shard repeats setup. Runners are billed per minute and start at once. The proposed splitter assigns equal file counts. We have no per-file timings yet. What would justify rolling it out?
