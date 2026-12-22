# Decide the content

A metric earns its place by a question a reader asks and a source production proves real. Open [examples/catalog-excerpt.md](../examples/catalog-excerpt.md) before writing the catalog, and check the draft against [examples/catalog-rejected.md](../examples/catalog-rejected.md).

## Inventory

With `--observability`, take the inventory from [observability.md](observability.md) instead. Otherwise list what exists before inventing anything:

- data the pages already fetch and discard;
- rollups and aggregates, with their grain;
- telemetry the code emits but never shows;
- tables with rows and no UI;
- what comparable products show for the same question, from live web research.

## Proof

Prove each candidate with read-only production queries, through `inspect-db` when installed:

- The code path that should write the field writes it. An error rate reads 0.0% forever when the status was never written.
- Id spellings fold to one canonical id before anything is counted.
- Percentiles come from raw rows, never from a rollup that stores sums.
- A trend has a per-bucket series behind it.

A question with no source gets a capture design per [capture.md](capture.md) before it gets a catalog row.

## Catalog row

A row missing one of these fields is not a candidate yet.

| Field | Content |
|---|---|
| Metric | Name as it will appear |
| Question | The one question it answers, in the reader's words |
| Source | Exact `table.column` or event kind, verified by reading, never guessed |
| Aggregation | One line at SQL level (group by, window, denominator) |
| Tier | A data in hand (already fetched or one import), B one endpoint or query over an existing rollup, C a new field or capture designed per [capture.md](capture.md) with the standard that defines it named as the source when one exists, D a new dataset or deferred with the reason |
| Production says | The numbers a read-only query returned today, with the window named (count per day over the last 14 full days, distribution, null rate, distinct groups per tenant), and what they imply for the form |
| Form and place | From the question to form table in [forms.md](forms.md); page, position, and what it links to |
| Fate | keep, restore, new form, do not build (with reason) |

A ships in the first batch, B in the second, C only with its capture, and D never in this pass.

Kill a candidate, and list it with its reason, when it:

- is empty in production (design the empty state and the call that fills it instead);
- duplicates a panel that already answers the question;
- quantizes magnitude away, as one dot per period hides a tenfold change;
- has groups that collapse to one or two slices for most tenants.

Then choose each form, and place, color, and link it, by [forms.md](forms.md).

## Removal table (with `--restore`)

One row per visual that existed at the base: what it was, its page, its fate at head (removed, restyled, orphaned file, query still running), what was lost in one sentence, and how it returns (restore, new form, keep, do not build). Delete the orphaned files and discarded query results that do not return, in the same change as the build.

## Grammar artifact

A redesign puts the catalog's results into its blueprint and skips this artifact. A content ask ends here: publish the artifact through the harness's artifact surface when one exists, otherwise as markdown in the scratchpad. Sections, in order:

1. Verdict: what the previous pass got right and wrong, what charts are for on this surface, and where the return is cheap.
2. Removal table (restore runs only).
3. Production evidence: fact, numbers, implication for the chart layer.
4. The grammar: the rules the surface adopts, written to sit beside the repository's design contract, and each fork decided with its basis. The rendering engine is one of those forks.
5. Page by page: the question in the title, the tiles, the chart or strip, the rail, and a wireframe drawn from the real series, captioned with the viewport and the count of ruled objects.
6. Not built: every candidate killed, with its reason.
7. Batches: kit and exemplar page, then breadth pages, then detail pages.
