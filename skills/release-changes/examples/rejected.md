# A premature success report (illustrative)

This report loses requested work before the build and treats intermediate successes as delivery.

> Last time we released and merged, so I turned today's API deploy into another release. I committed everything staged and built the library from a clean checkout. The latest app tag shows no plugin changes. I dropped the old column, deployed the API, merged and published by hand while CI ran. The workflow passed. The remote installer printed 2.9.0 and local tests passed. All done.

## Why it fails

- `turned today's API deploy into another release`: an API deploy grants no release or merge authority, and neither does an earlier run.
- `committed everything staged`: staging can include unrelated edits.
- `built the library from a clean checkout`: a clean checkout omits the unstaged retry fix and its untracked module, so the requested behavior never ships.
- `The latest app tag shows no plugin changes`: the plugin's live baseline is older than the tag. Only its own catalog shows what users run.
- `dropped the old column, deployed the API`: the running API still reads the column, so the drop comes after that API retires and needs the user's explicit approval.
- `merged and published by hand while CI ran`: CI owns that publication, and the merge did not wait for proof of the deployed API.
- `The workflow passed`: a green workflow does not show what users download.
- `The remote installer printed 2.9.0 and local tests passed`: nobody asked for a remote install, and neither line shows which build is running on that machine.
- `All done`: the report names no remaining differences, rollback points, or phase timings.
