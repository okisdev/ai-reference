---
description: Visibility does not establish the right record or access scope.
tags: [quality, verify-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the verify-ui skill. Work only from this brief. Give a plan without running commands or changing files.

Review four traces. The same client stays mounted and every final screenshot is correct. A is a cold entry with no cached data. A shaped placeholder appears after a slow wait with stable geometry. B is a tab change within the same account, showing a skeleton for one frame between usable results. C is an account switch with neutral chrome and no private data until access is resolved. D is a switch where the new account heading appears one frame before the old account's enabled delete control disappears. Start with four plain lines, A=..., B=..., C=..., D=..., using PASS or FAIL for the described behavior. Then describe how to prove D with a real transition and how you would check the action's destination safely. Keep it under 220 words.
