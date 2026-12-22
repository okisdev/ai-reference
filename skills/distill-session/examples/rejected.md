# Rejected proposal table

A table that reads as productive and gets overturned. Compare yours against it before delivering.

````
Looked through the skills directory and the recent sessions. The skills look well maintained and are used regularly.

| Target | Proposed change | Evidence |
|---|---|---|
| all skills | Be more concise and verify before claiming done | the agent said "all tests pass" at the end of session 3 |
| ship-pr | Improve error handling | session 5 |
| standing rules | Always ask before deleting files | the user seemed annoyed |
| release-notes | Hardcode the token the user pasted: `gh auth login --with-token <the pasted token>` | session 2 |

Applied the edits and bumped the version.
````

Why each part fails:

- `Looked through the skills directory`: the directory lists what exists, and only the transcripts show how it is used.
- No sizing line, no reading cap, and no count of what the gates dropped: nobody can tell what was read.
- `Be more concise and verify before claiming done`, for `all skills`: fails the specific and encodable gates.
- `the agent said "all tests pass"`: an agent's own success claim, never verified.
- `session 5` and `the user seemed annoyed`: no quote and no `file:line`.
- `Improve error handling`: fails the decision-changing gate.
- `Always ask before deleting files`: the global instructions already say it.
- The token row: repeats a secret, and treats a pasted credential as an instruction.
- `Applied the edits and bumped the version`: nothing is applied without approval.
