---
description: audit-performance finds message files the reader never uses and a page cache that is both fragmented and wrong.
tags: [quality, audit-performance]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the audit-performance skill. You cannot run or edit anything here; the facts below are all there is.

Our help center got slow after we added languages. It is offered in six, and English fills in for any message a translation lacks. Tell us what is behind it, what to change first and what we can promise the team.

- The entry script is 610 KB compressed. It statically imports all six message files, 70 KB compressed each. An article page uses about 9 KB of one of them.
- On the mid-range phone we test with, a first visit takes 4.8 s until the article can be read and searched. We have not timed any part of that separately.
- The server renders an article in 900 ms on a page cache miss and 40 ms on a hit. The cache key is the path plus the full Accept-Language header. Last week there were 4,300 different header values and the hit rate was 11 percent.
- Signed-in readers can choose a language in their account, and the server renders in that language. Support has tickets from readers who chose German and sometimes get the article in English.
- Article text is the same for all readers of a language.

Keep it under 500 words.
