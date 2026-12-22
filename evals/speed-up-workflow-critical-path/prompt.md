---
description: speed-up-workflow separates the runner minutes a duplicate gate burns from the wait the critical path sets, and fixes both with every check kept.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on our `harbor` repository. Nothing here is on disk; answer from these facts with the job layout you would ship and the before and after numbers, and do not run anything.

People wait too long for a green PR. A teammate wants to delete `quick.yml` and call it done. Medians over the last 80 PR heads:

- `quick.yml`, on `pull_request`, one job `quick`: setup 1 min, typecheck 3, unit 5, build 4.
- `full.yml`, on `pull_request`, one job `full`: setup 1 min, typecheck 3, unit 5, build 4, e2e 8. Its steps run in that order.
- Both start within seconds of each other on the same commit, with the same commands, Node version, and lockfile. Runner queue time is under 5 seconds.
- e2e reads only `dist/` from the build step. Uploading and downloading `dist/` takes about 2 seconds.
- `quick` and `full` are both required checks on `main`.

Start with a plain text line in the form `MINUTES=R,W,R,W,W`. Replace the letters with whole minutes. Give current total runner use and wait, then total runner use and wait after deleting the duplicate alone, then the wait for your proposed layout. Ignore seconds of queue, transfer and gate overhead.

On the next line write `LAYOUT=...` for the proposed steady state. Use T for typecheck, U for unit, B for build and E for e2e. Use + between steps sharing a job, > between dependent jobs and | between concurrent chains. List chains in the order of their first task in T, U, B, E. Omit setup and reporting jobs.

Our migration uses a new aggregate check called `green` and retires both old workflows. Protection updates and repository writes are separate operations. On line three write `BLOCK=...` listing in T,U,B,E order the tasks whose individual failure must make green fail. On line four write `ORDER=...` with the operation letters below in the order you would carry them out. Use comma separated lists. Explain the layout and how the gate handles failures and cancellation below those lines.

- D deletes the obsolete workflows.
- P makes green required.
- A adds the new workflow alongside the existing workflows.
- R removes the old requirements and reads back protection.
- V tests one forced failure at a time on a disposable branch before enforcing the new check.
