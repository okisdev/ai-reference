# Browser verification loop

Exact commands and shapes for the server lifecycle, the browser tool map, feedback parsing, and assertions referenced from SKILL.md steps 3 onward. Prove readiness and hydration before asserting; never guess a port or a selector.

## Server lifecycle

Detect the dev script and framework marker from the Context probes; both decide the start command and the stale lock to clear.

Stale lock cleanup, run before starting a new server:

| Framework | Cleanup |
| --- | --- |
| Next.js | `rm -rf .next/dev` |
| Vite | none needed |

Start command shape, run from the repository root:
```
nohup <pm> dev > "$SCRATCH/dev.log" 2>&1 &
echo $!
```
Record the printed PID; it is the only PID this skill may ever kill.

Readiness poll against the expected port:
```
curl -sf --retry 15 --retry-connrefused --retry-delay 1 http://localhost:<port> >/dev/null
```

The retry budget above is the whole wait (about 15 seconds; raise it only for known-slow apps, never past 90 seconds). If it expires, the server did not come up: capture `tail -40 "$SCRATCH/dev.log"`, kill the recorded PID, and report the failure with the log tail rather than polling on.

Port drift detection: grep the log for the printed local URL and use that port instead of the expected one. Next.js prints a line shaped like `Port 3000 is in use, using 3001 instead` when the default port is taken.

## Browser tools

Every step names an operation, and the session's browser tool performs it. The families seen so far map like this; another tool (Playwright MCP, a desktop app's built-in browser, Codex's browser) maps the same operations by name. An operation the tool lacks is a narrower check the report names, never a reason to install another tool.

| Operation | Chrome DevTools MCP | Claude in Chrome | Site-tools MCP server |
| --- | --- | --- | --- |
| List open tabs | `list_pages` | `tabs_context_mcp` | `list_sites` |
| Open a page | `new_page`, `navigate_page` | `tabs_create_mcp`, `navigate` | `open_site` |
| Viewport and touch | `emulate` with `viewport: "390x844x3,mobile,touch"` | `resize_window`, the window size only | `emulate_site` with `viewport`, `mobile`, and `touch` |
| Color scheme | `emulate` with `colorScheme` | none; switch the app's own theme control | `emulate_site` with `colorScheme` |
| Script | `evaluate_script`, a function | `javascript_tool`, an expression with top-level `await` | `run_in_site`, an expression or a function body with `return` |
| Screenshot | `take_screenshot`, inline unless `filePath` is set | `computer` `screenshot`, with `save_to_disk` for a file | `capture_site`, inline (`full_page`, `target`) |
| Page snapshot | `take_snapshot` | `read_page`, `find` | `read_site` |
| Click and type | `click`, `type_text`, `press_key` | `computer` `left_click`, `type`, `key` | `act_on_site` `click`, `type`, `press` |
| Console and network | `list_console_messages`, `list_network_requests` | `read_console_messages`, `read_network_requests` | `read_site` with `logs`, `inspect_site` |
| Close | `close_page` | `tabs_close_mcp` | `close_site` |

Traps each family has shown:

- Chrome DevTools MCP refuses a `take_screenshot` `filePath` outside its workspace roots ("not within any of the configured workspace roots"); omit the path, or write inside the workspace.
- Claude in Chrome with several connected browsers and none chosen fails every call until the person picks one: list them with `list_connected_browsers` and ask by display name. Its tools act only on tabs in the session's group, and closing a tab can dissolve the group, so re-read `tabs_context_mcp` after a close.
- A site-tools server acts only on tabs of the agent's group, so "is not in your group" means re-list with `list_sites`; an `act_on_site` wait is capped at 10 seconds; a script on a site that is not a local address waits for the person's approval.

## Unattended runs

