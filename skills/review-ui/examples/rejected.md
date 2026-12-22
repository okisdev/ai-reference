# A review that gets stopped by the user (illustrative)

````
I looked at the page and it looks great overall. The spacing feels a bit off and the colors could be more polished, and the animation seems a little slow. Maybe consider making the empty state nicer. I'd also say the design should feel more premium, so I switched the buttons to a pill shape and used a softer gray.

Everything else looks fine. LGTM, approved.
````

Why each part fails:

- `it looks great overall`: it names no system judged against and no rule checked.
- `spacing feels a bit off`, `colors could be more polished`, `a little slow`: an adjective is not a finding. Give `file:line`, the quoted rule, the severity, and the exact value (`gap: var(--space-3)`, `180ms`).
- `Maybe consider making the empty state nicer`: a missing state is a blocking finding with an exact fix, not a suggestion.
- `should feel more premium`, `pill shape`, `softer gray`: the system states none of this taste, and neither do the craft rules.
- `I switched the buttons`: a review changes no files.
- `Everything else looks fine`: the review never says which registers and states it checked in the browser, which only in code, and which not at all.
- `LGTM, approved`: the missing empty state alone withholds approval.
