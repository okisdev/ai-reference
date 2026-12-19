# Rejected report

> The dashboard is slow because of heavy queries and too many re-renders. The stats endpoint takes 1.8 s and the list takes 1.5 s, so fixing both saves 3.3 s. I added a 10 minute cache keyed by URL, memoized the components and added a skeleton. On localhost it now loads in 0.3 s, an 85% improvement, and it will scale to larger customers. I also raised the budget so the check passes.

- "Slow" names no task, start or finish, account size, device or state. Nobody can repeat it.
- The two requests run side by side. Removing both can recover 1.8 s at most, and only if nothing else then holds the screen.
- "Heavy queries" and "too many re-renders" carry no count, no needed amount and no line that multiplies the work.
- A URL key ignores who is asking, so one user can see another's figures. No writer clears it, so an edit can stay invisible for ten minutes.
- The first visit and every expiry still pay the whole cost. Only the hit was timed.
- The before number came from production and the after number from a warm local build with seed data. The 85% compares two different things.
- A skeleton appears sooner without bringing the figures sooner, yet it is counted as speed.
- Three changes landed together, so none has a measured effect and a useless one cannot be undone.
- "It will scale" has no second size behind it.
- Raising a budget to pass removes the evidence that the task is still slow.
