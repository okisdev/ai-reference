# A run that clears the bar

The bar: the surface is designed for this product's data and room, every fact people relied on survives, each part's pattern comes with why it fits, and every departure from a default is named.

> Ask: redesign the devices page of our network console; it feels crowded.
>
> Read `apps/console/DESIGN.md` (extends `skill:personal-web-design`, no override for this page), then `references/taste.md` and `references/web.md`.
>
> Brief: people open this page to see which of 14 devices are online and what each is doing right now. Today it is one long table of 14 rows with nine columns, the region "Taiwan" and "Reachable" on every row, and the right 40 percent of a 1440 pane empty. Facts shown today: name, kind, IP, MAC vendor, region, reachability, latency, traffic today, last seen.
>
> - Devices are peers people compare at a glance and the pane is wide, so a grid of cards, three across at 1440 and one at 390 (taste, Patterns: rows or cards). Each card: the device mark and name with its state dot on one line, IP and vendor as the meta line, latency as the figure, and a sparkline of today's traffic sized to the card (taste, Principles 3 and 11).
> - Region and reachability are the same on 13 of 14 devices, so the page header says "Taiwan · 13 reachable" once and the one unreachable card carries "Unreachable" in the danger tone; both facts stay on screen (taste, Principle 2 and `majority-caption`).
> - Last seen joins the meta line, so it reads at 390 wide where there is no hover; on the offline card it leads the line, where it is the answer.
> - Default changed: card padding 20 instead of 16, because the figure and sparkline need the room at three across; recorded as a proposal for the product file.
> - What makes it this product's page: the sparkline uses the console's traffic series color, the same slot as its traffic chart.
>
> Deviation found while reading: the page's filter bar draws a native `<select>`; reported against taste Principle 12, not copied.

Why it clears the bar (the choices are this product's; another brief yields other patterns):
- It writes the brief first: what people come for, the data and how much, the room.
- It keeps all nine facts, regrouping two of them instead of deleting them.
- It picks cards over rows with the reason, and states the default it changed.
- Code that breaks a principle is reported, not followed.
