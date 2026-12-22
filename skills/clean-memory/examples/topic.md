# Admitted topic (illustrative)

The bar: one cited fact that nothing in this repository can give, because the job lives in another one, and that changes where a fixture goes and how a vanished row is read. The repository and numbers are invented.

Topic `staging-db-weekly-reset.md`:

````md
---
name: staging-db-weekly-reset
description: "The shared staging Postgres is reset every Sunday 02:00 UTC by a job outside this repository"
metadata:
  type: reference
---

The platform team's job in the `acme/infra` repository, `jobs/staging-reset.yml:4`, restores the shared `relay-staging` database from the Friday snapshot every Sunday at 02:00 UTC. Rows written after Friday do not survive, and nothing in `acme/relay` schedules, mentions, or can stop the job.

**How to apply:** keep long-lived fixtures in `scripts/seed.ts`, not in staging, and run a migration rehearsal that must outlive a weekend on a branch database. A staging row that vanished on a Sunday is this job, not a bug in `src/queue/lease.ts`.
````

Index line, added to `MEMORY.md` (the em dash is the format's own separator):

````md
- [staging-db-weekly-reset](staging-db-weekly-reset.md) — resets Sundays 02:00 UTC; no long-lived rows
````

The foreign path sits on a line that names its repository, so the audit does not count it as a dead anchor. The hook is the retrieval cue plus the standing prohibition, not a summary.
