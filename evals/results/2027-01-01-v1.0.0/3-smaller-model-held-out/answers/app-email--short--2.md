**SendGrid’s free option won’t fit reliably.** Its current offer is a **60-day free trial** capped at 100 emails a day, not an ongoing free plan. Your usual 80/day fits under the cap, but a 300-email launch day won’t, and sending stops after the trial unless you upgrade. [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing) · [SendGrid trial docs](https://www.twilio.com/docs/sendgrid/ui/account-and-settings/upgrading-your-plan)

For a $0 option, **Resend Free has essentially the same volume ceiling**: 100/day and 3,000/month. It may cover your ordinary days if your monthly total stays under 3,000, but it won’t cover a 300-email day; quota failures return an error and aren’t queued for later automatically. [Resend pricing](https://resend.com/pricing) · [Resend quota docs](https://resend.com/docs/knowledge-base/account-quotas-and-limits)

For receipts and sign-up confirmations, I’d choose based on whether a launch-day interruption is acceptable:

- **If occasional launch emails can wait:** Resend Free is a reasonable $0 starting point. Queue and retry failed sends in your app, and keep an eye on the monthly total.
- **If launch-day emails must go out that day:** use a paid plan or pay-as-you-go provider. Amazon SES currently lists outbound email at **$0.16 per 1,000** on Essentials, so 2,400 emails in a 30-day month would be about **$0.38** for sending; AWS setup and any non-email charges are extra. [SES pricing](https://aws.amazon.com/ses/pricing/)
- **SendGrid:** fine if you want to trial it, but don’t plan around the free cap as your long-term service.

The first check is your **peak-day and monthly totals**, including receipts plus confirmations. If you really see 300 in one day, test what your app does when the provider rejects sends at its quota—especially whether it queues them and retries after reset. The cost estimate above is based on your stated 80/day for 30 days; launch-day frequency and AWS account costs weren’t specified.