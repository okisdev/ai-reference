# Define failure semantics

## Writes

| Event | Decision | Check |
| --- | --- | --- |
| Response lost after commit | Retain one stable intent identifier across reloads and retries when duplicate effects matter | Drop the reply, retry and compare the stored result and side effects |
| Same identifier, different input | Distinguish a conflict from a legitimate revision | Verify the first result is intact |
| Two valid independent intents | Scope uniqueness to the business operation | Submit identical content twice with different intent and confirm the promised count |
| Two editors start at one revision | Choose an atomic version check, merge or explicit overwrite policy | Race both edits and read the final version independently |
| Failure between related changes | Use one transaction for local invariants | Interrupt before commit and inspect all affected records |

- For deduplication, scope the identifier to the actor or tenant and operation. Compare the original intent, persist the result with the change and cover the supported retry window. Test simultaneous arrivals as well as sequential replay.
- For a limited resource, reserve capacity atomically. Recover failed or abandoned reservations after checking that no external action can still complete against them.
- On uncertain completion reconcile against a receipt or fresh status before issuing a new intent. Retain recoverable input and explain whether the user can safely retry.
- A database transaction cannot undo an external effect. If delivery must survive a crash, persist the pending work with the change and make redelivery safe at the recipient. Reconcile ambiguous outcomes before repeating irreversible actions.

## Long running operations

- Keep work inline when it fits the request and needs no independent lifetime. Otherwise define who owns durable progress, terminal states, cancellation and retry limits.
- Claim work atomically. Recover abandoned claims and reject completion from a superseded worker. Test termination before and after the external effect.
- Separate accepted, running and completed outcomes. Reopen the operation by stable identity after reconnect. Expose a useful failure and a bounded recovery path after retry exhaustion.
- For callbacks verify the intended source and delivery identity. Apply events according to the provider's ordering guarantees. Test duplicate, late and missing messages with a local substitute.
