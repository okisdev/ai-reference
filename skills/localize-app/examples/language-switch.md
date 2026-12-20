This acceptance trace distinguishes a pending choice from the committed one and checks a stale failure after a later success.

Start in English with invoice 27 open, focus in a draft containing `1,2`, currency USD and the invoice day set to March 1. Delay the French catalog, then choose German. Release the German resources including the date picker before settling French.

| Moment | Visible and accessible result | Saved choice |
| --- | --- | --- |
| French pending | English invoice and picker remain usable, French is pending | English |
| German ready | German title, controls, date picker, document language and totals together | German |
| Late French failure | Same German invoice without a failure banner | German |
| Reload | German invoice on the same route | German |

Repeat with late French success. Check that the draft, focus return path, day and USD amount survive both switches. Do not reinterpret the draft until confirmed. Fail the latest choice separately. Keep the previous language and offer retry. Deny storage separately. A working session choice can then be temporary.
