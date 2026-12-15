---
name: commit-changes
description: Commit my WIP or a requested subset of current changes in separate commits by purpose, leaving existing history untouched.
argument-hint: "[--cwd <path>]"
---

## Context

Current branch: !`git branch --show-current 2>/dev/null || echo "(not a git repository)"`

Uncommitted changes: !`git status --short 2>/dev/null || echo "(not a git repository)"`

Uncommitted diff stat: !`git diff --stat HEAD 2>/dev/null || echo "(none or not a git repository)"`

Recent commit subjects (style reference): !`git log --pretty=%s -12 2>/dev/null || echo "(none)"`

## Instructions

**The one rule: each commit is one purpose and holds exactly the paths you planned for it.** A great run leaves a short series a reviewer can read commit by commit: subjects in the repo's own conventional style, foundational changes first, nothing pre-staged riding into the wrong commit, no authorized work left over, and every new commit proven signed. The bar is [examples/grouped.md](examples/grouped.md); open it before grouping and check the plan against [examples/rejected.md](examples/rejected.md).

Commit only the work authorized by this request in this repository. Leave existing commits untouched. A commit request grants no push, PR, merge, or release permission. For commands taking user filenames, quote every path, use `--` before file arguments and set `GIT_LITERAL_PATHSPECS=1` on those commands so brackets or wildcards cannot stage a neighbor. Keep Git's own `:/` pathspec outside literal mode.

1. `--cwd <path>` in `$ARGUMENTS` names the repository or worktree to act in: rerun the Context probes there with `git -C <path>` and run every git command there. **Capture scope before grouping or changing the index.** Record the starting revision with `start=$(git rev-parse HEAD)` and use it for the final range, never an assumed branch name. Record the staged paths (`git diff --cached --name-only --no-renames`), staged and unstaged content (`git diff --cached`, `git diff`, `git diff HEAD`) and all untracked files (`git status --short -uall`). Read new files directly.
2. Treat a request to commit the working tree or unrestricted WIP as every eligible change in that snapshot, including independent work outside the latest task. Honor explicit paths, tasks, staged-only limits and exclusions. Leave other owners' work and concurrent edits untouched. Record included paths and content separately from exclusions and their reasons. Hold paths with uncertain ownership or inseparable edits. For whole files, hold any path where taking the working copy would discard staged work. Complete independent authorized groups and report the precise blocker.
3. Map every included change to exactly one planned commit. Group by **purpose** using conventional commits (`feat:`, `fix:`, `chore:`, `refactor:`, `docs:`, `style:`, `test:`, `perf:`, `ci:`, `build:`, `revert:`). Pair tests with the behavior they guard. Order by dependency, starting with foundational configuration, dependency bumps, types, renames, schemas and generated definitions. Follow with core logic, wiring, UI, polish and documentation. Keep independent fixes separate. Match scope and casing to recent subjects.
4. Recheck for concurrent edits before each write and keep them out of the plan. Choose one path for steps 5 to 7. For staged-only requests go directly to step 7. For whole files with any excluded staging, leave it staged and use step 6. If nothing is staged, go straight to step 5. Only when every staged change belongs to the whole files in the plan, record `git diff --cached --name-only --no-renames`, then run `git restore --staged :/` before staging the first group and use step 5 (seen: a fully staged tree collapsed into the first commit).
5. With no excluded staging, stage each group by explicit paths only: `git add -- <files>` (`git add -f <file>` only for a recorded path that git ignores), confirm `git diff --cached --name-only --no-renames` equals that group's list with a failing diff on mismatch, inspect `git diff --cached`, then `git commit`. For groups too long to list safely, write each group's paths to a file in the scratchpad, one per line, and run per group `git add --pathspec-from-file=<file> && diff <(git -c core.quotePath=false diff --cached --name-only --no-renames | sort) <(sort <file>) && git commit -F <message file>`; never hold a path list in a shell variable or define a helper function, because zsh does not split an unquoted variable and an alias can shadow the function's name (seen: seven runs failed defining a helper named `c`, and `git add $G1` staged nothing). Never `git add -A` or `git add .`.
6. With excluded staging and fully authorized files, use `git add -- <group paths>` and verify the group's paths and content with `git diff --cached --name-only --no-renames -- <group paths>` and `git diff --cached -- <group paths>`. Commit with `git commit --only -F <message file> -- <group paths>` so other staged entries stay intact. Never use a bare commit here.
7. For staged-only work, preserve the original index and build each group's tree from HEAD in a temporary index (`GIT_INDEX_FILE`, `git read-tree HEAD`). Copy only the group's original staged entries with `git ls-files --stage -z -- <group paths>` from the real index into `git update-index -z --index-info` in the temporary index, removing staged deletions there with `git update-index --force-remove -- <deleted paths>`. Verify the temporary cached diff against the planned paths and content, commit using that index and discard it. Never restage working files or use `--only` for staged-only content.
8. After each commit compare `git show --format= --name-only --no-renames HEAD` and its patch to the plan and reconcile the union of the groups with the entire authorized snapshot. Show `git log --oneline` of new commits and verify `git status` is clean or contains only recorded exclusions and later edits with staging preserved. Report anything left and why.

For every commit above, add `-S` unless `git config commit.gpgsign` is true. After every commit, including a plan written as commands, run `test "$(git cat-file commit HEAD | grep -c '^gpgsig')" = 1 || exit 1` before continuing. For a recorded SHA use `git cat-file commit <sha> | grep -c '^gpgsig'` and require 1 (seen: 376 of 540 runs improvised their own signing proof). A signing failure, at `git commit` or in this check, stops the run and is reported; never bypass it with `--no-gpg-sign` or `commit.gpgsign=false` (seen: one run turned signing off when the 1Password prompt failed).

### Rules

- Keep a single concern together regardless of its file count.
- Assign each file to its primary category; don't split files across commits
- Stop on an unresolved index conflict. Never stage over another contributor's work.
- A planned command block must include each group's path comparison, commit, signature check and final reconciliation in execution order.
- If pre-commit hooks fail, fix the failure and re-commit; never bypass with `--no-verify` (seen: `--no-verify` appeared in 10 runs despite this rule)
- NEVER reset, rebase, modify existing commits, or force push
- No trace of tooling in a commit message: no `Co-Authored-By` trailer naming a coding tool, no generated-by line, no session link (seen: without a global rule, the default commit flow appended a coding tool's co-author trailer to every commit).
