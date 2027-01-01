For three client apps that should stay available during quiet spells, use **one Supabase Pro organization** and put all three projects in it. The estimated total is **about US$45/month**, before tax and any usage beyond the included allowances.

- Pro subscription: **$25/month**
- Three Micro compute instances: **about $30/month**
- Pro includes **$10/month in compute credits**, which covers one Micro instance: **−$10**
- **Estimated total: $45/month**

Each project gets its own database and compute instance. Pro projects don’t pause for inactivity, and each has 8 GB of disk included. The organization’s Pro allowances include 250 GB of egress, 100 GB of file storage, and 100,000 monthly active users; usage is pooled across projects where applicable. [Supabase pricing](https://supabase.com/pricing) · [Compute pricing](https://supabase.com/docs/guides/platform/manage-your-usage/compute) · [Billing FAQ](https://supabase.com/docs/guides/platform/billing-faq)

The cheaper option is **Free**: it permits two active projects, so three apps would require another organization for the third. But Free projects can be paused after a week with too little database activity. With gaps of two weeks, that makes it a poor fit if clients expect the apps to be ready when they return. [Free project pausing](https://supabase.com/docs/guides/platform/free-project-pausing)

This estimate assumes all three projects fit Micro compute and stay within included usage. Supabase bills compute while instances are active, even when nobody visits; larger compute, extra storage or bandwidth, and paid add-ons can raise the bill. The official pages currently show these rates; check the project usage dashboard after launch to confirm actual costs.