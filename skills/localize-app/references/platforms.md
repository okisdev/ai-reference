# Fit the existing client

| Surface | Prefer | Check at the boundary |
| --- | --- | --- |
| Web or desktop renderer | Existing framework catalog and a reactive provider per root | Component defaults, portals, shell menus, titles, live regions and noncomponent helpers read the active resources |
| Server rendered framework | Installed routing, extraction and request scoped message support | Middleware, route loading, document, hydration and later navigation agree |
| Apple platforms | Existing String Catalog, typed localized resources and native format styles | Package bundle, plural variations, per app language, widgets and permission text reach the installed target |
| Android | Native string and plural resources with locale qualifiers | Default resources, process recreation, per app settings, notifications and layout direction |
| Component library | A provider for built-in text and format defaults with host overrides | Nested providers, standalone defaults, accessible close and pagination controls use the same locale |
| Service or scheduled job | Explicit audience and a renderer independent of the browser | Parallel requests and delayed deliveries cannot share mutable language |
| CLI and SDK | Localized human help or diagnostics with stable machine errors | Preserve commands, option names, exit status, JSON keys and parseable output |

- Check pinned source and runtime capabilities before adding a polyfill or replacing a framework. Share resolution fixtures and semantics when native resource formats differ. Avoid forcing a web runtime into native targets.
- Apply writing direction to the appropriate root and overlays. Use logical layout properties. Mirror navigation according to platform convention, preserve media controls, logos and code, isolate mixed direction names and values and check reading and keyboard order.
- Test real fonts for glyph coverage and script shaping. Allow wrapping, line height and accessible text scaling. Avoid splitting a grapheme for truncation. Confirm essential actions stay reachable on a narrow device.
