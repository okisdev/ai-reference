# Clean review (illustrative)

This is the bar for a PR that needed fixes and now holds, because everything after the verdict is something the patch cannot say for itself. The PR, files, and numbers are invented.

---

````
lgtm as `patch`. the paste handler now reads `clipboardData.files` before its first `await`, and that is the whole fix: browsers clear the clipboard data once the event returns, so your version (paste.ts:37) read an empty list for anything large and attached 0 bytes. i pasted a 4 MB png into the dev build in chromium and firefox; both now attach 4194304 bytes, where your head attached 0 in both.

the trap for the next reader is `file.type`, which is empty for files pasted from some file managers. the check sniffs the first bytes instead (`sniffMime` in attachments.ts), and `file.type.startsWith("image/")` looks equivalent while silently dropping those files. i did not run safari, so the paste path there is a reading, not a check. i left two things out on purpose: multi file paste needs a product call on the attachment cap, and the sniff covers png and jpeg only.
````
