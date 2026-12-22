# Chat reply to a teammate (illustrative)

This is the bar because it says what is true, including that two of the asks are not finished, promises no date, and reads like a person talking. The people, channel, and links are invented.

---

The thread, read from where the topic starts:

````
#team-billing, thread started by Mira Lindqvist
mira: is the invoice pdf export done? the pilot customer asks on thursday
mira: also does it handle multiple currencies
````

Findings, shown to the user first, in the user's language:

````
Mira asks whether the PDF export is done, and whether it handles multiple currencies:

- Done: single currency invoice export, merged in #318 and live since Tuesday (https://github.com/acme/billing/pull/318).
- In progress: multiple currencies; PR #331 is still a draft because the rounding tests fail (https://github.com/acme/billing/pull/331).
- Not started: the bulk export the pilot customer wants on Thursday; there is no issue or branch for it.

You gave no stance, so I suggest saying exactly that and promising no date.
````

The draft:

````
Nothing has been sent. This waits for your approval.
target: Slack thread in #team-billing, reply to Mira Lindqvist, with the messaging tool's send call
after sending: none

single currency export is done and live since tuesday (<https://github.com/acme/billing/pull/318|#318>). multi currency is in progress, the pr is still a draft because the rounding tests fail (<https://github.com/acme/billing/pull/331|#331>). bulk export is not started.

so for thursday the pilot customer can have single currency pdfs, not the rest.
````
