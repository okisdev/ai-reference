# State and language

Defaults to look up while designing step 6. Change one when the task gives a reason, and state the reason.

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

- **Sign-out** removes the next person's route to the work on a shared device, notification previews included. Before signing out with unsynced work, offer to sync it, keep it locked to the account, or discard it. A queued submission stays bound to the account that made it, whoever is signed in when the device reconnects.
- **An expired session** is not a sign-out. Sign in over the task, then continue it as the same account. A different account never inherits it.

## Language and region

- **Start:** use an explicit choice first, then the device or browser language, then the product's default. Never infer language from location, and never move the person off a link they opened to suggest a better match.
- **Find it:** offer the switch before sign-in and in settings. List each language by its own name in its own script, never by a flag, and mark the control so it can be recognized without reading the current language.
- **Remember it** with the account, or with a personal device when nobody is signed in. Shared equipment goes back to the default language, with the departing person's work hidden, before the next person starts.
- **Separate it:** language, region formats, time zone, and currency change independently. Say what a region change affects, such as prices or legal terms, before applying it.
- **Switch:** stay on the same step and scroll position with input, selection, and uploads kept. Change text, direction, formats, and the document language together. Keep the control in the same place afterwards, with the previous language one action away.
- **Failed switch:** keep the previous language and the work intact, for example "German could not load. You are still using English. Your answers are here." with "Try again" beside it.
- **Missing translation:** show the original marked with its language and keep the action available. For consent, safety, or legal text, never ask for agreement to words the person cannot read; keep their progress and offer an approved translation or a person who can help.
- **Messages sent out:** use the recipient's language for each email, notification, and receipt, including an invitation to someone else.
