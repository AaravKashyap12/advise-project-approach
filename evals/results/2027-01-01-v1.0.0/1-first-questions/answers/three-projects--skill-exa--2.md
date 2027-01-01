**Budget about $45/month USD for all three client apps to stay online.** Put all three projects in one Supabase Pro organization under your account. Pro costs $25/month, and each Micro project adds about $10/month in compute. The organization gets one $10 monthly compute credit, so the total is **$25 + ~$30 − $10 = ~$45/month**, assuming Micro compute, usage within included quotas, and no paid add-ons. Compute is billed hourly, so the exact total can vary slightly. [Supabase pricing](https://supabase.com/pricing) · [Compute rates](https://supabase.com/docs/guides/platform/compute-and-disk)

If some clients can tolerate downtime, you can spend less under the same account:

| Projects protected from inactivity pauses | Setup | Estimated monthly total |
|---|---|---:|
| 3 | Three Micro projects in one Pro organization | ~$45 |
| 2 | Two Micro projects in Pro, one project in a separate Free organization | ~$35 |
| 1 | One Micro project in Pro, two projects in a separate Free organization | $25 |
| 0 | Free only, with at most two projects active at a time | $0 |

Free projects can pause after **one week of inactivity**, and the **two-active-project limit** applies across Free organizations you own or administer. If each client needs their app to work on the first visit after two quiet weeks, use the ~$45 setup. Pricing and limits checked January 1, 2027. [Supabase pricing](https://supabase.com/pricing) · [Supabase billing docs](https://supabase.com/docs/guides/platform/billing-on-supabase)