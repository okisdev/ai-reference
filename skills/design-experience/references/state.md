# State, waiting and return

Defaults to look up while designing steps 6 and 7. Change one when the task gives a reason, and state the reason.

## Where state lives

| State | Owner | Survives | Watch for |
|---|---|---|---|
| What is being viewed: record, tab, filters, search | The address on the web, the navigation state in an app | Back, reload, sharing where access allows | Private search text in a shared link |
| Scroll, focus, expanded rows | The view, keyed to its entry in history | Going into a detail and back | Items added or removed above the position: anchor to an item, not an offset |
| Unsent input | A draft keyed to account, workspace and record | Navigation, reload, app termination; other devices only after it syncs | Two windows editing one draft |
| Position in a long flow | Worked out from what is finished | Everything the finished work survives | A stored step number pointing at a step that moved or no longer applies |
| A submitted action | The server, under an identity the client made before sending | A lost response, a retry, a restart | A new identity on retry, which repeats the action |
| Preferences | The account; the device when they describe the device | Sign-out and return | A text size set for a phone applied to a desktop |
| Access and entitlements | The server, read again at the action | Nothing on the client's word | A cached yes after access was removed |

Sign-out removes another person's route to the work on a shared device. Before signing out with unsynced work, offer to sync it, keep it locked to the account or discard it. A session that expires is not a sign-out: sign in over the task, then continue it as the same account. A different account never inherits it.

## Coming back

1. Resolve who is here and what they may open.
2. Open the explicit destination if there is one. Keep the unfinished work reachable without putting it in the way.
3. Otherwise restore the last accessible workspace for this account. Continue unfinished work or start at the next task after a completed one.
4. Compare the draft with the current record. Merge changes that do not touch each other, show the ones that do, and keep the person's version until they choose.
5. For a missing or forbidden destination explain only what can be disclosed and offer an authorized alternative. Never silently replace an explicit link.

## Waiting

| Situation | Show | Never |
|---|---|---|
| First load, nothing cached | The frame at its final size, delayed placeholders matching slow regions, then content as it becomes usable | An empty state before the answer arrives |
| Refresh with content on screen | The content, usable, with a quiet sign of refresh | A blank screen or a lost scroll position |
| Filter or range changed | Mark the choice pending. Switch the heading, content and actions together when ready | An old result presented as the new one, or a late answer overwriting a newer one |
| Failed navigation | Restore the prior URL and selection with retry or commit the destination with its own error | New address and old data that disagree after reload or Back |
| Reversible action | The result at once, reversed with an explanation if it fails | A silent reversal |
| Payment, send, delete, publish | Progress, then the confirmed outcome | Success before it is confirmed |
| Outcome unknown | "Checking whether it went through", resolved by the action's identity | A plain "Try again" that may repeat it |
| Long work | Real progress or the current stage, whether leaving is safe, and where the result will appear | An invented percentage |
| Part of the page failed | The parts that work, with a retry on the part that failed | One error replacing everything |

## Choose the next action

- **Nothing yet:** one sentence on what will be here and the action that creates the first one.
- **Nothing matches:** the filters in force and a way to clear them.
- **Nothing you can see:** the access that is missing and how to get it, unless saying so reveals something private.

- **Setup unfinished:** resume at the first missing prerequisite. If setup is complete but input has not arrived, show how to verify the source.
- **Outside this period:** offer a range where records exist when that is known. Distinguish an expired record and explain any supported recovery.
- **Finished:** confirm completion. Keep history reachable without asking the person to set things up again.
- **Unavailable:** preserve safe input and give a retry at the failed step. Never present a failed read as an empty collection.

## Language and region

- **Start:** use an explicit choice first, then the device or browser language, then the product's default. Suggest a better match in that language without moving the person off a link they opened. Never infer language from location.
- **Find it:** offer the switch before sign-in and in settings. List each language by its own name in its own script, never by a flag, and mark the control so it can be recognized without reading the current language.
- Remember the choice at the promised scope, whether session, device or account. Preserve an existing account choice when it differs from the device. On shared equipment restore the default language and hide the departing person's work. Follow the sign-out rule above for unsynced work and keep queued submissions bound to the original account.
- **Separate it:** let language, region formats, time zone and currency change independently. Say what a region change affects before applying it, such as prices, availability or legal terms.
- **Switch:** stay on the same record, step and scroll position with input, selection and uploads kept. Change text, direction, formats and the document language together. Announce the result in the new language and return focus to the control. Leave what the person wrote untranslated and unaltered.
- **Undo:** keep the control in the same place after the switch, with the previous language one action away.
- Keep the previous language and work intact on load failure. For example, say “German could not load. You are still using English. Your answers are here.” Offer “Try again” beside the message. If persistence alone failed, explain how long the choice will last.
- **Missing translation:** show the original marked with its language and keep the action available. For consent, safety or legal text, do not ask for agreement to words the person cannot read. Offer an approved translation or a person who can help.
- Identify the recipient and applicable language preference for each email, notification or receipt, including invitations to someone else.

Check it by switching from a language the tester cannot read with a half finished form, failing the load once, undoing the switch, then opening the product as the next person on that device.

## At the edges of the journey

- Compare narrow touch and wide keyboard paths with large text, long translations and reduced motion. Keep controls reachable and announce asynchronous results without moving focus away from a task in progress.
- Preserve the original instant, local day, numeric precision and currency when changing language, time zone or device. Check a date boundary and a pasted value in another locale.
- Choose an inline receipt for a routine change. Interrupt only when delay has a consequence. Link a notification to the exact result, suppress private previews on shared devices and avoid duplicate alerts across sessions.
- Offer a preview for import conflicts and show row failures after submission. Verify the exported artifact with another reader. Explain retention, ownership, sharing and what can be restored before transfer, archive or closure.
- Keep an action to discover advanced options or get help. Show a safe reference the person can give support, with private details removed and an explicit choice before sharing.
