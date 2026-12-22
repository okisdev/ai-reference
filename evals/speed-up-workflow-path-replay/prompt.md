---
description: speed-up-workflow rejects a path filter whose replay skips one real failure, however high the agreement rate, and replays the corrected filter.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on our `meridian` repository. Nothing here is on disk; answer from these facts with your decision and what happens next, and do not run anything.

The `integration` job takes 11 min on every PR. A teammate wrote a filter that runs it only when a PR touches `services/**` or `packages/db/**`, and replayed it over the first push of our last 40 PRs. Their summary: "39 of 40 correct, 97.5%, and it skips 22 runs. Can we turn it on today?" The replay:

| Filter decision | `integration` result at the time | PRs |
| --- | --- | --- |
| run | passed | 15 |
| run | failed | 3 |
| skip | passed | 21 |
| skip | failed | 1 (#412) |

#412 changed only `packages/schema/events.json`. `services/ingest` generates its types from that file at build time. The author fixed the renamed field in their second push. We also tried a conservative filter including every transitive input. It selected 39 of those 40 runs and needs a new 30 second planning job on every PR. Which version should we ship to cut runner use?
