# Define a message contract

- Give each independent meaning its own message, even when the English matches: the verb that opens a file is not the status of an open ticket. Keep the identity stable when the English is revised, and flag a change of meaning for translation review.
- Validate keys, parameter names, types, and required branches against a canonical schema. Detect values dropped inside a translation too, because a function can accept a count and never render it.
- Give the translator the entire sentence, with typed values and named rich text slots for links, names, and code. The translation may move the action before the amount or repeat a name. Never interpret translated markup or user-supplied braces as executable templates.
- Pass the raw number to locale-aware plural selection before formatting it. Separate copy for exactly zero from the grammatical zero category. Avoid a component branch for singular English, because other locales need other categories.
- Map finite domain values to typed labels exhaustively. Never translate an arbitrary name just because it equals a key.
- Keep codes and arguments in state, history, and jobs, and resolve the message at presentation time. Recompute derived labels, charts, menu options, and accessibility summaries on a language change.
- Investigate a string that extraction does not match until its provenance proves it obsolete.

## Review the words in use

- Reconcile different labels for the same action across the picker, settings, notifications, and help.
- A script converter supplies only a draft, and a script does not identify a region. For example, a project may read `项目` in a mainland interface and `專案` in a Taiwan one. Verify the product's own vocabulary before adopting either.
- Read an entire task in one language, including mistakes and recovery. Check destructive verbs, negation, permission scope, numbers, time limits, and consequences against the original, and reject a fluent translation that changes the action. Say which wording is unreviewed.
- Associate each translation review with its source revision, even under stable keys. Prevent an unfinished locale from appearing as supported.
