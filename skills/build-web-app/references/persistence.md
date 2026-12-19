# Design records from writes and reads

## Identity and history

- Name the stable identifier, ownership scope, uniqueness and lifetime of each record. Separate an item's identity from its current name, position, parent and revision. Check imports and automated writers alongside user input.
- Distinguish a reference to the current entity from a historical snapshot. Decide whether editing a template should change completed submissions before choosing what to store.
- Specify what survives deletion, movement and expiry. Preserve a meaningful unavailable state for a retained reference whose target can expire.

## Storage and access

- Compare the full set of known writes and reads. For repeated relational business operations prefer schema derived types when supported by the chosen driver. For example, evaluate Drizzle for a new TypeScript app against the project's existing query layer and production runtime. Avoid converting an established store for a single feature.
- Keep parameterized SQL for operations it expresses directly, such as a conditional claim or a set aggregation. Measure representative workloads before trading readability for speed.
- Enforce invariants that competing writers share using constraints or atomic conditions. Scope unique keys to their actual owner. Choose foreign key actions deliberately and name insert columns.
- Project and aggregate at the store when that avoids moving unused rows. Measure rows examined as well as returned. Compare the cost of maintaining an index or summary to the reads it saves. Check that pagination or a fixed cap cannot silently change a total.
- Match each important query to its filters, order and stable tie breaker. Check the plan and rows visited with representative cardinality before adding an index. Count queries as the result grows to catch one lookup per row.

## Evolve existing data

- Use the project's ordered migration mechanism independently of the query library. Establish the current schema as a verified baseline before adopting a new migration history.
- Introduce compatible fields first when old writers remain. Backfill only facts that can be recovered. Preserve unknown durations as unknown. Check collisions and orphans before tightening constraints.
- Test an empty install, an upgrade from a supported fixture and a second run of the migration runner. Compare identities, counts, relationships and representative values. Exercise production engine semantics where a local substitute differs.
- Verify the supported rollback path with the upgraded data. Delay destructive cleanup until readers, writers and recovery paths no longer depend on the old representation.
