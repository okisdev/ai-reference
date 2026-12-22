This small catalog sets the bar because it keeps the two meanings of open independent and lets another language supply its own inflection without changing the caller.

```ts
type Localized<T> = {
  readonly [K in keyof T]: T[K] extends (...a: infer A) => string
    ? (...a: A) => string
    : T[K] extends string ? string : Localized<T[K]>
}

const enNumber = new Intl.NumberFormat("en")
const enPlural = new Intl.PluralRules("en")
const en = {
  ticket: {
    openAction: "Open ticket",
    openState: "Open",
    count: (n: number) => enPlural.select(n) === "one"
      ? `${enNumber.format(n)} ticket`
      : `${enNumber.format(n)} tickets`,
  },
}

const twNumber = new Intl.NumberFormat("zh-TW")
const zhHant = {
  ticket: {
    openAction: "開啟工單",
    openState: "處理中",
    count: (n) => `${twNumber.format(n)} 筆工單`,
  },
} satisfies Localized<typeof en>

function heading(t: Localized<typeof en>, total: number) {
  return t.ticket.count(total)
}
```

For this integer count, expect `heading(en, 1)` to return `1 ticket` and `heading(zhHant, 2)` to return `2 筆工單`. Removing `openState` or calling `count("1")` must fail type checking. A translator who drops the number still satisfies the signature, so check the rendered count separately. Bind the formatters to the chosen regional settings if the product allows independent regions.
