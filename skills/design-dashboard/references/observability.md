# Observability dashboards

For surfaces owned by a telemetry tool (Axiom, Grafana, PostHog, Better Stack). This replaces the inventory in [content.md](content.md) and, when the user asks for the build, steps 9 to 14 of the skill. The catalog and the question to form table still apply.

## Inventory

- Work through the tool's own MCP or API, and use the browser only for what it does not expose. Learn the schema from an existing dashboard's definition.
- Count events by service, by source, and by kind over the last hour and the last week, and set aside the noise (build logs, health checks, a sample dataset the vendor seeded) before proposing anything.
- A trace or waterfall view renders only for a dataset declared as that kind, and the same metric can be counted twice across parent and child spans.

## Dashboards

- Organize by system, not by dataset. A dashboard answers "how is X doing", mixes datasets per panel when the tool allows it, and is named for the question or the system.
- Shared surfaces carry English labels.
- Measure a cache hit rate over the routes that were meant to cache.

## Monitors and datasets

- Before proposing a monitor for a process failure, ask whether the failure can be removed (automate the missed human step), because a monitor is often a stopgap for a fixable cause.
- Take every threshold from a measured baseline window, scoped to the narrowest metric that isolates the failure (one call kind's p95, not the blended p95).
- Tune a log or sampling config to each service's own signal. A config made for a service with one meaningful log line silences a service whose signal sits elsewhere.
- Stage a pipeline change that risks the schema (a new drain, a new exporter, a filter at the source) in a throwaway parallel dataset, and diff the fields before cutting over a live dataset that dashboards read.

## Batches and verification

- Build one dashboard per batch. Run every panel query standalone and read back its row count before wiring it in, then fetch the dashboard back by id and diff its panel list against the grammar artifact.
- Fire each monitor against a probe window, and verify a notifier by one delivered test message.
- Delete probe objects. The handoff names every dataset with no dashboard left and every monitor whose baseline was guessed rather than measured.
