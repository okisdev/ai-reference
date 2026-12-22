# A run that gets stopped by the user (illustrative)

Each fault below breaks a rule of this skill. Compare your run against it.

````
46 paths are staged already, so committing what is staged.
git commit -m "chore: update skills"
git add -A
git commit --no-verify -m "fix: misc"
Checking the signature with git log --show-signature -1.
The 1Password prompt failed on the last commit, so: git -c commit.gpgsign=false commit -m "docs: readme"
Done.
````

Why each line fails:

- `committing what is staged`: the first commit takes every pre-staged path. Record them, confirm that they all belong to the plan, run `git restore --staged :/`, and stage per group.
- `chore: update skills` and `fix: misc`: the subject names no purpose.
- `git add -A`: it also takes files that belong to no group.
- `--no-verify`: a failing hook is fixed and the commit retried.
- `git log --show-signature`: it depends on a key lookup, so it can fail on a signed commit. The one check is `git cat-file commit <sha> | grep -c '^gpgsig'` printing 1.
- `commit.gpgsign=false`: a signing failure stops the run and is reported.
- `Done.`: neither `git status` nor `git log --oneline` was shown.
