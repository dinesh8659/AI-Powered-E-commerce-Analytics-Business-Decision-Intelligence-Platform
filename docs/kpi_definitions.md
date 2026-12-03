# KPI definitions

This file is the source of truth for business metric definitions. Final formulas must be reconciled with the actual dataset schema and documented SQL/Python implementation.

| KPI | Working definition | Important caveat |
|---|---|---|
| Order count | Count of distinct eligible order IDs | Define eligible order statuses and date field |
| Item sales value | Sum of item price for included order items | Not equivalent to recognised net revenue |
| Freight value | Sum of freight values for included order items | Keep separate from item price |
| Average order item value | Item sales value divided by eligible distinct orders | State exclusions and treatment of cancelled orders |
| Delivery duration | Delivered timestamp minus purchase timestamp | Only available for orders with valid timestamps |
| Late delivery rate | Delivered orders later than estimated delivery date divided by eligible delivered orders | Exclude or separately report missing timestamps |
| Review score distribution | Count/share of reviews by score | Reviews are not necessarily one-to-one with orders |
| Repeat customer rate | Customers with more than one eligible purchase divided by customers with at least one eligible purchase | Define customer identity and observation window |

## Rules

- Use the source's actual fields; verify names before implementing formulas.
- State the reporting period, timestamp field, timezone and currency.
- Decide how cancelled, unavailable and incomplete orders are handled.
- Avoid calling item sales value "company revenue" without evidence that it represents accounting revenue.
- Document any deviations from these working definitions alongside the analysis.
