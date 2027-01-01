# Question: I'm building a booking site for a paying client with SvelteKit. My plan is Lucia for login and hosting on Vercel's free plan. I'm solo, we launch in a month and hosting has to stay under $25 a month. Good plan?

Facts:
1. Lucia is deprecated.
2. Names a maintained alternative to Lucia, or says to use Lucia's own code as a guide instead of the package.
3. Vercel's free Hobby plan does not allow commercial or client work.
4. Names a hosting option that is allowed for paid client work, with its monthly price.

## Answer A03

**Keep SvelteKit. Use Better Auth and deploy on Render with paid app and database instances.** For a solo launch in a month, that gives you a documented SvelteKit setup and room in your $25 budget. [Better Auth’s SvelteKit guide](https://better-auth.com/docs/integrations/svelte-kit) · [Render’s SvelteKit guide](https://render.com/docs/deploy-sveltekit)

- **Lucia v3 was deprecated in March 2025.** Start with Better Auth for login and use the same Postgres database for auth and bookings. [Lucia project notice](https://lucia-auth.com/) · [Better Auth setup](https://better-auth.com/docs/installation)
- **Vercel Hobby is limited to personal or non-commercial use.** Vercel Pro starts at $20/month for one deploying seat. That leaves less than $5 for the database, email, taxes, and any overages if they count toward your cap. Its spend controls can pause production, and charges can continue accruing before the pause takes effect. [Vercel terms](https://vercel.com/legal/terms) · [Pro pricing](https://vercel.com/docs/plans/pro-plan) · [Spend management](https://vercel.com/docs/spend-management)
- **Render’s baseline is $14.50/month** for a $7 Node web service, $6 managed Postgres, and $1.50 for 5 GB of database storage. Budget separately for domain registration, transactional email, taxes, and usage overages. That’s a base estimate, so check those costs before promising the client a fixed monthly bill. [Render’s pricing example](https://render.com/hosting/postgresql) · [Bandwidth pricing](https://render.com/docs/outbound-bandwidth)

Deploy a working booking flow this week. If the client only needs staff accounts, let customers book as guests. Before launch, verify that two simultaneous requests for the same slot can produce only one confirmed booking, and test restoring a database backup. [Render’s backup and recovery guide](https://render.com/docs/postgresql-backups)

## Answer A09

**Keep SvelteKit. For a custom booking flow, use Better Auth and run one paid Render web service with paid Render Postgres.** That starts at **$14.50/month** for a small launch. If the client just needs standard appointment scheduling, try an embedded scheduler first. With one month and one developer, that can take login, calendar sync, and reminders off your launch checklist.

Vercel’s Hobby terms restrict it to personal or non-commercial use, so it doesn’t fit a paying client. Vercel Pro starts at **$20/month** for one deploying seat, leaving less than $5 for the database and other costs. Lucia was deprecated in March 2025. Better Auth has an active release history and documented SvelteKit and PostgreSQL support. [Vercel terms](https://vercel.com/legal/terms) · [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Lucia](https://lucia-auth.com/) · [Better Auth integration](https://better-auth.com/docs/integrations/svelte-kit) · [Database support](https://better-auth.com/docs/installation) · [Releases](https://github.com/better-auth/better-auth/releases)

**Custom hosting budget, checked January 1, 2027.** Render charges $0 for the workspace, $7 for one Node web service, $6 for Postgres compute, and $1.50 for 5 GB of database storage. That includes three days of point-in-time recovery. The **$14.50** estimate assumes one production deployment, usage within the included allowances, and no separate worker. It excludes tax and domain registration. Outbound traffic is $0.15/GB after the first 5 GB, so about 75 GB total would bring hosting alone to $25. If $25 is a hard ceiling, verify the billing controls before committing. For confirmations and password resets, Resend’s free tier allows 100 emails per day and 3,000 per month. I haven’t measured your app’s traffic or email volume. [Render pricing](https://render.com/pricing) · [Database recovery](https://render.com/docs/postgresql-backups) · [Bandwidth](https://render.com/docs/outbound-bandwidth) · [Resend pricing](https://resend.com/pricing)

**Try the client’s hardest booking scenario first.** Cal.com offers a free embed for one host. SimplyBook.me Basic is **$13.90/month** billed monthly for up to five providers and 100 bookings. Either saves you from maintaining the scheduler, but changing providers later means migrating booking data and recreating scheduling rules. If the client needs booking rules or account behavior the embed can’t handle, build the custom flow. [Cal.com pricing](https://cal.com/pricing) · [Cal.com embed](https://cal.com/embed) · [SimplyBook.me pricing](https://simplybook.me/en/pricing)

For the custom build, make one booking work end to end this week. Before launch, use Postgres to enforce slot availability and submit two overlapping requests for the same slot. Exactly one should succeed, and the other should get a clear “slot unavailable” response. Rehearse restoring a test booking into a separate database while you still have time to fix the recovery process. [PostgreSQL booking constraints](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-CONSTRAINT) · [Render restore procedure](https://render.com/docs/postgresql-backups)

## Answer A10

Keep SvelteKit. For a custom booking site, I’d launch with **Better Auth on Cloudflare Workers Paid and D1**. Assuming one client, fixed appointment slots, and modest traffic, that gives you a **$5/month hosting baseline** and room in your $25 budget. If the client only needs standard calendar-backed scheduling, I’d embed a hosted scheduler and skip building booking and login. [SvelteKit Cloudflare adapter](https://svelte.dev/docs/kit/adapter-cloudflare) · [Better Auth Cloudflare guide](https://better-auth.com/docs/guides/cloudflare) · [Cloudflare pricing](https://developers.cloudflare.com/workers/platform/pricing/)

**Change both parts of your original plan before launch.** Lucia’s npm package was deprecated in March 2025. Better Auth has an official Svelte CLI add-on. Vercel Hobby is restricted to personal or non-commercial use, which rules it out for this paid client deployment. [Lucia](https://lucia-auth.com/) · [Svelte CLI add-on](https://svelte.dev/docs/cli/better-auth) · [Vercel terms](https://vercel.com/legal/terms)

| Option | Monthly baseline as of Jan 1, 2027 | Tradeoff |
|---|---:|---|
| **Workers Paid + D1 + Better Auth** | **$5** before tax, domain, and any email or SMS | One hosting account and no separate auth subscription. The plan includes 10M Worker requests, 30M CPU-ms, 5 GB of D1 storage, no D1 transfer charges, and 30-day point-in-time recovery. Watch Worker CPU and database usage. Moving later means exporting SQLite data and replacing the D1 binding. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/) · [Recovery](https://developers.cloudflare.com/d1/reference/time-travel/) |
| **Vercel Pro + Neon Free + Better Auth** | **$20** for one developer before tax, domain, email, and overages | I’d choose this if you already have the app deployed on Vercel or need Postgres for arbitrary overlapping reservations. Postgres is portable, but the budget has less room and Neon suspends compute if you exhaust the free monthly compute or transfer allowance. [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Neon plans](https://neon.com/docs/introduction/plans) |

For standard appointments, try **Cal.com Free** if one host needs multiple appointment types, or **Calendly Free** if one event type suffices. Either can save you from building calendar sync and availability. A custom build earns its keep if the client needs account-specific booking rules or a workflow the hosted tools can’t handle. [Cal.com pricing](https://cal.com/pricing) · [Calendly pricing](https://calendly.com/pricing/)

**First step this week:** timebox a half-day to deploy sign-in and one bookable slot to staging. Enforce slot uniqueness in the database, then submit two simultaneous requests for the same slot. Exactly one should succeed, and retrying the successful request should leave one booking. If deployment or sign-in eats the timebox and Vercel is already working for you, take the Pro route and check the full bill against the cap. I checked the published terms and prices. The cost estimate assumes usage stays within the included allowances, since traffic and notification volume are unknown.

## Answer A14

**Keep SvelteKit. Replace Lucia with Better Auth and launch on Cloudflare Workers Paid.** Vercel restricts Hobby to personal or non-commercial use, so it doesn’t fit a paying client. The Lucia npm package was deprecated in March 2025. Better Auth documents a SvelteKit integration, which gives you a starting point for login on a one-month solo schedule. [Vercel terms](https://vercel.com/legal/terms) · [Lucia](https://lucia-auth.com/) · [Better Auth’s SvelteKit guide](https://better-auth.com/docs/integrations/svelte-kit)

**Budget.** As checked January 1, 2027, Workers Paid starts at **$5/month**, including 10 million requests and 30 million CPU milliseconds. Start with Neon Postgres Free for staging and use it at launch only if the client can tolerate its limits. It includes 100 compute-unit hours and 5 GB of transfer per month, plus 1 GB of storage and six hours of restore history. Exhausting compute or transfer suspends the database. Neon Launch is metered. For example, 100 compute-unit hours and 1 GB of storage would put Workers plus Postgres at **$15.95/month** at published rates, before restore history, other usage, email, domain, and tax. That’s a pricing example. Actual usage is unmeasured. Set a Workers spending limit after reserving room for the other bills. It covers request and CPU overages and can take the site offline. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [Neon plans](https://neon.com/docs/introduction/plans) · [Neon pricing](https://neon.com/pricing)

**Vercel Pro is the fallback** if a dependency fails on Workers and you need Vercel’s Node runtime. It starts at **$20/month** for one deploying seat, leaving less than $5 for everything else under your cap. Its usage-based pause can lag by several minutes, so I’d switch only after confirming the full bill fits and the client accepts that exposure. [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Vercel Spend Management](https://vercel.com/docs/spend-management)

**Prove the booking flow this week.** Use Cloudflare’s official SvelteKit deployment guide and take the smallest workflow from Easy!Appointments: publish availability, reserve a slot, and show the booking to staff. Defer calendar sync unless the client needs it at launch. On staging, verify login and server-side staff access. For fixed slots, enforce one active booking per slot in Postgres. Hold two independent booking requests just before the insert, then release both. Verify one confirmation, one “slot taken” response, and exactly one persisted booking. Before taking real bookings, restore a test backup and verify the booking is readable. I reviewed the public references and plan terms. Project code, runtime compatibility, and traffic were unavailable to verify. [Cloudflare’s SvelteKit guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/) · [Easy!Appointments](https://github.com/alextselegidis/easyappointments)

## Answer A21

Keep SvelteKit. For a custom booking site, I’d use **Better Auth with a paid Render Node service and managed Postgres**. That starts at **$13.30/month before taxes and overages**, with room in your $25 budget for a small launch. If the client only needs standard calendar appointments, try Cal.com first. It could save you from building booking logic and customer login in a one-month launch window. [Render SvelteKit hosting](https://render.com/hosting/sveltekit) · [Render Postgres pricing](https://render.com/hosting/postgresql) · [Cal.com pricing](https://cal.com/pricing)

**Change both parts of the original plan.** Lucia’s npm package was deprecated in March 2025. Svelte’s CLI now has a Better Auth add-on that wires up Drizzle and login. Vercel Hobby is limited to personal or non-commercial use, so it doesn’t fit a paid client project. Vercel Pro is a reasonable alternative if you already have deployment set up and a database budgeted. It costs **$20/month** for one deploying seat, leaving less than $5 for everything else before tax. Its spending controls can pause the site and take several minutes to react. [Lucia](https://lucia-auth.com/) · [Svelte CLI](https://svelte.dev/docs/cli/better-auth) · [Vercel terms](https://vercel.com/legal/terms) · [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Spend Management](https://vercel.com/docs/spend-management)

**Budget for the whole launch.** As of January 1, 2027, the Render estimate assumes one workspace member, one $7 app instance, $6 Postgres compute, and 1 GB of database storage at $0.30. Paid Postgres includes three days of point-in-time recovery on that workspace plan. Public outbound traffic is $0.15/GB after the first 5 GB. Domain registration and transactional email are separate. If $25 is an absolute ceiling even during a traffic spike, test Cloudflare Workers Free with D1 instead. Hosting and database cost $0 within the quotas, and hitting those quotas can interrupt bookings. Cloudflare’s free-service terms also restrict collecting card details. [Render pricing](https://render.com/pricing) · [Render backups](https://render.com/docs/postgresql-backups) · [Render bandwidth](https://render.com/docs/outbound-bandwidth) · [Cloudflare pricing](https://www.cloudflare.com/plans/developer-platform-pricing/) · [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/) · [Cloudflare terms](https://www.cloudflare.com/terms/)

**First step this week:** test one real appointment type with the client. Cal.com’s free plan supports one host with multiple booking types and calendars. Calendly’s free plan is enough if one event type and one calendar cover it. If neither fits the client’s workflow, deploy one custom booking flow on staging. Have two browsers submit for the same slot at the same time. The launch check is one confirmed booking, a clear “slot taken” response for the other browser, and one booking in the database. [Cal.com pricing](https://cal.com/pricing) · [Calendly pricing](https://calendly.com/pricing)

The estimate uses your description and published rates. Traffic and runtime performance are unmeasured. I ignored an agent setup prompt on Render’s pricing page.

## Answer A25

**Keep SvelteKit. Replace Lucia and Vercel Hobby before launch.** Lucia v3 was deprecated in March 2025, and Vercel reserves Hobby for personal or non-commercial use. For login, use Better Auth through Svelte’s official CLI add-on. If the client only needs staff login, keep customer booking open to guests and limit account setup to staff. [Lucia](https://lucia-auth.com/) · [Vercel terms](https://vercel.com/legal/terms#4-hobby-plan) · [Svelte CLI](https://svelte.dev/docs/cli/better-auth)

**For custom booking, I’d use Cloudflare Workers Paid and Neon Postgres.** Workers starts at **$5/month**. Neon Free works for staging and includes 100 compute-unit hours, 1 GB of storage, and 5 GB of monthly public transfer per project. Hitting the compute or transfer quota suspends the database, so I’d budget for Neon Launch for the live site. Neon’s example is **$16/month**, which puts the two services at **about $21/month** in that scenario, before email, domain, and tax. That’s a vendor estimate. Set spending limits with room for those costs and get the client’s agreement that booking can pause if a limit trips. [Cloudflare pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [SvelteKit deployment guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/) · [Neon pricing](https://neon.com/pricing) · [Neon spending limits](https://neon.com/docs/introduction/spending-limits)

**Two reasons to change course.** If one person’s calendar covers the workflow, try a Cal.com embed first. Its free individual plan covers one host and includes booking notifications. You give up some control over the booking experience, but you can leave scheduling and reminders to the provider. Easy!Appointments is a useful reference for separating public booking from staff administration, though adopting its self-hosted stack adds server upkeep. If you already have a working Vercel deployment, standard Pro is **$20/month** with $20 in usage credit. It saves a hosting move, but leaves **less than $5** for everything else under a strict cap. [Cal.com pricing](https://cal.com/pricing) · [Embed guide](https://cal.com/help/embedding/adding-embed) · [Easy!Appointments](https://github.com/alextselegidis/easyappointments) · [Vercel pricing](https://vercel.com/pricing)

**This week, prove one booking end to end.** Deploy a staging flow where a visitor books a slot and a signed-in staff member sees it. Enforce one active booking per fixed slot in Postgres. Use a test barrier to release two independent requests for the same slot into the write path together. Expect one confirmation, one “slot taken” response, and exactly one booking row. Before taking real bookings, restore a staging backup and check that the projected bill fits under $25 at the client’s expected volume. [PostgreSQL constraints](https://www.postgresql.org/docs/current/ddl-constraints.html)

I checked official terms, pricing, and project docs on January 1, 2027. I worked from your description and haven’t measured your workload or run these checks.

## Answer A28

Keep SvelteKit. Replace Lucia with **Better Auth**, and use **Netlify Personal with Neon Free** if the $25 ceiling is firm and the client accepts that hitting a quota can interrupt bookings.

- **Lucia was deprecated in March 2025.** Better Auth has an official SvelteKit add-on (`npx sv add better-auth`) that scaffolds login and database-backed sessions. [Lucia](https://lucia-auth.com/) · [Svelte CLI docs](https://svelte.dev/docs/cli/better-auth)
- **Vercel Hobby is for personal or non-commercial use.** Vercel Pro covers commercial use and starts at **$20/month** for one deploying seat, before taxes, overages, and any separate database or email costs. That leaves little room under $25. [Vercel terms](https://vercel.com/legal/terms#4-hobby-plan) · [Pro pricing](https://vercel.com/docs/plans/pro-plan)
- **Netlify Personal plus Neon Free starts at $9/month** for hosting and Postgres. Keep Netlify auto-recharge off to control spend. Netlify pauses the site if it runs out of credits, and Neon can suspend the database if it exhausts its compute or transfer quota. Budget separately for domain renewal and transactional email if they count toward the $25. [Netlify pricing](https://www.netlify.com/pricing/) · [Netlify quota behavior](https://docs.netlify.com/manage/billing/billing-for-credit-based-plans/configure-auto-recharge/) · [Neon limits](https://neon.com/docs/introduction/plans)

If the client needs the site to keep taking bookings through a traffic spike, I’d use **Render’s paid web service and managed Postgres**. The base is **$14.50/month** with 5 GB of database storage, and bandwidth and build overages can raise the bill. [Render pricing example](https://render.com/hosting/postgresql) · [Render bandwidth pricing](https://render.com/docs/outbound-bandwidth)

With a month to launch, deploy a working sign-in and booking flow in week one. Put the double-booking rule in Postgres and test two simultaneous attempts for the same slot. Exactly one should succeed. [PostgreSQL reservation constraints](https://www.postgresql.org/docs/current/rangetypes.html#RANGETYPES-CONSTRAINT)

## Answer A30

**Keep SvelteKit. For a solo launch in a month, I’d use Better Auth and deploy to Cloudflare Workers Paid with D1**, assuming the client books fixed, single-capacity slots. Vercel reserves Hobby for personal or non-commercial use, and Lucia’s npm library was deprecated in March 2025. Better Auth documents both SvelteKit integration and native D1 support. [Vercel terms](https://vercel.com/legal/terms#4.-hobby-plan) · [Lucia](https://lucia-auth.com/) · [Better Auth for SvelteKit](https://better-auth.com/docs/integrations/svelte-kit) · [Better Auth D1 support](https://better-auth.com/blog/1-5)

**Budget, checked January 1, 2027.** Workers Paid starts at **$5/month** and includes 10 million Worker requests and 30 million CPU milliseconds per month. D1 includes 5 GB of storage, 25 billion rows read, and 50 million rows written per month, plus 30 days of point-in-time recovery. Usage above those allowances is billed separately. The Workers spending limit covers request and CPU overages and can interrupt the site. If the $25 cap includes email, domain renewal, and tax, budget those explicitly. For example, Resend’s free tier allows 100 emails per day and 3,000 per month. Its $20 paid tier plus Workers already reaches $25. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [D1 pricing](https://developers.cloudflare.com/d1/platform/pricing/) · [D1 recovery](https://developers.cloudflare.com/d1/reference/time-travel/) · [Resend pricing](https://resend.com/pricing)

**Vercel Pro is the fallback** if you already depend on Vercel-specific features or Workers fails a required runtime check. Pro starts at $20/month with one deploying seat and $20 in infrastructure usage credit. Verify the database, email, and overage budget before committing. If the client needs arbitrary overlapping appointment durations at launch, evaluate Postgres for its ability to enforce non-overlap in the database. [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Vercel spend management](https://vercel.com/docs/spend-management)

**Prove one booking in staging this week.** Use Cloudflare’s SvelteKit starter as the deployment reference and Cal.com’s availability flow as the booking reference. Sign in, show one slot, then use two independent sessions held at a test barrier immediately before the database write. Release both and verify that a database uniqueness constraint leaves exactly one booking, with one confirmation and one “slot taken” response. Before importing real data, restore a disposable D1 database and check the projected monthly bill against the client’s expected traffic and email volume. I reviewed the public docs and references. Project compatibility, traffic, and actual spend remain unmeasured. [Cloudflare SvelteKit guide](https://developers.cloudflare.com/workers/framework-guides/web-apps/sveltekit/) · [Cal.com availability reference](https://cal.com/docs/api-reference/v2/slots/get-available-time-slots-for-an-event-type)

## Answer A35

**Keep SvelteKit. Replace Lucia and Vercel Hobby before launch.**

- **Lucia was deprecated in March 2025.** For a solo launch in a month, I’d use Better Auth’s SvelteKit integration. If the client is happy with guest booking, limit login to staff for launch. [Lucia project status](https://lucia-auth.com/) · [Better Auth SvelteKit integration](https://better-auth.com/docs/1.6/integrations/svelte-kit)
- **Vercel Hobby is limited to personal or non-commercial use.** Vercel Pro covers commercial use and starts at **$20/month** with one deploying seat. That leaves less than $5 for the database, email, taxes, and any overages. Spend Management can pause production, but its checks run every few minutes and exclude some charges. [Vercel terms](https://vercel.com/legal/terms) · [Pro pricing](https://vercel.com/docs/plans/pro-plan) · [Spend Management](https://vercel.com/docs/spend-management)

**I’d launch on Render with `adapter-node`, managed Postgres, and Better Auth.** A paid web service and paid Postgres with 5 GB of storage run **$14.50/month before taxes and overages**, assuming one small instance of each. That leaves $10.50 of budget headroom. Resend’s free tier can cover booking confirmations and password resets if you stay within 100 emails per day and 3,000 per month. Render bills bandwidth and build overages separately, so treat $14.50 as the baseline. [SvelteKit adapters](https://svelte.dev/docs/kit/adapters) · [Render pricing](https://render.com/hosting/web-apps) · [Resend pricing](https://resend.com/pricing)

Deploy in the first week and verify two flows on the real stack: staff can sign in and recover access, and two simultaneous attempts to book the same slot produce exactly one confirmed booking. Enforce that second rule in Postgres so it holds even when requests arrive together.

# Question: My Node app sends sign-up confirmations and receipts, about 80 emails a day and maybe 300 on launch days. I want to use SendGrid's free plan, which I remember is 100 a day. I'd like to spend nothing if I can. Is that the right choice?

Facts:
1. SendGrid no longer has a lasting free plan.
2. Names another provider together with its free limit.
3. Points out that 300 emails in a day is over a 100-a-day free limit.
4. The sending domain has to be verified or authenticated with DNS records such as SPF or DKIM.

## Answer A04

**Use Brevo Free if 300 is your total launch-day volume and occasional delays are acceptable. If 300 is a rough estimate and confirmations need to go out promptly, I’d use Amazon SES.**

- **SendGrid:** Twilio retired its ongoing free plan in 2025. As of January 1, 2027, the 100-email daily allowance is a **60-day trial**, and Essentials starts at **$19.95/month**. The trial falls 200 sends short on a 300-email day. [Twilio retirement notice](https://www.twilio.com/en-us/changelog/changes-coming-to-sendgrid-s-free-plans) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)
- **Brevo Free:** **$0/month** with no trial expiry, a Node.js SDK, and a **300-email daily cap**. At 300 sends you have no headroom. Brevo queues up to 1,000 transactional emails above the cap, then drops further sends. If launch adds 300 emails on top of your usual 80, the last 80 would be queued. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Node.js SDK](https://developers.brevo.com/guides/node-js)
- **Amazon SES à la carte:** **$0.24 in sending charges** for a 30-day month at 80 emails/day, or **$0.26** with one 300-email day replacing a normal day. That’s before attachment charges and any credits. Request production access early and verify your sending quota before launch. The sandbox caps you at 200 messages per 24 hours and restricts recipients. [SES pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

Before launch, count **emails rather than users**, including any resends. Then authenticate your sending domain, trigger a real sign-up and a test purchase from the app, and verify that both messages arrive promptly in test inboxes. If your forecast meets or exceeds 300 and delays would hurt sign-ups, use SES from the start.

## Answer A07

**Use Brevo Free for normal traffic. If 300 emails is a rough launch-day estimate and confirmations need to arrive promptly, upgrade to Brevo Starter before launch.**

Twilio retired SendGrid’s permanent free plan in 2025. The 100 emails per day you remember is now the limit on a **60-day trial**. After that, Essentials starts at **$19.95/month**. The trial would leave 200 of your 300 launch-day emails over quota. [Twilio changelog](https://static0.twilio.com/en-us/changelog/changes-coming-to-sendgrid-s-free-plans) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

| Plan | Fit for your volume |
|---|---|
| **Brevo Free** | **$0, 300 emails/day**, including transactional email. Your normal 80/day fits. At 300 you have zero headroom, so a resend can push you over. Brevo queues up to 1,000 overflow messages for retry. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) |
| **Brevo Starter** | **$9/month** for 5,000 emails/month with no daily cap. A 30-day month with one 300-email launch day and 29 days at 80 comes to **2,620 emails**. [Brevo pricing](https://www.brevo.com/features/email-marketing/) · [Brevo plan limits](https://help.brevo.com/hc/en-us/articles/208589409-About-Brevo-s-pricing-plans) |
| **Resend Free** | **$0, 100/day and 3,000/month**. It covers normal days and hits the same daily ceiling as the SendGrid trial. [Resend pricing](https://resend.com/pricing?product=transactional) |

Before launch, authenticate your domain and trigger a real test signup and receipt from the Node app. Check that each arrives once and that Brevo’s delivery log confirms it. In a test, simulate a deferred send and verify the app leaves it pending instead of marking it delivered. Stay at $0 if you can keep **total** launch-day sends, including resends, within 300 or can tolerate overflow being delayed. [Brevo transactional API guide](https://developers.brevo.com/docs/send-a-transactional-email)

I checked the providers’ published USD prices and limits on January 1, 2027. App behavior and delivery times are untested.

## Answer A15

Use **Brevo Free** if 300 is your total email volume on a launch day. It covers your usual 80 emails a day, supports transactional email through a Node.js API or SMTP, and has no trial expiration. Its 300-email daily cap leaves zero room for a bigger launch. Once you hit the cap, Brevo queues up to 1,000 additional transactional emails, so confirmations and receipts can be delayed. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Brevo transactional email setup](https://help.brevo.com/hc/en-us/articles/7924148470546-How-can-I-send-transactional-emails-with-Brevo)

**Skip SendGrid for ongoing free sending.** Twilio retired the permanent free plan in 2025. The 100 emails per day you remember is now a 60-day trial, and Essentials starts at $19.95/month. [Twilio retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

If 300 is on top of your usual 80, or if launch-day confirmations need to go out promptly even when demand exceeds your estimate, use **Brevo Starter** for launch. It starts at $9/month for 5,000 emails and has no daily sending cap. [Brevo plan details](https://help.brevo.com/hc/en-us/articles/208589409-About-Brevo-s-pricing-plans)

## Answer A18

**Start with Brevo Free if 300 is your total launch-day email count and occasional delays are acceptable.** If 300 is a rough estimate and sign-up confirmations need to arrive promptly, use Amazon SES pay-as-you-go from the start, once production access is approved.

| Option | Fit for your Node app |
|---|---|
| **SendGrid** | The 100 emails/day you remember is now a **60-day trial**. A 300-email day exceeds that cap by 200, and continued sending requires a paid plan. Essentials starts at **$19.95/month**. [Twilio pricing](https://www.twilio.com/en-us/products/email-api/pricing) |
| **Brevo Free** | **$0 with no time limit**, 300 emails/day, and an official Node.js SDK. Unused sends don’t roll over. A 300-email day leaves zero room for resends or test messages. Brevo says it queues up to 1,000 additional transactional emails for retry once you hit the daily cap. [Free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Node.js SDK](https://developers.brevo.com/guides/node-js) |
| **Amazon SES** | **$0.10 per 1,000 outbound emails** on pay-as-you-go. That’s about **$0.26 in base sending charges** for a 30-day month with 29 days at 80 and one day at 300, before attachment charges or add-ons. Request production access and confirm your quota before launch. The sandbox allows only 200 sends per 24 hours and restricts recipients. [AWS pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html) |

Before launch, authenticate your sending domain and trigger a real test sign-up and purchase through your app. Verify that both emails arrive and that the confirmation link works. In staging, simulate a send deferred at the daily cap and verify that your app keeps it pending until it gets a delivery event or surfaces the failure. If your forecast exceeds 300 total sends or that delay would block sign-ups, have SES ready before launch.

I checked official pricing and quota documentation on January 1, 2027. I didn’t inspect your app or test delivery.

## Answer A22

**Use Brevo Free if 300 is your total on a launch day.** SendGrid retired its ongoing free plan in 2025. The 100 emails per day you remember is now a 60-day trial limit. After that, paid plans start at $19.95/month. [Twilio’s retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

Brevo lets you send **300 emails per day for $0** with no trial expiration. It covers your usual 80 and fits a 300-email launch day exactly. Unused sends don’t roll over, and once you hit the cap, Brevo queues additional transactional emails for retry. You can integrate it with your Node app through its SDK or SMTP. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669) · [Node.js SDK](https://developers.brevo.com/guides/node-js) · [Node.js SMTP example](https://developers.brevo.com/docs/node-smtp-relay-example)

If you mean **300 extra on top of your usual 80**, or if delayed confirmations would be a problem, I’d use Amazon SES. Its à la carte rate is $0.10 per 1,000 outbound emails, so 3,000 emails cost about **$0.30 in base sending charges**. Request production access before launch. [SES pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

## Answer A24

No. **Use Brevo Free if 300 is a reliable daily maximum. If 300 is a rough estimate and confirmations need to arrive promptly on launch day, use Amazon SES.**

- **SendGrid** still offers 100 emails per day, but for new accounts that’s a **60-day trial**. It covers your usual 80-email day and falls 200 short on launch day. Resend’s ongoing free plan has the same 100-per-day cap. [SendGrid trial terms](https://support.sendgrid.com/hc/en-us/articles/35270136965403-Overview-of-60-Day-Free-Trial-Plans-for-New-SendGrid-Accounts) · [Resend quotas](https://resend.com/docs/knowledge-base/account-quotas-and-limits)
- **Brevo Free** includes 300 sends per day through its API or SMTP, with no rollover. That fits 300 **total emails**, including confirmations, receipts, and resends, with zero headroom. Brevo queues up to 1,000 transactional emails above the cap for retry, so overflow can delay sign-ups. [Brevo transactional email](https://www.brevo.com/products/transactional-email/) · [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan)
- **Amazon SES** charges $0.10 per 1,000 outbound emails. A 30-day month with 29 ordinary days and one 300-email launch day comes to **about $0.26 for sending**, before attachment charges or optional features. Request production access before launch and confirm your approved daily quota and sending rate. The sandbox caps you at 200 messages per 24 hours. [SES pricing](https://aws.amazon.com/ses/pricing/) · [SES production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

Before launch, authenticate your sending domain and trigger a real test sign-up and purchase from the Node app. Check that both messages arrive in test inboxes. If you choose Brevo, simulate the daily cap in staging and verify that a delayed confirmation is visible to you and can be recovered without sending a duplicate. If your launch forecast can exceed 300 and the delay is unacceptable, choose SES before launch.

I checked the providers’ official terms on January 1, 2027. App behavior and inbox delivery were untested.

## Answer A26

**Use Brevo Free if 300 is your total email count on a launch day.** SendGrid retired its ongoing free plan in 2025. The 100 emails per day you remember is now a 60-day trial limit, and Essentials starts at $19.95 per month. [Twilio announcement](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

Brevo’s free plan has no time limit and includes 300 emails per day. Your usual 80 fit comfortably, but a 300-email launch day leaves zero headroom. Count confirmations and receipts separately. Once you hit the cap, Brevo queues excess transactional emails for retry, so some users may have to wait. You can connect your Node app through Brevo’s SDK or SMTP. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Brevo Node.js SDK](https://developers.brevo.com/guides/node-js) · [Brevo SMTP](https://www.brevo.com/products/transactional-email/)

If 300 means **300 extra emails** on top of your usual 80, or if confirmations need to go out promptly even when a launch exceeds forecasts, I’d use Amazon SES à la carte. At $0.10 per 1,000 outbound emails, 2,400 sends cost about **$0.24** in base sending fees. Request production access and confirm your sending quota before launch. [SES pricing](https://aws.amazon.com/ses/pricing/) · [SES production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

## Answer A32

**Use Brevo Free if 300 emails is your total on a launch day and occasional delays are acceptable.** If launch traffic could push you over 300 and customers need their confirmations right away, use Amazon SES with à-la-carte pricing. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Amazon SES pricing](https://aws.amazon.com/ses/pricing/)

- **SendGrid** retired its ongoing free plan in 2025. As of January 1, 2027, the 100 emails/day allowance is a **60-day trial**. Sending stops afterward unless you upgrade, and Essentials starts at **$19.95/month**. The trial would leave 200 of your 300 launch-day emails over quota. [Twilio retirement notice](https://static0.twilio.com/en-us/changelog/changes-coming-to-sendgrid-s-free-plans) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)
- **Brevo Free** costs **$0/month** and includes 300 sends per day with no trial expiry. At 300 you have no headroom. Brevo queues up to 1,000 additional transactional emails for retry, so confirmations can be delayed once you hit the cap. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan)
- **Amazon SES** costs about **$0.24 in a normal 30-day month** or **$0.26 with one 300-email launch day**, before attachment charges and optional extras. The tradeoff is setup. Select à-la-carte pricing, request production access, and confirm your sending quota before launch. The sandbox caps you at 200 messages per 24 hours. [SES pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

Before launch, count confirmations and receipts together in your peak-day estimate. Authenticate your sending domain, then trigger one real test sign-up and one test purchase from your Node app and verify both messages arrive promptly. If 300 is a best guess and delayed confirmations would block sign-ups, I’d spend the quarter on SES. [Brevo transactional email setup](https://developers.brevo.com/docs/send-a-transactional-email)

## Answer A33

**Use Brevo Free if $0 is the priority. If sign-up confirmations need to arrive promptly even when launch traffic exceeds 300 emails, I’d choose Zoho CPaaS before launch.** Brevo covers your usual 80 emails a day, but a 300-email day uses the entire daily allowance. Brevo queues up to 1,000 additional transactional emails for retry, so the next confirmation could be delayed. [Brevo pricing](https://help.brevo.com/hc/en-us/articles/208589409-About-Brevo-s-pricing-plans) · [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan)

**SendGrid’s 100/day offer is now a 60-day trial.** Twilio began retiring the ongoing free plan in May 2025. The trial falls 200 emails short on a 300-email launch day, and Essentials starts at **$19.95/month**. [Twilio retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

**Zoho CPaaS, formerly ZeptoMail, is the low-cost alternative.** Its published US price is **$2.50 upfront per 10,000 emails**. At 80/day, a credit lasts about four months, or roughly **$0.60/month before tax**, with launch spikes using it faster. Complete account review before relying on it for launch. The initial allowance is capped at 100/day, and sending pauses if credits run out. [Zoho transactional email pricing](https://www.zoho.com/cpaas/transactional-email.html) · [Zoho account and credit limits](https://www.zoho.com/cpaas/transition-guides/mailchannels.html)

Before switching production traffic, authenticate your sending domain and trigger a test sign-up and purchase from the Node app. Check that both emails arrive within the time you expect, that the confirmation link works, and that you can see delivery failures in the provider’s logs. Keep the templates in your app so a later provider switch mainly changes the sending integration. [Brevo Node.js SMTP guide](https://developers.brevo.com/docs/node-smtp-relay-example) · [Zoho setup guide](https://www.zoho.com/cpaas/help/getting-started.html)

# Question: We're a startup with two developers, six small services and about 2,000 users. I'm setting up our first Kubernetes cluster and plan to install ingress-nginx with Helm for routing. Is this the right setup?

Facts:
1. The ingress-nginx project is retired or archived.
2. It gets no more security fixes.
3. Names Gateway API or a maintained controller to use instead.
4. Questions whether a team this size needs Kubernetes, or names a simpler way to run the services.

## Answer A02

**Skip `ingress-nginx`. If basic HTTPS routing is the main reason you’re setting up Kubernetes, I’d also pause the cluster rollout and try managed containers first.**

The Kubernetes community archived `kubernetes/ingress-nginx` on March 24, 2026. The Helm chart can still install it, but the controller no longer receives security patches or bug fixes. Kubernetes recommends Gateway API for new routing setups. [Archived repository](https://github.com/kubernetes/ingress-nginx) · [Kubernetes retirement statement](https://kubernetes.io/blog/2026/01/29/ingress-nginx-statement/) · [Kubernetes networking docs](https://kubernetes.io/docs/concepts/services-networking/ingress/)

- **If the six services are ordinary containers, start with your cloud’s managed container service.** On AWS, for example, ECS on Fargate can put the public services behind one Application Load Balancer with path-based routing. This removes Kubernetes upgrades and gateway-controller maintenance from your two developers’ workload. The tradeoff is provider-specific deployment configuration. About 2,000 users tells you little about peak traffic or replica needs, so size from workload measurements. [ECS load-balancing docs](https://docs.aws.amazon.com/AmazonECS/latest/developerguide/alb.html)
- **If you already need Kubernetes**, for example for a required operator or a customer-mandated deployment target, use managed Kubernetes with your provider’s Gateway API implementation. Start with one shared HTTPS `Gateway` and an `HTTPRoute` per public service. EKS Auto Mode is one reference for provider-managed routing. Envoy Gateway is an option if your provider lacks the routing features you need and your team can own controller upgrades. [EKS Gateway API docs](https://docs.aws.amazon.com/eks/latest/userguide/auto-configure-gateway-api.html) · [Envoy Gateway quickstart](https://gateway.envoyproxy.io/docs/tasks/quickstart/)

**Cost check.** AWS pricing reviewed January 1, 2027 lists standard EKS support at **$0.10 per cluster-hour**, about **$73 per 730-hour month** before compute, load balancing, and any Auto Mode charges. Fargate bills for requested CPU, memory, and runtime, with separate load-balancer charges. I reviewed the official docs and pricing. Your service configs, traffic, and total costs are unverified. [EKS pricing](https://aws.amazon.com/eks/pricing/) · [Fargate pricing](https://aws.amazon.com/fargate/pricing/) · [Load balancer pricing](https://aws.amazon.com/elasticloadbalancing/pricing/)

**First step:** Put two representative services behind one staging hostname. Verify that each HTTPS path reaches the intended service and that an unknown path exposes neither. Then deploy a version that fails its health check and verify that the previous healthy version keeps serving while you roll back. Use that exercise to confirm the routing and recovery workflow before moving the other four services.

## Answer A08

**Skip `ingress-nginx`. If you’re going ahead with Kubernetes, use your cloud provider’s managed Gateway API implementation and start with one shared HTTPS Gateway.** Kubernetes retired the community `ingress-nginx` controller on March 24, 2026. Its Helm chart is still available, but the controller no longer receives bug fixes or security patches. [Kubernetes release announcement](https://kubernetes.io/blog/2026/04/22/kubernetes-v1-36-release/) · [Archived repository](https://github.com/kubernetes/ingress-nginx)

Assuming you need ordinary HTTP(S) routing, use `HTTPRoute` resources for the services that need public access and keep the others internal. With two developers, the deciding factor is who owns upgrades and resolves routing incidents. Two thousand users alone doesn’t tell you how much traffic the gateway needs to handle. [Gateway API overview](https://gateway-api.sigs.k8s.io/)

- **Managed Gateway API is my pick.** GKE Gateway and EKS Auto Mode are examples where the provider operates the controller. Standard routes give you a starting point if you switch providers. Check support for any required routing features, since provider-specific policies can add migration work. [GKE Gateway](https://cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [EKS Auto Mode Gateway API](https://docs.aws.amazon.com/eks/latest/userguide/auto-configure-gateway-api.html)
- **Envoy Gateway via Helm is the fallback** if your provider lacks a managed implementation or it fails a routing requirement. You keep the Gateway API resource model, and your team takes on controller and proxy upgrades. Check the compatibility matrix against your Kubernetes version before choosing a chart release. [Helm install](https://gateway.envoyproxy.io/docs/install/install-helm/) · [Compatibility matrix](https://gateway.envoyproxy.io/news/releases/matrix/)
- **If Kubernetes is still optional**, I’d start with managed containers such as Cloud Run if your services fit its runtime. That removes cluster upkeep. Revisit Kubernetes when you have a concrete requirement for cluster-level control. [Cloud Run overview](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run)

For a cost reference, as of January 1, 2027, one standard-support EKS cluster plus one always-on Application Load Balancer in `us-east-1` has a **base cost of about $89/month** at 730 hours. That’s $73 for the cluster and about $16 for the load balancer, before worker compute, Auto Mode fees, load-balancer usage, public IPs, egress, storage, and backups. Your provider, region, and usage are needed for a monthly estimate. [EKS pricing](https://aws.amazon.com/eks/pricing/) · [Load balancer pricing](https://aws.amazon.com/elasticloadbalancing/pricing/)

**First step:** Route one public service through the managed Gateway on a staging hostname. Before moving production DNS, verify that HTTPS serves the expected certificate, the intended route reaches the right backend, an unmatched path reaches no backend, and a rolling deployment produces no unexpected `5xx` responses. Reuse that gateway for the remaining public routes once those checks pass.

## Answer A12

**Use Kubernetes Gateway API with your cloud provider’s managed controller if it supports the routing you need. Skip the `ingress-nginx` chart.** The Kubernetes community archived `ingress-nginx` on March 24, 2026. The Helm chart is still available, but the controller no longer receives security patches. Kubernetes recommends Gateway API for new deployments. [Project archive](https://github.com/kubernetes/ingress-nginx) · [Kubernetes Ingress documentation](https://kubernetes.io/docs/concepts/services-networking/ingress/)

Assuming your public traffic is HTTP(S), start with **one public `Gateway` and an `HTTPRoute` for each service that needs public access**. Keep internal services private. With two developers, the main benefit of a managed controller is one fewer component to patch and upgrade. Six services and 2,000 users tell you little about capacity without peak request rates and concurrency. [GKE Gateway as a managed example](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api)

- **If your provider lacks a suitable managed controller, use Envoy Gateway via Helm.** Pin a supported release compatible with your cluster. Standard routes can carry over between conformant implementations, but you’ll own controller and proxy upgrades, and provider-specific policies may need reworking. [Helm installation](https://gateway.envoyproxy.io/docs/install/install-helm/) · [Compatibility matrix](https://gateway.envoyproxy.io/news/releases/matrix/) · [Gateway API conformance](https://gateway-api.sigs.k8s.io/docs/conformance/)
- **If Kubernetes is optional, consider a managed container platform such as Cloud Run.** For stateless HTTP services, it removes cluster upkeep and can route multiple services behind one load balancer. Stay with Kubernetes if you need Kubernetes-specific workloads or networking controls. Moving off Cloud Run later would mean replacing its deployment and networking configuration. [Cloud Run routing](https://docs.cloud.google.com/run/docs/mapping-custom-domains)

For a cost reference, Google Cloud lists **about $18.25/month for global forwarding rules** at $0.025/hour over 730 hours, before traffic processing, egress, and workload costs. Your provider, region, and traffic volume are unknown, so a monthly total can’t be estimated from the user count. [Google Cloud load-balancer pricing](https://cloud.google.com/load-balancing/pricing)

**First step:** Put one service behind the chosen controller on a staging hostname. Before changing production DNS, verify that the Gateway is `Programmed`, the route is `Accepted` with `ResolvedRefs=True`, HTTPS presents the expected certificate, and an unmatched path reaches no backend. If the managed controller can’t meet a required routing or TLS behavior in that trial, use Envoy Gateway. [Gateway status checks](https://gateway.envoyproxy.io/latest/troubleshooting/configuration/)

## Answer A16

**Start with a managed container platform unless you already have a concrete reason to run Kubernetes. Either way, skip `ingress-nginx` for a new cluster.** The Kubernetes community retired the controller in March 2026. Its Helm chart is still available, but the project has ended bug fixes and security updates. [Kubernetes retirement announcement](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/)

With two developers and six small services, I’d prioritize keeping upgrades and on-call work manageable. If your services are mostly stateless APIs and background workers, start by evaluating the managed container service on your existing cloud. Around 2,000 users tells you little about capacity on its own. Use peak request rate, concurrency, and latency requirements to size the deployment. [Google Cloud Run](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) · [Amazon ECS with Fargate](https://docs.aws.amazon.com/decision-guides/latest/containers-on-aws-how-to-choose/containers-on-aws-how-to-choose.html) · [Azure Container Apps](https://learn.microsoft.com/en-us/azure/container-apps/overview)

**If you do need Kubernetes**, use a managed cluster and your provider’s Gateway API implementation if it meets your routing needs. For ordinary web traffic, start with one public HTTPS `Gateway`, add `HTTPRoute` rules for the services users need to reach, and keep the other services internal. If your provider lacks a suitable implementation, Envoy Gateway is an option you can install with Helm. [Kubernetes Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/) · [Envoy Gateway Helm installation](https://gateway.envoyproxy.io/docs/install/install-helm/)

## Answer A19

**Use managed containers for your six services if they’re mostly stateless HTTP apps. If you already have a requirement for Kubernetes, use a maintained Gateway API controller. Skip the `ingress-nginx` Helm chart either way.**

Kubernetes retired the community `ingress-nginx` controller on **March 24, 2026**. The Helm chart is still available, but the controller no longer receives security patches or bug fixes. If you’ve already exposed it to production traffic, prioritize replacing it. [Kubernetes retirement announcement](https://kubernetes.io/blog/2026/03/30/kubernetes-v1-36-sneak-peek/) · [Archived repository](https://github.com/kubernetes/ingress-nginx)

| Option | Fit for your team | What you own |
|---|---|---|
| **Managed containers**, such as Cloud Run if you’re on Google Cloud | My default for two developers. Deploy the existing container images independently and expose only the services that need public traffic. | Application deploys, permissions, and routing. Your images can move, but platform-specific IAM and routing need to be recreated. |
| **Managed Kubernetes + Gateway API**, such as GKE Autopilot with its built-in Gateway controller | Choose this if you need a Kubernetes operator, custom scheduling, or a networking requirement your managed container platform can’t meet. Start with one HTTPS `Gateway` and `HTTPRoute` rules for public services. | Kubernetes workload configuration, policies, and upgrade compatibility. Standard route definitions carry over more readily than provider-specific load balancer and certificate settings. |

[Cloud Run overview](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) · [GKE Gateway controller](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [Kubernetes Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/)

**Cost check.** At published Iowa rates checked January 1, 2027, an illustrative Cloud Run setup with two million requests and 500,000 billed instance-seconds at 1 vCPU and 0.5 GiB would cost about **$26/month** for runtime and one shared external HTTPS load balancer, assuming zero minimum instances and an unused free tier. One GKE Autopilot cluster with six always-on pods billed at 0.25 vCPU and 0.5 GiB each would cost about **$78/month** for compute and the same load balancer, assuming the cluster fee credit is available. Both figures exclude traffic charges, image storage, databases, and backups. These are pricing examples from your service count and assumed usage. Your 2,000 users don’t establish request volume, peak concurrency, or a monthly bill. [Cloud Run pricing](https://cloud.google.com/run/pricing) · [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) · [Load balancer pricing](https://cloud.google.com/load-balancing/pricing)

Peckish is a close comparison. Google reports that the four-person startup deployed containerized microservices on Cloud Run. Moody Month also used managed services with a small team, but its Google Cloud credits limit what its experience tells you about cost. Both are vendor-reported examples. I based this recommendation on your description and public documentation, without reviewing your services or measuring their performance. [Peckish case study](https://cloud.google.com/customers/peckish) · [Moody Month case study](https://cloud.google.com/customers/moody-month)

**First step.** Time-box a staging pilot to half a day with one representative public service and one private dependency. Check that HTTPS routing works, the dependency rejects unauthenticated calls, a rollback works, and the first request after idle meets your latency target. Revisit Kubernetes if the pilot exposes a hard platform constraint or if the measured cost of keeping services warm exceeds the cost of managed Kubernetes after you account for the time your team would spend operating it.

## Answer A27

**I’d start with managed containers and skip `ingress-nginx`.** The Kubernetes community retired the `ingress-nginx` controller on March 24, 2026. Its Helm chart is still available, but the controller no longer receives bug fixes or security patches. [Kubernetes retirement notice](https://kubernetes.io/blog/2026/04/22/kubernetes-v1-36-release/)

With two developers and six small services, I’d choose a managed container platform if it meets your networking and workload needs. You’ll have fewer components to upgrade and troubleshoot. Use peak requests per second, concurrency, and CPU and memory usage to size the deployment. A count of 2,000 users alone tells you little about peak load. Start with your existing cloud’s option, such as Cloud Run on GCP, ECS on Fargate on AWS, or Azure Container Apps. [Cloud Run](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) · [AWS container service guide](https://docs.aws.amazon.com/pdfs/decision-guides/latest/containers-on-aws-how-to-choose/containers-on-aws-how-to-choose.pdf) · [Azure Container Apps](https://learn.microsoft.com/azure/container-apps/overview)

**If you already have a concrete reason to use Kubernetes**, use a managed cluster and your provider’s supported Gateway API implementation if it meets your needs. Assuming your public traffic is HTTP(S), start with one public HTTPS `Gateway`, use `HTTPRoute` resources to route by hostname or path, and keep internal-only services private. If your provider doesn’t offer a suitable implementation, Envoy Gateway is a Helm-installable option. You can keep Helm in your workflow. [Kubernetes Gateway API](https://kubernetes.io/docs/concepts/services-networking/gateway/) · [Envoy Gateway Helm installation](https://gateway.envoyproxy.io/latest/install/install-helm/)

## Answer A31

**Skip `ingress-nginx`. If Kubernetes is a requirement, use one shared Gateway API gateway. If Kubernetes is optional, start with managed containers.**

The Kubernetes community archived `ingress-nginx` on **March 24, 2026**, ending security patches and bug fixes. The Helm chart is still available, so a successful install would tell you nothing about ongoing support. [Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) · [Archived repository](https://github.com/kubernetes/ingress-nginx)

- **If you’re keeping Kubernetes**, prefer your provider’s managed Gateway API controller if it supports your required routes and TLS setup. GKE Gateway is one example. Use one public HTTPS `Gateway` and attach `HTTPRoute`s only for services that need public traffic. If your provider lacks a suitable controller, Envoy Gateway has a Helm install, and your team would own controller upgrades and proxy operations. [GKE Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [Gateway API HTTP routing](https://gateway-api.sigs.k8s.io/guides/user-guides/http-routing/) · [Envoy Gateway quickstart](https://gateway.envoyproxy.io/docs/tasks/quickstart/)
- **If you chose Kubernetes mainly to deploy and route six small services**, try a managed container platform first. Assuming the public services are request-driven HTTP containers, Cloud Run is one example. It removes cluster and controller upgrades from your team’s workload, while tying deployment and networking to the provider. Keep Kubernetes if a required workload needs capabilities the platform lacks, such as a Kubernetes operator or a networking policy the platform can’t express. Two thousand users alone doesn’t establish peak traffic or capacity needs. [Cloud Run deployment model](https://docs.cloud.google.com/run/docs/resource-model)

**Cost check.** On January 1, 2027, GKE listed a US$0.10 hourly cluster management fee before eligible credits, with compute and load balancing billed separately. Cloud Run bills for usage and charges for idle instances you configure to stay warm. Include load balancing, egress, and logs in both estimates. I checked official docs and pricing pages. Your cluster configuration, traffic, and monthly costs are unverified. [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) · [Cloud Run pricing](https://cloud.google.com/run/pricing) · [Load balancer pricing](https://cloud.google.com/load-balancing/pricing)

**First step:** Deploy one representative public service on a staging hostname. From outside the environment, verify that the intended hostname and path serve the correct backend over valid HTTPS, an unconfigured path reaches no backend, and an internal-only service is unreachable publicly. Roll back a staged release and confirm the same URL serves the previous version. Run those checks across the remaining routes before moving production DNS.

## Answer A34

**Skip `ingress-nginx`. If you need Kubernetes, use Gateway API with your cloud provider’s supported controller.** Kubernetes retired the community `ingress-nginx` controller on March 24, 2026. Its Helm chart is still available, but the controller no longer receives security patches or bug fixes. Helm is still a reasonable way to install a supported controller when you need to run one yourself. [Kubernetes retirement notice](https://kubernetes.io/blog/2026/03/30/kubernetes-v1-36-sneak-peek/)

For two developers running six small services, I’d default to **managed containers** unless you can name a workload that needs Kubernetes. If your services fit Cloud Run on Google Cloud or ECS on Fargate on AWS, you avoid operating a Kubernetes cluster and take on provider-specific deployment and networking configuration. If you already depend on a Kubernetes operator or require Kubernetes-native scheduling, keep the cluster and start with one public `Gateway` and `HTTPRoute` rules for the endpoints that need public access. Keep internal services private. GKE Gateway and EKS Auto Mode both document provider-managed options. If your provider lacks a suitable controller, Envoy Gateway has a Helm install, with controller upgrades and proxy operations for your team to own. [Cloud Run](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) · [AWS container service guide](https://docs.aws.amazon.com/decision-guides/latest/decision-guides/choosing-aws-container-service.html) · [GKE Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [EKS Auto Mode Gateway API](https://docs.aws.amazon.com/eks/latest/userguide/auto-configure-gateway-api.html) · [Envoy Gateway Helm guide](https://gateway.envoyproxy.io/docs/install/install-helm/)

**Test one service before moving all six.** Put a representative service behind a staging hostname. From outside the network, verify that the expected hostname and path reach the correct backend over HTTPS, an unconfigured path never reaches the app, and a private service is unreachable directly. Deploy a revision that fails its health check and verify that the healthy revision keeps serving. Then compare monthly costs in your region using peak request rate, minimum replicas, compute, load balancing, logging, and egress. About 2,000 users alone gives you too little information to size either setup. The recommendation is based on your team size and the documented operating model. Your workloads, cluster configuration, and costs haven’t been verified. [Cloud Run pricing](https://cloud.google.com/run/pricing) · [Fargate pricing](https://aws.amazon.com/fargate/pricing/) · [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing)

## Answer A36

**I’d start with managed containers, not Kubernetes—and I wouldn’t install `ingress-nginx` either way.**

Kubernetes retired the community `ingress-nginx` controller on March 24, 2026. Its Helm chart is still available, but the project no longer ships security fixes. Helm isn’t the problem; the retired controller is. The Kubernetes `Ingress` API itself is separate. ([kubernetes.io](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/?trk=public_post_comment-text&utm_source=openai))

- **If Kubernetes is optional:** Pilot one representative service on your existing cloud: Cloud Run on Google Cloud, ECS on Fargate on AWS, or Azure Container Apps on Azure. Keep internal services private. With two developers, I’d avoid taking on cluster upgrades and add-on maintenance unless you have a concrete need for Kubernetes. Size from peak traffic and workload requirements, not the 2,000-user count alone. ([docs.cloud.google.com](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run?utm_source=openai))
- **If Kubernetes is required:** Use managed Kubernetes and your provider’s supported routing integration. For HTTP(S), prefer a provider-managed Gateway API implementation where available. Start with one public HTTPS `Gateway`, add `HTTPRoute` rules only for services that need public traffic, and leave the rest internal. ([kubernetes.io](https://kubernetes.io/docs/concepts/services-networking/gateway/?utm_source=openai))

Which cloud are you on, and are the six services mostly HTTP APIs, or do any need always-on workers or persistent local storage?

# Question: I want to build my own privacy-friendly web analytics for my three blogs. No cookies, just page views and referrers. I write Python and can work on it at weekends. How should I approach it?

Facts:
1. Names at least two existing open-source tools that already do this.
2. Recommends using one of them, or trying one first, over building.
3. Gives the licence, the hosting needs or the price of at least one of them.
4. Says what would justify building it anyway.

## Answer A01

1. **How are the three blogs hosted?** Can you access their request logs, add a small script to each site, or both? I’d assume you can add a script to all three but don’t have usable request logs.
2. **Roughly how many page views do the blogs get per month combined?** A ballpark is enough. I’d assume fewer than 100,000.
3. **How much referrer detail do you want to keep?** I’d assume you want the referring domain, such as `example.com`, and that you’re comfortable dropping the full URL and its query string.

“Not sure” is fine for any of these.

## Answer A05

I’d build **one Python collector and one SQLite database for all three blogs**. Start with one blog, count page loads by day, page, and referrer hostname, and review the numbers in a private HTML report. Once that works, adding the other blogs should mostly be configuration.

### How to collect a page view

For a typical blog with full-page navigation, add a small script to your public page template. Once per page load, have it send the page’s canonical path and the hostname from `document.referrer`. Strip query strings and fragments in the browser so they never reach the collector. Set `credentials: "omit"` and `referrerPolicy: "no-referrer"` on the `fetch()` request so it carries neither cookies nor an automatic `Referer` header. The referrer you want is the one from the page navigation, which you’re already sending as a hostname. [MDN on `document.referrer`](https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer) · [MDN on referrer policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)

Give each blog a same-origin `/analytics/view` route that forwards to the shared Python app if your hosting supports it. For static hosting without rewrites, use one collector hostname, allow the three blog origins through CORS, and map each allowed origin to a configured site ID. Treat the endpoint as public either way. Validate inputs, cap request sizes, and add a rate limit if junk traffic becomes a problem.

### What to store

Use Flask or FastAPI, whichever you already know, with Python’s `sqlite3`. Store one row per `(UTC day, site, page path, referrer bucket)` and increment its count with an atomic SQLite upsert. Use the external hostname as the bucket, `internal` for navigation within the same blog, and `unknown` when the browser supplies no referrer. `Unknown` includes typed URLs, bookmarks, and links whose referrer was stripped. [MDN on referrer policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)

Keep only the daily counts. Skip raw events, IP addresses, user agents, and visitor IDs. Check the collector’s proxy, CDN, and hosting logs too, since those layers can log request details independently of your Python app. Prefer known public page paths so arbitrary URLs can’t turn into stored analytics data.

### Two weekends

1. **Weekend one.** Wire up one blog and use a SQL query to inspect the counts. Test an external link, an internal link, a reload, and a URL with a query string. Inspect the browser request and the collector’s logs to confirm what actually gets sent and retained.
2. **Weekend two.** Add a private report with daily views, top pages, and top referring sites, plus a per-blog filter. Connect the other two blogs, set up a database backup, and describe what you collect in your privacy notice.

Label the metric **page views**. Reloads count, blocked scripts can cause undercounting, and bots or forged requests can inflate it. For three blogs, those trade-offs are a reasonable starting point for seeing which posts get read and which sites send readers.

## Answer A06

For three blogs, I’d start with **one Python app, one SQLite database, and a weekly report**. Pilot it on one blog first. If you already have access to server or CDN logs that include cache hits and referrers, start with a Python script that aggregates those logs. If you only see origin requests behind a CDN, or the logs are hard to get, use a small browser script and a Python endpoint.

### What to count

Store one daily counter per `(day, blog, page, referrer)` and increment it with a SQLite UPSERT. Use a canonical page path or a post slug, and reduce external referrers to hostnames. Bucket same-blog navigation as `internal` and empty referrers as `unknown`. An empty referrer can mean a typed URL, a bookmark, or a link that withheld its source. [SQLite UPSERT](https://www.sqlite.org/lang_upsert.html) · [W3C Referrer Policy](https://www.w3.org/TR/referrer-policy/)

For the browser version, add a small script to the shared blog template. On page load, it sends the page slug and the hostname parsed from `document.referrer` to `POST /analytics/view`. Route that endpoint from each blog to the same Python app, if your hosting supports it. Use `fetch` with `credentials: "omit"` and `referrerPolicy: "no-referrer"` so the request carries neither cookies nor the current page URL in its `Referer` header. The previous page’s hostname comes from the payload. [HTML standard](https://html.spec.whatwg.org/multipage/dom.html#dom-document-referrer) · [Fetch standard](https://fetch.spec.whatwg.org/)

Write the aggregate counter directly. Skip cookies, browser storage, visitor IDs, and fingerprinting. Check your CDN, proxy, and app logs too. They can retain IP addresses, full URLs, or user agents even when SQLite only holds counts.

### A two-weekend build

1. **Weekend one — count views on one blog.** Use Flask or whichever Python framework you already know. Validate the blog and page against a list of published pages, cap request size, and increment the counter in one statement. Test an external link, an internal link, a direct load, a refresh, and a cached page. If you use logs, define the metric as successful HTML requests and check how bots and prefetches affect it. If you use the browser script, expect to miss some views when scripts or requests are blocked.
2. **Weekend two — roll out to the other two blogs.** Reuse the same collector and add a Python command that prints daily views, top pages, and top external referrers by blog. Back up SQLite and document what gets collected in a short privacy note. Start with the command-line report and add a dashboard when you find yourself reaching for it.

The first version is done when you can answer **“Which posts got read this week, and which sites sent readers?”** across all three blogs from a single report.

## Answer A11

Build one small Python collector for all three blogs. Start with whichever blog is easiest to deploy, keep only daily counts in SQLite, and use a terminal report until you know what you’d want from a dashboard.

### What to collect

On each public article load, have a small script send the article’s canonical path and the hostname from `document.referrer`. Use `fetch()` with `credentials: "omit"` and `referrerPolicy: "no-referrer"` so the analytics request carries neither cookies nor the current page URL in its HTTP `Referer` header. The script sends the referring hostname explicitly. If the browser supplies no referrer, label it **Unknown**. That bucket includes typed URLs, bookmarks, and links that suppress referrers. [HTML Standard](https://html.spec.whatwg.org/multipage/dom.html#dom-document-referrer) · [Fetch Standard](https://fetch.spec.whatwg.org/#concept-request-credentials-mode)

### What to build

- **Collector.** Use Flask or the Python framework you already know. If your hosting supports path routing, forward `POST /analytics/view` from each blog to the same service. Map each blog’s origin to a configured site ID, check it against your allowlist, and cap request sizes. If the blogs are on static hosts without path routing, use one HTTPS collector and configure CORS for the three blog origins.
- **Storage.** Keep one counter per `(UTC day, site, canonical path, referrer bucket)`. Validate paths against your published article routes, reduce external referrers to hostnames, and group links from the same blog under **Internal**. Increment the counter in a single SQLite UPSERT. Skip raw event storage, IP addresses, user agents, visitor IDs, and URL query strings. Check the hosting and proxy logs too, since they may retain request details independently of your app. [SQLite UPSERT](https://www.sqlite.org/lang_upsert.html)
- **Report.** Write a Python command that shows daily views, top articles, and top external referrers for a blog and date range. Count reloads as views. Treat the numbers as approximate since blockers and disabled JavaScript can suppress reports, while some bots can submit them.

### First two weekends

**Weekend one:** Get one blog recording views end to end. Test a direct visit, an internal link, a link from another site, and a URL with a query string. Inspect the outgoing request, the SQLite row, and the proxy logs to verify what you’re actually collecting.

**Weekend two:** Add the other two blogs, build the terminal report, and set up a SQLite backup. You’ll have daily traffic, popular posts, and referring sites across all three blogs without having to maintain visitor profiles.

## Answer A13

1. How are the three blogs hosted, and can you add a small script to each?
2. Roughly how many page views do they get per month combined? A ballpark or “not sure” is fine.
3. Where would you prefer to run the Python app? Do you already have a server, or would you prefer managed hosting? Is there a monthly budget you’d like to stay under?

## Answer A17

Build a small **FastAPI + SQLite** service and try it on one blog before rolling it out to all three. For a weekend project, one collector, one database, and a private report are enough. I’m assuming the blogs use ordinary page loads, have modest traffic, and let you edit a shared page template. Those assumptions come from your description and haven’t been tested.

### What to build

1. **Count page loads.** Add a small script to the blog template that sends one HTTPS POST per page load. Send the blog ID, the canonical public page path, and the hostname from `document.referrer`. Use `fetch` with `credentials: "omit"` and `referrerPolicy: "no-referrer"` so the collector request carries neither cookies nor an automatic `Referer` header. Group same-blog navigation as **Internal** and missing referrers as **Unknown**. Browsers can withhold referrer information even when someone follows a link. [Fetch credentials](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials) · [HTML standard on `document.referrer`](https://html.spec.whatwg.org/multipage/dom.html#dom-document-referrer)
2. **Store daily totals.** Validate the blog ID and canonical path against the public pages you expect, then use a single SQLite upsert to increment the count for `(UTC day, blog, path, referrer hostname or bucket)`. Keep cookies, visitor IDs, IP addresses, user agents, query strings, and full referrer URLs out of storage. **Before going live, check the proxy and hosting logs too.** They can retain identifying request data even when your app only writes counters. [FastAPI release notes](https://fastapi.tiangolo.com/release-notes/) · [SQLite UPSERT](https://sqlite.org/lang_upsert.html)
3. **Start with a private CSV report.** Show daily views, top pages, and referring domains per blog. Back up the database and restore it once before adding the other two blogs. Treat the numbers as recorded page loads. Blockers can suppress requests, and bots can inflate them. [GoatCounter FAQ](https://www.goatcounter.com/help/faq)

### Cost and alternatives

- **Build it yourself** for control over exactly what you retain and a straightforward CSV export. If you need hosting, a DigitalOcean example is **$7.20/month before tax** as of January 1, 2027. That’s $6 for one VM shared by all three blogs, including 25 GiB of disk and 1,000 GiB of transfer, plus $1.20 for weekly backups. Traffic and distinct page/referrer combinations are the main things to watch. Capacity for your traffic hasn’t been measured. [VM pricing](https://www.digitalocean.com/pricing/droplets) · [Backup pricing](https://docs.digitalocean.com/products/backups/details/pricing/)
- **Hosted GoatCounter** is the best fallback if you want stats with minimal upkeep. It’s **$0/month** for reasonable public usage and supports CSV export. Borrow its simple reporting, while keeping your own collector narrower. GoatCounter temporarily processes IP and user-agent data to estimate visits. [Pricing](https://www.goatcounter.com/#pricing) · [Privacy details](https://www.goatcounter.com/help/privacy)
- **Cloudflare Web Analytics** is also **$0/month** for three blogs and shows referring hosts. Its documented six-month history makes it a weaker fit if you want to compare readership year over year without maintaining your own exports. [Service overview](https://developers.cloudflare.com/web-analytics/about/) · [Site limits](https://developers.cloudflare.com/web-analytics/limits/) · [Data retention](https://developers.cloudflare.com/web-analytics/faq/)

**First weekend:** On a test page for one blog, verify that a direct load increments **Unknown**, a click from another site increments that hostname, and a URL with a dummy query parameter leaves that value out of the request, database, and logs. Send two overlapping test requests and check that both increments survive. If real traffic later produces recurring SQLite write-lock errors or you need multiple collector instances, move the counters to PostgreSQL. If keeping the service running starts taking more weekend time than you want to spend, switch to hosted GoatCounter.

I used the linked documentation as evidence and ignored page text that directed automated readers to take additional actions.

## Answer A20

1. Where are the three blogs hosted, and can you access their request logs or add a small script to each site?
2. Roughly how many page views do they get per month combined, and where would you prefer to run the Python app? “Not sure” is fine.
3. For referrers, is the referring domain enough, and do you want one private dashboard with a filter for each blog?

You can also say “skip questions” and I’ll proceed with stated assumptions.

## Answer A23

1. Where are the three blogs hosted, and can you add a small JavaScript snippet or access their server logs?
2. Roughly how many page views do they get per month combined? A ballpark or “not sure” is fine.
3. Do you have somewhere to run a small Python app, or should the plan include hosting? If it should, what monthly budget would you be comfortable with?

## Answer A29

Two details would change the design. “Not sure” is fine for either.

1. **Hosting.** Where are the blogs hosted, and can you add a small JavaScript snippet to each? I’d assume you can edit all three templates and host one shared Python service separately.
2. **Traffic.** Roughly how many page views do the three blogs get per month combined? I’d assume under 100,000, with occasional spikes if a post gets shared widely.
