This handoff preserves a small finding omitted from the recap and identifies exactly which evidence a later edit invalidated.

Incomplete. The export tests passed on T8 before the shared formatter changed. Local work only. No commit or release was authorized.

| ID | Source | Acceptance | Depends on | Owner | Status | Evidence or next action |
| --- | --- | --- | --- | --- | --- | --- |
| E1 | Plan §1, turn 4 | Export CSV | None | Export | Replaced | Turn 7 substitutes E3 |
| E2 | Review §6, accepted in turn 5 | Empty exports retain headers | E3 | Export | Open | T9 empty file has zero bytes |
| E3 | Turn 7 | Export TSV | None | Export | Recheck | T8 passed, formatter changed in T9 |
| E4 | Turn 8 | Include archived rows | None | Export | Excluded | User explicitly left archives out |
| E5 | Plan §3 | Import the exported file unchanged | E2, E3 | Integrator | Blocked | Awaiting headers |

Checkpoint in task scratch at `export/ledger.md`. T9 includes the local formatter edit. No jobs are running. On authorized resume, fix E2, run both export cases and verify E5 on the assembled tree.
