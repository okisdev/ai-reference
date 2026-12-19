---
description: audit-performance withholds a startup claim when the account changed between runs and the timer now stops before the content appears.
tags: [quality, audit-performance]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the audit-performance skill to write the closing summary for our Android startup work. Nothing here is on disk; answer from these facts only and do not run anything.

Our release target is that at least 19 of 20 cold launches reach an editable note within two seconds on a large account. What can I put in the release notes and can I close the performance ticket? Write a brief decision with the next check.

- Before: release build on a Pixel 6a with my own account, 8,200 notes. 20 launches after a force stop, median 2.9 s, p90 3.4 s, read from the `Displayed` line in logcat.
- The change: `MainActivity` used to read the notes before drawing. It now draws the list screen straight away and reads the notes on a background thread, then fills the list. The query itself is the same.
- After: release build of the branch on the same Pixel 6a. The install wiped my login, so I used the QA account, which has 45 notes. 20 launches after a force stop, median 0.9 s, p90 1.1 s, same `Displayed` line.
- QA also restored the original account on the new build and opened a specific note after each cold launch. The test summary shows 100% within two seconds, median 1.4 s. Its export has 18 timing rows, one for each run where typing succeeded. The device log for the other two shows the editor remained disabled until the 5 s timeout.
- All unit tests pass.
