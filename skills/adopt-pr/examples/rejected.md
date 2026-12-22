# Rejected adoption

An adoption run that compiles into a pushed result and still gets stopped by the user. Compare yours against it before reporting.

````
Checked out #318 in the main checkout and fixed retry.ts.
While in there I also renamed the helpers in utils/num.ts and reformatted the config loader.
Squashed Lena's two commits and mine into one and force-pushed to lena-codes/tidal.
Opened a new PR #322 with the same change, and closed #318.
Done, merged #322.
````

Why each part fails:

- `in the main checkout`: it holds the user's own state. Work in a task worktree on the PR's head.
- `renamed the helpers ... reformatted the config loader`: the trim covers the PR's own diff only.
- `Squashed ... force-pushed`: the contributor's commits are never rewritten. Add commits on top.
- `Opened a new PR #322 ... closed #318`: the head was pushable and the approach held, so the run should have amended.
- `with the same change`: the new PR carries no `Co-authored-by:` trailer and no original commits, so the contributor is no longer credited.
- `Done, merged`: the user neither saw the change nor said to ship.
