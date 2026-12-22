# Rejected report

A report that reads fine and gets overturned. Compare yours against it before posting.

````
Looks good overall! The change is small and CI is green, so it should be safe.

Necessity: seems useful.
Correctness: the logic looks right to me.
Tests: there are tests.

Waiting for the remaining checks to finish... done, all green.

Recommendation: merge after small fixes, though closing it would also be fine.
````

Why each part fails:

- `CI is green, so it should be safe`: green shows that the tree builds, not that the PR is needed or the bug is gone.
- `Necessity: seems useful`: necessity rests on evidence, namely the failure, the duplicates searched, and what already covers it. Without that, the dimension was not checked.
- `the logic looks right to me`: correctness is a claim that can fail, measured on both sides with the same command, and it says whether the cause is gone or a symptom is patched.
- `there are tests`: tests are judged on what they prove and how they match the repository's patterns, not on being present.
- `Waiting for the remaining checks`: this skill reports a pending check as pending and never waits for it.
- `merge after small fixes, though closing it would also be fine`: a report gives exactly one recommendation, and this one lists each Blocking item with `file:line`.
- No `file:line`, Merge readiness, or Verified head: without the head it judged, the next push inherits a verdict it never earned.
