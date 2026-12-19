---
description: design-experience keeps the outer task intact while something missing is created inside it, including for people who may not create it and when the response is lost.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill on one part of Larkbook, our web and tablet app for quotes. Nothing is on disk, so answer from these facts and do not run anything. Keep it under 500 words.

Someone writing a quote often finds that the supplier they need is not in the list. Today they go to Suppliers, fill in eleven fields, come back and start the quote again.

- A quote only prints the supplier's name and currency. Purchasing needs the other nine fields before the first order.
- The supplier list already holds many near duplicates, such as "Alder Ltd" and "Alder Limited".
- Sales assistants write quotes but the server does not let them add suppliers. Managers can.
- On tablets the connection often drops just after someone presses Save.

Design what happens from the moment the supplier is missing.
