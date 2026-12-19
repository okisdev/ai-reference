# Personal design taste: web

What the web adds to [taste.md](taste.md), for browser apps and for desktop apps built on a web stack (Electron, Tauri, a webview shell). A product's `DESIGN.md` overrides both, and these values are defaults it may change with its reason. Values are stated for any styling stack; the Tailwind lines say how they bind on Tailwind, and a product on plain CSS variables binds the same values in its own token file.

## Tokens
- One token stylesheet holds light in `:root` and dark under `prefers-color-scheme` or `.dark`, as semantic variables (`--background`, `--foreground`, `--muted`, `--border`, `--chart-1` to `--chart-8`, `--chart-seq-1` to `--chart-seq-7`); a component reads the semantic variable, never a raw palette step or hex.
- Lines and fills are the ink mixed with transparency (`color-mix(in srgb, var(--foreground) 7%, transparent)` or an oklch alpha), so one definition stays right in both themes and on stacked surfaces.
- Tailwind: the variables map to colors through `@theme inline`, so a component writes `bg-muted` or `ring-border`.

## Registers
- Type sizes add 16 and 18 to the taste scale; Tailwind's scale is remapped so `text-xs` 12, `text-sm` 13 (the body), `text-base` 14, `text-lg` 16, `text-xl` 18, `text-2xl` 24, and nothing larger or arbitrary (`text-[13px]`).
- Type: the platform's UI face (`system-ui`, SF on Apple devices) unless the product's `DESIGN.md` names a family; because a browser draws SF without the platform's optical tracking, the roles carry their own: names and titles 13 on 18 medium at -0.08px, body 13 on 18 at -0.08px, reading 14 on 22 at -0.15px, section titles 14 on 20 medium at -0.15px, meta 12 on 16 (11 reads thin in Chromium), figures 20 on 26 medium at -0.26px; Han text follows the document's `lang`, so Simplified never falls back to other regional forms (seen: a desktop web app whose type the maintainer called "mediocre, not refined").
- Top bar 48 with its controls centred; the sidebar header takes the same height; page gutter 24, 16 at 760 or narrower.
- Use 4px layout steps. Start with 4px for a value and unit, 8px between related actions, 12px from heading to content, 16px between panels and 28px between independent sections (24px in a dense workspace). Keep optical corrections inside controls separate from structural spacing.
- Give the page, sibling layout and surface one edge each. Align header, filters and collection. Keep the page gutter at 24 (16 at 760 or narrower) rather than shrinking it to match compact rows, and keep compact row height independent of the gutter.
- Keep a heading closer to its content than to the previous group. Where whitespace alone distinguishes groups, aim for twice the inner distance between them, including when columns fold into one. For a dense single column, use the section gap between independent groups. Count surface padding in the measured distance before adding a gap.
- Preserve a heading gap and row height that already match the system when independent groups run together. Increase the group separation first. Measure the rendered edges before inferring any extra space from line height.
- Sidebar rows 28 (`h-7`) inset 8 from the sidebar edge; controls 28 in every size of a button, input, or select.
- A page grid with wide gutters narrows them in a container query (24 under 900, 8 under 640), because eleven fixed 40 gaps alone are wider than a phone.
- Ease `cubic-bezier(0.23, 1, 0.32, 1)`; a transition names its properties, because Tailwind v4 compiles `translate-*` and `scale-*` to standalone properties that `transition-transform` misses.
- Radius 8 on controls and rows and 12 on cards, panels and floating surfaces (Tailwind: `--radius-md` 8 and `--radius-lg` 12, so `rounded-md` and `rounded-lg` carry them, never the default 6); badges 5; fully round only for dots, avatars, radios and tracks.
- Where a surface has an edge (an input, a select trigger) it is a 1 pixel ring in `--border`, so a focus ring replaces it without shifting layout; soft buttons, rows and cards carry a fill and no ring; focus shows only on `:focus-visible`.
- The page never moves on its own while scrolling: the root takes `overscroll-behavior: none` so the window does not rubber band past its top or bottom and drag the sidebar and top bar with it, and `scrollbar-gutter: stable` so content does not shift sideways when a page grows long enough to scroll.
- A bar over scrolling content dissolves into it (taste principle 7): a backdrop blur layer exactly the bar's height with no background, masked opaque to transparent over its last 16 to 24 px, no border and no tint, so the content stays faintly visible behind it; at scroll top the content starts below the bar; nothing else blurs.
- The sidebar and a detail rail are resizable from their inner edge within a clamp (sidebar 208 to 360, default 232; rail 256 to 480, default 320), and the width is kept in a cookie read on the server into a CSS variable, so a reload draws the chosen width in the first frame instead of jumping to it.
- Scrollbars are thin and drawn in the ink at low alpha (`scrollbar-width: thin`, `scrollbar-color`); a horizontal strip of tabs or chips hides its scrollbar, and a scrolling pane keeps a stable gutter so content never shifts when the bar appears.

## Components
- Primitives live in one layer every page imports (Base UI composed with the `render` prop on React, the product's own components elsewhere), and a shared folder holds what every page must reuse (confirm dialog, empty and error state, copy to clipboard).
- A native `<select>`, `<input type="date">`, `<input type="range">`, a `title` attribute as a tooltip, `window.confirm`, `alert()`, or a browser default menu never ships; the kit's select, date picker, slider, tooltip, confirm, and menu do.
- A select always receives its options so it renders the chosen label, never the raw value.
- Keep the previous result when a parameter changes or data refreshes within the same scope and announce the update. On account, tenant or permission changes clear ineligible data, cancel old work and reject late responses even if cancellation loses the race.
- A text input shows a small clear control once filled, and a secret field has a reveal toggle.
- Popups (menu, popover, tooltip, dialog) share one motion definition: opacity and scale from 95 percent over 150 ms.
- Charts render through one shared chart frame and theme reading `var(--chart-N)`; entrance animation off.

## Desktop shell
- A desktop app on a web stack follows this file, and where its frame has a sidebar under a hidden title bar it borrows the Mac window conventions: a hidden title bar with the traffic lights centred in the sidebar's top strip and as far from the leading edge as from the top, a sidebar on the under window vibrancy reading as light as the system's own, a top strip that drags the window, and text sized like the system's windows (the type roles above); its sizes, rows and controls stay this file's.
- It never takes a native Mac file's SwiftUI values as CSS, because the two render type and controls differently.

## Before calling a surface done
- Both themes, a 390 wide and a 1440 wide viewport with no horizontal page scroll, keyboard focus order, and the empty, loading and error states were looked at in a browser.
