---
description: Make a paid booking safe when the response is lost, the page reloads and two people want the last seat.
tags: [quality, build-web-app]
runs: 2
max_turns: 8
timeout_seconds: 240
allowed_tools: [Skill, Read, Bash]
---

Use the build-web-app skill. Some customers of our workshop booking page were charged twice, and one workshop was oversold. Tell us how booking should work. Use only these notes. Do not run commands or write files.

Today the Book button is disabled while a request is running. The server reads the seats left, returns "Sold out" if there are too few, charges the card, then inserts the booking and lowers the count. After 10 seconds without a response the page says "Booking failed, please try again" and enables the button. A teammate's fix is to send a random ID, made on each click, and ignore IDs the server has already seen. The payment provider accepts an idempotency key and can look up a charge by that key.

Walk your design through this. A workshop has 3 seats left and no bookings yet.

1. Ana books 2 seats. The server completes everything, but the response never reaches Ana's browser.
2. Ana reloads the page and tries the same booking again.
3. Ben and Cho each book 1 seat at the same moment. Their requests reach two different servers.

Start with the totals after all three steps, assuming every card is good and nobody cancels. Count only charges the customers end up paying. Use the exact three field names below with integer values, each on its own line.

```
bookings=...
paid_charges=...
seats_left=...
```

Then describe the design: what identifies Ana's attempt, how the last seat is decided and what happens to seats on failed or abandoned payments, what happens if our server dies right after asking the provider to charge, and what Ana sees while the outcome is unknown. Keep it under 400 words.
