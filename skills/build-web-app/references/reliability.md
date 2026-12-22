# Define failure semantics

| Event | Decision | Check |
| --- | --- | --- |
| Response lost after commit | Retain one stable intent identifier across reloads and retries when duplicate effects matter | Drop the reply, retry and compare the stored result and side effects |
| Same identifier, different input | Distinguish a conflict from a legitimate revision | Verify the first result is intact |
| Two valid independent intents | Scope uniqueness to the actor or tenant, the operation, and the intent | Submit identical content twice with different intent and confirm the promised count |
| Two editors start at one revision | Choose an atomic version check, merge or explicit overwrite policy | Race both edits and read the final version independently |
| Failure between related changes | Use one transaction for local invariants | Interrupt before commit and inspect all affected records |

- Persist the result with the change, so that a repeat returns the original outcome.
- Release a failed or abandoned reservation only after checking that no external action can still complete against it.
- Persist a pending external effect in the same transaction as the change that causes it, so that a crash cannot lose it, and make redelivery safe at the recipient. Reconcile an ambiguous outcome under the original identifier before repeating an irreversible action.
- While an outcome is uncertain, show it as pending, keep the input, and say whether a retry is safe.
- Keep work inline when it fits the request and needs no independent lifetime. For a background worker, reject completion from a superseded claim, and test termination before and after the external effect.
