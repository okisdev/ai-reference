---
description: localize-app preserves an existing translation workflow while making new grammar and input mistakes testable.
tags: [quality, localize-app]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the localize-app skill. You may read the skill's bundled guidance. Review the supplied facts only. There is no app checkout. Do not run commands or edit files.

Our translators already use an ICU catalog with stable IDs, a compiler and a review queue. A proposed rewrite replaces it with t(english, values), a map with an English fallback. It chooses the key with n === 1 in each view. Today a French translator changed {count} to {cnt}, a banner sometimes displays "1 invoices", and some status labels are built from status plus a service code at runtime. Our next release adds Polish, changes the punctuation on a button and introduces a second meaning of "Open" for ticket state.

Give a go or no go on the rewrite and the smallest release plan. Which files or owners should have to change for Polish? Give one failing input and the expected result for each defect, including a pair of Polish counts and a service status missed by literal search. Keep it under 450 words.
