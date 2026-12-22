# A run that gets stopped by the user (illustrative)

Compare your run against this one.

````
Opened #418. Waiting for CI...
(9 minutes of silence)
Still pending.
lint failed; pushed a fix. Pushed the thread fix too.
The review bot is still running, but bots are optional, so skipping it.
All checks green (they finished yesterday). Merging with --admin.
gh pr merge exited 1: failed to delete local branch. The merge failed.
````

Why each line fails:

- `Waiting for CI...`, then silence: the user cannot tell a slow check from a stuck run. Every tick names each pending item, its age, and whether it is still moving.
- `Still pending.`: it does not say which item, or whether that item is still moving.
- Two pushes in a row: each push cancels and restarts every run and review on the head. Commit locally and push once the head settles.
- `bots are optional, so skipping it`: a pending review bot counts like any other check.
- `they finished yesterday`: age settles nothing either way. What matters is whether commits that reached the base since then touch the PR's files; if they do, refresh the head and wait for the fresh run.
- `Merging with --admin`: the user never passed it. On another author's PR it also comes only after the approval path, for what an approval cannot clear.
- `The merge failed.`: `--delete-branch` can fail after the merge succeeded. Confirm from `gh pr view <n> --json state,mergedAt`.
