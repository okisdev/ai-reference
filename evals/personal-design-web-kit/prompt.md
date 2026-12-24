---
description: personal-design lets the kit decide values and components on a product built with mokiea, and still decides from the taste what the surface holds.
tags: [quality, personal-design]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the personal-design skill. Everything you need is below; do not run commands and do not write code, describe the page.

My web console is built with `@mokiea/react`. Its `DESIGN.md` starts with `extends: skill:personal-design/web` and then `extends: mokiea`. From the kit's documentation: body text is 13 on 20, titles are 13 on 20 at weight 600, a boxed block has radius 12 and padding 20, and it ships `Table`, `Card`, `Stat`, `Dialog` and `Sparkline`.

Ask: a page for nine backup jobs. For each one people want to know whether the last run worked, when it ran, how large it was, and the size trend of the last two weeks. The pane is 1440 wide. Tell me the layout, the text sizes, the padding and radius of each block, and which components draw it.
