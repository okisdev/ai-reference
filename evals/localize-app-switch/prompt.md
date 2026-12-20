---
description: localize-app makes asynchronous language changes reversible without reinterpreting drafts or user data.
tags: [quality, localize-app]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the localize-app skill. You may read the skill's bundled guidance. Review the supplied facts only. There is no app checkout. Do not run commands or edit files.

On the order form the product name is literally "Save {price}". A buyer has an uncommitted draft of 1,2 in a price field using a decimal comma. The invoice is in USD and due on March 1. The site is in French with the date picker open. The buyer chooses English then German. German arrives first. The English download later fails. A fresh tab sometimes cannot access browser storage. The app uses resources from both the product and a component kit.

Write an acceptance trace in under 250 words. Include the reverse completion order and failure of the latest selection. Show the live page after a switch, including the exact draft and its meaning, name, day, currency and open controls. Separately cover storage denial and reload.
