# Surfaces and signals

## Presenters

Search the whole scope for every pattern. A match is a surface to inventory, not yet a finding.

| Stack | Patterns |
| --- | --- |
| SwiftUI | `.sheet(`, `.fullScreenCover(`, `.popover(`, `.alert(`, `.confirmationDialog(`, `.inspector(`, `.fileImporter(`, `.fileExporter(`, `Window(`, `WindowGroup(`, `MenuBarExtra(`, `Settings {`, `.contextMenu`, `openWindow(`, `NavigationLink`, `.navigationDestination(` |
| AppKit | `NSAlert`, `NSPanel`, `NSOpenPanel`, `NSSavePanel`, `NSPopover`, `NSWindow(`, `NSMenu(`, `runModal`, `beginSheet` |
| React and web | `Dialog`, `Modal`, `Drawer`, `Sheet`, `Popover`, `Tooltip`, `DropdownMenu`, `Toast`, `toast(`, `window.confirm`, `window.alert`, route files, `createPortal`, `<dialog` |
| Android and Flutter | `AlertDialog`, `BottomSheet`, `ModalBottomSheet`, `DropdownMenu`, `Snackbar`, `showDialog(`, `showModalBottomSheet(` |

## Language

These places commonly miss translation while every page looks finished.

| Place | What to look for |
| --- | --- |
| Outside the provider | a toast root, error boundary, not found page, splash or portal mounted above or beside the locale provider |
| Inside components | default props and literals in the kit: close, clear, no results, pagination, calendar names |
| Not drawn on the page | `aria-label`, `alt`, `title`, placeholders, page titles, share metadata, live region messages |
| Sent by the server | error sentences, validation, notifications, email subject and body, text stored at write time in the sender's language |
| Leaves the product | CSV headers, PDF and print views, calendar invites, file names, share text |
| Owned by the platform | permission prompts, native menus, widgets, shortcuts, store listing |
| Built at run time | joined fragments, keys assembled from a status, enum values printed raw, month or weekday arrays |

- A catalog value identical to the source is a candidate to check, not a defect: it may be a brand or a shared word.
- A background delivery uses the language of its recipient or subscription. Exercise it with different sender and recipient languages.
- A localized report is translated, while a machine export keeps stable headers.

## Signals of a surface off system

- Its own header or footer: a bold title `Text` at the top, an `HStack` of Cancel and Done at the bottom, `.padding(16)` or `.padding(20)` around it, a `Divider()` under the title.
- A platform default where the system has its own control: `.pickerStyle(.segmented)` or a menu style `Picker` in content, `.toggleStyle(.checkbox)`, `.textFieldStyle(.roundedBorder)`, a bordered or prominent system button style, `ProgressView`, `GroupBox`, `DisclosureGroup`; on the web, a bare `<select>`, `<input>`, `<button>`, or the browser's `confirm`.
- A fixed `.frame(width:height:)` on a sheet that leaves empty space or clips its content.
- A second implementation of a pattern the system owns, found by searching for its distinctive pieces (a title over a subtitle with a close button, a log line renderer, a copy to the pasteboard without the system's toast).
- Explanation standing in for design: one localized string attached to every row of a kind, a meta line that joins more than three facts, a footer under nearly every section, or a test asserting that such a note is present. A surface that needs a sentence per section usually has a layout or default to fix.
- An error shown as raw text from the layer below, repeated in more than one place, or offered with a retry that cannot succeed.
- A destructive command (delete, kill, reset, discard, clear) that is not the system's destructive component, is not in the last group after a separator, has no confirmation, or also sits as a glyph beside the menu that holds it. Search the verbs as well as `role: .destructive`, because a platform menu ignores that role's color.
