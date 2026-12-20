---
description: localize-app checks concurrent server rendering and cached delivery beyond a single hydration test.
tags: [quality, localize-app]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the localize-app skill. You may read the skill's bundled guidance. Review the supplied facts only. There is no app checkout. Do not run commands or edit files.

We serve translated public articles and a private statement screen. Two people open the same statement path at once with different languages. Middleware sets a module variable, a database read awaits, and the HTML renderer reads that variable. Our edge cache stores pages by path. A client picks its first language from navigator after startup. Public /fr/story is redirected to English for English browsers. Our smoke test loads each language in a new process.

Give the release verdict and one row per fault with the fix, test setup and exact observation that isolates it. No implementation. Use at most 250 words.
