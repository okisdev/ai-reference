# A measured fix

This illustrative report sets the bar because the work disappears instead of hiding behind a delay, the same runs show it at three sizes, and the new stored value is proven to follow every edit.

**Search keeps up with typing again. At 12,000 recordings each letter now shows its results in 11 ms instead of 210 ms.** The agreed budget is 50 ms.

Each letter lowercased and stripped accents from every title, and the screen did that three times, for the list, the count and the empty state (`Library/SearchView.swift:34`, `:52` and `:71`). That was 36,000 titles per letter on the thread that handles typing. Titles are now prepared once when a recording is added or renamed (`Library/RecordingStore.swift:88`), and the screen filters once per letter.

Release build on an iPhone 12, old and new alternated, 30 letters per size, time from key to correct results on screen:

| Recordings | Before, median and p90 | After, median and p90 |
|---:|---:|---:|
| 1,000 | 18 ms, 29 ms | 2 ms, 4 ms |
| 12,000 | 210 ms, 340 ms | 11 ms, 18 ms |
| 50,000 | 880 ms, 1,310 ms | 44 ms, 71 ms |

The old build against itself varied by up to 9 ms at 12,000. At 50,000 the p90 is still over budget. The largest real library has 14,200 recordings, so I stopped there.

**Cost moved.** The first launch after updating prepares existing titles in the background in 140 ms at 12,000. Search uses the old path until that finishes. Memory grew by 3 MB. Launch time stayed within its spread over 10 cold starts.

**Still correct.** Results and order match the old search for 400 recorded queries, including accents and mixed scripts. A rename, a delete, a recording synced from another device and an account switch each showed up on the next letter. Typing quickly and then clearing the field never brought back older results.

**Guard.** `SearchCostTests` loads 12,000 recordings and allows one filter pass and no title preparation per letter. Restoring the old code made it fail with 36,000.

**Tried and undone.** Caching thumbnails changed the median by 2 ms, inside the spread. A 250 ms typing delay was rejected because each result would arrive later than it did before.

iPad and the Mac app use the same store but were not measured. Nothing is committed. Repeat with `./scripts/perf-search.sh 12000`.
