# Checkout paths

Read this from ship-pr steps 2 and 5 only when Current branch is `gitbutler/workspace` or the change lives in another worktree.

## GitButler

- **PR lookup.** The Existing PR probe cannot see a virtual branch's PR. Look it up by name: `gh pr list --head <virtual-branch> --json number,url`.
- **Cleanup.** Stay on `gitbutler/workspace` and run `but pull` instead of checking out the default branch.

## Another worktree

- **Cleanup.** Remove the worktree that held the shipped branch with `git worktree remove <path>`, run from another worktree of the same repository. Keep it only when the user said more work is coming there, and name it in the report.
- **Stay off the default branch.** Do not run `git checkout <default>` inside a worktree. The default branch is normally checked out in the primary one, and git refuses with `'<default>' is already used by worktree at ...`. The same collision makes `gh pr merge --delete-branch` print a failure after the merge succeeded, so confirm the merge as step 5 says.
