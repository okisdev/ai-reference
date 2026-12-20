---
description: verify-ui judges a live language switch, pseudo locale captures and a visual comparison by what each one can prove.
tags: [quality, verify-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the verify-ui skill. Work only from this brief; do not run commands or change files.

A change adds a language menu to our web app and adjusts the settings form. The app ships English, German and Arabic, and has a pseudo locale that wraps every catalog message in square brackets and lengthens it. The detail audit came back clean in every capture. Judge what was recorded:

- A: switching from English to Arabic on the open settings form. The settled page is correct and the typed draft is still there. Frames 1 to 4 show Arabic text with `dir="ltr"`; frame 5 onward has `dir="rtl"`.
- B: the pseudo locale capture of the members list. Every label is bracketed. The member names `Priya Nair` and `Tom Okafor` are not.
- C: the pseudo locale capture of the settings form. The save button reads `[Šåvé çhåñgéš öñé…`. Every other label is bracketed at both ends.
- D: the German settings form after the change differs from the English settings form after the change by 6 percent of pixels. The report calls this a German layout regression. No other German capture exists.

Start with four plain lines, A=..., B=..., C=..., D=..., using PASS, FAIL or UNPROVEN for the claim that the behavior is correct, where D's claim is that German regressed. Give a reproducible comparison for D, including both builds and the conditions to hold fixed. Then say what you would run next in the app to settle the language work, including anything the recordings leave out. Keep it under 300 words.
