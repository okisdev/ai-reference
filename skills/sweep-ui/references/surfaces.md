# Surfaces and signals

Where hidden surfaces come from in each stack, and the code that marks a surface as off system. Search the whole scope for every pattern; a match is a surface to inventory, not yet a finding.

## Presenters

| Stack | Patterns |
| --- | --- |
| SwiftUI | `.sheet(`, `.fullScreenCover(`, `.popover(`, `.alert(`, `.confirmationDialog(`, `.inspector(`, `.fileImporter(`, `.fileExporter(`, `Window(`, `WindowGroup(`, `MenuBarExtra(`, `Settings {`, `.contextMenu`, `openWindow(`, `NavigationLink`, `.navigationDestination(` |
| AppKit | `NSAlert`, `NSPanel`, `NSOpenPanel`, `NSSavePanel`, `NSPopover`, `NSWindow(`, `NSMenu(`, `runModal`, `beginSheet` |
| React and web | `Dialog`, `Modal`, `Drawer`, `Sheet`, `Popover`, `Tooltip`, `DropdownMenu`, `Toast`, `toast(`, `window.confirm`, `window.alert`, route files, `createPortal`, `<dialog` |
| Android and Flutter | `AlertDialog`, `BottomSheet`, `ModalBottomSheet`, `DropdownMenu`, `Snackbar`, `showDialog(`, `showModalBottomSheet(` |

## Branches

Search each surface's body for the branches a person can land in: an `if let error`, `catch`, `failure`, `isEmpty`, `isLoading`, `!available`, `unauthorized`, `permission`, `offline`, `notFound`, and `#if` platform splits. Each is a state of that surface and is reported with how to force it.

## Language

Text that commonly misses translation while every page looks finished. Search for each kind, then record its file, its trigger and where it gets its locale.

| Place | What to look for |
| --- | --- |
| Outside the provider | a toast root, error boundary, not found page, splash or portal mounted above or beside the locale provider |
| Inside components | default props and literals in the kit: close, clear, no results, pagination, calendar names |
| Not drawn on the page | `aria-label`, `alt`, `title`, placeholders, page titles, share metadata, live region messages |
| Sent by the server | error sentences, validation, notifications, email subject and body, text stored at write time in the sender's language |
| Leaves the product | CSV headers, PDF and print views, calendar invites, file names, share text |
| Owned by the platform | permission prompts, native menus, widgets, shortcuts, store listing |
| Built at run time | joined fragments, keys assembled from a status, enum values printed raw, month or weekday arrays |

In the catalogs, compare keys, placeholders and plural branches per locale, and list values identical to the source. An identical value may be correct (a brand, a shared word), so each is a candidate to check. Use the intended recipient or subscription preference for each background delivery. Exercise it with different sender and recipient languages. Distinguish a localized report from a machine export whose headers must stay stable.

## Signals of a surface off system

- Its own header or footer: a bold title `Text` at the top, an `HStack` of Cancel and Done at the bottom, `.padding(16)` or `.padding(20)` around it, a `Divider()` under the title.
- A platform default where the system has its own control: `.pickerStyle(.segmented)` or a menu style `Picker` in content, `.toggleStyle(.checkbox)`, `.textFieldStyle(.roundedBorder)`, a bordered or prominent system button style, `ProgressView` where the system has a progress line, `GroupBox`, `DisclosureGroup` where the system has a disclosure row; on the web, a bare `<select>`, `<input>`, `<button>`, or the browser's `confirm`.
- A fixed `.frame(width:height:)` on a sheet that leaves empty space or clips its content.
- Raw values where tokens exist: literal colors, font sizes, radii, durations, and paddings.
- A second implementation of a pattern the system owns, found by searching for the pattern's distinctive pieces (a title over a subtitle with a close button, a log line renderer, a copy to the pasteboard without the system's toast).
- Explanation standing in for design: one localized string attached to every row of a kind (a per platform or per type note), a meta line that joins more than three facts, a footer under nearly every section, or a test asserting that such a note is present; count footers, subtitles, and row notes per surface from the string catalog, because a surface that needs a sentence per section usually has a layout or default to fix.
- An error shown as raw text from the layer below, repeated in more than one place, or offered a retry that cannot succeed.
- A destructive command (delete, kill, reset, discard, clear) that is not the system's destructive component, not in the last group after a separator, has no confirmation, or also sits as a glyph beside the menu that holds it; search every `role: .destructive` and every such verb, because a platform menu ignores the destructive role's color.
