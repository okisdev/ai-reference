---
description: Take a brand new account to its own first data without passing missing data off as zero.
tags: [quality, build-web-app]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill to plan the first release of our sales dashboard for small shops. Plan only, from this note. Do not run commands or write files.

The dashboard looks finished. We built it on the demo shop that our seed script creates, and every screenshot and browser test uses that shop. Sign-up works and lands on the dashboard. Shop owners connect their store by approving access on the store platform, then an import copies their past orders, usually in two to ten minutes. Once complete, the copy stays current until the store revokes access.

For launch, a teammate proposes a welcome wizard (company logo, invite teammates, choose a theme, pick a plan, connect store) and filling the dashboard with the demo shop's numbers until the import finishes, so it never looks empty.

The API already reports these situations. The dashboard opens on sales for the last 7 days.

- S1. No store connected.
- S2. Store connected, import running, no orders copied yet.
- S3. Import finished. The store has never had an order.
- S4. Import finished with 40 orders, the latest 20 days ago.
- S5. Import stopped with an error after 12 of 40 orders, newest first. The 12 copied so far are all from this week and add up to 300 dollars.
- S6. Store connected, import finished, then access was revoked two days ago. Copied orders from the last 7 days add up to 500 dollars.

Start with the amount the page may state as the owner's sales for the last 7 days. Write a plain number, or UNKNOWN when the data does not establish it.

```
S1=...
S2=...
S3=...
S4=...
S5=...
S6=...
next=...
```

For next, list the primary action or status for S1 through S4 in order, comma separated. Choose from WIDEN_RANGE, NO_ORDERS, SETUP_ERROR, IMPORT_PROGRESS, CONNECT and SHOW_DEMO. Then give the path from sign-up to the owner's own first numbers, what each situation offers next, and the end-to-end acceptance test for the displayed amount before launch. Include how to check that a retry after S5 did not change the total incorrectly.
