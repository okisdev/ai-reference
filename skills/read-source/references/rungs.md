# Source ladder rungs

## L0 installed

Check for a local patch of the pin. pnpm keeps the list in `pnpm-workspace.yaml`, and older versions keep it in `package.json`:
```
sed -n '/^patchedDependencies/,/^[^ #]/p' pnpm-workspace.yaml 2>/dev/null
jq -r '.pnpm.patchedDependencies // empty' package.json; ls patches/ 2>/dev/null
```

### An installed CLI without a `node_modules` entry

```
<bin> --version; realpath "$(command -v <bin>)"
ls -d ~/.npm/_npx/*/node_modules/<pkg> 2>/dev/null
```
Bound a run of the binary with a SIGTERM wrapper, since macOS ships no `timeout`: `perl -e '$p=fork or exec @ARGV; $SIG{ALRM}=sub{$t=1; kill TERM=>$p}; alarm 60; waitpid $p,0; exit($t ? 124 : $? & 127 ? 128+($? & 127) : $? >> 8)' <bin> <args>`.

### A worktree without `node_modules`

Take the pin from the worktree's own lockfile, and the files from the main checkout or the pnpm store. A scoped `@scope/pkg` sits in the `.pnpm` directory as `@scope+pkg`:
```
grep -n '<pkg>@' pnpm-lock.yaml | head -3
main=$(git worktree list --porcelain | sed -n '1s/^worktree //p'); ls -d "$main"/node_modules/.pnpm/<pkg with / as +>@<ver>*/node_modules/<pkg>
ls -d ~/Library/pnpm/store/v*/links/*/<pkg>/<ver>* 2>/dev/null
```

### A Rust crate

Take the pin from `Cargo.lock`. When the sandbox makes `~/.cargo/registry` read-only or empty, fetch into a scratch `CARGO_HOME`:
```
ls -d ~/.cargo/registry/src/*/<crate>-<ver>/src || CARGO_HOME="$SCRATCH/cargo" cargo fetch
```

### A Maven or AAR artifact without published source

Read the bytecode from the Gradle cache, and cite the class and method, since there are no source lines:
```
find ~/.gradle/caches/modules-2/files-2.1/<group>/<artifact>/<ver> -name '*.aar' -o -name '*.jar'
unzip -o <artifact>.aar classes.jar -d "$SCRATCH/aar" && javap -c -p -classpath "$SCRATCH/aar/classes.jar" <fully.qualified.Class>
```

## L1 published artifact

```
mkdir -p "$SCRATCH/pkg-probe/<ver>" && cd "$SCRATCH/pkg-probe/<ver>" && npm pack <pkg>@<ver> --ignore-scripts && tar -xzf <pkg>-<ver>.tgz && rg -n '<symbol>' package/
```
Give each version its own directory, because files left from another version would pass for this one's. A scoped `@scope/pkg` packs as `scope-pkg-<ver>.tgz`, and an `@types` package extracts to a directory other than `package/`, which `tar -tzf` shows.

## L2 upstream source

Tag naming varies (`v16.4.3`, `rust-v0.164.0`, `@changesets/cli@3.0.3`), so read it from the latest release and probe the target version in that form first:
```
npm view <pkg> repository.url
gh release view -R <owner>/<repo> --json tagName -q .tagName
gh api repos/<owner>/<repo>/git/ref/tags/<prefix><ver> || gh api repos/<owner>/<repo>/git/ref/tags/v<ver> || gh api repos/<owner>/<repo>/git/ref/tags/<ver>
```
Fetch a single file at that ref, or make a shallow clone in scratch to trace across files:
```
gh api "repos/<owner>/<repo>/contents/<path>?ref=<tag>" -H "Accept: application/vnd.github.raw"
gh repo clone <owner>/<repo> "$SCRATCH/<repo>-ref" -- --depth=1 --branch <tag>
```

When `gh api` answers `error connecting to api.github.com` or the host does not resolve, the sandbox has no network. Return to the local copies at the pinned version instead of retrying. When none holds the answer, report the claim as unverified and name the blocked command.
