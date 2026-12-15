# Local integration

This handoff accounts for both layers of a shared file and proves why one edit disappeared.

Moved the parser changes from `draft` to the existing `retry` checkout at `/work/retry`. In `retry.ts` the parser fix is staged and the new error wording remains unstaged. The destination's staged timeout and unstaged trace are unchanged. The source retains only its unrelated edits. Both copies of the selected changes matched before I reversed the source patches. The untracked fixture and ignored credentials stayed in the source with identical bytes and modes.

Kept the new parser's bounds check. It already rejects negative delays, so I omitted the duplicate guard from `draft`. The negative delay, timeout and error wording tests passed. Both diff checks passed and neither branch tip moved.
