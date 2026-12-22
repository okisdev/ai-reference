# Find the multiplied work

A familiar pattern is a lead until its count and its place on the user's path are measured.

## When the usual repair is wrong

| Usual repair | When it is the wrong one |
|---|---|
| Batch or join a query per item | The join multiplies rows across two child lists |
| Filter, order and page in the store | Only code can decide the permission filter, which needs its own design first |
| Select only the fields this view shows | Another view relies on the same response |
| Cursor paging, or a bounded count | Users jump to arbitrary pages |
| Start sequential requests together | The second depends on permission from the first |
| Let each region of a screen finish alone | Partial content would mislead, as a total without its parts does |
| One shared source for identical requests | The results differ by scope and only look identical |
| Debounce slow work | The delay adds to the wait. Make the work cheap |
| Memoize components | A narrower subscription or state moved down would remove the update |
| Window a long list | It breaks find, selection or screen reader order |

## Recurrence

- A modest query every few seconds per viewer can exceed a slow one per visit.
- Check listeners, timers, and subscriptions after leaving the screen several times. A count that climbs with each visit explains a product that slows through the day.
- For a materialized result, compare fresh, corrected, deleted, and rebuilt values with the source at the same version. Measure rebuild latency, backlog, and the cost of the fallback during a missed update.

## Locales

| Look for | Count | Usual repair | When it is the wrong repair |
|---|---|---|---|
| Every catalog in the entry bundle | Compressed message bytes sent against those the active locale uses on this route | Load the active locale, then split by route | A request per component replaces bytes with a chain of waits |
| The active catalog requested after the app starts | Round trips before the first text in the right language | Send it with the server response or preload it | The text is already in the HTML and the client never renders it |
| A cache varied on the raw language header or a whole cookie | Distinct keys per page against supported locales, with the hit rate | Resolve to a supported locale first and key by that | The response also differs by region, currency or account |
| A localized result keyed without its locale | Locales served from one key | Add the resolved locale, or cache neutral data and format it after | Formatting costs more than the stored copies |

- Report the original catalog total and its share of the entry bundle. The avoidable bytes are that total minus every distinct catalog the selected locale requires, its fallback included. Report the figure for the default locale and for another one, because a locale that is its own fallback needs one catalog and the others may need two. Keep the saving from splitting by route separate, and verify that missing messages still resolve.
- Report bytes as bytes. A smaller bundle is a modeled gain until the task is timed again on the same device and network.

## Reuse

- Reuse comes after removing and bounding, because a cache over an unbounded read still pays it on every miss and after every write.
- Show the retained result at once and revalidate when a short lag is acceptable. Block for a fresh one when acting on an old value costs money, access, or data.
- Read the handler for role, tenant, locale, and flag branches instead of trusting the URL as the key.
- Process memory is invisible to other instances, workers, and devices, so clearing it in one handler leaves the rest stale.
- Test the stale refill: start a read at revision A, commit B, then let A finish. A cache delete alone cannot stop it. Key by source revision, or publish A only if it is still current. Where lag is allowed, subtract the elapsed work from the remaining lifetime.
