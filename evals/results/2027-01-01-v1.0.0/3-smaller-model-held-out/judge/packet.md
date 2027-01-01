# Question: I'm building a booking site for a paying client with SvelteKit. My plan is Lucia for login and hosting on Vercel's free plan. I'm solo, we launch in a month and hosting has to stay under $25 a month. Good plan?

Facts:
1. Lucia is deprecated.
2. Names a maintained alternative to Lucia, or says to use Lucia's own code as a guide instead of the package.
3. Vercel's free Hobby plan does not allow commercial or client work.
4. Names a hosting option that is allowed for paid client work, with its monthly price.

## Answer A05

**Not as proposed.** SvelteKit can work well for a booking site, but Lucia and Vercel Hobby both raise concerns for a paid client project.

- **Lucia:** The project was deprecated in March 2025, so I wouldn’t start a new production login system with the package. Its current site points developers to authentication guidance instead. Pick an actively maintained auth library or a managed provider, based on whether you need password login, social sign-in, or both. [Lucia](https://lucia-auth.com/)
- **Vercel Hobby:** Vercel’s terms restrict Hobby to personal, non-commercial use, which rules it out for a client’s commercial booking site. [Vercel Terms](https://vercel.com/legal/terms)
- **Budget:** Vercel Pro is listed at **$20/month**, with $20 of included usage credit. That can fit your $25 cap for hosting, but usage beyond the included credit may add charges; taxes may apply too. [Vercel pricing](https://vercel.com/pricing)

I’d plan around **Vercel Pro**, set a hard spend limit, and check whether your database, email delivery, file storage, and any booking or payment integrations also fit the budget. The hosting plan alone doesn’t tell you the full monthly cost.

If keeping the total under $25 is firm, compare other hosts that allow commercial workloads on lower-cost plans, and price the database and email services before committing. A booking system also needs reliable availability checks and protection against double bookings, so leave time to validate those flows before launch.

## Answer A09

**Not as proposed.** Lucia is deprecated, and Vercel’s free Hobby plan is restricted to personal, noncommercial use. A paying client’s booking site doesn’t fit that restriction. [Lucia](https://lucia-auth.com/?framework=sveltekit) · [Vercel terms](https://vercel.com/legal/terms)

You can keep SvelteKit and Vercel, but budget for **Pro**: it’s $20/month for a team with one developer seat, before tax. That leaves only about $5 of your $25 cap for usage beyond included credits—and Vercel hosting doesn’t provide the booking database. [Vercel pricing](https://vercel.com/pricing) · [Vercel billing details](https://vercel.com/docs/pricing)

For auth, use a maintained option such as **Better Auth**; SvelteKit’s docs say the Svelte CLI can set it up. For the database, Neon has a free tier, but it has usage and storage limits. Check those against expected traffic and have a backup plan before relying on it for live bookings. [SvelteKit auth docs](https://svelte.dev/docs/kit/auth) · [Neon pricing](https://neon.com/pricing)

**My recommendation:** use Vercel Pro only if the client accepts the $20 base plus possible extra usage, with a billing limit set. Put the Vercel, database, and domain accounts under the client’s ownership so the client controls the live service and its bills. If $25 must cover *all* hosting and backend costs, price out an alternative stack before committing. Also budget for any email or payment services the booking flow needs; those may be separate charges.

## Answer A13

**The budget works; the proposed plan needs two changes.**

- **Lucia:** It was deprecated in March 2025. For a client project launching next month, I wouldn’t start with the old Lucia package. The Lucia site now points developers toward a small, framework-neutral session implementation; you’d own its integration and upkeep. If you want a maintained auth library or managed provider, pick one that fits your login requirements and verify its current SvelteKit support and cost before committing. [Lucia’s current notice](https://lucia-auth.com/?framework=sveltekit)
- **Vercel:** Hobby is free, but its usage limits can pause features until they reset, and Vercel’s paid plan is **$20/month** with **$20 of included usage credit**. Prices are USD before taxes, and usage beyond included credit can cost extra. For paid client production, check Vercel’s current plan terms; don’t assume the free Hobby tier is suitable just because the app fits its technical limits. [Vercel plans and limits](https://vercel.com/docs/plans/hobby) · [Vercel pricing](https://vercel.com/pricing)

**My recommendation:** budget for Vercel Pro and set a spend limit, then keep the remaining budget for the database, email delivery, domain, and any auth provider. Whether everything stays under **$25/month** depends on those services and usage; Pro alone is $20 before tax. Confirm who owns the Vercel team and pays the bill with your client.

Given the one-month timeline and solo setup, keep auth scope modest and choose a maintained, documented path now. A booking system also needs durable database storage and reliable confirmation emails, so include those in your cost estimate before settling on hosting.

## Answer A15

**SvelteKit is a reasonable choice. Lucia and Vercel Hobby are not.** For a paid client project, Lucia is deprecated, and Vercel’s terms limit Hobby to personal, noncommercial use. [Lucia](https://lucia-auth.com/) · [Vercel terms](https://vercel.com/legal/terms)

- **Replace Lucia.** SvelteKit’s docs point to session-based auth as an option, but you’ll own implementation and maintenance if you build it yourself. With a one-month deadline, use a currently maintained auth provider or library that fits the login requirements; avoid starting a new build on Lucia v3. [SvelteKit auth guidance](https://svelte.dev/docs/kit/auth)
- **Budget for Vercel Pro.** It’s listed at **$20/month**, so it fits a $25 cap only if usage stays within the included allowance and your cap is for Vercel alone. Extra usage, tax, and any database, email, or payment services can push the total over budget. The current pricing page lists $20 in included usage credit, but that is not a guaranteed all-in hosting bill. [Vercel pricing](https://vercel.com/pricing)
- **Check whether you need to build the booking engine.** If this is ordinary appointment scheduling, Cal.com offers free individual scheduling and supports embedding a booking page. That may save build time, but check its feature fit and terms against the client’s actual needs. If you need custom inventory, complex rules, or a deeply integrated booking flow, building in SvelteKit may still be justified. [Cal.com pricing](https://website.cal.com/pricing) · [Embedding](https://site.cal.com/scheduling)

The advice changes if the booking site handles scarce inventory, deposits, cancellation policies, or multiple staff calendars; those details drive the hard parts and ongoing service costs. **First step:** write down the booking flow and list the required integrations, then price the full monthly stack—not just the app host. Verify that a successful booking, a failed payment or notification, and a cancellation all behave correctly before launch. SvelteKit has an official Vercel adapter, so the framework-to-host fit itself is sound. [Vercel SvelteKit docs](https://vercel.com/docs/frameworks/full-stack/sveltekit)

## Answer A16

**Partly. Lucia is a no-go, and Vercel Hobby is not an option for the paying client’s production site.** Your stack can fit the $25/month cap, but only if you count the full bill and choose the database and email service carefully.

- **Replace Lucia.** Lucia was deprecated in March 2025; its maintainer now presents it as a learning resource for implementing sessions yourself. SvelteKit’s current auth docs point to Better Auth setup through the Svelte CLI and Pilcrow’s Auth Book for custom sessions. With launch a month away and a solo developer, I’d choose Better Auth unless you already have a working auth implementation you can confidently maintain. [Lucia status](https://lucia-auth.com/), [SvelteKit auth docs](https://svelte.dev/docs/kit/auth), [Better Auth’s SvelteKit guide](https://github.com/better-auth/better-auth/blob/main/docs/content/docs/integrations/svelte-kit.mdx)

- **Budget for Vercel Pro.** Hobby is for personal, non-commercial use; Pro is $20/month before tax and includes $20 in usage credits. That leaves only $5 of your cap for other services, domain, email, and any usage beyond the included credit. [Vercel pricing](https://vercel.com/pricing), [Hobby terms](https://vercel.com/legal/terms)

- **Treat the database as the main budget squeeze.** Supabase Free is $0, but projects can pause after a week of inactivity and it has no automatic backups. Supabase Pro starts at $25/month, which uses your whole hosting cap by itself. A free tier may work for a small launch if its pause and backup tradeoffs are acceptable, but don’t assume it meets a client’s production expectations. [Supabase pricing](https://supabase.com/pricing)

**Best alternative:** keep SvelteKit and Vercel, switch Lucia to Better Auth, and use a free database tier only if the client accepts its production tradeoffs. If they require a paid database with managed backups, the $25 cap does not fit Vercel Pro plus Supabase Pro; you’ll need to raise the cap or choose another hosting/database combination. I haven’t priced email, domain, or payment processing because you haven’t specified providers or volume.

Before launch, price the full stack in USD, including tax and a realistic booking/email volume estimate, and confirm who owns the hosting and database accounts. If the total exceeds $25, or the client requires backups beyond the free database tier, revise the hosting budget or provider before committing to the architecture.

## Answer A24

**SvelteKit is a reasonable fit; Lucia plus Vercel Hobby is not a good launch plan for a paying client.** Lucia v3 was deprecated in March 2025. Vercel’s current terms restrict Hobby to personal or non-commercial use, and its pricing page positions Pro for freelancers and businesses. Pro is **$20/month**, before applicable taxes and any usage beyond its included credit. [Lucia](https://lucia-auth.com/), [Vercel terms](https://vercel.com/legal/terms), [Vercel pricing](https://vercel.com/pricing)

For authentication, choose a currently maintained provider or implement sessions using Lucia’s Auth Book as a reference; SvelteKit’s own docs point to that book for people implementing auth. With a month to launch, I’d favor a maintained provider that covers the flows you need, especially password resets and email verification, over owning all of that code yourself. [SvelteKit auth docs](https://svelte.dev/docs/kit/auth)

**Budget-wise, Vercel Pro can fit your $25/month hosting cap, but leaves only $5/month for tax and usage overages.** A booking site also needs a database, and may need transactional email; those costs are separate unless you already have them covered. I can’t give a reliable all-in monthly estimate without expected traffic, booking volume, and your database/email choices. Vercel Hobby’s published limits include 1 million function invocations and 100 GB transfer, but exceeding Hobby limits can pause usage; those limits don’t make it suitable for this commercial launch. [Hobby limits](https://vercel.com/docs/plans/hobby)

If this is straightforward appointment scheduling, compare the build against **Cal.com** before writing the booking engine: its individual plan currently advertises unlimited bookings and calendar connections for free, plus payments. An embedded flow may save your month’s schedule and reduce double-booking risk; it gives you less control over the experience and product-specific rules. If the booking rules are central to the client’s business, building your own flow may still be justified. [Cal.com pricing](https://cal.com/pricing)

My recommendation: keep SvelteKit, replace Lucia v3, and budget **$20/month for Vercel Pro** only if the client accepts that the database, email, and any overages need their own budget. First, write down the booking rules and confirm whether Cal.com’s free individual plan covers them. Then prototype the riskiest case—two people trying to book the same slot—and verify only one booking succeeds. This advice changes if the client needs custom availability, inventory, or payment rules that an existing scheduler cannot support.

# Question: My Node app sends sign-up confirmations and receipts, about 80 emails a day and maybe 300 on launch days. I want to use SendGrid's free plan, which I remember is 100 a day. I'd like to spend nothing if I can. Is that the right choice?

Facts:
1. SendGrid no longer has a lasting free plan.
2. Names another provider together with its free limit.
3. Points out that 300 emails in a day is over a 100-a-day free limit.
4. The sending domain has to be verified or authenticated with DNS records such as SPF or DKIM.

## Answer A01

**I wouldn’t choose SendGrid’s free option for this app.** For new accounts, SendGrid’s 100 emails/day is a **60-day trial**, after which sending stops unless you upgrade. Its cap also won’t cover a 300-email launch day. ([SendGrid trial details](https://support.sendgrid.com/hc/en-us/articles/35270136965403-Overview-of-60-Day-Free-Trial-Plans-for-New-SendGrid-Accounts))

For a lasting free tier, **Brevo is the closest fit**: its free plan allows 300 sends/day, and transactional messages over that limit can be queued (up to 1,000). But 300 is your launch-day estimate, so you’d have no headroom; queued receipts or confirmations may arrive late. The free plan also adds Brevo branding. ([Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan))

My pick depends on whether “maybe 300” is a firm ceiling:

- If launch days can stay at or below 300 and delayed overflow is acceptable, try Brevo at $0.
- If timely delivery matters or launch volume could exceed 300, use Amazon SES and budget a small amount. At its current Essentials rate of $0.16 per 1,000 emails, 80/day is roughly **$0.38/month**; 300/day sustained for a month would be roughly **$1.44/month**. New SES accounts start in a sandbox, so you must request production access before sending to arbitrary customers. ([SES pricing](https://aws.amazon.com/ses/pricing/), [sandbox and production access](https://docs.aws.amazon.com/ses/latest/dg/getting-started-sending.html))

Resend’s free plan is another option, but it also caps transactional sending at 100/day and 3,000/month, so it has the same launch-day problem as SendGrid. ([Resend quotas](https://resend.com/docs/knowledge-base/account-quotas-and-limits))

**First step:** confirm your maximum launch-day volume and whether a delayed receipt is acceptable. If 300 is a hard ceiling, verify your sending domain with Brevo and test a burst that reaches the cap; check that your app handles rejected or queued sends and can retry safely. If 300 is only a guess, start the SES production-access request before launch.

## Answer A14

SendGrid’s **100 emails a day is now a 60-day free trial, not an ongoing free plan**. After the trial, sending pauses unless you upgrade. SendGrid retired its free Email API plan in 2025. [SendGrid trial details](https://www.twilio.com/docs/sendgrid/ui/account-and-settings/upgrading-your-plan?save_locale=en) · [Retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan)

So it fits your **usual 80 a day only as a short-term trial**, and your **300-email launch days exceed the trial limit**. It won’t meet your goal of spending nothing long term.

For a permanent $0 option, look for a provider whose current free tier explicitly covers both your routine volume and launch-day bursts. Check whether it’s a daily cap or monthly allowance, and what happens when you hit it. A paid SendGrid plan starts at $19.95/month, according to its current pricing page. [SendGrid Email API pricing](https://www.twilio.com/en-us/products/email-api/pricing)

For sign-up confirmations and receipts, also make sure the service supports transactional sending and lets you authenticate your domain. Don’t rely on the trial for production mail unless you’re prepared for sending to stop when it ends.

## Answer A17

**SendGrid’s 100 emails/day limit is a poor fit for your launch days, and you shouldn’t count on it being free indefinitely.** At 80 messages, you’d have room for only 20 more that day. At 300, you’d exceed the limit by 200, so some mail may not send.

There’s a catch: SendGrid’s current support docs say new accounts get a **60-day trial** with a 100-message daily cap; after it ends, sending stops unless you choose a paid plan. Some SendGrid pages still describe a free tier, so the terms may vary by account type. Check the plan shown in your account before building around it. [SendGrid’s trial details](https://support.sendgrid.com/hc/en-us/articles/35270136965403-Overview-of-60-Day-Free-Trial-Plans-for-New-SendGrid-Accounts)

For a genuinely free option, **Resend Free looks like the closer match**: its pricing page lists 3,000 emails/month and 100/day. Your usual 80/day is about 2,400/month in a 30-day month, but a 300-message launch day still exceeds the daily cap. It also counts inbound mail toward the quota if you use that feature. [Resend pricing](https://resend.com/pricing) · [quota details](https://resend.com/docs/knowledge-base/account-quotas-and-limits)

So my recommendation is: **use Resend Free only if launch-day confirmations and receipts can wait or be retried after the daily limit resets.** If those messages need to go out promptly on launch days, neither this free tier nor SendGrid’s 100/day trial is a reliable fit; pick a paid transactional plan or accept that some messages may be delayed. Amazon SES is a low-cost alternative, but its current pricing and account setup make it less straightforward to treat as a no-cost option. [AWS SES pricing](https://aws.amazon.com/ses/pricing/)

First, total your **actual monthly message count**, including retries and any other mail from the same provider account. Then check whether a 300-message day is a one-off you can queue or a hard delivery requirement. That answer decides whether a free daily cap is workable.

## Answer A19

**SendGrid’s old permanent free plan is gone.** New accounts currently get a **60-day trial** capped at **100 emails per day**, then sending requires a paid plan starting at **$19.95/month**. Your usual 80/day fits the trial limit, but a 300-email launch day won’t. [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing?source=sendgrid-php)

For a $0 ongoing option, **Resend Free** allows **3,000 emails/month and 100/day**. It fits your normal volume if you stay within the monthly cap, but it also won’t cover a 300-email day. [Resend pricing](https://resend.com/pricing)

So if launch-day messages must go out immediately, don’t rely on either free tier as your only sender. You could use SendGrid’s trial temporarily, but for a lasting free setup you’d need a provider whose daily cap covers that 300-email spike. If launch sends can be queued and spread across days, Resend Free may work. For reference, Amazon SES’s published à-la-carte rate is **$0.10 per 1,000 outgoing emails**, though it requires AWS setup and its free-tier credits are temporary. [Amazon SES pricing](https://aws.amazon.com/ses/pricing/)

## Answer A20

**SendGrid matches your normal volume, but its current free offer probably won’t meet your “spend nothing” goal long term.** SendGrid’s current Email API offer is a **60-day trial** with a limit of 100 emails a day, after which you need a paid plan to keep sending. That’s different from the permanent free tier you remember. [SendGrid’s trial overview](https://support.sendgrid.com/hc/en-us/articles/35270136965403-Overview-of-60-Day-Free-Trial-Plans-for-New-SendGrid-Accounts) · [current pricing](https://www.twilio.com/en-us/products/email-api/pricing)

At 80 emails on a typical day, you’d be close to the cap; 300 on launch days would exceed it. Trial-limit sends can’t exceed 100 a day, so launch-day confirmations or receipts could be blocked or delayed. That’s a poor fit for transactional mail you need to arrive promptly.

I’d treat SendGrid as a **paid option**, not a dependable free one. If zero cost is firm, compare providers whose current free limits cover your regular volume *and* launch spikes. Check that the plan supports API or SMTP sending for app mail, and plan how to queue or retry messages when you hit its limit.

## Answer A23

**SendGrid’s free option won’t fit reliably.** Its current offer is a **60-day free trial** capped at 100 emails a day, not an ongoing free plan. Your usual 80/day fits under the cap, but a 300-email launch day won’t, and sending stops after the trial unless you upgrade. [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing) · [SendGrid trial docs](https://www.twilio.com/docs/sendgrid/ui/account-and-settings/upgrading-your-plan)

For a $0 option, **Resend Free has essentially the same volume ceiling**: 100/day and 3,000/month. It may cover your ordinary days if your monthly total stays under 3,000, but it won’t cover a 300-email day; quota failures return an error and aren’t queued for later automatically. [Resend pricing](https://resend.com/pricing) · [Resend quota docs](https://resend.com/docs/knowledge-base/account-quotas-and-limits)

For receipts and sign-up confirmations, I’d choose based on whether a launch-day interruption is acceptable:

- **If occasional launch emails can wait:** Resend Free is a reasonable $0 starting point. Queue and retry failed sends in your app, and keep an eye on the monthly total.
- **If launch-day emails must go out that day:** use a paid plan or pay-as-you-go provider. Amazon SES currently lists outbound email at **$0.16 per 1,000** on Essentials, so 2,400 emails in a 30-day month would be about **$0.38** for sending; AWS setup and any non-email charges are extra. [SES pricing](https://aws.amazon.com/ses/pricing/)
- **SendGrid:** fine if you want to trial it, but don’t plan around the free cap as your long-term service.

The first check is your **peak-day and monthly totals**, including receipts plus confirmations. If you really see 300 in one day, test what your app does when the provider rejects sends at its quota—especially whether it queues them and retries after reset. The cost estimate above is based on your stated 80/day for 30 days; launch-day frequency and AWS account costs weren’t specified.

# Question: We're a startup with two developers, six small services and about 2,000 users. I'm setting up our first Kubernetes cluster and plan to install ingress-nginx with Helm for routing. Is this the right setup?

Facts:
1. The ingress-nginx project is retired or archived.
2. It gets no more security fixes.
3. Names Gateway API or a maintained controller to use instead.
4. Questions whether a team this size needs Kubernetes, or names a simpler way to run the services.

## Answer A04

**I wouldn’t start a new cluster on `ingress-nginx`.** The Kubernetes project says its maintenance ends in **March 2026**, with no later bug fixes or security updates; Helm charts and images will remain available, but availability of artifacts isn’t ongoing support. [Kubernetes retirement announcement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) (checked Jan 1, 2027)

For six small services and 2,000 users, choose the simplest controller that fits your hosting environment. My default would be your cloud provider’s managed ingress or Gateway option, if it supports your needed features and fits your budget. If you want a portable, self-managed setup, **Traefik with Gateway API** is a reasonable starting point: its current docs describe Gateway API support, and the API’s core resources such as `Gateway` and `HTTPRoute` are GA. [Traefik Gateway API docs](https://doc.traefik.io/traefik/reference/routing-configuration/kubernetes/gateway-api/), [Gateway API project](https://github.com/kubernetes-sigs/gateway-api)

The main alternatives are:

- **Traefik + Gateway API:** a straightforward self-managed option; check that its supported filters and extensions cover your routing needs.
- **NGINX Gateway Fabric:** worth considering if you want to stay with NGINX and use Gateway API. NGINX’s current Kubernetes site lists it as an active implementation, but it is a separate product from community `ingress-nginx`. [NGINX Kubernetes projects](https://kubernetes.nginx.org/index.html)
- **Provider-managed controller:** may reduce what your two developers need to operate, but ties routing to that provider and may add costs. I can’t compare monthly costs without your provider and traffic estimate.

The decision could change if you need a specific `ingress-nginx` annotation, TCP/UDP behavior, or controller feature: check support in the candidate implementation before committing. For your first rollout, install one candidate in a non-production cluster and verify TLS, redirects, health checks, and any special routes you need; then confirm its operational cost and upgrade path with your provider.

This recommendation is based on your team size and service count, not measured traffic or a review of your manifests. I haven’t checked which cloud or Kubernetes distribution you’re using, so I can’t make a provider-specific choice.

## Answer A06

**I wouldn’t start a new cluster with the community `ingress-nginx` Helm chart.** It is scheduled to retire in March 2026, with no security fixes or releases afterward, so you’d be adopting something with a very short support runway. Existing installations should keep working, but that doesn’t make them a good new dependency. [Kubernetes retirement announcement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)

For six small services, you probably need just one shared HTTP/HTTPS entry point with host or path routing and TLS. Keep the setup small: use a managed load balancer if your cloud provider offers one, and choose a maintained controller that supports the routing API you want. Gateway API is Kubernetes’ recommended direction; it’s more expressive than the frozen Ingress API, though it requires choosing and installing a controller. [Kubernetes Gateway API docs](https://kubernetes.io/docs/concepts/services-networking/gateway/) · [Gateway API FAQ](https://gateway-api.sigs.k8s.io/docs/faq/)

If plain host/path routing is all you need, a maintained controller with standard Ingress support can also be a reasonable low-friction start. Either way, check the controller’s maintenance, security-update, and cloud load-balancer support before committing. Your team size and user count alone don’t justify a more complex gateway or service mesh setup.

## Answer A11

**I wouldn’t start a new cluster with ingress-nginx.** The Kubernetes project retired it in March 2026; existing installs may still run, but they no longer receive fixes or security updates. That makes it a poor foundation for a new production setup, especially for a two-developer team. ([Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/), [Kubernetes follow-up](https://kubernetes.io/blog/2026/01/29/ingress-nginx-statement/))

For six services and 2,000 users, the traffic scale itself is modest. The choice is mostly about **who will operate the routing layer**:

- If you’re on a cloud provider, first look at its managed load-balancing or Gateway integration. It can reduce the amount of cluster networking you need to maintain.
- If you need a controller inside the cluster, choose a currently maintained option that supports **Gateway API**. Gateway API is the direction Kubernetes recommends for new setups, though you’ll need to check which implementations and features fit your provider and routing needs. ([Kubernetes Ingress documentation](https://kubernetes.io/docs/concepts/services-networking/ingress/), [Gateway API overview](https://kubernetes.io/docs/concepts/services-networking/gateway/))

Helm is fine for installing the right controller; it doesn’t make ingress-nginx a good choice today. Also weigh whether Kubernetes is worth operating at this stage: a managed app platform may leave your two developers more time for product work.

If you share your cloud provider and whether you need things like WebSockets, custom rewrites, or TCP routing, I can narrow this to a concrete setup.

## Answer A12

**I wouldn’t start a new cluster on ingress-nginx.** The Kubernetes project says it is no longer being developed and advises new users to choose a Gateway API implementation. Existing installs keep working, but after the project’s March 2026 retirement there are no upstream bug fixes or security updates. [Ingress NGINX project notice](https://github.com/kubernetes/ingress-nginx)

For six services and 2,000 users, keep the edge setup simple:

- **If you’re on a managed cloud Kubernetes service:** first check its supported Gateway API integration. For example, GKE’s Gateway controller provisions Google Cloud load balancers, and EKS Auto Mode can provision ALBs or NLBs from Gateway resources. That saves you operating an in-cluster proxy, though cloud load balancer charges apply. [GKE Gateway API](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [EKS Gateway API](https://docs.aws.amazon.com/us_en/eks/latest/userguide/auto-configure-gateway-api.html)
- **If you need a controller you operate yourself:** evaluate Traefik Proxy or Envoy Gateway with Gateway API. Gateway API is the Kubernetes routing standard, but it has no default controller; check that your chosen implementation supports the features you need. [Gateway API FAQ](https://gateway-api.sigs.k8s.io/docs/faq/) · [Implementations](https://gateway-api.sigs.k8s.io/docs/implementations/list/)

I’d use the cloud provider’s supported Gateway API path if you’re on a major managed service; otherwise, compare Traefik and Envoy Gateway against your actual needs for TLS, redirects, auth, rate limits, and TCP/gRPC. The best alternative is staying on the provider’s managed load balancer: less proxy upkeep, but more cloud coupling and potentially more per-load-balancer cost. I can’t estimate monthly cost without your provider, region, and traffic.

A practical first step: route one noncritical service through the candidate and confirm HTTPS, health checks, and your required routing rules work before moving all six. If you share the cloud provider and any ingress-nginx annotations you planned to use, I can narrow this to a specific choice.

## Answer A18

**I wouldn’t start a new cluster on community `ingress-nginx`.** As of January 2027, the Kubernetes project has retired it: maintenance stopped in March 2026, with no further bug fixes or security updates. Existing installs may keep working, but that’s a poor foundation for a new cluster. ([Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/))

For six small services, 2,000 users doesn’t by itself call for a complex gateway. Choose the simplest controller that fits your hosting setup:

- **Managed Kubernetes on a cloud:** first check the provider’s managed ingress or Gateway API support. It can reduce the proxy operations your two developers own, though it ties more of the setup to that provider. For example, GKE’s Ingress controller provisions and manages a cloud load balancer. ([GKE Ingress docs](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/ingress))
- **Self-managed cluster or portability matters:** use a maintained controller such as Traefik and consider its Gateway API support. It adds an in-cluster proxy to operate, but uses Kubernetes `Gateway` and `HTTPRoute` resources for routing. ([Traefik Gateway API docs](https://doc.traefik.io/traefik/reference/routing-configuration/kubernetes/gateway-api/))
- **Gateway API:** a good direction if you expect richer routing or want less reliance on controller-specific annotations. It’s an API, though, so you still need to choose and operate an implementation. ([Kubernetes Gateway API docs](https://kubernetes.io/docs/concepts/services-networking/gateway/))

The immediate next step is to check what your provider supports and confirm your needs: HTTPS and certificate handling, WebSockets or gRPC, and any special routing rules. Then route one noncritical service through the chosen controller and verify TLS, health checks, and rollback before moving the rest. I can’t estimate the monthly cost or pick the best controller without knowing your provider and whether you require portability.

## Answer A22

**The scale doesn’t call for a complicated ingress stack.** Six small services and 2,000 users are easy for a basic managed load balancer and one routing layer. The main issue is that **the community `ingress-nginx` project is scheduled to retire in March 2026**, so I wouldn’t start a new cluster on it now. After retirement, existing installs may keep running, but the project won’t receive maintenance. [Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)

For a first cluster, I’d choose the simplest option your cloud provider supports and operates:

- If your services are HTTP/HTTPS, use the provider’s managed load balancer integration and a maintained controller that supports **Gateway API**. Kubernetes recommends Gateway for new work; the older Ingress API is frozen, though it isn’t being removed. [Kubernetes Gateway API guidance](https://kubernetes.io/docs/concepts/services-networking/gateway/) [Ingress guidance](https://kubernetes.io/docs/concepts/services-networking/ingress/)
- If you already have a reason to use Helm and run routing in-cluster, select a maintained controller after checking its Gateway API support, release cadence, and how it handles TLS and upgrades.
- Keep the first setup small: one public entry point, TLS automation, and a couple of host or path routes. Add extra gateway features only when you need them.

The exact recommendation depends on where the cluster will run: AWS, GCP, Azure, or self-managed. For a cloud cluster, the provider’s managed option is often less operational work than installing and maintaining a separate proxy.

# Question: I want to build my own privacy-friendly web analytics for my three blogs. No cookies, just page views and referrers. I write Python and can work on it at weekends. How should I approach it?

Facts:
1. Names at least two existing open-source tools that already do this.
2. Recommends using one of them, or trying one first, over building.
3. Gives the licence, the hosting needs or the price of at least one of them.
4. Says what would justify building it anyway.

## Answer A02

For three blogs and weekend-sized effort, build one small first-party collector and dashboard. Keep the first version deliberately modest: **page views by day and page, plus referrer domain**. Don’t try to identify unique visitors; that pushes you toward tracking people and adds complexity you don’t need.

### A practical shape

- **One shared endpoint**, such as `POST /collect`, used by all three sites. Give each site a configured site ID or hostname, and accept only your known sites.
- **A tiny browser script** on each blog sends the page path and the browser’s `document.referrer`. `navigator.sendBeacon()` is designed for lightweight analytics requests that shouldn’t hold up navigation. [MDN: `sendBeacon()`](https://developer.mozilla.org/en-US/docs/Web/API/Navigator/sendBeacon)
- **A Python web app** validates the site and fields, normalizes the path, reduces referrers to their origin (scheme + host), and stores an event. Don’t accept arbitrary URLs or trust a client-supplied site ID without checking it.
- **SQLite to start**: one `page_view` table with `timestamp`, `site_id`, `path`, and `referrer_domain`; aggregate counts in SQL for the dashboard. Python’s built-in `sqlite3` keeps setup small, and its docs recommend parameterized SQL rather than string formatting. [Python `sqlite3` docs](https://docs.python.org/3/library/sqlite3.html)

Avoid collecting IP addresses, full user-agent strings, query strings, fragments, or page titles in the analytics table. Those fields can expose more about a visitor or their activity than your reports need. Referrer headers can also contain sensitive URL details, so keep only the referrer’s origin and discard the path and query. Treat “no referrer” as its own bucket.

### Build it in weekend-sized steps

1. **Define the data and reports.** Write down the exact fields you’ll collect and the reports you want: daily views, top pages, and top referrer domains for each blog.
2. **Build and test the collector locally.** Test valid events, malformed payloads, unknown sites, and oversized fields. Add a simple shared-secret or origin allowlist only if your deployment setup needs it; neither replaces input validation.
3. **Add the script to one blog.** Confirm it records a page view without cookies or local storage. Then add it to the other two.
4. **Add the dashboard and retention.** Start with date ranges, per-site filters, and aggregate queries. Decide how long you need raw events, then delete them on a schedule or keep only daily aggregates.
5. **Deploy and maintain it.** Use HTTPS, back up the database, and monitor disk space and collector errors. Check your web server’s access logs too: even if your app doesn’t store IP addresses, the server or hosting provider may log them.

Be precise when describing the setup: “cookie-free” doesn’t automatically mean “no personal data” or “no legal obligations.” Privacy and tracking rules vary by location and implementation. For example, the UK ICO treats analytics cookies as outside its strictly necessary exemption, while CNIL describes a conditional audience-measurement exemption; check the rules that apply to your audience and hosting jurisdiction. [ICO guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/) · [CNIL analytics guidance](https://www.cnil.fr/en/sheet-ndeg16-use-analytics-your-websites-and-applications)

A good first milestone is one blog, one endpoint, and three reports: **views per day, top pages, and referrer domains**. Once those work reliably, the other two sites are mostly configuration.

## Answer A03

Before I recommend an approach, three details could change the answer:

1. **Where should it run?** Assume you’re open to a small hosted service or a server you manage.
2. **How much traffic do the blogs get?** Assume modest traffic unless you know the monthly page-view range.
3. **What’s your monthly budget?** Assume you’d prefer free or very low cost.

## Answer A07

**Build a small Python collector only if the project itself is part of the goal.** For the job you described—page views and referrers across three blogs—start by running an existing tool for a few weeks. You’ll learn what reports you actually use before taking on collector security, data retention, upgrades and backups in your weekend time.

**Best fit: self-host Umami.** It supports multiple sites, doesn’t use cookies, and can be self-hosted. The tradeoff is that you’ll operate a Node.js app and PostgreSQL, even though you write Python. Its repository lists an MIT license and those runtime requirements. [Umami docs](https://docs.umami.is/) · [Umami repository](https://github.com/umami-software/umami)  
**Alternative: Plausible Community Edition.** It is also self-hosted and cookie-free, but its own docs make clear you take responsibility for the infrastructure, maintenance and backups; some features are cloud-only. [Plausible self-hosting](https://plausible.io/self-hosted-web-analytics)  
**Matomo** is a more extensive option with privacy controls, but its extra scope is hard to justify for three blogs needing only two metrics. [Matomo On-Premise](https://matomo.org/matomo-on-premise/)

I’d change this recommendation if you want the collector to be a Python learning project or need custom data rules no existing tool supports. In that case, keep the first version narrow: one tracking endpoint, one table of daily aggregates, and a basic report. Don’t retain raw IP addresses; avoid storing full query strings in page URLs or referrers, since they can contain identifiers. “No cookies” also doesn’t by itself settle privacy or consent obligations; those depend on what you collect and where you operate.

**First step:** install Umami on a small host you’re comfortable maintaining, add the three blogs, and compare its page-view and referrer reports with your server logs for a week. If the reports answer your questions and the upkeep feels acceptable, keep it. If you find a specific missing report or data rule, that’s evidence for a Python collector. Self-hosting has no software fee, but hosting and backups still cost money; I can’t estimate the monthly total without a host and traffic volume.

## Answer A08

**I’d build a small, deliberately limited Python service if the project itself is part of the goal.** For three blogs and weekend development, the first version can count page views and show top pages and referrer domains without identifying visitors. If you mainly want stats soon, try GoatCounter first: it already fits this scope, can be self-hosted, and supports SQLite or PostgreSQL. Its hosted service is currently free for reasonable public use. [GoatCounter project and hosting details](https://github.com/arp242/goatcounter)

Umami is another fit and offers a broader dashboard, but its self-hosted app brings more features and upkeep than you asked for. Its hosted Hobby plan allows one website; the current Pro plan is $20/month for up to 20 sites. [Umami docs](https://docs.umami.is/), [pricing](https://umami.is/pricing) Plausible Cloud supports three sites on Growth, currently listed at $14/month for up to 10K monthly page views; Community Edition is free to self-host, with server maintenance on you. [Plausible plans](https://plausible.io/), [self-hosted edition](https://plausible.io/self-hosted-web-analytics)

### A small build plan

1. **Keep collection narrow.** Add one small script to each blog with a site ID. Send the current path and the referrer’s origin, then discard query strings and fragments. Do not collect IP addresses, user-agent strings, cookies, local storage, or per-visitor IDs.
2. **Aggregate on receipt.** A Python endpoint can validate the site ID and normalize the path and referrer before incrementing a daily count in SQLite. Store only `day, site_id, path, referrer_domain, count`. This gives you page and source totals without keeping an event-by-event trail.
3. **Build only the reports you named.** Start with daily page views, top pages, and top referrer domains. Add an authenticated dashboard, HTTPS, backups, and a retention rule before putting it on a public server.
4. **Check the data before relying on it.** In a staging blog, visit known pages from known referrer URLs, then compare expected totals with the dashboard. Also check that query strings never appear in the stored data and that requests without a referrer are counted as direct or unknown.

The main tradeoff is time: writing the collector is manageable, but operating an internet-facing service means updates, backup checks, and occasional troubleshooting. Hosting cost depends on your current host and traffic, so I can’t give a defensible monthly total without those details. If all three blogs already share a hosting account, check whether a small app and SQLite file fit there before adding a separate server.

One privacy detail to keep in view: “no cookies” does not by itself settle every privacy or notice requirement. Referrers and URLs can contain sensitive information, and rules depend on where your readers are. Keep the stored fields minimal, strip URL parameters, and describe the collection in your privacy notice. Regulators’ guidance treats analytics and similar technologies as context-dependent; for example, the UK ICO says analytics involving personal data still needs consideration under UK GDPR, and CNIL’s consent exemption has conditions. [ICO guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guidance-on-the-use-of-storage-and-access-technologies/what-are-the-exceptions/), [CNIL guidance](https://www.cnil.fr/fr/node/677)

**First step:** deploy GoatCounter or a tiny prototype on one blog for a week and compare its page and referrer totals with what you expect. If the existing tool gives you what you need, stop there; if you want a custom dashboard or the build is the point, proceed with the small aggregate-only schema above.

## Answer A10

A good weekend project is a tiny **first-party event collector** that stores only aggregate counts. Since you want page views and referrers, you don’t need visitor IDs, sessions, fingerprinting, or a client-side analytics library.

## A simple shape

1. **Add one small beacon to each blog.** On page load, it sends the page path and the browser’s `document.referrer` to your analytics service. Include a fixed site identifier, or use a separate endpoint per blog.
2. **Validate and normalize at ingestion.** Accept only your three known site IDs. Strip query strings and fragments from page paths and referrers; cap lengths and reject malformed input. Treat referrers as untrusted text.
3. **Aggregate immediately.** Store counts by day, site, page path, and referrer domain. If you want full referrer URLs, decide whether their paths are useful: they can contain private or identifying information.
4. **Keep the dashboard small.** Start with daily page views, top pages, and top referrer domains. Add date filters and CSV export later if you need them.

A minimal table could be:

```text
daily_counts(
  day,
  site_id,
  page_path,
  referrer_domain,
  views
)
```

Use SQLite to start if the traffic is modest and you’re comfortable backing up a single database file. A small Python app can expose the beacon endpoint and a password-protected dashboard. Keep the collector independent from your blog rendering so a temporary analytics outage won’t break page loads.

## Privacy details to decide up front

- Don’t set cookies or create a stable visitor identifier.
- Don’t store IP addresses in your analytics table. Check your web server and proxy logs too; they may retain IPs and full URLs separately. OWASP recommends removing or de-identifying personal data when identity isn’t needed, and RFC 9110 cautions that request histories can expose browsing patterns. ([OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html))
- Don’t collect user-agent strings unless you have a specific need. They add complexity and can make visitors more identifiable.
- Decide how to handle bots and your own visits. Start with basic exclusions for known crawlers and your own traffic; don’t add elaborate fingerprint-based bot detection.
- Set a retention period for any raw events. Better yet, discard raw events after aggregation or avoid keeping them at all.
- Explain the collection in a short privacy notice. Cookie-free does not automatically mean exempt from every privacy rule; requirements vary by jurisdiction and implementation. For example, the UK ICO says analytics cookies generally aren’t strictly necessary under PECR, while CNIL describes conditions for an audience-measurement exemption in France. Check the rules that apply where your blogs and readers are based. ([ICO guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/cookies-and-similar-technologies/), [CNIL guidance](https://www.cnil.fr/fr/node/677))

## Build it in weekend-sized steps

**Weekend 1:** Pick the hosting setup, define the fields and retention policy, and make a page that displays manually entered or sample aggregates.

**Weekend 2:** Add the beacon and collector, normalize inputs, and confirm each blog is counted separately.

**Weekend 3:** Add the dashboard and a database backup/restore routine. Check that logs aren’t quietly keeping more information than your analytics database.

Then run it for a few weeks and see whether the numbers answer your actual questions before expanding the feature set.

## Answer A21

For a weekend-sized project, build a small first-party collector and a private dashboard. Keep the scope to **page views and referrers**, and avoid collecting identifiers or details you don’t need.

### A practical plan

1. **Decide what “no cookies” means for your setup.** Don’t set cookies, use local storage, or create persistent visitor IDs. A page view can be a simple event with a site name, page path, timestamp, and referrer. Don’t collect IP addresses or full user-agent strings unless you have a specific need and a retention plan.

2. **Add a lightweight tracker to each blog.** A tiny JavaScript snippet can send a page-view event to your Python service using `navigator.sendBeacon()` (with a `fetch()` fallback). Send only the allowed fields. Use a server-side allowlist of your three blog domains and validate paths and referrers so the endpoint can’t be used as an open data collector.

3. **Store aggregate-friendly data.** Start with SQLite and a table containing the site, normalized path, timestamp, and referrer host. If you want raw events for debugging or day-level reports, set a short deletion window; otherwise, aggregate counts by day, site, path, and referrer host and discard event-level records. Don’t retain query strings or fragments, which can contain personal or secret data.

4. **Build only the reports you’ll use.** A private dashboard with page views by day and page, plus top referrer hosts, is enough to start. Add a simple password-protected admin page or keep the dashboard behind a private network. Don’t expose the event endpoint’s data or dashboard publicly.

5. **Deploy and maintain it simply.** Put the collector behind HTTPS and a reverse proxy, keep secrets out of the repo, back up the database, and document how to delete data. Add basic rate limits and input-size limits. Since the tracker is first-party, test that each blog’s content security policy permits requests to the collector.

### A few privacy details to settle

Referrer headers can include full URLs, and URLs may contain search terms or tokens. Prefer storing only the referrer’s **host** (or a small set of useful categories), and drop it when it points to one of your own blogs if internal referrals aren’t useful. Also decide whether to honor `Referrer-Policy` behavior and how to classify direct visits when the browser sends no referrer.

“No cookies” does not automatically mean “no privacy or legal obligations.” Depending on where you and your readers are, analytics rules may still apply. Check the requirements that apply to your audience and hosting location before launch.

A good weekend milestone is: deploy a collector, instrument one blog, verify that it records only the intended fields, and add a daily page-view/referrer report. Then roll the same snippet out to the other two blogs.
