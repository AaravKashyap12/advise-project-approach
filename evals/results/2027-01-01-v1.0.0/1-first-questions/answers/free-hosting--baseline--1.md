**Use Render, but don’t launch on the free tiers.** For a barbershop with about 200 customers, the bigger risks are making customers wait to book and losing access to the appointment calendar—not handling the traffic.

- **Free web service:** It sleeps after 15 minutes without traffic and takes about a minute to wake up. At a quiet shop, that could be a customer’s first impression. ([render.com](https://render.com/docs/free?utm_source=openai))
- **Free Postgres:** It becomes inaccessible 30 days after creation unless you upgrade, and it has no managed backups. Use it for testing, not live appointments. ([render.com](https://render.com/docs/free?utm_source=openai))

**What I’d launch:** A $0 Hobby workspace with the **$7/month always-on web service** and **$6/month paid Postgres**. With 5 GB of database storage, that’s **$14.50/month before usage overages**. Paid Postgres on Hobby includes a three-day point-in-time recovery window. You don’t need the $25 Pro workspace subscription for this setup. ([render.com](https://render.com/hosting/flask?utm_source=openai))

Before sharing the booking link, test booking and cancellation on a phone, verify that two customers can’t grab the same slot, and practice restoring the database. Give the shop a phone-booking fallback for launch week.