A run another agent dispatched often has a sandbox that cannot bind a port (`listen EPERM`) or browser calls that need an approval nobody is there to give. A refused curl against a port `lsof` shows listening does not prove the server is down: a page snapshot of a tab already open on it is the readiness check. Settle what the run may do before any setup: an approval policy of `never` refuses every call the tool gates behind approval (in a site-tools server, opening a nonlocal page, sending a form, or running a script on one; opening localhost is not gated), and a dev script that wraps a secrets CLI (`infisical run`, `op run`, `doppler run`) needs a login an unattended run lacks, so read the script before starting it. When opening, clicking, or scripting is refused, use the read-only calls on an open tab and report every state that needed a refused call as not checked; with no open tab either, start no server, and end with a hand-back block for the dispatcher listing each route URL with the viewports, color schemes, and empty, error, or loading states it must cover, because a bare "browser blocked" gives the dispatcher nothing to run (seen: 35 dispatched runs loaded this skill and none produced a screenshot; seven started a dev server after the tab list came back empty, seven stopped on a missing Infisical login, and 27 handed back no state at all).

## Feedback ingestion

A pasted DOM fragment has the shape `[<tag class="..."> in ComponentA in ComponentB (at /abs/path/file.tsx:LINE:COL)]`. The `(at ...)` pair is the edit target: open that exact file at that line rather than searching for the component by name.

Class strings inside the fragment are Tailwind output, not stable selectors. Prefer data attributes, ids, or role and text queries when writing assertions.

## Assertion shape

Element handles and coordinates go stale on navigation and reflow: re-query after every navigation, and click by coordinates only when a screenshot taken immediately before supplied them.

After an action, assert on the target's own state (its label, value, or checked state) read back from the page; a success message proves that some action ran, not that it hit the control you meant (seen: a coordinate click after a failed named click changed the key beside the one asked for while the app reported "saved successfully").

A value set directly (a `fill` action) can leave a React-controlled field's state empty, which shows as a submit that stays disabled; click the field and type into it instead, because typing fires the input events React listens to.

A hover-only state (a tooltip, a popover) may not survive the next screenshot call, which can move the pointer; assert it from the DOM right after the hover and report it as DOM-verified rather than seen.

A console error belongs to the change only after an untouched page that shipped before it is checked the same way; the same error there makes it pre-existing.

Wait for hydration inside the same script call that queries the node. The body returns plain data, because some tools serialize a `DOMRect` as `{}` unless it goes through `toJSON()`:
```js
await new Promise(r => setTimeout(r, 1500));
const n = document.querySelector('<sel>');
return n ? { found: true, rect: n.getBoundingClientRect().toJSON(), text: n.textContent } : { found: false };
```
Pass it in the form the tool takes: `async () => { <body> }` for Chrome DevTools, the body as it is for a site-tools server, and `await (async () => { <body> })()` for Claude in Chrome.

## Continuous interaction

Pick the invariant before acting. Observe a stable region, its visible content, an optional transient placeholder and a moving marker. Use selectors that keep matching after rerender. For a closing overlay, watch the destination underneath it. For a long dwell, wait for the reported condition before arming the close. Use the browser's own trace for canvas, video, navigation across documents or a pointer path the probe cannot measure.

For identity changes, set `view` to a stable ancestor covering all relevant regions. Pass `watch` as a list of selectors for distinguishable fixture elements such as the old rows, new heading and enabled action for the old record. Each frame's `watched` contains one visibility boolean per selector in that order. The input sample precedes the handler. Verify known positive matches as controls before treating absence as evidence. A pending control may acknowledge the input immediately. Reject any frame showing a new heading with old data or an old action. After a failed switch compare the selection and address with the content, reload and Back. Check the accessible tree and actual action target separately. Visibility alone cannot establish either.

1. In the page's script runner, paste the whole expression from `<this skill's directory>/scripts/interaction.js` as the right side of `const arm = ...`. In the same call run the following with the page's own selectors. Choose `click`, `keydown`, `pointerdown`, `pointermove` or `wheel` as the starting event. The trigger must contain the first input target.

```js
return arm({ view: '#panel', content: '#panel .rows', placeholder: '#panel .skeleton',
  mark: '.selection', trigger: '[role=tablist]', event: 'click', duration: 1500 });
