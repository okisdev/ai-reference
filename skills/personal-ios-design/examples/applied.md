# A run that clears the bar

The bar: the frame comes from the product's own places and is drawn in the product's own style, the platform adds glass and behaviour on top, and every choice names the move and why it fits.

> Ask: redesign the home of our iPhone note app.
>
> Read `DESIGN.md` (extends `skill:personal-ios-design`, components in the app's UI package, no navigation recorded yet), then `references/taste.md`, `references/swift.md` and `references/ios.md`.
>
> Places, from the code: Notes (what did I write; daily), Habits (am I keeping my streaks; daily), Settings (how the app behaves; now and then), Export (once).
>
> - Notes and Habits are both visited every day and people move between them in one session, so the product's own tab bar floats at the bottom on glass with two marks drawn for the app, and Settings as a third glyph at its end (ios.md, Moves: switching places; Principle 1).
> - The header is drawn by the app: the place's name in the largest title role with today's date as its meta line, search and new note as glyphs on glass, since the header floats over the notes; notes scroll under it through a transparent fade with no line (ios.md, Moves: header; taste, Principle 7).
> - Settings is a place of the app's own rows in groups, Export a row inside it, reset apart in the danger tone (ios.md, Moves: settings).
> - The note is the signature element: one anatomy as a row, a context menu preview and a widget (ios.md, Principles 2 and 3).
> - Habits shows each streak as a card in a two column grid with its week as a small chart, because streaks are peers compared at a glance (taste, Patterns: rows or cards).
> - The places, their visits and these moves go into the product's `DESIGN.md`.
>
> Deviation found while reading: the existing settings screen is a stock `Form` with a large title; reported against ios.md Principle 1, not copied.

Why it clears the bar (the choices are this product's; another brief yields other patterns):
- It lists the places before it picks a move, and names why each move fits this product.
- The frame is the product's own; glass, the fade and gestures are added on top.
- Code that breaks a principle is reported, not followed.
