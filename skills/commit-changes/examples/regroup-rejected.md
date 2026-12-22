# A rewrite that gets stopped by the user (illustrative)

Compare your run against it.

````
8 init checkpoints ahead of master; regrouping them.
git reset --soft $(git merge-base HEAD master)
git commit -m "feat: recap activity and other fixes"
git add skills/diagnose-root/SKILL.md
git commit -m "feat(diagnose-root): count a remote failure's recorded log as its observation"
git push --force origin feat/recap-activity
Reorganized into 2 commits. Done.
````

Why each line fails:

- The reset comes before any plan or question. 3 of the 8 commits were already pushed, and "rewriting 3 pushed commit(s); publishing requires force-push" was never said.
- No `git branch _backup/<branch>` and no `ORIGINAL_TREE` were recorded before the reset.
- `git commit` straight after `git reset --soft`: the whole range was still staged, so the first commit holds all 10 paths and the later groups have nothing left to take.
- `git add skills/diagnose-root/SKILL.md` runs in the session's directory while the branch lives in a worktree that the request named only in prose. Treat that worktree as `--cwd <path>`.
- `git push --force`: this needs the user's explicit permission.
- `Done.`: no `git status`, no log, and no comparison with `ORIGINAL_TREE` that shows the content unchanged.
