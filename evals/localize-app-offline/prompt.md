---
description: localize-app protects offline orders and the receipt language when staff order for someone else.
tags: [quality, localize-app]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the localize-app skill. You may read the skill's bundled guidance. Review the supplied facts only. There is no app checkout. Do not run commands or edit files.

We are adding Arabic to a store tablet shared by French speaking staff. Customers may have their own delivery language. A staff member opens a pending order for a customer who requested Arabic receipts, types 12,50 in French and chooses Arabic for the tablet. WiFi drops during the download. Staff restart the tablet offline, complete the order and sign out before another person uses it. A worker syncs offline orders and emails receipts. The connection can drop after the server accepts a write but before the tablet gets a response. An item has a Latin model code. The new build changes the fonts, date picker and catalog together.

Give a release fixture for this sequence. Start with three plain lines with the following fields in order, separated by spaces. Use language tags, numbers and the words PASS or FAIL.

1. Start with SYNC= and give the expected complete pack language at offline restart, the literal draft, its numeric value with a decimal point, committed order count and email count after two syncs. Append PASS or FAIL for a restart with the old catalog and the new picker.
2. Start with MAIL= and give the expected email language after the failed switch. Give it again for a French receipt customer after a successful Arabic switch. Append PASS or FAIL for each actual Arabic email capture. A has Arabic body text with left to right page direction. B uses right to left direction but the model code reads backwards. C uses right to left direction with an isolated legible Latin code in its original order.
3. Start with VIEW= and give PASS or FAIL for each observation. A switches the page to Arabic while the open picker remains left to right. B updates the open picker to Arabic and right to left in the same frame while keeping its selected day. C shows the prior account's draft after sign out. D hides the queued order from the next person but still syncs under its original account.

Then walk through the interrupted checkout and successful switch. Explain where to observe each result and why. No device or email is available here.
