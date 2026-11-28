# A run that clears the bar

The bar: the product's structure is derived from its own places before any move is picked, and every visible choice traces to a principle, a move with the reason it fits, a default, or the product file.

> Ask: redesign the home of our iPhone note app.
>
> Read `DESIGN.md` (extends `skill:personal-ios-design`, system drawn, no navigation recorded yet), then `references/taste.md`, `references/swift.md` and `references/ios.md`.
>
> Places, from the code: Notes (what did I write; daily), Habits (am I keeping my streaks; daily), Settings (how the app behaves; now and then), Export (once).
>
> - Notes and Habits are both daily with equal weight, so a segmented picker in the system bar's principal slot switches them (ios.md, Moves: switching places); a tab bar was weighed and dropped, since two places do not pay for a permanent band.
> - The title, the gear and search are the system's own bar, toolbar button and bottom search field; the app draws nothing above the content (ios.md, Principle 1; Moves: header).
> - Settings and Export open from the gear as a sheet with the system title and close button, Export a row inside it (ios.md, Principle 7; Moves: settings).
> - The note is the signature element: one anatomy as a row, a context menu preview and a widget (ios.md, Principles 2 and 3).
> - Notes are a long list of one kind, so rows on the ground with inset hairlines; text at Dynamic Type styles (ios.md, Moves: lists; Defaults).
> - The places, their visits and these moves go into the product's `DESIGN.md` (ios.md, Before calling a surface done).
>
> Deviation found while reading: the existing settings screen sets `.font(.system(size: 15))`, which breaks Dynamic Type; reported, not copied.

Why it clears the bar:
- It lists the places before it picks a move, and names why each move fits this product and why a rival move does not.
- Defaults are applied with their values; the product file is where a changed value would be recorded.
- Code that breaks the system is reported, not followed.
