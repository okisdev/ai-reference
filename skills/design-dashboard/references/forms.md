# Form follows the question

## Question to form

| Question | Form | Notes |
|---|---|---|
| Is it changing | Trend area | Five date ticks, four grid lines, mono axis |
| Is the mix changing | Stacked trend area | Hue by part, fixed order everywhere the parts appear |
| Is anything spiking above this table | Volume strip | Directly above the table; a click writes the bucket into the URL and filters the table |
| What is the mix now | Share bar with a ranked ledger | Replaces the donut; the bar is a column beside its label, never a track beneath it |
| Which is biggest | Category bars | Ranked |
| What is the shape of the population | Histogram | Reference lines for p50, p95, p99 in the trailing slot |
| Trend at cell scale | Sparkline | 96 by 24, scrubbable; only where a real per-bucket series exists |
| How close to the limit | Meter | Two stops (included, limit), status tone only; one per capacity |
| When, across two dimensions | Heatmap | Weekday by hour is a second order question, last |
| A person's year | Activity calendar | 365 days |
| How concentrated | Concentration curve | Top k of n carry x percent in the trailing slot |
| Where the funnel loses | Funnel steps | Uniform rows (label, bar, count, share); no per-step prose |
| What moved a total | Waterfall | |
| Two quantities across orders of magnitude | Log or log-log scatter | Any metric spanning three or more orders of magnitude gets a log axis by default |
| Cohorts | Retention grid | |
| Hierarchy at scale (host, namespace, instance) | Treemap or icicle | Over a node graph once the count passes a few dozen |
| Spans on a time ruler | Trace view | Name, proportional bar, duration; hue by kind; one grammar for every trace on the site |
| Is the tail bad while the median is fine | Range bars | p50 to p95 bar with a p99 tick, ranked by p99 over p50 |
| What moved per row between two periods | Dumbbell bars | Previous and current dots with a connector toned by direction |
| How a judgment splits per row | Diverging stacked bars | Negative left, positive right, neutral centred, ranked by net |
| Where a share of one kind concentrates within another | Marimekko | Width is the share, fill is the outcome |
| Did the composition change, independent of volume | Normalized stacked area | A variant of the trend area, never a second component |
| Slower at peak, tail and bimodal at once | Latency heatmap (period by duration bucket) | Aggregated in SQL, never sampled |
| A sparse integer series | Sparkbar | A line through 0, 1, 0, 2 is lying |
| Did a change matter (a model switch, a setting) | Event marks on a trend area | From the audit log; an annotation lane, not a form |

Reject by name:

- a metric switcher that hides two of three answers behind a click, where small multiples show all three;
- logos or icons inside a chart, because identity lives in the row;
- a percentile band drawn from three static percentiles with no time series;
- a chart column repeating a value the page is already scoped to.

## Expanding the vocabulary

Expand when no form in the kit answers a question well, or when the user asks which forms the product has not used.

- **Survey** sibling kits on the same stack for forms never ported, then the organization's own chart library, even unfinished, then the known chart types by question family. Deliver one table: question family, have, worth adding, not applicable, with a reason per cell.
- **Admit** a form only for a question a current page answers badly. A variant (normalize, events, band, cumulative) or an existing form in a new place beats a new component.
- **Choose the rendering engine** as a fork in the blueprint or the grammar artifact: the kit's own hand-drawn rows, the charting library already installed, or the organization's library. An unfinished internal package never enters production until its owner says so.
- **Mock each candidate** from real series before the build is paid for, then write one exemplar and mirror the rest.

A new form is done when:

- it has a fixed height and a skeleton with the same footprint;
- a row form follows the shared row grammar: 28px row, label column, mark column, right-aligned mono value column, no divider;
- a numeric scale shared by sibling rows draws dashed guide lines through every row at 1, 2, 5 step ticks with a label under each, and its far edge is the next round step past the data max;
- a part-to-whole form folds parts too thin to draw into one "N more" part;
- tooltip position animation is off;
- it was seen in a browser with ordinary data, with none, with a single entity, and with an entity under 2 percent of the total, in both themes and on a narrow viewport.

## Placement

- The overview summarizes and links onward, with six tiles or fewer. The detailed chart stays on the subject page.
- Every mark links into the row-level view it summarizes: tile to page, strip bucket to filtered table, row to the list filtered by that entity.
- Rows past eight fold into one Other row, so a variable-length panel keeps a fixed height.

## Every chart

- The title is its question, and its trailing slot carries the one sentence it is read for.
- It has no entrance animation.
- Unknown is never zero: a stat with a missing denominator reads "not available", never a dash and never a fake trend.

## Tiles

- A tile states its window, comparison, and denominator: "Runs, 14 days, +9% vs the previous 14 days, 21,391". A number without them is a key/value row.
- Polarity is explicit per metric (`inverted` for cost, latency, errors), and trend color keys to polarity, never to sign.
- Scrubbing a tile's sparkline replaces the headline with the hovered bucket, and the caption compares that bucket with the previous one. The first bucket of the range shows no delta.

## Color

- Hue is reserved for state tones, chart series, and at most one in-progress accent when the repository's contract defines one. A single series takes the foreground neutral or that accent.
- Hue follows the entity, never its rank. An entity kind with a closed set of parts owns fixed slots in fixed order everywhere. An open-ended entity takes slots in first-seen order and keeps them when a filter removes a neighbour.
- Both themes keep the same hue per series and re-step its lightness.

## Time and buckets

- A page has one range, kept in the URL as UTC days or instants to the second.
- A relative range runs back from the current instant on a real time axis, where a bucket without data is a gap, never interpolated.
- One function derives the bucket from the span (daily beyond three days, down to seconds for a range of seconds, capped near ninety bars) and is shared by URL state, SQL grouping, and axis labels.
- Daily rollups serve day granularity only. A narrower view recomputes from base rows.
- Bucket boundaries live in one fixed zone. The displayed zone is a render-time toggle applied on Apply, with Reset visible.
- Every time-bucketed chart on a page shares one hover key, so scrubbing one marks the same bucket on all of them, tiles included.

## Interaction

- A legend of two or more series toggles. A hidden series is not drawn and its item goes hollow, while the axis keeps its scale and the other series keep their place. The last visible series cannot be hidden.
- A strip's selected bucket is outlined in the foreground neutral, never in a hue.

## Before a chart ships

- Run every new SQL shape read-only against the named staging or production connection.
- Check palette contrast in both themes and axis hygiene (`dataviz` when installed).
- In the browser, scrub a sparkline, toggle a legend, click a strip day, change the range and the zone, and view the empty variant.
