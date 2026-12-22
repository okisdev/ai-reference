# Reproduce a runtime fix

Read this from step 5 when the PR fixes runtime behavior. The goal is one command whose output shows the symptom on the merge base and not on the head.

1. **Check out the PR in its own worktree.** The user's checkout stays untouched, so `gh pr checkout` and `git apply` run only here. Detach, because the PR branch may already be checked out elsewhere, and confirm that `git rev-parse HEAD` equals `headRefOid`:

   ```bash
   git worktree add --detach .claude/worktrees/verify-<num> && cd .claude/worktrees/verify-<num> && gh pr checkout <num> --detach
   ```

2. **Prepare it.** A fresh worktree has no dependencies and no build output. Install with the package manager version the repository pins (`packageManager`, through `mise exec` when that is how the machine provides it), then build the workspace packages the tested code imports (`pnpm turbo build --filter=<pkg>^...` or the repository's equivalent).
3. **Run the same command and inputs on both sides**, the merge base and the head. Use the issue's repro or the PR's added tests, against the real code. Put `set -o pipefail` in front of a piped test command, because the pipe otherwise reports the last command's exit status.
4. **Judge the merged result too** when the PR forked from an older base than `origin/<base>`: merge the head into the fetched base in the throwaway worktree and run again, because a green branch can fail once merged.
5. **Remove the worktree** when done.

When the sandbox refuses the worktree, the install, or the test runner, run the real source of the head and of the merge base in an in-memory harness, and label the evidence as such in the report.
