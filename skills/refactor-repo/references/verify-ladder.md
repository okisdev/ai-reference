# Verify ladder

Run typecheck, lint fix, lint, the narrowest test run that covers the change, and build, in that order, scoped to the touched package. The chain stops at the first failure:

```bash
set -o pipefail; pnpm --filter <pkg> typecheck 2>&1 | tail -60 && pnpm --filter <pkg> lint:fix >/dev/null && pnpm --filter <pkg> lint 2>&1 | tail -60 && pnpm vitest run <file> && pnpm turbo build --filter=<pkg>
```

When only the root has lint scripts, run its linter on the changed paths, because a root fix rewrites unrelated packages. Keep `set -o pipefail` on any piped rung you run alone, because a pipe otherwise reports the exit status of `tail` and a failed check passes. Outside a pnpm workspace, use the root scripts in the same order.

## Failure decode

| Symptom | Meaning | Fix |
| --- | --- | --- |
| `ERR_PNPM_RECURSIVE_RUN_FIRST_FAIL` | The recursive run masks which package failed | Rerun per package with `--filter` to expose it |
| `Cannot find module '@<scope>/<pkg>'` right after editing that workspace package | The workspace dependency's dist is stale | Build the dependency first with `pnpm turbo build --filter=<dep>`, then run typecheck again |
| pnpm re-resolves dependencies mid-run and aborts | The verify-deps preflight is interfering | Prefix the run with `PNPM_CONFIG_VERIFY_DEPS_BEFORE_RUN=false` |
| `ERR_PNPM_ABORTED_REMOVE_MODULES_DIR_NO_TTY` | pnpm 10 has to recreate `node_modules` and has no TTY to confirm it | Run `pnpm install --config.confirmModulesPurge=false` |
