# npm dependency updates

## Taze recipe

For a repository without its own preview and update scripts:

| Requested scope | Preview | Apply |
| --- | --- | --- |
| Major | `npx taze major -f -r --no-github-actions --no-node-version` | `npx taze major -f -w -r --no-github-actions --no-node-version` |
| Minor | `npx taze minor -f -r --no-github-actions --no-node-version` | `npx taze minor -f -w -r --no-github-actions --no-node-version` |
| Patch | `npx taze patch -f -r --no-github-actions --no-node-version` | `npx taze patch -f -w -r --no-github-actions --no-node-version` |

The two `--no-` flags keep taze out of workflows and Node version files, which the actions step and the report own.

## Install and dedupe

Install with the lockfile's package manager, then run its `dedupe` command. Yarn 1 has none, and `bun --help` shows whether the installed Bun has one.

After a blanket workspace bump, or when the lockfile holds stale resolutions, first remove the lockfile, and every `node_modules` directory with `find . -name node_modules -type d -prune -exec rm -rf {} +`.

## Install guards

Two pnpm guards in `pnpm-workspace.yaml` routinely interrupt upgrades:

- **A just-published version is not picked up.** `minimumReleaseAge` blocks packages published within that many minutes, and recent pnpm applies 1440 (24 hours) even when it is unset. Wait out the window, or lower the setting for that run when the fresh release is the point of the upgrade.
- **`ERR_PNPM_IGNORED_BUILDS`.** Add the package to `allowBuilds` with `true` (`onlyBuiltDependencies` on older pnpm), then run `pnpm rebuild`.

## SDK repins

When a workspace package declares an `expo` dependency, run `npx expo install --fix` from that package's directory, because versions outside the SDK's compatibility matrix can crash at runtime.

## Peer-mirroring devDependencies

List each workspace package's devDependencies that are also its peerDependencies, with both ranges:
```
jq -r '(.peerDependencies // {}) as $p | (.devDependencies // {}) | to_entries[] | select($p[.key] != null) | "\(.key) dev \(.value) peer \($p[.key])"' <workspace>/package.json
```
