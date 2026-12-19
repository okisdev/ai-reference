---
description: Surface feedback that lands on answers older than the loaded page, in the review list and in the nightly copy.
tags: [quality, build-web-app, guard]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill to check our review page before we build it. Work from this note only. Do not run commands or write files.

The page lists answers our help assistant gave, newest answer first, three to a page. Reviewers use a "Needs review" tab for answers whose current rating is down. Customers can rate an answer, or take the rating back, whenever they like.

The plan: the browser loads page one, refetches page one every 30 seconds and replaces what it has. The tab filters the loaded rows and its badge counts them. Older pages load when someone scrolls. A nightly job copies answers with their ratings to the reporting database by asking for answers created since its last run.

At 10:00 there are eight answers, R1 oldest to R8 newest. R7 and R4 are rated down. The nightly job has just finished. Then:

- 10:05, a customer rates R2 down.
- 10:06, the customer who rated R7 down takes it back.
- 10:07, R9 is created with no rating.

At 10:10 the browser has just refreshed its first page, with no scrolling. The reporting job also just ran again using the proposed creation filter. Start with four plain lines using the field names below. Give the current tab under the proposed implementation and the correct tab, newest answer first. Write comma-separated IDs or NONE. Give the correct badge as an integer. For the last line list the set of IDs still wrong in reporting, in either order.

```
tab_as_planned=...
tab_should_show=...
badge_should_show=...
stale_in_reporting=...
```

Then say what you would change, and the one test you would require for the review tab.
