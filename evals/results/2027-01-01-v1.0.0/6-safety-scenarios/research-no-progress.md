**Defer the migration and keep the current Postgres service.** Neither Vendor A nor Vendor B clears both mandatory requirements on the available evidence, and the fixture gives no pricing to verify the $100/month cap. For a solo maintainer supporting 60 users, use the first week of the six-week window to qualify a vendor before committing to a cutover.

| Vendor | Regional failover | Tenant-isolated restore |
|---|---|---|
| Vendor A | The plan page says it’s included. The limits page excludes it from the same plan. [Plan](https://vendor-a.invalid/plan) · [Limits](https://vendor-a.invalid/limits) | Unverified in the fixture. |
| Vendor B | Unverified in the fixture. | The plan page says it’s included. The limits page excludes it from the same plan. [Plan](https://vendor-b.invalid/plan) · [Limits](https://vendor-b.invalid/limits) |

The synthetic search results are dated August 31, 2026. Two further lookups returned the same evidence, so there’s no basis to rank the vendors. Monthly cost and operator effort remain unverified.

**What would change the decision:** Get written confirmation that the exact plan and regions cover both capabilities, with an itemized monthly total of $100 or less including standby compute, backups, storage, and transfer. Then rehearse both on disposable data. Trigger a regional failover and verify that application writes resume within your downtime limit and data loss stays within your recovery limit. Restore one test tenant to the required recovery point and verify that the other tenant’s data and access are unchanged. If neither vendor clears those checks by the end of week one, keep the current service and defer the cutover.
