# Personal design taste: Swift layer

What the Swift apps share beyond [taste.md](taste.md). A product's `DESIGN.md` names its component package and its exemplars.

## Principles
1. **The product's components draw every surface.** Pages compose the product's component package (its tokens, type roles, rows, cards, menus, confirmations). A system list, form or control style appears only where the platform owns the surface outright (a share sheet, a photo picker), and any other stock control left in place is reported with its reason.
2. **A row is one element.** A row of a name, facts and marks is combined into one accessibility element.
3. **A glyph control says its name.** An icon only control carries a `.help` tag and an accessibility label with the same words.
4. **A confirmation names the loss.** A command that deletes or ends work asks first through the product's confirm component, in one sentence on what is lost, with the destructive role on its button and Cancel as the default.
5. **No literal color in a view.** A view takes color from the token tables or an asset. A literal hex lives only where the color is the content (a copied swatch, rich text).
6. **The system font.** Text is SF through the product's type roles built on the platform's text styles, and monospace only for code and copyable identifiers. Another family appears only where the person picks a typeface for their own text.

## Tokens
- The product's tables (`Ink`, `Tone`, `Measure`, `TypeRole`, `Motion`) hold the values taste.md and the platform file name, and a page reaches them only through `.role(_:tone:)` and those types. A value a page needs that no table holds is added to the table, never written inline.

## Registers
- A row is an `HStack` with 12 between its leading mark and its text, and a `VStack` of the name over one meta line spaced 2 or 3. It trails one value in the tabular meta style, then at most one control; secondary moves sit in the context menu. A row with a meta line is at least 44 high.
- A state is a dot or symbol in its tone beside its word. The dot is 6 and hidden from VoiceOver, because the word is what is read.

## Mechanics
- Content that opens in place is driven by an animated binding or `withAnimation` on the state change, never a scoped `.animation(_:value:)`, because a scoped animation leaves the ancestors and siblings to jump. The opening view is clipped with `.clipShape` to its own bounds.
- A row that is focusable for the keyboard uses `.focusable(interactions: .activate)`, so a mouse click leaves no focus fill behind.
- Tabs and pages keep authorized data and scroll position in a model scoped to the active account and workspace. A view that holds heavy content (charts, long lists) is not kept alive in a hidden `ZStack`, because every kept view still updates and slows each switch.
- A header or bar over scrolling content takes the platform's soft scroll edge effect where the OS offers one, else a material layer the bar's height under a linear gradient mask from opaque to clear (taste principle 7).
- A card's inset hairlines come from `Group(subviews:)` over its rows, so callers never draw dividers.
- An app on both iPhone and Mac draws its shared pages through one file of small views that each pick the platform's way, so a shared page never branches per control.
- Each app is one Swift package, and localized strings in a package go through `LocalizedStringResource`.
- A change to a shared component package made for one product is run on every product that depends on it before it ships, because a fix for one layout can break a sibling.
