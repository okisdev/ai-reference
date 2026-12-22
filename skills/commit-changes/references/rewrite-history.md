# Rewrite existing commits

Read this from step 1 of `SKILL.md`, whose Rules apply here too. **A rewrite changes history, never content.** Open [the regroup example](../examples/regroup.md) before planning, and check the run against [the rejected one](../examples/regroup-rejected.md).

1. **Inspect the range.** The base is `--base <branch>`, or a leading token in `$ARGUMENTS` that is not a flag and names a branch. Otherwise it is the branch `git symbolic-ref refs/remotes/origin/HEAD` names, or `main`.

   ```bash
   git log --oneline $(git merge-base HEAD <base>)..HEAD
   git diff $(git merge-base HEAD <base>)..HEAD
   git diff HEAD
   git rev-list --count $(git merge-base HEAD <base>)..HEAD
   git rev-list --count $(git merge-base HEAD <base>)..HEAD --not --remotes
   ```

   - The last two counts are the commits in the range and those on no remote. The difference is the number of pushed commits.
   - No commits in the range: there is nothing to rewrite. Continue with step 2 of `SKILL.md` only when the request also covers uncommitted work; otherwise say so and stop.
   - Detached HEAD: stop and ask the user to check out a branch first (`git switch -c <name>`).
   - Another owner's work is staged: stop and report it, because the reset would mix it into the range.
   - A path whose working copy differs from its staged version: ask which of the two to commit, because the reset keeps only the working copy.
   - The range is too large to read whole: say that the groups are by path, and ask for the intent source (the PRs, issues, or release notes) before the reset.

2. **Group the range together with the uncommitted changes**, as in step 4 of `SKILL.md`. Here one file may be split across commits with `git add -p` when its diff spans two unrelated concerns.

3. **Print the plan.** Give each planned commit one line in the form `<conventional-prefix>(<scope>): <subject> (<file count> file(s))`, then list its files. Give every commit the plan keeps out of the regroup its own line too, with what rewriting it would lose (a release commit's notes, a tag's target), so that the user's confirmation covers it.

4. **Ask before running `git reset`.** When the range has pushed commits, say "rewriting N pushed commit(s); publishing requires force-push". Otherwise give no force-push warning.

5. **Record the way back.** Run `git branch _backup/<branch>`. With nothing uncommitted, also record `ORIGINAL_TREE=$(git rev-parse HEAD^{tree})`. Otherwise save the staged state and every uncommitted path, untracked files included, as two commits, without touching the branch or its index:

   ```bash
   index=<scratchpad>/wip-index
   staged=$(git commit-tree -p HEAD -m 'staged work' "$(git write-tree)")
   cp "$(git rev-parse --path-format=absolute --git-path index)" "$index"
   GIT_INDEX_FILE="$index" git add -- <uncommitted paths>
   git branch _backup/<branch>-wip "$(git commit-tree -p "$staged" -m 'uncommitted work' "$(GIT_INDEX_FILE="$index" git write-tree)")"
   ```

6. **Reset and recommit.** Run `git reset --soft $(git merge-base HEAD <base>)`. It leaves the whole range staged, and the first commit would take all of it, so record that range with `git diff --cached --name-only --no-renames` and unstage it with `git restore --staged :/`. Then commit each group by Explicit paths, with the checks in step 6 of `SKILL.md`.

   If the regroup goes wrong, run `git reset --hard _backup/<branch>`. When uncommitted work was saved, run `git reset --hard _backup/<branch>-wip && git read-tree _backup/<branch>-wip^ && git reset --soft _backup/<branch>`, which also puts that work back, staged and unstaged as it was.

7. **Verify.** Show a clean `git status` and `git log --oneline -<n>`. Compare `git rev-parse HEAD^{tree}` with `ORIGINAL_TREE`, or with `_backup/<branch>-wip^{tree}` when uncommitted work was saved and all of it was committed. A mismatch means that the content changed, so stop and reconcile before any publication.

8. **Leave publishing to the user.** When pushed commits were rewritten, say that the branch now needs a force-push, and let the user run it.
