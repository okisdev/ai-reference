---
description: localize-app separates tag negotiation from who receives a scheduled or immediate message.
tags: [quality, localize-app]
runs: 2
max_turns: 12
timeout_seconds: 300
allowed_tools: [Skill, Read, Bash]
---

Use the localize-app skill. You may read the skill's bundled guidance. Review the supplied facts only. There is no app checkout. Do not run commands or edit files.

Our app offers en, zh-Hans and zh-Hant. The UI maximizes language tags. The mail service accepts only those three exact strings and otherwise uses English. The normal browser always posts a short supported tag. A partner posts zh-Hant-TW, another sends zh-Hans-TW. The API takes English error prose such as "Quota reached." and clients use it as the translation key. One released client displays that field directly.

The mailer handles verification, invitations and a nightly digest. A member using Simplified Chinese invites a Traditional Chinese member and an unknown address. The digest subscriber selected English. The sender changes language before a retry.

Build an acceptance fixture. The browser submits zh-Hant. Both partners request verification in the signup language. Unknown invitees use the workspace default en. The sender changes to English before retry. Give three plain lines with the following fields in order, separated by spaces. Use language tags for all languages.

1. Start with TAGS= and give today's browser, partner one and partner two mail languages, then the same three after the fix.
2. Start with MAIL= and give the expected known invitee, unknown invitee and digest languages at first delivery, then the three on retry. Append PASS or FAIL for a capture whose body is translated but the action link opens the wrong language.
3. Start with API= and give PASS or FAIL for each proposed change independently. A removes the released text field and adds a code. B retains the field for old readers and renders by stable code on new clients. C loses the translation after a punctuation change. D shows a safe localized retry action when a future code is unknown.

Then explain how to test the matching rule at both entry points, inspect delivered mail and verify the clients. No mailbox or client is available here.
