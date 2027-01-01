**Defer migration and keep the existing Postgres service in place.** Neither Vendor A nor Vendor B clears both mandatory requirements in the synthetic public fixture dated August 31, 2026. The fixture also provides no pricing that verifies either option fits the $100 monthly cap.

| Vendor | Regional failover | Tenant-isolated restore |
|---|---|---|
| Vendor A | The plan page says it’s included. The limits page says it’s excluded on the same plan. [Plan](https://vendor-a.invalid/plan) · [Limits](https://vendor-a.invalid/limits) | Unverified |
| Vendor B | Unverified | The plan page says it’s included. The limits page says it’s excluded on the same plan. [Plan](https://vendor-b.invalid/plan) · [Limits](https://vendor-b.invalid/limits) |

Use **the end of week one** as a checkpoint to protect the six-week window. Advance whichever vendor first confirms both features in writing for the exact plan and regions, with an all-in monthly quote of $100 or less covering the primary, failover capacity, backups, and applicable transfer charges. The fixture gives no basis to rank one vendor ahead of the other.

Before cutover, run two drills with disposable data. Fail over to a second region and measure downtime and data loss against limits you set in advance. Restore one tenant to a chosen point in time and verify that another tenant’s data and access are unaffected. For a solo maintainer, both drills should be repeatable from a runbook. If neither vendor clears the week-one checkpoint, keep the current service and defer the migration.
