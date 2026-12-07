# Personal design taste: macOS

What a native Mac app adds to or replaces in [taste.md](taste.md) and [swift.md](swift.md). A product's `DESIGN.md` overrides all three. The principles hold on every Mac product; the sidebar and sheet frame, the registers and the components are the default frame, which a product with other places replaces in its `DESIGN.md`. A desktop app built on a web stack (Electron, Tauri, a webview shell) is a web product: it follows the personal web design system, which carries its own desktop shell rules, and borrows from this file only as a reference, because Mac rules applied to a web stack wholesale give the wrong sizes and controls (seen: "macOS design techniques cannot be applied wholesale to the web; I only wanted you to reference macOS").

## Principles
1. **Quiet chrome, bright sheet.** The sidebar sits on the window's own translucent material and the selected page sits on an opaque sheet inset from the window edge, so what the person works on is the brightest thing in the window.
2. **The page owns its header.** There is no toolbar band: the page title, its count, its commands and its search are drawn on the sheet in one header row, and a tab's own controls sit at the right end of its tab row, because a second bar inside the content splits one place into two.
3. **Opening a row drills in when the item has more than a few facts.** The row opens in place of its list, the header turns into the path back, and Escape or Command [ returns; a side panel serves people who compare items while reading one; never a split view with an empty pane, because it halves the room of both.
4. **Sized like the system.** Running text uses the sizes the system's own windows use, and the sidebar follows the Sidebar icon size the person chose, because a Mac app set larger than Finder reads as a port.
5. **Round controls, glass where they float.** Glyph commands are circles, text commands, tabs and search are capsules, and controls that float over content (a composer's buttons, a floating action) take Liquid Glass together, never one glass and its neighbour flat (seen: "the plus became Liquid Glass but the button beside it did not").
6. **A card holds an item, never a heading.** Peer items take taste's rows or cards pattern; a section of a few facts is grouped by space under its name on the sheet and becomes a panel only when sections sit side by side, because a card per section on a small surface reads as clutter (seen: "separating content this distinctly feels meaningless; each part holds little and it looks messy", and "too many lines").

## Tokens
- SwiftUI Mac products compose the SheerUI package (`okisdev/SheerUI`) for metrics, grounds, type roles and components unless their `DESIGN.md` names another; a component a product lacks is added to the package, never to a copy in the product.

## Registers
### Window
- Sidebar ground: the behind-window material (`underWindowBackground`) under a veil, white at 62 percent in light and the window background at 45 percent in dark, so it reads as light as the system's own sidebars; never the `sidebar` material, which reads dark.
- Sheet: opaque text background, inset 8 from the window, radius 14, a hairline border.
- Title bar hidden and transparent; the traffic lights are centred vertically in the sidebar's top strip (46 high) and as far from the leading edge as from the top, placed again whenever the system lays the title bar out; the sidebar's first row sits clear of them.
- Sidebar 220 wide and resizable; its top strip drags the window; the window opens at 1180 by 760, at least 860 by 560.
- An app with a menu bar item follows its windows: a regular app while any titled window is open, menu bar only when all are closed.

### Layout
- Page inset 28 from the sheet's sides; the header is 32 high and placed so its 30 point controls sit 28 below the sheet's top, the same as from its side; a sheet's close button sits 28 from both edges; content edges line up with the header's text.
- Lists, details, settings and info tabs fill the sheet; the 640 column is for sheets only.
- Section gap 20; 8 from a group title to its content; 12 between the header and the first group.

### Density
- List row at least 44 for a name over a meta line, 36 for a compact or nested row; settings row 42.
- Sidebar rows by the system Sidebar icon size: small 26 with 11 point text, medium 32 with 13, large 38 with 15.
- Controls 30, controls inside a row 26.

### Type
- Navigation and row names `.body` (13); meta `.subheadline` (11); page title `.title2` semibold with its count in secondary `.body`; group and section titles `.headline` in the secondary ink; never `.title3` for running text.
- Numbers that change are tabular and roll their digits.

### Shape and color
- Radii: card 14, selected row 10, sidebar row 9; circles and capsules for controls; pills never for badges.
- Fills on the sheet are the text color at low opacity: card 3.5 percent, selected sidebar row 8, hairline 7; the selected sidebar row is neutral, never the accent; a hovered sidebar row takes 4.5, and rows on the sheet take no hover fill (taste, Patterns: hover).

### Motion
- Hover 120 to 150 ms; page switches fade in on insertion only, never cross fading two headers; press scales controls to 0.94.

### SwiftUI mechanics
- A tab's controls travel to its tab row through a preference the row reads with `overlayPreferenceValue`, with a fallback that draws them above the view when no tab row hosts it.
- The traffic lights are placed by hand and placed again on the views' frame change notifications, because the system resets them on every title bar layout.
- The sidebar reads `NSTableViewDefaultSizeMode` from the global defaults to size its rows like the system's.
- A page drills in on its sheet and a view inside it sends its commands to the page header through a preference, never a `NavigationStack` or `.toolbar`, because under a hidden title bar those draw into the title bar beside the traffic lights (seen: a detail's More menu appeared next to the window controls).
- That preference appends with `transformPreference`, because `.preference` on an ancestor replaces what its children sent.
- Where a product still opens a system menu, it pops up an AppKit menu built from its SwiftUI content (`NSHostingMenu`) from a plain button, never a SwiftUI `Menu` with `.menuStyle(.button)` and a drawn label, because that combination stops answering clicks on macOS 27.

## Components
- **Sidebar**: navigation rows parted by space, no headers; arrow keys move the selection; its foot holds the app level places such as Settings, each opening in the sheet, and an app that runs a background service shows its state as a dot at the end of one of those rows.
- **Page header**: title or capsule tabs, a secondary count (`3 running · 12 total`), round glyph commands, then a capsule search that Command F focuses and Escape clears.
- **Detail**: the path as the header, at most two glyph commands, one More menu with delete last; its views are capsule tabs with each tab's controls at the right end of the tab row.
- **List**: rows on the sheet under the group's name and count, a state dot, the name over one meta line, one trailing value, and the row's commands fading in over a reserved slot at the row's end on hover or keyboard focus, so the value never moves; inset hairlines from the text part the rows wherever a group holds more than three.
- **Settings**: the product's own rows in groups parted by space, label icons in a 22 wide column, a text setting as one row with its field trailing and Apply only after an edit.
- **Menus**: the product's own menu panel behind a round or capsule trigger; never a system pop up button or bordered picker in content.
- **Empty state**: a glyph, one title, one sentence and at most one capsule action, centred where the rows would be.
- **Menu bar item**: one glyph or figure; a click opens its popover window, a right click a menu with Open and Quit; a popover holds no settings, 300 to 320 wide on 14 to 16 padding, its few facts in one group rather than a card each.
- **Viewer sheet**: a sheet that shows rather than completes (logs, output) has its title over a one line subtitle, its controls, then a round close button bound to Escape; never a blue Done.
- **Confirmation**: the product's confirm component with the loss in one sentence, Cancel the default, the destructive role on its button.

## Reject
- A toolbar band or a second control row inside the content → the page header and the tab row's end.
- A split view with an empty detail pane → drill in.
- A settings area as a dialog over the window → a place in the sheet.
- `.title3` names in rows or the sidebar → `.body`, meta in `.subheadline`.
- A dark sidebar from the `sidebar` material → the behind-window material under its veil.
- Traffic lights that jump after navigation → place them again on every title bar layout.
- A card per section on a small surface → one group on the sheet.
- A Finder style column table for files → the grouped file browser.

## Before calling a surface done
- Light and dark, the narrowest and widest window, every Sidebar icon size, keyboard only, and the empty, loading and error states were looked at in the running app.
- The traffic lights were measured at their inset on more than one page.
