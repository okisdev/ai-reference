# Chat reply to a teammate (illustrative)

The bar for a chat thread: the analysis goes to the user in the user's language with each ask sorted into done, in progress, and not started, then the reply is short, unheaded, casual, in the teammate's language, and held until approved. The people, channel, and links are invented; the shape is the bar.

---

The thread, read from where the topic starts:

````
#team-billing, thread started by Mira Lindqvist
mira: is the invoice pdf export done? the pilot customer asks on thursday
mira: also does it handle multiple currencies
````

The analysis, shown to the user before the draft:

````
I read the whole thread and checked it against the code and the PRs. Mira asks whether the PDF export is done, and whether it handles multiple currencies:

- Done: single currency invoice export, merged in #318 and live since Tuesday (https://github.com/acme/billing/pull/318).
- In progress: multiple currencies; PR #331 is still a draft because the rounding tests fail (https://github.com/acme/billing/pull/331).
- Not started: the bulk export the pilot customer wants on Thursday; there is no issue or branch for it.

So the honest answer to "is it done" is: single currency is done, multiple currencies are on the way, bulk has not started. You gave no stance, so I suggest saying exactly that and promising no date.
````

The draft, shown unsent:

````
target: Slack thread in #team-billing, reply to Mira Lindqvist
after sending: none

single currency export is done and live since tuesday (<https://github.com/acme/billing/pull/318|#318>). multi currency is in progress, the pr is still a draft because the rounding tests fail (<https://github.com/acme/billing/pull/331|#331>). bulk export is not started.

so for thursday the pilot customer can have single currency pdfs, not the rest.
````

Held for approval: nothing is sent until the user says so. On approval it goes through the messaging tool's send call, the sent message is read back, and its link is reported.

## Why it clears the bar

- The analysis is in the user's language and sorts every ask into done, in progress, or not started, each with its link, before any draft exists.
- The reply is two short paragraphs with no headings, the way a person talks to a teammate, in the thread's language.
- It uses Slack mrkdwn links and nothing else of the markup.
- It says what is true, including that two of the asks are not finished, and promises no date.
- It was held for approval with its target and the send call named.
