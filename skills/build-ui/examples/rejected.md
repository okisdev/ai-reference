# A run that gets stopped by the user (illustrative)

````
Which existing page should I use as a design reference for the billing settings? Meanwhile I made it clean and modern.

I wrote my own dropdown for the plan picker. Styles:
  background: #f7f7f8; border-radius: 10px; padding: 14px; box-shadow: 0 4px 12px rgba(0,0,0,.15);
  transition: all 0.3s ease-in;
  <Spinner /> while invoices load.
Added `framer-motion` for the card hover and a new `--card-bg-2` token.

I took a screenshot of the page and it looks good. Done.
````

Why each part fails:

- `Which existing page should I use as a design reference`: the system's Exemplars section already answers it.
- `I made it clean and modern`: a generic look, tied to no system rule, exemplar, or need of this product's data and room.
- `I wrote my own dropdown`: the library already provides one, and the exemplar shows how to compose it.
- `#f7f7f8`, `10px`, `14px`, the raw shadow: tokens exist for all of them.
- `transition: all 0.3s ease-in`: off the Motion register, and `all` animates properties nobody meant to.
- `<Spinner />`: the system's loading pattern is the skeleton, and it rejects the stock spinner.
- `framer-motion` and `--card-bg-2`: neither says what it replaces and why, and the repository already covered the need.
- `a screenshot ... looks good`: one screenshot proves one state, and none of the others or the walk across pages has evidence.
- What is missing: variants for an open direction, and a review against the system.
