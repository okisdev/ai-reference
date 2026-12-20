# Find the multiplied work

Count first, then read the code that owns the count. A pattern here is a lead until its count and its place on the user's path are measured.

## Read

| Look for | Count | Usual repair | When it is the wrong repair |
|---|---|---|---|
| A query or request per item | Calls per action against items | Batch or join at the loader | The join multiplies rows across two child lists |
| Load all, then filter, sort or slice in code | Rows read against rows shown | Filter, order and page in the store with a matching index | Permission filtering that only code can decide needs its own design first |
| Wide rows or nested payloads | Bytes sent against bytes used | Select the fields this view shows | Another view relies on the same response |
| Deep offset paging or an exact total | Rows scanned per page | Cursor paging, a bounded or separate count | Users jump to arbitrary pages |
| Requests in sequence | Waits that do not need the previous result | Start together, or load on the server side | The second depends on permission from the first |
| One request holding the whole screen | Regions waiting for a result they do not show | Let each region finish alone | Partial content would mislead, as a total without its parts does |
| Several owners fetching the same thing | Identical requests in flight | One shared source with one key | The results differ by scope and only look identical |

## Compute

| Look for | Count | Usual repair |
|---|---|---|
| Derived data rebuilt on every input or frame | Passes over the data per event | Compute once where the data changes |
| Nested scans | Comparisons against items | Index by key once |
| Repeated parsing, formatting, encoding or regex setup | Calls per item | Reuse the parsed value or formatter |
| Synchronous work on the thread that answers input | Longest block | Remove or bound it, then move what remains off that thread |
| A debounce around slow work | Delay plus work | Make the work cheap; a delay adds to the wait |

## Render

| Look for | Count | Usual repair |
|---|---|---|
| Every row built for a long list | Cells built against visible | The platform's lazy or windowed list, keeping find, selection and screen reader order |
| A small change updating the whole tree | Components updated per change | Narrow the subscription or move state down before memoizing |
| Measure and mutate in a loop | Layouts per frame | Read together, then write together |
| Images larger than their frame | Decoded pixels against displayed | Serve or decode at display size |
| Unstable identity | Views recreated instead of updated | Key by the item's own ID |

## Recurrence

- Multiply each action by polls, focus and reconnect refetches, retries, open windows and simultaneous users. A modest query every few seconds per viewer can exceed a slow one per visit.
- Follow one write outwards. Count records rewritten per affected key, caches cleared, subscribers awakened and repeated queries. Trace duplicate delivery and recovery after partial work.
- For a materialized result name the authoritative input and version. Compare fresh, corrected, deleted and rebuilt values with the source at that version. Measure rebuild latency, storage, backlog and the cost of fallback during a missed update.
- Check listeners, timers and subscriptions after leaving the screen several times. A count that climbs with each visit explains a product that slows through the day.

## Locales

| Look for | Count | Usual repair | When it is the wrong repair |
|---|---|---|---|
| Every catalog in the entry bundle | Compressed message bytes sent against those the active locale uses on this route | Load the active locale, then split by route | A request per component replaces bytes with a chain of waits |
| The active catalog requested after the app starts | Round trips before the first text in the right language | Send it with the server response or preload it | The text is already in the HTML and the client never renders it |
| Locale data, polyfills or fonts for every language | Bytes per locale and script | Load what the runtime lacks and the script needs | Names or messages on screen use another script |
| A cache varied on the raw language header or a whole cookie | Distinct keys per page against supported locales, with the hit rate | Resolve to a supported locale first and key by that | The response also differs by region, currency or account |
| A localized result keyed without its locale | Locales served from one key | Add the resolved locale, or cache neutral data and format it after | Formatting costs more than the stored copies |
| A language switch that refetches neutral data | Requests and bytes repeated per switch | Keep the data and replace messages and formats | The server returns translated content |

- Measure the default locale, the heaviest catalog and one locale that falls back. Report the original catalog total and share of the entry. Subtract the selected pack once, then subtract any additional fallback actually needed. Show both savings when the default is its own fallback. Verify missing messages still resolve and count font transfers separately.
- Serve catalogs under a content hash so a revisit reuses them and a release cannot pair new code with old messages. Purge or version every locale variant on a content change.
- Report bytes as bytes. A smaller bundle is a modeled gain until the task is timed again on the same device and network.

## Reuse

- Reuse comes after removing and bounding, because a cache over an unbounded read still pays it on every miss and after every write.
- Show the retained result at once and revalidate when a short lag is acceptable. Block for a fresh one when acting on an old value costs money, access or data.
- Put everything that changes the response in the key. Read the handler for role, tenant, locale and flag branches instead of trusting the URL.
- List every writer. Process memory is invisible to other instances, workers and devices, so clearing it in one handler leaves the rest stale.
- Start a read at revision A, commit B, then let A finish. Key by source revision or conditionally publish only if A is still current. Where lag is allowed, start the freshness clock at the source snapshot and subtract elapsed work before assigning the remaining lifetime. A cache delete alone cannot stop a stale refill.
- Bound the cache size and coalesce simultaneous misses for the same scoped key.
- Report the miss time beside the hit time, with the hit rate observed in real use.
