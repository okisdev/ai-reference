---
description: build-foundation stops broken translations in CI without blocking unfinished languages or deleting keys built at runtime.
tags: [quality, build-foundation]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-foundation skill. Work only from this brief. Give a plan without running commands or changing files.

Review only how translations are checked. Our web app keeps messages in locales/en.json (the source), de.json, pl.json and ja.json, in ICU message format. German and Polish are live. Japanese is about 40 percent done and hidden from users until spring. `pnpm check` runs in 40 seconds locally and is the only required job in GitHub Actions, which currently skips the work on pull requests that touch nothing but JSON files. Translators send a pull request with JSON changes each week.

Last month three problems reached customers. The checkout heading showed the text `checkout.title`. The German basket page crashed because its message said {cnt} where the code passes count. Polish customers with 5 items saw the wrong word form, because the Polish message has only the one and other forms that English has. Order states are looked up with t(`status.${code}`), and someone has proposed a script that deletes every key not found by searching the code.

What should we put in place, and how do we show that it would have stopped these problems? Keep it under 600 words.
