---
description: design-experience lets someone stuck in the wrong language recover without losing work or affecting the next person.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill to design how people change language in Larkfield, our clinic check-in product. Nothing is on disk, so answer from these facts and do not run anything. Keep it under 500 words and include the exact wording for a failed change. Walk through a patient choosing the wrong entry by mistake and the handoff to the next patient.

- Patients fill in a six-step form on a tablet at the front desk, or on their own phone from a link, where they can sign in. The tablet is handed from one patient to the next.
- We offer English, Polish, Arabic and Vietnamese. Today the choice is under Settings, Preferences, Language, as a list written in whatever language is showing.
- Changing it reloads the product at step one with an empty form.
- Each language is downloaded when chosen, and the clinic's wifi often drops. When that happens people see a mixture of two languages.
- The consent text on step five has no approved Vietnamese translation yet.
- Our product lead wants a change of language to also move the clinic's appointment times to the time zone of that language's country.
