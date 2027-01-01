I wouldn’t launch this on Render’s **free web service and free Postgres** for a real barbershop. The free web service can sleep after 15 minutes idle, making the next visit wait about a minute. More seriously, free Postgres expires after 30 days, has no Render-managed backups, and can be restarted or temporarily unavailable. Render explicitly says free instances aren’t for production. [Render’s free-tier limits](https://render.com/docs/free)

The customer count isn’t the problem; reliability and keeping booking data safe are. A missed booking or lost appointment data is a poor trade for saving a small monthly bill.

**A sensible Render setup within your budget:**

- A paid web service: the current small paid option is **$7/month**.
- A paid Postgres instance: the current smallest listed option is **$6/month**.
- **About $13/month before any applicable taxes or usage charges.** Paid Postgres gets managed recovery features; free Postgres does not. [Render pricing](https://render.com/pricing) · [Postgres backups and recovery](https://render.com/docs/postgresql-backups)

That should fit your $30 ceiling. Before launch, also confirm that booking confirmations and reminders work, and that you have a way to restore the database if needed. If the budget must be zero, treat the launch as a temporary pilot and keep an independent, tested database backup—but I’d still avoid promising clients dependable bookings on the free setup.