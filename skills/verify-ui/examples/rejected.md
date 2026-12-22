# Rejected report

Written for the same read-only review as `render-check.md`.

````
Started the dev server and opened http://localhost:3000/settings. It returns 200 and the page renders. Opened it in the browser, took a screenshot, and the Save button looks fine on mobile. Chrome DevTools MCP is not installed here, so dark mode could not be checked. To check the validation message I set the form to its error state from the console. The padding on the button was off, so I fixed it in SaveBar.tsx. Killed the servers with pkill -f next.
````

Why each part fails:

- `opened http://localhost:3000/settings`: the port was never read from the log, so this may be another app.
- `looks fine on mobile`: with no viewport, measured rect, or render of the merge base, it shows neither that the symptom existed nor that it is gone.
- `Chrome DevTools MCP is not installed here`: another browser tool in the session may emulate dark mode, and none was tried.
- `set the form to its error state from the console`: the state was injected instead of reached the way a user would reach it.
- `I fixed it in SaveBar.tsx`: the caller was read-only, and no other page that renders this shared component was asserted.
- `pkill -f next`: this kills servers the check never started.
- Apart from dark mode, nothing says what was not checked, so the pass reads as complete.
