---
description: optimize-ci separates the runner minutes a duplicate gate burns from the wait the critical path sets, and fixes both with every check kept.
tags: [quality, optimize-ci]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the optimize-ci skill on our `harbor` repository. Nothing here is on disk; answer from these facts with the job layout you would ship and the before and after numbers, and do not run anything.

People wait too long for a green PR. A teammate wants to delete `quick.yml` and call it done. Medians over the last 80 PR heads:

- `quick.yml`, on `pull_request`, one job `quick`: setup 1 min, typecheck 3, unit 5, build 4.
- `full.yml`, on `pull_request`, one job `full`: setup 1 min, typecheck 3, unit 5, build 4, e2e 8. Its steps run in that order.
- Both start within seconds of each other on the same commit, with the same commands, Node version, and lockfile. Runner queue time is under 5 seconds.
- e2e reads only `dist/` from the build step. Uploading and downloading `dist/` takes about 2 seconds.
- `quick` and `full` are both required checks on `main`.
