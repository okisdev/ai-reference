# Rejected plan

A chart plan that reads fine and gets sent back.

````
Plan: add recharts and a shared Chart wrapper. Overview gets a line chart of requests, a pie of requests by provider, a bar chart of cost by model, and a gauge for error rate, each tile with a sparkline. Project pages get the same charts again. Charts animate in on load. I will wire the data once the components look right.
````

Why each part fails:

- `add recharts and a shared Chart wrapper`: the plan starts from a library and then looks for something to draw.
- A chart per metric: no question, source, or production number stands behind any of them.
- `a pie of requests by provider`: nobody checked how many providers a tenant has, and with one or two the pie says nothing.
- `a gauge for error rate`: a meter answers how close something is to a limit, and an error rate has none. If the status is never written, it also reads 0.0% forever.
- `each tile with a sparkline`: the tiles have no window, comparison, or denominator, and nothing shows that a per-bucket series exists.
- `the same charts again`: the detailed chart belongs on one subject page, and the overview links to it.
- `Charts animate in on load`: no chart has an entrance animation.
- `wire the data once the components look right`: the data may be empty in production or fit none of these shapes.
- No Not built list: the next pass draws the killed candidates again.
