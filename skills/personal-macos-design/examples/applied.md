# A run that clears the bar

The bar: the surface is designed for its data and the window it lives in, each choice names its pattern and why it fits, every fact survives, and the product's components draw everything.

> Ask: show each container's processes and let people expand a compose project to see its services.
>
> Read `DESIGN.md` (extends `skill:personal-macos-design`, components from SheerUI), then `references/taste.md`, `references/swift.md` and `references/macos.md`. The product file names the containers page and its detail as exemplars.
>
> Brief: people open a container's Stats tab to see what is running inside it and what it costs; a container holds 1 to 40 processes. The tab fills the sheet at 860 to 1600 wide.
>
> - Processes are a long list of one kind people scan, so rows on the sheet under "Processes" with its count, no card around them; each row is the command over `PID 1 · root · 0:01`, CPU as the trailing value, one VoiceOver element (taste, Patterns: rows or cards; macOS, Principle 6; swift.md, Principle 2).
> - The tab is wide, so CPU and memory over time sit side by side above the list as two panels with their charts sized to half the sheet each (taste, Principle 3; Patterns: sections).
> - The project row becomes a disclosure: a leading chevron that turns as it opens, services beneath in the 36 point compact row lined up with the project's title, no guide line (taste, Disclosure row).
> - Opening is an animated binding on the expanded state with a 200 ms spring and a clipped reveal, so the rows below move with it; checked in frames captured mid change (swift.md, Mechanics).
> - Rows take no hover fill; their kill command fades in over a reserved slot at the row's end on hover, so CPU never moves (taste, Patterns: hover).
>
> Deviation found while reading: the volumes page still opens its settings in a dialog; reported against macOS Reject, not copied.

Why it clears the bar (the choices are this product's; another brief yields other patterns):
- It writes the brief and uses the width for charts instead of leaving it empty.
- Each choice names its pattern and why it fits this data.
- Code that breaks a principle is reported, not followed.
