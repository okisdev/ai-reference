This acceptance trace sets the bar because it distinguishes a pending choice from the committed one and checks a stale failure after a later success.

Start in English with invoice 27 open, focus in a draft containing `1,2`, currency USD, and the invoice day set to March 1. Choose French with its catalog delayed, then choose German. Release the German resources, including the date picker, before settling French.

| Moment | Visible and accessible result | Saved choice |
| --- | --- | --- |
| French pending | English invoice and picker remain usable, French is pending | English |
| German ready | German title, controls, date picker, document language and totals together | German |
| Late French failure | Same German invoice without a failure banner | German |
| Reload | German invoice on the same route | German |

Repeat with a late French success. Check that the draft, the focus return path, the day, and the USD amount survive both switches, and do not reinterpret the draft until the person confirms it.

Then run two separate cases. When the latest choice fails, the previous language stays and a retry is offered. When storage is denied, the choice works for the session and may not survive a reload.
