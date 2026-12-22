# Rejected report

An answer that is mostly right, cites nothing it read, and recommends something the project cannot import. Compare yours against it before replying.

````
`z.coerce.boolean()` is just `Boolean(value)`, so `"false"` becomes `true`. It has always worked that way, and if you want real string handling the newer `z.stringbool()` does it. Per the docs, it is safe to rely on.
````

Why each part fails:

- `is just Boolean(value)`: right, but recalled rather than read, and nothing tells the reader so.
- `It has always worked that way`: a history claim with no versions compared.
- `the newer z.stringbool()`: that API is on the default branch and absent from the pinned `3.23.8`, so the project cannot import it.
- `Per the docs`: docs are not proof, and this mention has no link, quote, or version.
