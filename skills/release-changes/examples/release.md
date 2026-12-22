# A release with one pending channel (illustrative)

This report accounts for both named changes and catches a stale plugin after a successful workflow.

> Release share links and offline sync. You can commit and push those changes in both repositories, publish the library, deploy the API and merge the app PR to publish the plugin. Update the test machine and run the sync test there.

## Before any changes

| Repository | Original state | Scope |
| --- | --- | --- |
| App at `91a0bce` | Share route staged, nullable migration `0042_add_share_token.sql` untracked, sync consumer unstaged | Include all three and update the library pin. Leave the unrelated staged theme hunk intact. |
| Library at `7ac34de` | Unstaged offline retry fix and untracked retry module | Include both. The remote head alone loses offline sync. |

Four destinations and one test machine. Estimated time is 35 minutes.

| Destination | Live baseline and recovery | Pending work in order |
| --- | --- | --- |
| Library | 1.4.0 archive verified | Publish 1.4.1 with offline retry and verify the consumer download. |
| Database | Migration 0041, restore point verified | Apply 0042 before the API. Retain the nullable column on code rollback. |
| API | Deployment `7c1d` available and compatible with 0042 | Deploy share links and sync with the verified 1.4.1 pin. Check both endpoints and logs. |
| Plugin | 2.7.0 archive verified, one release behind the app tag | Merge after API checks. CI publishes 2.9.0 with the previous parser fix and both new features. Fetch the catalog artifact. |
| Docs | Live source matches candidate | Skip. No pending content. |

Update the test machine only after the catalog check passes.

## Result

**Partial release.** Review fixes landed before verification. Version and changelog commits cleared final checks on the remote library `4ab108e` and app `2c8a5d4`. The packaged retry module and pinned dependency match the snapshot. The theme hunk remains staged in the original tree.

1. Library 1.4.1 downloaded from the registry. The retry test passed on the archive.
2. Migration 0042 recorded as applied. The share token column accepts nulls.
3. API 2.9.0 at deployment `f41a` reports `2c8a5d4`. Share creation and offline replay passed with no new errors in one minute of logs.
4. Merge `6b13f0e` matched the verified app tree. The publish workflow passed, but the catalog still resolves to 2.7.0. Its download lacks the parser fix, share links and offline sync. The test machine update and sync test remain blocked.

Rechecking the manifests and workflows against live downloads found no other pending product changes. The recovery points above remain available. No duplicate publish was attempted.

Elapsed time was 30 minutes. Review and fixes took 5, verification 8, final checks 3, library build and publish 2 each, migration 1, API build and deployment 2 each, merge 1, plugin build 1 and publication checks 3. Verification took the longest.
