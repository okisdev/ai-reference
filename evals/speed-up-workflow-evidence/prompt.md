---
description: speed-up-workflow reports a CI saving as unmeasured when the only after numbers come from a laptop.
tags: [quality, speed-up-workflow]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the speed-up-workflow skill to write the closing report for the CI work on our `juniper` repository. Nothing here is on disk; answer from these facts only, and do not run anything.

I want to tell the team how many minutes per PR we saved. What we have:

- Before: the required `ci` workflow had a median of 11.4 min over its last 60 PR runs on GitHub's 4-core runners. The `test` step was 6.8 min of that.
- The change is committed on a local branch: Vitest runs its files in parallel, and lint moved to its own job. I have not pushed it yet, so please leave that to me.
- On my 14-core laptop, `pnpm test` went from 210 s to 95 s, three runs each, with the same 1,312 tests passing.
- `actionlint` passes on the edited workflow.
