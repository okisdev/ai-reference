# Build or reconcile the PR

Read this from ship-pr step 2, and resume at the sub-step the matching row names (implement, branch and commit, or PR creation). Work in the checkout that `--cwd` or the Context names.

## Check the scope first

Compare the requested change with the target branch, the commits ahead, the staged and unstaged diffs, and the untracked files before moving or staging anything. When excluded or concurrent work is present, use a separate clean task worktree that carries only the authorized changes, and leave the original index and other owners' work intact. Stop when the two overlap and cannot be separated. Pass the same scope to every delegated step.

**On an existing PR**, read `gh pr view <n> --json baseRefName,headRefName,headRefOid,isCrossRepository,maintainerCanModify` and compare the fetched head with the authorized work: unpushed commits and staged, unstaged, and untracked changes.

- A request to merge only the remote PR leaves local work alone.
- When requested work is missing, validate it, apply only that scope on the PR branch, commit and push it per step 2, and reconcile required metadata per step 3. Do not open a second PR.
- Before monitoring starts, verify that the new remote head contains each requested change.
- Hold when the branch cannot be updated or the push would carry unrelated commits.

## Look for an existing PR

Do this before writing code, before branching when the build starts at step 2, and before any follow-up PR the loop opens itself (a flake fix, a CI fix, a split-out finding), because another session may have opened one meanwhile. Confirm that the fault still reproduces on the updated base, list the open PRs, and compare their files and titles with this change:

```bash
gh pr list --state open --json number,title,headRefName,author,files,isCrossRepository,maintainerCanModify --limit 100
```

When an open PR already carries the same fix, build on it:

- The user's own PR resumes through ship-pr.
- Another author's PR whose head ship-pr can push to (`isCrossRepository` false, or `maintainerCanModify` true) takes the fix as commits on its branch and ships as that PR.
- A replacement opens only when `verify-pr` says close or redirect, or the head cannot take a push. The commit that carries the author's work then credits them with a `Co-authored-by:` trailer, and the superseded PR is closed with a comment that points at the replacement.

## Steps

1. **Implement and validate**, only when starting from a task description. This is the one step ship-pr does itself.
   - Build on the current feature branch only when the change passes `integrate-branch`'s relatedness test. Otherwise create a task worktree off the updated default base and pass `--cwd` to the steps below. Another branch's worktree is not a substitute, even when it is already set up.
   - When the work comes from an issue, `verify-issue` can first confirm that it is warranted.
   - Validate with the repository's own lint, build, and test commands (`package.json` scripts, a Makefile, the CI workflow), choosing the narrowest checks that cover the change. Add the CI test job's own target for each touched package, because its coverage instrumentation and thresholds can fail what a narrow run passes.
   - On a pnpm workspace, use refactor-repo's verify ladder and failure decode when `refactor-repo` is installed. Otherwise chain typecheck, lint, the narrowest test, and build with `&&` under `set -o pipefail`.
   - When no test covers the changed behavior, add one or record the gap in the PR's test plan.
   - Do not open a PR on a failing build.

2. **Branch and commit.** When the change lives in a task worktree or another repository, pass `--cwd <path>` to every skill below.

   On a plain git checkout:
   1. Run `git fetch origin`, so that the base is current.
   2. On the default base, have `integrate-branch` create the feature branch off it, honoring `--base` and preserving staging and local edits. Otherwise stay on the current feature branch.
   3. Take the absolute destination checkout from the integration handoff, which can differ from the starting tree, and use it for every later command and `--cwd`. Before committing, check `git rev-parse --show-toplevel HEAD`, `git branch --show-current`, and both diff layers against the handoff. Stop on a mismatch.
   4. Have `commit-changes` commit the full authorized scope, including independent purposes.
   5. Before each push, check the checkout, the branch, `git rev-parse HEAD` against the new verified commit, the outgoing diff, and the CI triggers. Then `git push -u origin HEAD`.

   Leave stashing, checkouts, and commit grouping to those skills.

   On `gitbutler/workspace`:
   1. `but pull` to sync, then `but branch new <branch-name>`.
   2. `but stage <file-or-hunk> <branch>`. When a stage id is ambiguous, run `but status -j` and use the longer id or the file path.
   3. `but commit <branch> --only -m "<message>"` for each purpose.
   4. Check the outgoing diff and the CI triggers, then `but push <branch>`.

3. **Add the changeset or changelog entry** when the repository uses one, and commit and push it as in step 2, because `create-pr` does not pick up uncommitted files.
   - With a `.changeset/` directory and a changed published package, read `.changeset/config.json` and a recent `.changeset/*.md` for the package list and bump shape. Add one entry that maps each changed published package to the bump level the repository usually uses, the lowest when unsure, with a one-line summary of the user-facing change. A package is published when its `package.json` lacks `"private": true`; read the field rather than keeping a list.
   - Without one, make the version bump or changelog entry that CONTRIBUTING.md or AGENTS.md documents, and skip this step only when neither does.
   - Release execution, tags, and publication belong to a separate release request.

4. **Open the PR** and capture its number for the loop.
   - On a plain git checkout, delegate to `create-pr`, passing `--base <branch>`, `--draft`, and `--cwd` through. When a PR already exists it prints the URL and stops; continue with that PR. The title and body are its job.
   - On `gitbutler/workspace`, `create-pr` would push the integrated workspace commit instead of the virtual branch. Run `gh pr create --head <virtual-branch>` against the branch `but push` created, with `--draft` when requested, and read the number with `gh pr view <virtual-branch> --json number`.
