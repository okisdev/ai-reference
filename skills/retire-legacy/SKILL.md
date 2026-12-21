---
name: retire-legacy
description: Find and remove obsolete backward compatibility across a codebase or assess whether old routes, APIs, configuration, protocols and data readers can retire safely.
argument-hint: "<compatibility paths or contracts>"
---

## Context

Nearest tagged ancestor for locating builds: !`git describe --tags --abbrev=0 2>/dev/null || echo "(none)"`

## Instructions

**The one rule: retire a path only when evidence accounts for its consumers, stored state and support obligations through rollback.** Give each item a decision, the evidence behind it and a concrete condition for revisiting it. Open [examples/retirement.md](examples/retirement.md) before reporting and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. Scope a named contract in `$ARGUMENTS` to its producers and consumers. For a repository sweep, start with every product, package, device and operational entry point. Keep questions, inventories and plans read only. For a long review, give the scope size and time estimate first, run `date` at each step and report any step over twice its estimate.
   - Inventory current operations from their writers, emitted URLs, generated clients, schemas and shipped defaults. Compare what each reader accepts with what current producers emit. Trace alternate shapes, aliases, missing field defaults, version checks and error retries even when no identifier says `legacy` (seen: an old query parameter still selected a page).
   - Follow each candidate through routing, configuration precedence, environment variables, installers, deployment scripts, jobs, exports, fixtures and tests. Search for the old values and their replacements. Group aliases by operation and record source locations, the intended current form and every remaining caller. Account for uninspected surfaces explicitly.
   - Separate historical behavior from present duties within the same branch. Prove what still requires optional fields, recovery, negotiation or a device protocol by following the current failure or input path. Record false positives separately. A compatibility label alone proves nothing.
2. Establish what shipped per channel and version from distributed archives, build manifests or deployment records. Trace bundled private modules into apps, device firmware and plugins. Neither a private package flag nor a source tag proves what reached users. Mark distribution unknown where records are missing.
3. Trace each entry point through direct calls, dynamic registration, configuration, scheduled jobs and external integrations. Match active versions to the support policy, published deprecation notice, promised removal date or version and replacement availability. Include offline installs that can reconnect and independently updated clients.
4. Check usage at the boundary that selects the old path. Record event counts against eligible traffic by version and channel, sampling, collection gaps and the observation window. Require coverage of the longest relevant reconnect, job or restore cycle before treating zero as evidence. Count failures before normal logging and exercise rare failover paths separately.
5. Map every persisted format to writers, readers, queues, exports and restorable backups. Check upgrades from each supported starting format, including skipped versions, against synthetic fixtures. Account for every remaining old store and test edits created after conversion on a real downgrade path. A snapshot alone loses later writes. Keep the old format writable, prove reverse conversion or wait until rollback is retired. Verify values survive interruption, retry and reopen. Keep conversion reachable for late restores even after current records have migrated. For each supported upgrade and rollback pair, run the direct jump, write a new record after migration, revert, then compare both the original and new values. State that exact rehearsal in a review without execution.
6. Check mixed versions in both directions, including an old client against a new server and a new client against the rollback server. Verify negotiation, unknown fields, unavailable replacements and graceful fallback. Check that a supported downgrade can read newly written state without loss. Show each supported version pair and the protocol it requires. An old server working today proves a continuing dependency while rollback to it remains possible. For each retained fallback, state how to force its trigger and the successful result the caller must still observe. Give the earliest removal condition as the conjunction of all obligations, including promises that outlast usage.
7. Assign one decision per independently removable item. Cite the decisive artifact, consumer, test or gap and the observable trigger for reconsideration. A known obligation takes precedence over missing usage data.
   - **Remove now** when no remaining consumer, state, fallback or policy needs the path and applicable checks pass. Name the evidence that would reopen the decision.
   - **Migrate data or consumers first** when a known dependency has a viable replacement. Name the transition order, how to confirm completion and what must keep working during it.
   - **Retain** while a support promise, rollback requirement or capability lacks a safe substitute. Name the expiry or replacement test.
   - **Instrument** when reach is unknown. Keep the path and specify the missing measurement or inventory, coverage and decision window.
8. For authorized implementation, move owned producers and consumers to the current contract before removing alternate paths. Drain or convert queued work and verify retries, scheduled producers and rollback builds can no longer recreate it before deleting a handler. Where supported, convert old state at the import or upgrade boundary and let normal reads and writes use one representation. Preserve required restore and rollback paths. Withhold each removal whose proof fails or is unavailable.
   - Before deleting a migration, trace every side effect into the current initializer. Compare a fresh install with an upgraded store for schema, constraints, indexes, defaults, seed data and a real first write and reopen through the product (seen: only an old migration created the pairing table). Preserve migration history required by the deployment system.
   - Remove obsolete registrations, adapters, flags and helpers together. Update examples and fixtures that accidentally exercise the old path. Keep historical inputs needed to prove conversion, rollback or contractual rejection. Split out assertions that still guard current behavior before dropping obsolete tests.
   - Repeat the inventory across source and generated outputs. Explain each surviving match and check for dynamic callers. Run affected builds and contract, upgrade, recovery and fallback tests on disposable fixtures. Exercise the replacement and the intended response to an old input through the public entry point.
9. Reconcile the inventory with decisions and removals. In a review, lead with a compact table of item, verdict, decisive evidence, revisit condition and proposed proof. Include a forced failure and expected public result for every fallback you keep, even when no edit touches it. Report changed client behavior, minimum upgrade steps, unresolved stores and `skip: <reason>` for evidence gaps. Distinguish executed checks from proposals.

### Rules

- Never destroy stored data, reset installations or run a migration against live systems.
- Leave releases, deployments and deprecation announcements to an explicit request.
