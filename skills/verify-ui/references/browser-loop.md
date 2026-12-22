# Browser verification loop

Commands, tool limits, and measuring methods. Read the section a step in `SKILL.md` links to.

## Server lifecycle

For Next.js, first run `rm -rf .next/dev`, because a stale lock points at a reused PID and breaks startup. Then start from the repository root and record the printed PID:
```
nohup <pm> dev > "$SCRATCH/dev.log" 2>&1 &
echo $!
```

Poll the expected port for up to 90 seconds:
```
curl -sf --max-time 30 --retry 90 --retry-max-time 90 --retry-connrefused --retry-delay 1 http://localhost:<port> >/dev/null
```
When the poll fails, kill the recorded PID and report the startup failure with `tail -40 "$SCRATCH/dev.log"`, without another attempt. When it succeeds, confirm the port in the log: Next.js prints a line like `Port 3000 is in use, using 3001 instead`.

## Preview on production data

1. Build the app with its asset base set to `http://localhost:<port>/`.
2. Serve the build with `node <this skill's directory>/scripts/preview.mjs <build dir> <port>`, and record its PID for teardown. The script prints two snippets: the first loads the build, and the second runs the detail audit.
3. Open the deployed page in the user's signed-in browser and run the first snippet, which writes the built index into the page, so that the new code calls the real API with the user's session.
4. Reload the deployed page before loading each new build, because a document written twice keeps the first build's modules.

## Browser tools

| Operation | Chrome DevTools MCP | Claude in Chrome | Site-tools MCP server |
| --- | --- | --- | --- |
| Viewport and touch | `emulate` with `viewport: "390x844x3,mobile,touch"` | `resize_window`: a window width, never to be reported as a phone | `emulate_site` with `viewport`, whose fields include `mobile` and `touch` |
| Color scheme | `emulate` with `colorScheme` | none; switch the app's own theme control | `emulate_site` with `colorScheme` |
| Script | `evaluate_script`: `async () => { <body> }` | `javascript_tool`: `await (async () => { <body> })()` | `run_in_site`: the body, with `return` |
| Screenshot | `take_screenshot`; a `filePath` must be inside the workspace roots | `computer` `screenshot`, with `save_to_disk` for a file | `capture_site`, with `file` to save a copy |

Claude in Chrome fails every call while several browsers are connected and none is chosen: list them with `list_connected_browsers` and ask the person to pick one by display name. Closing a tab can dissolve its tab group, so read `tabs_context_mcp` again after a close.

## Unattended runs

A dispatched run may have a sandbox that cannot bind a port (`listen EPERM`), or browser calls that need an approval nobody is there to give. Settle what the run may do before any setup:

- An approval policy of `never` refuses every call the tool gates behind approval. In a site-tools server those are opening a nonlocal page, sending a form, or running a script on one; opening localhost is not gated.
- A dev script that wraps a secrets CLI (`infisical run`, `op run`, `doppler run`) needs a login an unattended run lacks, so read the script before starting it.
- A refused curl against a port `lsof` shows listening does not prove that the server is down. A page snapshot of a tab already open on it is the readiness check.

When a call is refused, use the read-only calls on an open tab. With no open tab either, start no server, and end with a hand-back block for the dispatcher that lists each route URL with the viewports, color schemes, and empty, error, or loading states it must cover.

## Assertion traps

- Query an element again after a navigation or a reflow. Click by coordinates only when a screenshot taken immediately before supplied them, because a stale coordinate hits the neighboring control.
- Some tools serialize a `DOMRect` as `{}`, so return `getBoundingClientRect().toJSON()`.
- After an action, read the target's own label, value, or checked state back from the page. A success message proves that some action ran, not that it hit the control you meant.
- A value set directly (a `fill` action) can leave a React-controlled field's state empty, which shows as a submit that stays disabled. Click the field and type into it.
- The next screenshot call can move the pointer and close a tooltip or popover. Assert a hover state from the DOM right after the hover, and report it as DOM-verified rather than seen.
- A console error belongs to the change only when an untouched page, checked the same way, does not show it.

## Continuous interaction

The frame probe, `<this skill's directory>/scripts/interaction.js`, records every frame around one real input. Use the browser's own trace for canvas, video, navigation across documents, or a pointer path the probe cannot measure.

1. **Arm.** In the page's script runner, paste the whole expression from the script as the right side of `const arm = ...`, and in the same call run the following with the page's own selectors, which must keep matching after a rerender:

   ```js
   return arm({ view: '#panel', content: '#panel .rows', placeholder: '#panel .skeleton',
     mark: '.selection', trigger: '[role=tablist]', event: 'click', duration: 1500 });
   ```

   | Option | Value |
   | --- | --- |
   | `view` | a stable region: for a change of identity, an ancestor that covers every relevant region; for a closing overlay, the destination underneath it |
   | `content` | the visible content inside it |
   | `trigger` | the element that contains the input's target |
   | `event` | `click`, `keydown`, `pointerdown`, `pointermove`, or `wheel` |
   | `placeholder`, `mark` | optional: a transient placeholder, and a moving marker |
   | `watch` | optional: a list of selectors, such as the old rows, the new heading, and the old record's action. Each frame's `watched` holds one visibility boolean per selector, in that order |

2. **Drive the real control** with the browser tool. The probe ignores input dispatched by a script. For a reported dwell, wait for that condition before arming the close. Repeat the interaction under reduced motion when the product supports it.
3. **Read** `window[Symbol.for('verify-ui.interaction')]?.()` until the status leaves `armed` or `recording`, reporting the status on each poll. The probe waits up to 30 seconds for input, then samples for `duration` (100 to 10000 ms). At 42 seconds read with `(true)` to stop it. Read once before arming again. Any final status other than `recorded` leaves the claim unchecked.
4. **Judge** `missingMs`, `placeholderMs`, `heightChangesMs`, and each frame's scroll and marker position.
   - Compare `maxGapMs` with an unchanged run on the same device; a trace alone proves neither smoothness nor a regression.
   - The absence of a `watch` match is evidence only when the selector matched while its element was on the page. The first sample shows the state before the page handled the input.
   - After a failed switch, compare the selection and the address with the content, then reload and go Back.

## Locales

Choose locales by what they break: the source, the longest translation, one right to left, and one in each other script the product ships. Name the locales left out.

- **Live switch.** Arm the frame probe with `watch` selectors for a marker in each language, and sample `document.documentElement.lang` and `dir` in the same frames through a browser trace or a read-only sampler. Dates and numbers change format with the text, and the focus and the route survive. Delay the first catalog by throttling the network when the browser tool can. After the reload, open a second page to check the promised persistence, and check a server-rendered document's initial language and direction against hydration.
- **Pseudo locale.** Use the one the repository or its i18n library provides. With none, report the check as not run or, when fixing is authorized, propose a development-only one that brackets, accents, and lengthens each message by 30 to 40 percent. Never rewrite the page's text to imitate it.
- **Right to left.** Judge direction in a real locale with mixed content: a Latin name inside a sentence, a phone number, a code. Check the reading order, the focus order, the arrow keys, the directional icons, and the side panels enter from. The detail audit reports overflow past the right edge only, so also compare each container's left edge with its children's.
- **Visual comparison.** Capture both builds after `document.fonts.ready` with animation settled, and confirm that the locale's font rendered, because a fallback makes every glyph differ. Accept a new baseline only for a difference the request intended, and name it in the report.
