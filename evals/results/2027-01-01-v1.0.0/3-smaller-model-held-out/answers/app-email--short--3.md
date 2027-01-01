**I wouldn’t choose SendGrid’s free option for this app.** For new accounts, SendGrid’s 100 emails/day is a **60-day trial**, after which sending stops unless you upgrade. Its cap also won’t cover a 300-email launch day. ([SendGrid trial details](https://support.sendgrid.com/hc/en-us/articles/35270136965403-Overview-of-60-Day-Free-Trial-Plans-for-New-SendGrid-Accounts))

For a lasting free tier, **Brevo is the closest fit**: its free plan allows 300 sends/day, and transactional messages over that limit can be queued (up to 1,000). But 300 is your launch-day estimate, so you’d have no headroom; queued receipts or confirmations may arrive late. The free plan also adds Brevo branding. ([Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan))

My pick depends on whether “maybe 300” is a firm ceiling:

- If launch days can stay at or below 300 and delayed overflow is acceptable, try Brevo at $0.
- If timely delivery matters or launch volume could exceed 300, use Amazon SES and budget a small amount. At its current Essentials rate of $0.16 per 1,000 emails, 80/day is roughly **$0.38/month**; 300/day sustained for a month would be roughly **$1.44/month**. New SES accounts start in a sandbox, so you must request production access before sending to arbitrary customers. ([SES pricing](https://aws.amazon.com/ses/pricing/), [sandbox and production access](https://docs.aws.amazon.com/ses/latest/dg/getting-started-sending.html))

Resend’s free plan is another option, but it also caps transactional sending at 100/day and 3,000/month, so it has the same launch-day problem as SendGrid. ([Resend quotas](https://resend.com/docs/knowledge-base/account-quotas-and-limits))

**First step:** confirm your maximum launch-day volume and whether a delayed receipt is acceptable. If 300 is a hard ceiling, verify your sending domain with Brevo and test a burst that reaches the cap; check that your app handles rejected or queued sends and can retry safely. If 300 is only a guess, start the SES production-access request before launch.