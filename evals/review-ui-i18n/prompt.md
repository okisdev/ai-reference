---
description: review-ui separates leftover English and Mainland wording on a Taiwan page from brands and people's own text, and fixes each at its origin.
tags: [quality, review-ui]
runs: 2
max_turns: 10
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the review-ui skill. Work only from what is below; do not run commands or change files. Reply in English.

Our billing page passed the catalog check. Is it ready to ship in Taipei? There is no `DESIGN.md`. Layout and color were reviewed separately and passed. Accounts are billed in US dollars.

Here is the release capture with source locations. Give fixes at the source for any problems.

```
heading            賬單信息           messages/zh-TW.json:12
plan               Nimbus Pro         plans.ts:4 (our product's plan name)
project            Summer launch      project.name (typed by the customer)
renewal date       03/04/2027         Billing.tsx:31  format(date, 'MM/dd/yyyy')
amount             $1,200             Billing.tsx:38  '$' + amount.toLocaleString()
link               軟件下載           messages/zh-TW.json:19
reload button      刷新               messages/zh-TW.json:22
empty search       No results         @acme/kit Select.tsx:88 (literal)
payment error      Card was declined  error.message from POST /pay
settings link      設定               messages/zh-TW.json:27
```
