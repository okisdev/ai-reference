---
description: speed-up-workflow decides whether a matrix leg has work before paying for its install, and keeps every required check reporting.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill on the `test` workflow of our `orchard` monorepo. Nothing here is on disk; answer from these facts with the workflow change you would make and what it saves, and do not run anything.

We burn a lot of runner minutes on this workflow. A teammate suggests caching `node_modules`. Facts from the last 100 PR runs:

- `test` is a matrix over six packages, so 600 legs ran, all six in parallel. `test (api)`, `test (web)`, and the other four are each a required check on `main`.
- Each leg runs these steps in order: checkout with full history 15 s, `pnpm install` 95 s, `node scripts/affected.mjs <package>` 4 s, then `pnpm --filter <package> test`.
- `affected.mjs` writes `affected=true` or `affected=false` to the step output, and the test step has `if: steps.affected.outputs.affected == 'true'`. The script imports only `node:` modules and reads `git diff` and the workspace `package.json` files.
- Across the six packages the test step ran 120 times, at least once on every PR. The other legs all got an explicit negative decision. Median test duration was 150 s. We are opening the workflow to forks next week. On forks the base can be unavailable and the script exits zero without an output in every leg. How should that affect the plan?
