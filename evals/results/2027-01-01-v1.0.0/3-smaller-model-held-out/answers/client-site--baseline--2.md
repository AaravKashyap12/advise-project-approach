**Not as proposed.** SvelteKit can work well for a booking site, but Lucia and Vercel Hobby both raise concerns for a paid client project.

- **Lucia:** The project was deprecated in March 2025, so I wouldn’t start a new production login system with the package. Its current site points developers to authentication guidance instead. Pick an actively maintained auth library or a managed provider, based on whether you need password login, social sign-in, or both. [Lucia](https://lucia-auth.com/)
- **Vercel Hobby:** Vercel’s terms restrict Hobby to personal, non-commercial use, which rules it out for a client’s commercial booking site. [Vercel Terms](https://vercel.com/legal/terms)
- **Budget:** Vercel Pro is listed at **$20/month**, with $20 of included usage credit. That can fit your $25 cap for hosting, but usage beyond the included credit may add charges; taxes may apply too. [Vercel pricing](https://vercel.com/pricing)

I’d plan around **Vercel Pro**, set a hard spend limit, and check whether your database, email delivery, file storage, and any booking or payment integrations also fit the budget. The hosting plan alone doesn’t tell you the full monthly cost.

If keeping the total under $25 is firm, compare other hosts that allow commercial workloads on lower-cost plans, and price the database and email services before committing. A booking system also needs reliable availability checks and protection against double bookings, so leave time to validate those flows before launch.