# Design records from writes and reads

- Separate an item's identity from its current name, position, parent, and revision. When the target of a retained reference can expire, keep a meaningful unavailable state for it.
- For repeated relational operations, prefer schema-derived types when the driver supports them. In a new TypeScript app, evaluate Drizzle against the production runtime. Use parameterized SQL for an operation it expresses directly, such as a conditional claim or a set aggregation. Do not convert an established store for a single feature.
- Check that pagination or a fixed cap cannot silently change a total.
- Establish the current schema as a verified baseline before adopting a new migration history.
- Add compatible fields first while old writers remain, and backfill only facts that can be recovered. Delay destructive cleanup until no reader, writer, or rollback path depends on the old representation.
- Test an empty install, an upgrade from a supported fixture, and a second run of the migration runner. Compare identities, counts, relationships, and representative values before and after, and run the supported rollback on the upgraded data. Exercise the production engine's semantics where a local substitute differs.
