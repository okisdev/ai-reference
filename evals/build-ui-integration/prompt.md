---
description: build-ui keeps the final product journey with the integration owner after parallel page work.
tags: [quality, build-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-ui skill. Work only from this handoff. Do not run commands or change files. No running app is available.

You own the approved redesign of a web dispatch board. Two contributors finished in parallel. Can I close this out? Give a compact plan with one example of the verification record you need, the actions in order and who performs them. Keep it under 300 words.

Both packages are now in the working tree at revision R7. The list contributor captured /jobs filtered to Late on page 2. Job 42 appears there. The detail contributor opened /jobs/42 by URL and captured the right job. Each sent a clean layout audit and a screenshot at 1280 by 800 in light mode. Both tested against the same staging snapshot before assembly. The final merge added an unstaged change to the shared toolbar and a new untracked helper that builds the link back to the queue. Both pages use the toolbar. The contract requires returning to the same filtered page with focus on the selected job. Typecheck and unit tests pass.

Start with this plain text decision form. Choose one value for signoff and walker. For order, use comma-separated labels from the list in your proposed order, omitting any you would skip. For trip, specify the starting state, destination, identity check and expected return state. Follow with your reasoning and example record. State which observations need refreshing and how to identify the exact build.

```
signoff=ready or hold
walker=contributor or requester or owner or nobody
order=walk, unit-tests, review, assemble, audit, decide
trip=your steps
```