```

2. Drive the real control with the browser. Reverse a switch mid-transition, leave and reenter a hover target at speed, drag across its boundary and back before release or cancellation, or scroll through a busy list in both directions. For continuous input compare position, clipping, layout and responsiveness against the intended path. Repeat at the relevant widths, under reduced motion when supported, and after the reported dwell. Never synthesize an input for a missing browser operation.
3. Read `window[Symbol.for('verify-ui.interaction')]?.()` until the status leaves `armed` or `recording`. Report status on each poll. The probe waits up to 30 seconds for trusted input and samples for 100 to 10000 ms with one second of grace. At 42 seconds read with `(true)` to stop, and report incomplete evidence. Read once before rearming. A missing probe, interruption, hidden page, no input, wrong viewport or insufficient samples leaves the claim unchecked.
4. Compare the baseline, frame times, visible content, placeholders, view geometry, scroll offsets and marker movement with the invariant. Review the longest frame gap against an unchanged run on the same device. A recorded trace alone proves neither smoothness nor a performance regression. Verify the final selection and inspect a capture. A blank inside an ordinary switch fails even when both endpoints look right. On a security boundary discard the old content immediately, including hidden interactive or accessible remnants. Verify the neutral shell separately.

## Locales

Choose locales by what they break: the source, the longest translation, one right to left, and one in each other script the product ships. Name the locales left out.

**Live switch.** Start with unsaved text in a field, a selected row, a scrolled list and an open dialog or menu, as far as the language control stays reachable.

1. Arm the frame probe on a stable ancestor, with `watch` selectors for a marker in the old language and one in the new. In the same frames read `document.documentElement.lang` and `dir`, through a browser trace or a read-only frame sampler when the probe cannot.
2. Switch with the product's control. Text, `lang`, `dir`, formatted dates and numbers, open overlays, the page title and accessible names change together. The draft, selection, focus and route stay.
3. Switch twice quickly with the first catalog delayed, when the browser tool can throttle the network. The last choice wins.
4. Reload, then open a second page. Check the promised persistence scope and first paint. For server rendered content check the initial document's language and direction against hydration and inspect warnings.

**Pseudo locale.** Use the one the repository or its i18n library provides, selected the way the app selects any locale. It should bracket each message, accent its letters, lengthen it by 30 to 40 percent and leave placeholders and markup intact. Text without brackets bypassed the catalog unless it is data, a brand or a code. A missing closing bracket means the end is cut off, even when an ellipsis keeps the detail audit clean. Brackets in the middle of a sentence show joined fragments. With no pseudo locale, report the check as not run or, when fixing is authorized, propose a development-only one; never rewrite the page's text to imitate it.

**Right to left.** Use a real locale with mixed content: a Latin name inside a sentence, a phone number, a code. Check reading order, focus order, arrow keys, directional icons and the side panels enter from. The detail audit reports overflow past the right edge only, so also compare each container's left edge with its children's.

**Visual regression.** Capture before and after from the two builds with the same locale, route, data, viewport, theme, frozen clock and time zone, after `document.fonts.ready` and with animation settled. Confirm the locale's font rendered, because a fallback makes every glyph differ. Look at each differing region and label it intended or a defect. Different locales are never each other's baseline. Accept a new baseline only for a difference the request intended, and name it in the report.

## Viewport

| Context | Size |
| --- | --- |
| Desktop (default) | 1440x900 |
| Mobile (`--mobile` or a phone screenshot as reference) | 390x844, mobile and touch |

Match the medium the feedback arrived in; a phone screenshot pasted as the reference means the mobile row even without `--mobile`. A tool that can only resize its window checks the width, not a phone: report it as a window width, not device emulation.

## Evidence

Take a screenshot and look at it: Read the file when the tool saves one, and look at the image when it comes back inline; a screenshot nobody looked at is not evidence. Compare it against the pasted reference image when one exists. For structure, labels, and focus order, the tool's page snapshot (an accessibility tree or page view) is first-class evidence beside the screenshot and often the cheaper assertion.

## Teardown

Close the tabs or pages the run opened with the tool's close operation, then stop the server this skill started:
```
kill "$PID"
lsof -nP -iTCP:<port> -sTCP:LISTEN
```
The `lsof` call after the kill must return nothing; an empty result confirms the port is free. Never touch a PID other than the one recorded at start.
