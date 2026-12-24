# Personal design taste: web

What the web adds to [taste.md](taste.md), for browser apps and for desktop apps built on a web stack (Electron, Tauri, a webview shell).

## On mokiea
A product whose components come from `@mokiea/react` or another mokiea runtime takes its look from the kit. One that installs only the icons or fonts does not, and follows the rest of this file.

- The kit decides tokens, type, sizes, radii, motion and components. Tokens, Registers and Components here, and Defaults and Components in taste.md, answer only what the kit leaves open, because two sources for one value drift apart. Where they differ (the body is 13 on 20 in the kit and 13 on 18 here), the kit is right.
- Principles, Patterns and Reject in taste.md still decide what a surface holds and which part fits it.
- A part the kit lacks is composed from its public parts and tokens in the product's own component layer. When a second product needs it, propose it for the kit.
- `DESIGN.md` carries both lines, `extends: skill:personal-design/web` and then `extends: mokiea`, because the later one wins. The kit's own skills (`npx mokiea skills install`) hold its rules, and `npx mokiea lint` checks them.

## Tokens
- One token stylesheet holds light in `:root` and dark under `prefers-color-scheme` or `.dark`, as semantic variables (`--background`, `--foreground`, `--muted`, `--border`, `--chart-1` to `--chart-8`, `--chart-seq-1` to `--chart-seq-7`). A component reads the semantic variable, never a raw palette step or hex.
- Lines and fills are the ink mixed with transparency (`color-mix(in srgb, var(--foreground) 7%, transparent)` or an oklch alpha).
- Tailwind: the variables map to colors through `@theme inline`, so a component writes `bg-muted` or `ring-border`.

## Registers
### Type
- Sizes 16 and 18 join the taste scale. Tailwind's scale is remapped to `text-xs` 12, `text-sm` 13 (the body), `text-base` 14, `text-lg` 16, `text-xl` 18 and `text-2xl` 24, with nothing larger or arbitrary (`text-[13px]`).
- The family is the platform's UI face (`system-ui`, SF on Apple devices) unless the product's `DESIGN.md` names one.
- Each role carries its own tracking, because a browser draws SF without the platform's optical tracking:

  | Role | Size on line height | Weight | Tracking |
  | --- | --- | --- | --- |
  | Names and titles | 13 on 18 | medium | -0.08px |
  | Body | 13 on 18 | | -0.08px |
  | Reading | 14 on 22 | | -0.15px |
  | Section titles | 14 on 20 | medium | -0.15px |
  | Meta | 12 on 16 (11 reads thin in Chromium) | | |
  | Figures | 20 on 26 | medium | -0.26px |

- Han text follows the document's `lang`, so Simplified never falls back to other regional forms.

### Layout
- The top bar is 48 with its controls centred, and the sidebar header takes the same height.
- The page gutter is 24, and 16 at 760 or narrower. Compact rows do not shrink it.
- The page, the layout between siblings, and the surface each own one edge. Align the header, filters and collection.
- Layout moves in 4px steps:
  - 4px between a value and its unit
  - 8px between related actions
  - 12px from heading to content
  - 16px between panels
  - 28px between independent sections, 24px in a dense workspace
- Where whitespace alone distinguishes groups, aim for twice the inner distance between them, including when columns fold into one. In a dense single column, use the section gap between independent groups. Count surface padding in the measured distance before adding a gap.
- When independent groups run together, increase the separation between them first, and preserve a heading gap and row height that already match the system.
- Sidebar rows are 28 (`h-7`), inset 8 from the sidebar edge. Controls are 28 in every size of a button, input, or select.
- A page grid with wide gutters narrows them in a container query (24 under 900, 8 under 640).
- The sidebar and a detail rail are resizable from their inner edge within a clamp (sidebar 208 to 360, default 232; rail 256 to 480, default 320). The width is kept in a cookie read on the server into a CSS variable, so a reload draws the chosen width in the first frame.

### Shape
- On Tailwind, `--radius-md` is 8 and `--radius-lg` 12, so `rounded-md` and `rounded-lg` carry the taste radii, never the default 6. Radios are fully round too.
- Where a surface has an edge (an input, a select trigger), it is a 1 pixel ring in `--border`, so a focus ring replaces it without shifting layout. Soft buttons, rows and cards carry a fill and no ring. Focus shows only on `:focus-visible`.

### Motion
- Ease `cubic-bezier(0.23, 1, 0.32, 1)`.
- Tailwind v4 compiles `translate-*` and `scale-*` to the standalone `translate` and `scale` properties, which `transition-transform` covers and a hand written `transition: transform` misses.

### Scrolling
- The root takes `overscroll-behavior: none`, so the window does not rubber band and drag the sidebar and top bar with it.
- The root and every scrolling pane take `scrollbar-gutter: stable`.
- Scrollbars are thin and drawn in the ink at low alpha (`scrollbar-width: thin`, `scrollbar-color`). A horizontal strip of tabs or chips hides its scrollbar.
- The fade of taste principle 7 is a backdrop blur layer exactly the bar's height, with no background, masked opaque to transparent over its last 16 to 24 px. At scroll top the content starts below the bar. Nothing else blurs.

## Components
- Primitives live in one layer every page imports (Base UI composed with the `render` prop on React, the product's own components elsewhere). A shared folder holds what every page must reuse: confirm dialog, empty and error state, copy to clipboard.
- A select always receives its options, so it renders the chosen label.
- A refresh that keeps the previous result is announced. On an account, tenant or permission change, cancel old work, and reject late responses even if cancellation loses the race.
- A text input shows a small clear control once filled, and a secret field has a reveal toggle.
- Popups (menu, popover, tooltip, dialog) share one motion definition: opacity and scale from 95 percent over 150 ms.

## Desktop shell
- A desktop app on a web stack follows this file and never takes a native Mac file's SwiftUI values as CSS. Where its frame has a sidebar under a hidden title bar, it borrows the Mac window conventions:
  - the traffic lights centred in the sidebar's top strip, as far from the leading edge as from the top
  - a sidebar on the under window vibrancy, reading as light as the system's own
  - a top strip that drags the window

## Before calling a surface done
- Both themes, a 390 wide and a 1440 wide viewport with no horizontal page scroll, keyboard focus order, and the empty, loading and error states were looked at in a browser.
