---
name: retire-legacy
description: Assess or retire old API versions, compatibility shims, data readers and fallbacks that shipped clients or stored data may still need.
argument-hint: "<compatibility paths or contracts>"
---

## Context

Nearest tagged ancestor for locating builds: !`git describe --tags --abbrev=0 2>/dev/null || echo "(none)"`

## Instructions

**The one rule: retire a path only when evidence accounts for its consumers, stored state and support obligations through rollback.** Give each item a decision, the evidence behind it and a concrete condition for revisiting it. Open [examples/retirement.md](examples/retirement.md) before reporting and check the draft against [examples/rejected.md](examples/rejected.md).

### Process

1. Bound the review to the requested contracts in `$ARGUMENTS` and their producers and consumers. Keep questions and plans read only, including proposals to instrument or migrate. For a long review, give the item count and time estimate first, run `date` at each step and report any step over twice its estimate.
2. Establish what shipped per channel and version from distributed archives, build manifests or deployment records. Trace bundled private modules into apps, device firmware and plugins. Neither a private package flag nor a source tag proves what reached users. Mark distribution unknown where records are missing.
3. Trace each entry point through direct calls, dynamic registration, configuration, scheduled jobs and external integrations. Match active versions to the support policy, published deprecation notice, promised removal date or version and replacement availability. Include offline installs that can reconnect and independently updated clients.
4. Check usage at the boundary that selects the old path. Record event counts against eligible traffic by version and channel, sampling, collection gaps and the observation window. Require coverage of the longest relevant reconnect, job or restore cycle before treating zero as evidence. Count failures before normal logging and exercise rare failover paths separately.
5. Map every persisted format to writers, readers, queues, exports and restorable backups. Check upgrades from each supported starting format, including skipped versions, against synthetic fixtures. Account for every remaining old store and test edits created after conversion on a real downgrade path. A snapshot alone loses later writes. Keep the old format writable, prove reverse conversion or wait until rollback is retired. Verify values survive interruption, retry and reopen. Keep conversion reachable for late restores even after current records have migrated. For each supported upgrade and rollback pair, run the direct jump, write a new record after migration, revert, then compare both the original and new values. State that exact rehearsal in a review without execution.
6. Check mixed versions in both directions, including an old client against a new server and a new client against the rollback server. Verify negotiation, unknown fields, unavailable replacements and graceful fallback. Check that a supported downgrade can read newly written state without loss. Show each supported version pair and the protocol it requires. An old server working today proves a continuing dependency while rollback to it remains possible.
7. Assign one decision per independently removable item. Cite the decisive artifact, consumer, test or gap and the observable trigger for reconsideration. A known obligation takes precedence over missing usage data.
   - **Remove now** when no remaining consumer, state, fallback or policy needs the path and applicable checks pass. Name the evidence that would reopen the decision.
   - **Migrate data or consumers first** when a known dependency has a viable replacement. Name the transition order, how to confirm completion and what must keep working during it.
   - **Retain** while a support promise, rollback requirement or capability lacks a safe substitute. Name the expiry or replacement test.
   - **Instrument** when reach is unknown. Keep the path and specify the missing measurement or inventory, coverage and decision window.
8. For requested implementation, make only proven removals or requested safe transition work in scope. Recheck references and run affected builds and contract, upgrade, recovery and fallback tests on disposable fixtures. Withhold removal if proof fails or is unavailable.
9. Report decisions with checks run, proposed checks and `skip: <reason>` for gaps. Distinguish recommendations from changes made.

### Rules

- Never destroy stored data, reset installations or run a migration against live systems.
- Leave releases, deployments and deprecation announcements to an explicit request.
