# Retire compatibility

Retire a path only when evidence accounts for its consumers, stored state, and support obligations through rollback. An inventory or assessment runs steps 1 to 7 and reports with step 9. An authorized removal also runs steps 9 to 11 and 13 of `SKILL.md` (tests, sweep, changeset and docs, verify ladder) before that report.

1. **Inventory the compatibility paths from what the system emits today,** and compare it with what each reader accepts. For a whole repository, start with every product, package, device, and operational entry point. An old path often has no identifier that says `legacy`, so trace alternate shapes, aliases, missing field defaults, version checks, and error retries.
   - Follow each candidate beyond direct calls, through dynamic registration, configuration, environment variables, installers, deployment scripts, scheduled jobs, fixtures, and tests. List the surfaces you did not inspect.
   - Separate historical behavior from present duties within the same branch. Follow the current failure or input path to prove what still requires a default, a recovery, or a fallback. Record a path that only looks old as a false positive.

2. **Establish what shipped,** per channel and version, from distributed archives, build manifests, or deployment records. Neither a private package flag nor a source tag proves what reached users, because private modules are bundled into apps, device firmware, and plugins. Mark distribution unknown where records are missing.

3. **Match active versions to the promises made to them**: the support policy, the published deprecation notice, and the promised removal date or version. Include offline installs that can reconnect and clients that update independently.

4. **Check usage at the boundary that selects the old path,** against eligible traffic by version and channel. Treat zero as evidence only when the window covers the longest relevant reconnect, job, or restore cycle, and the count includes calls and failures that happen before normal logging starts. Record sampling and collection gaps, and exercise rare failover paths separately, because a sampled count can read zero while clients remain.

5. **Map every persisted format** to its writers, readers, queues, exports, and restorable backups, and account for every remaining old store.
   - For each supported upgrade and rollback pair, including skipped versions, run the direct jump, write a new record after migration, revert, then compare both the original and the new values. In a review without execution, state that exact rehearsal.
   - Interrupt a conversion, run it again, reopen the store, and compare the values once more.
   - Protect edits made after conversion on a real downgrade path, because a snapshot alone loses later writes: keep the old format writable, prove reverse conversion, or wait until rollback is retired.
   - Keep conversion reachable for late restores even after current records have migrated.

6. **Check mixed versions in both directions,** including an old client against a new server and a new client against the rollback server. Show each supported version pair and the protocol it requires.
   - An old server that works today proves a continuing dependency while rollback to it remains possible.
   - For each retained fallback, state how to force its trigger and the successful result the caller must still observe.
   - Give the earliest removal condition as the conjunction of all obligations, including promises that outlast usage.

7. **Assign one decision per independently removable item,** with its decisive evidence and the observable trigger for reconsideration. A known obligation takes precedence over missing usage data.

   | Decision | When | Also name |
   | --- | --- | --- |
   | **Remove now** | No remaining consumer, state, fallback, or policy needs the path, and applicable checks pass. | The evidence that would reopen the decision |
   | **Migrate data or consumers first** | A known dependency has a viable replacement. | The transition order, how to confirm completion, and what must keep working during it |
   | **Retain** | A support promise, rollback requirement, or capability lacks a safe substitute. | The expiry or replacement test |
   | **Instrument** | Reach is unknown. Keep the path. | The missing measurement or inventory, its coverage, and the decision window |

8. **For an authorized removal, move producers and consumers to the current contract first,** and withhold each removal whose proof fails or is unavailable.
   - Before deleting a handler, drain or convert queued work, and verify that retries, scheduled producers, and rollback builds can no longer recreate it.
   - Convert old state at the import or upgrade boundary, so that normal reads and writes use one representation.
   - Before deleting a migration, trace every side effect into the current initializer, because an old migration can be the only code that creates something a fresh install needs. Compare a fresh install with an upgraded store for schema, constraints, indexes, defaults, seed data, and a real first write and reopen through the product. Preserve the migration history the deployment system requires.
   - Remove obsolete registrations, adapters, flags, and helpers together. Keep historical inputs that prove conversion, rollback, or contractual rejection, and keep assertions that still guard current behavior.
   - Run contract, upgrade, recovery, and fallback tests on disposable fixtures. Exercise the replacement and the intended response to an old input through the public entry point.

9. **Report,** leading with a compact table of item, verdict, decisive evidence, revisit condition, and proposed proof. Include a forced failure and its expected public result for every fallback you keep. Then give changed client behavior, minimum upgrade steps, unresolved stores, and `skip: <reason>` for evidence gaps. Distinguish executed checks from proposals.

Never destroy stored data, reset installations, or run a migration against live systems. Leave releases, deployments, and deprecation announcements to an explicit request.
