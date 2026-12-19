---
description: design-experience brings people back to their intent with their work intact on shared phones and a second platform, and spares frequent users the newcomer route.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill to design the flow for Fernway, our phone and web app for reporting damage to rental cars. Nothing is on disk, so answer from these facts and do not run anything. Start with two lines, tour=REQUIRED or tour=OPTIONAL and previous_car=AUTO or previous_car=CHOOSE for whether a report can silently reuse the last car. OPTIONAL includes omitting the tour. Contrast the first and fortieth submissions. Show the exact message and next action on a refused upload, and explain what happens to a local draft when a notification opens. Keep it under 400 words.

- A report needs the car, at least one photo and a description. Depot staff file up to 40 a day, and seasonal staff file their first one with no training.
- Staff pass the depot's phones between shifts and sign in with their own accounts.
- The garages have no signal. Today a report lives in memory until it is sent.
- A push notification tells staff when the office asks a question about a report they sent.
- The office can close a car's file at any time, after which the server refuses new reports on it.
- Our product lead proposes a four-screen tour at every sign-in until it is completed, always reopening the app on the last screen used, and the line "Saved, continue on any device".
