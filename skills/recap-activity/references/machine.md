# Machine

Paths are macOS. Open an app's database read-only (`file:<path>?mode=ro`). When the app holds a lock, copy the file with its `-wal` and `-journal` sidecars into one scratchpad directory and query the copy by its plain path, so that SQLite applies them. Safari and Messages data need Full Disk Access for the terminal; name that remedy when they are refused.

Each store keeps its own epoch. Compare against integer bounds, because a bound computed with `strftime` is text and silently matches nothing:

| Store | Epoch | To Unix seconds |
|---|---|---|
| knowledgeC, Safari, quarantine events | seconds since 2001-01-01 | `+ 978307200` |
| Chrome, Arc, Brave, Edge, Vivaldi | microseconds since 1601-01-01 | `/ 1000000 - 11644473600` |
| Firefox | microseconds since 1970-01-01 | `/ 1000000` |
| zsh extended history | Unix seconds | as is |

`<start>` and `<end>` below are the window's first and last second as Unix seconds.

## App usage

Foreground hours per app, then where the history starts, because the store keeps only recent weeks:

```
sqlite3 "file:$HOME/Library/Application Support/Knowledge/knowledgeC.db?mode=ro" "select ZVALUESTRING, round(sum(ZENDDATE - ZSTARTDATE) / 3600.0, 1) from ZOBJECT where ZSTREAMNAME = '/app/usage' and ZSTARTDATE + 978307200 between <start> and <end> group by ZVALUESTRING order by 2 desc"
sqlite3 "file:$HOME/Library/Application Support/Knowledge/knowledgeC.db?mode=ro" "select datetime(min(ZSTARTDATE) + 978307200, 'unixepoch', 'localtime') from ZOBJECT where ZSTREAMNAME = '/app/usage' and ZSTARTDATE > 0"
```

`ZVALUESTRING` is a bundle id: `mdfind "kMDItemCFBundleIdentifier == '<bundle-id>'"` names its app, and a shared id such as `com.github.Electron` stays an id.

## Browser history

Report sites and counts, never full URLs, whose query strings carry tokens. Count only visits made on this Mac: Chrome-family profiles mark a synced visit with a non-empty `originator_cache_guid`, and Safari (`~/Library/Safari/History.db`, `history_visits` joined to `history_items`) with an `origin` other than 0. Firefox keeps `moz_historyvisits` and `moz_places` in its profile's `places.sqlite`. A running Chrome-family browser locks its `History` databases, so query copies:

```
find ~/Library/Application\ Support/Google/Chrome ~/Library/Application\ Support/Arc/User\ Data ~/Library/Application\ Support/BraveSoftware/Brave-Browser ~/Library/Application\ Support/Microsoft\ Edge ~/Library/Application\ Support/Vivaldi -mindepth 2 -maxdepth 2 -name History -type f 2>/dev/null
sqlite3 <copy> "select u.url from visits v join urls u on u.id = v.url where v.visit_time / 1000000 - 11644473600 between <start> and <end> and v.originator_cache_guid = ''" > chrome-urls.txt
```

## Shell history

Count commands by name, skipping leading `NAME=value` assignments, and never quote whole lines, which carry tokens. For zsh with `EXTENDED_HISTORY`:

```
LC_ALL=C awk -F';' -v s=<start> -v e=<end> '/^: [0-9]+:[0-9]+;/ { split($1, a, ":"); t = a[2] + 0; if (t >= s && t <= e) { sub(/^[^;]*;/, ""); nw = split($0, w, " "); for (i = 1; i <= nw; i++) if (w[i] !~ /=/) { n[w[i]]++; break } } } END { for (k in n) print n[k], k }' "${HISTFILE:-$HOME/.zsh_history}" | sort -rn
```

A history without timestamps cannot be placed in a window; say so instead of counting it.

## Files and downloads

Files opened in the window. Spotlight keeps only the latest use, so a file reopened since the window drops out:

```
mdfind -onlyin ~ 'kMDItemLastUsedDate >= $time.iso(<start ISO 8601>) && kMDItemLastUsedDate <= $time.iso(<end ISO 8601>)'
```

Downloads, by the app that fetched them (`sharingd` is AirDrop):

```
sqlite3 "file:$HOME/Library/Preferences/com.apple.LaunchServices.QuarantineEventsV2?mode=ro" "select LSQuarantineAgentName, count(*) from LSQuarantineEvent where LSQuarantineTimeStamp + 978307200 between <start> and <end> group by 1 order by 2 desc"
```
