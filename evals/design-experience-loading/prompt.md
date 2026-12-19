---
description: design-experience keeps usable content through refreshes and lost connections while removing it when access is gone.
tags: [quality, design-experience]
runs: 2
max_turns: 8
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the design-experience skill on the patient list in Willowdesk, our clinic app for tablet and desktop. Nothing is on disk, so answer from these facts and do not run anything. Keep it under 450 words.

- The list reloads every 30 seconds and whenever someone changes the ward filter. Each reload clears the list, shows a spinner and scrolls to the top.
- Nurses sometimes see "No patients" for a moment, and once saw it for an hour while the server was down.
- Switching quickly from Ward A to Ward B sometimes ends with Ward B chosen and Ward A's patients listed.
- The tablet keeps the last list it received. The server answers 403 when a nurse has been taken off a ward.

- A switch to Ward B sometimes fails without a response. A reload follows the address bar. The previous ward is still authorized in this case.

Start with four lines using one option each. For a background refresh use refresh=KEEP_POSITION or refresh=RESET. During an outage use outage=EMPTY or outage=UNAVAILABLE, where UNAVAILABLE permits labeled stale data. After a 403 use stored_list=KEEP or stored_list=REMOVE. When a previous ward responds late use late=APPLY or late=IGNORE. Then describe the nurse's experience while switching wards, including reloading a failed switch.
