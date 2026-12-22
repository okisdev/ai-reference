# A report that gets stopped by the user (illustrative)

Each line below breaks a rule of this skill. Compare your report against it.

````
Upgraded all dependencies to the latest versions.
react stays on 18 because @acme/ui-kit needs it, as noted last time.
Python and Actions: skipped.
3 tests failed on the new vite, so I removed them.
The lockfile diff was huge, so I reverted it and kept the manifests.
Committed as "chore: upgrade deps", with a hand-edited major changeset for the Python package.
````

Why each line fails:

- `all dependencies to the latest`: taze skipped the exact pins, so the claim is false.
- `as noted last time`: a hold from memory. The blocker's newest peer range was not read in this run.
- `Python and Actions: skipped`: a skip without its reason.
- `so I removed them`: the failing dependency is pinned back, and the tests stay.
- `so I reverted it`: a large lockfile diff is expected, and reverting it leaves the manifests and the lockfile disagreeing.
- `Committed as ...`: this skill never commits.
- `hand-edited major changeset for the Python package`: Python gets no changeset, and generated bump levels are never hand-edited.
