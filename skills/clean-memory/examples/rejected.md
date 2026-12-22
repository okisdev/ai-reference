# Rejected report

````
Cleaned up the project memory.
Verifier 3 checked the clipboard manager claim with pbpaste and then pbcopy to put the contents back; the clipboard did not come back.
The pass hit an API error at topic 9 of 12, so I started it over from the beginning.
Removed the stale topics (anything older than 60 days) and trimmed the long ones.
Everything is consistent now and the store is much smaller. Let me know if something is missing.
````

Why each part fails:

- `pbpaste` and `pbcopy`: a verifier never touches user state. The claim should have come back `unverifiable`.
- `started it over from the beginning`: the ledger beside the snapshot holds the eight settled rows, so the pass should have resumed from them.
- `anything older than 60 days`: age alone can only demote a claim. Removing a topic takes evidence that it is false or recorded elsewhere.
- `trimmed the long ones`: nobody can tell which claims went, or which PR or issue carries them.
- `Everything is consistent` and `much smaller`: neither has a locator or a count behind it.
- What is missing: the size told at the start, the escalations, the snapshot path, and the next cleanup date.
