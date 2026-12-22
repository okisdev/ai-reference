# Rejected report

A reply that sounds decisive, passes the suite, and gets undone by the user. It answers the same failing test as the diagnosis example. Compare yours against it before posting.

````
Found it. The "totals without a coupon" test was asserting the wrong thing, so I updated it to expect 90, and I added `coupons.length = 0` in a `beforeEach` to be safe. All tests pass now. It was probably a caching issue. I also tidied up a few other things in `cart.js` while I was there.
````

Why each part fails:

- The whole reply is an edit, and the ask was why.
- `updated it to expect 90`: the assertion was right, and changing it to the buggy value hides the failure.
- `coupons.length = 0` in a `beforeEach`: a patch at the symptom that turns the suite green while carts keep sharing one list.
- `All tests pass now`: no failing output was shown before the edit, so the pass proves nothing about the cause.
- `probably a caching issue`: a guess delivered as the answer, with no origin as file and line. Nothing in the code caches anything.
- `a few other things in cart.js while I was there`: changes nobody asked for.
