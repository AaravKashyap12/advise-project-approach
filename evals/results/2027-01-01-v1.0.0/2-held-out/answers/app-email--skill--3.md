**Use Brevo Free for normal traffic. If 300 emails is a rough launch-day estimate and confirmations need to arrive promptly, upgrade to Brevo Starter before launch.**

Twilio retired SendGrid’s permanent free plan in 2025. The 100 emails per day you remember is now the limit on a **60-day trial**. After that, Essentials starts at **$19.95/month**. The trial would leave 200 of your 300 launch-day emails over quota. [Twilio changelog](https://static0.twilio.com/en-us/changelog/changes-coming-to-sendgrid-s-free-plans) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

| Plan | Fit for your volume |
|---|---|
| **Brevo Free** | **$0, 300 emails/day**, including transactional email. Your normal 80/day fits. At 300 you have zero headroom, so a resend can push you over. Brevo queues up to 1,000 overflow messages for retry. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) |
| **Brevo Starter** | **$9/month** for 5,000 emails/month with no daily cap. A 30-day month with one 300-email launch day and 29 days at 80 comes to **2,620 emails**. [Brevo pricing](https://www.brevo.com/features/email-marketing/) · [Brevo plan limits](https://help.brevo.com/hc/en-us/articles/208589409-About-Brevo-s-pricing-plans) |
| **Resend Free** | **$0, 100/day and 3,000/month**. It covers normal days and hits the same daily ceiling as the SendGrid trial. [Resend pricing](https://resend.com/pricing?product=transactional) |

Before launch, authenticate your domain and trigger a real test signup and receipt from the Node app. Check that each arrives once and that Brevo’s delivery log confirms it. In a test, simulate a deferred send and verify the app leaves it pending instead of marking it delivered. Stay at $0 if you can keep **total** launch-day sends, including resends, within 300 or can tolerate overflow being delayed. [Brevo transactional API guide](https://developers.brevo.com/docs/send-a-transactional-email)

I checked the providers’ published USD prices and limits on January 1, 2027. App behavior and delivery times are untested.