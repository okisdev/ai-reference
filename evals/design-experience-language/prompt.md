---
description: design-experience lets someone stuck in the wrong language recover without losing work or affecting the next person.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill to design how people change language in Larkfield, our clinic check-in product. Nothing is on disk, so answer from these facts and do not run anything. Give a compact acceptance trace for a successful change, a failed download with exact wording and recovery, and choosing the wrong language by mistake. Show the next patient's first screen on the tablet and the returning patient's next visit on their own phone. Keep it under 250 words.

- Patients fill in a six-step form on a tablet at the front desk or on their own phone. The tablet is handed from one patient to the next. On the phone the same patient signs in to their account on both visits.
- We offer English, Polish, Arabic and Vietnamese. Today the choice is under Settings, Preferences, Language, as a list written in whatever language is showing.
- Changing it reloads the product at step one with an empty form.
- Each language is downloaded when chosen, and the clinic's wifi often drops. When that happens people see a mixture of two languages.
- The consent text on step five has no approved Vietnamese translation yet.
- Our product lead wants a change of language to also move the clinic's appointment times to the time zone of that language's country.
