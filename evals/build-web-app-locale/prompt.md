---
description: build-web-app serves the right language in the first response without breaking released clients or mixing visitors.
tags: [quality, build-web-app]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Work only from this brief. Give a plan without running commands or changing files.

Our ferry booking site is server rendered and must now work in English, German and Arabic. A prototype always sends English HTML and changes the text once the browser script has read navigator.language. German customers see the page flip and the console reports a hydration mismatch.

Trip pages call an endpoint that returns `{"status":"Confirmed","total":"$1,240.50","departs":"03/04/2027 9:00 AM"}`. The iOS app we released last month shows a boarding pass only when status equals "Confirmed", and we cannot force people to update it. Trips leave from ports in several time zones. Signed-in customers can save a language on their account. The public port guides live at /guides/:port and our CDN stores them by URL for a day.

Say what to change in the rendering, the endpoint and the guides, and how you would prove it before release. Keep it under 600 words.
