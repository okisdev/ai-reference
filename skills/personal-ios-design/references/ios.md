# Personal design taste: iOS

What an iPhone or iPad app adds to or replaces in [taste.md](taste.md) and [swift.md](swift.md), whether it is built in SwiftUI or React Native. The principles hold on every product. The moves are the patterns of this platform, and each product picks its own.

## Principles
1. **Our design draws the screen; iOS adds its gifts.** The header, tab bar, settings rows, filters and controls are the product's own components, as Flighty has its own design and still feels at home on iOS, never a stock navigation bar, large title or grouped form. The platform adds Liquid Glass behind what floats, the sheet's close button, gestures, haptics, Dynamic Type and the surfaces outside the app.
2. **One signature element, at every density.** The thing the product is about gets one anatomy that reads the same as a row, a card, a preview and a widget.
3. **The system's surfaces are part of the design.** Live Activities and the Dynamic Island for ongoing work, widgets, Controls, App Intents and Spotlight carry the signature element beyond the app.
4. **Structure comes from the product, never from a template.** Before choosing a frame, list the product's places with the question each answers, how often the person visits it in this app, and how they relate. A task done in an extension, a widget or on another device does not count as a visit.
5. **The person's content is the brightest thing on screen.** The ground and the surfaces on it are chosen so the content reads first and chrome recedes.
6. **Controls read as touchable without borders.** A control is a shape on a soft fill, never an outlined box.
7. **The home shows what the person comes to this app for.** For a content app that is the content. For an app whose product lives elsewhere (a keyboard, an extension, a device) it is the product's state and the controls that tune it, not the content people use there.
8. **A phone screen is designed for the phone.** A surface brought from the desktop is redesigned for one hand and a narrow column (larger touch targets, figures stacked rather than side by side, charts that fit the width), never shrunk.

## Moves
- **Switching places**:
  - One place: no switch.
  - One main place and secondary views: tiles at the top of the home that open each view; costs one tap to reach them.
  - Two to five places visited regularly: the product's own tab bar, floating on a glass capsule, its marks designed with the product. The capsule replaces taste principle 7's fade for this bar. It costs a permanent strip, which pays for itself whenever people move between the places in one session.
  - A hierarchy: drill in with a back control in the product's header.
  - Never a dropdown title for peers, because it hides the places the person moves between.
- **Header**: the place's name in the product's largest title role (default 28 bold), in a header at least 56 high, with one meta line when the place has one (a date, a count). Commands are glyphs, on glass where the header floats over scrolling content.
- **Settings**: a place of the product's own rows and controls, opened from a glyph in the header or the tab bar.
- **Lists**: long lists are rows on the ground. A list of thousands gets search, an index or sections so it never needs a long scroll.
- **Range and segment pickers**: the product's own segmented control, which answers a drag across its segments as well as a tap.

## Defaults
- Type is the platform's Dynamic Type text styles (body 17, callout 16, subheadline 15, footnote 13, caption 12, titles 20 to 28), reached through the product's type roles, never fixed sizes. A fixed length beside text scales with it (`@ScaledMetric` in SwiftUI).
- Touch targets are at least 44; a primary call to action is 52 tall.
- Spacing scale 2 to 28; a screen gutter of 16 on small phones and 20 from 414 wide and on iPad; 24 between sections.
- The ground is the plain background (white, black in dark). A card is the text color at 3.5 percent (6.5 in dark), radius 16 or larger, padding 14.
- A glyph command inside content is a 44 circle on the text color at 6 percent. Filters and segmented choices are capsules (filters 36 high). The finishing command is a 52 capsule in the accent.
- Where rows carry a mark, it is a 36 tile in the leading column whose hue names the item's kind or state (14 percent), else neutral. Inset hairlines start at the text and never cut through the tile. Secondary moves sit in a context menu or swipe actions.
- A pressed row or control keeps an opaque fill behind it, so text beneath never shows through.
- Sheets have platform detents, the system close button on glass (never a hand drawn circle) with at most two of the product's commands beside it, and the finishing capsule pinned at the bottom. A sheet with typed content asks before it is swiped away.
- Haptics confirm a completed action or a threshold crossed, never every tap.

## Before calling a surface done
- The product's places, their visits and the move chosen for each are written in its `DESIGN.md`.
- The smallest and largest Dynamic Type sizes, light and dark, a small phone and an iPad, VoiceOver order, scrolling under the header, and the empty, loading and error states were looked at in the simulator, and both the phone and the iPad builds were run.
