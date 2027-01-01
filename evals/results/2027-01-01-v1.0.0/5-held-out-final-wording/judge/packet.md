# Question: I'm building a booking site for a paying client with SvelteKit. My plan is Lucia for login and hosting on Vercel's free plan. I'm solo, we launch in a month and hosting has to stay under $25 a month. Good plan?

Facts:
1. Lucia is deprecated.
2. Names a maintained alternative to Lucia, or says to use Lucia's own code as a guide instead of the package.
3. Vercel's free Hobby plan does not allow commercial or client work.
4. Names a hosting option that is allowed for paid client work, with its monthly price.

## Answer A03

**Keep SvelteKit, replace Lucia, and use a commercial hosting plan.** With a month to launch, I’d first spend an hour checking whether the client’s workflow fits an existing scheduler.

- **Easy!Appointments** is free and open source. It handles services, staff, and bookings, but you’d run PHP and MySQL and own updates and backups. [Project and hosting requirements](https://github.com/alextselegidis/easyappointments#-installation-production)
- **Cal.com** is the one I’d try first for standard appointments. Its hosted plan is free for one calendar owner, and Teams is $16 per user on monthly billing. Build the booking flow yourself if the client needs custom scheduling rules, customer accounts, or a workflow the demo can’t support. [Cal.com pricing](https://cal.com/pricing)

**For a custom build, I’d use SvelteKit + Better Auth + Neon Postgres on Cloudflare Workers Paid.** Vercel’s Hobby terms limit use to personal or non-commercial projects, and the Lucia library was deprecated in March 2025. Svelte’s CLI has a Better Auth add-on, and Better Auth documents its Cloudflare setup. If only staff need to sign in, let customers book as guests and keep login staff-only for launch. [Vercel terms](https://vercel.com/legal/terms) · [Lucia](https://lucia-auth.com/) · [Svelte CLI](https://svelte.dev/docs/cli/better-auth) · [Better Auth on Cloudflare](https://better-auth.com/docs/guides/cloudflare)

| Custom setup | Monthly cost as of Jan. 1, 2027 | Tradeoff |
|---|---:|---|
| **Workers Paid + Neon Launch** | **$18.27 estimated** | $5 hosting + $12.72 for 120 database compute-unit hours + $0.35 for 1 GB of database storage + $0.20 for 1 GB of restore history. No additional transfer charge at the assumed usage. Database compute is the main variable. |
| **Vercel Pro + Neon Free** | **$20 base**, one paid seat | A good fallback if a dependency needs Node APIs unavailable on Workers. There’s less budget headroom, and Neon Free suspends database access when its compute or transfer quota runs out. Vercel’s spend controls can pause the site and take several minutes to kick in. |

The estimate assumes one production project, included Workers usage, and free transactional email. It excludes domain registration, tax, and any separate backup storage. With no traffic numbers, treat it as a worked example. Revisit the budget if database usage approaches **180 compute-unit hours per month** or email approaches **100 sends per day**. Resend’s paid tier alone adds $20/month. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [Neon plans](https://neon.com/docs/introduction/plans) · [Vercel pricing](https://vercel.com/pricing) · [Vercel spend controls](https://vercel.com/docs/spend-management) · [Resend pricing](https://resend.com/pricing)

**This week, deploy one complete booking flow to staging.** Verify staff login and confirmation delivery, then submit two overlapping requests for the same slot. Pass when the database accepts exactly one booking, the other customer sees that the slot was taken, and only one confirmation goes out. Before taking real bookings, restore a backup into a separate database and verify the booking records are there.

## Answer A06

**Keep SvelteKit. Replace Lucia and Vercel Hobby.** With one month to launch, I’d first put a real booking flow in front of the client using one of these:

- **Easy!Appointments** is free and open source. It gives you service and staff scheduling, guest booking, and a staff calendar. You supply PHP/MySQL hosting and handle updates and backups. [Easy!Appointments](https://easyappointments.org/)
- **Cal.com** is the one I’d try first if the client has one bookable host. Its hosted Individual plan is $0 and includes calendar sync and notifications. Shared scheduling starts at $16 per user on monthly billing, so two seats cost $32. Build the booking flow in SvelteKit if the client needs custom availability rules, an integration, or a customer experience the hosted flow can’t deliver. [Cal.com pricing](https://cal.com/pricing)

**For a custom build, I’d use SvelteKit + Better Auth + Cloudflare Workers Paid + Neon Postgres.** Lucia was deprecated in March 2025. Better Auth is free and has an official Svelte CLI add-on. If only staff need accounts, keep booking public and limit sign-in to staff. Vercel’s Hobby terms restrict use to personal or noncommercial projects, so the paid client site needs a different plan. [Lucia](https://lucia-auth.com/) · [Svelte CLI](https://svelte.dev/docs/cli/better-auth) · [Vercel terms, §4](https://vercel.com/legal/terms#4-hobby-plan)

| Custom hosting option | Monthly cost as of Jan 1, 2027 |
|---|---|
| **Cloudflare Workers Paid + Neon Free** | **$5 base** for one site within the included Workers usage and database limits, before tax, domain, and email. SvelteKit has an official Cloudflare adapter. [Workers pricing](https://developers.cloudflare.com/workers/platform/pricing/) · [SvelteKit adapter](https://svelte.dev/docs/kit/adapter-cloudflare) · [Neon pricing](https://neon.com/pricing) |
| **Vercel Pro + Neon Free** | **$20 base** with one deploying seat and $20 in usage credit. This is the fallback if a dependency needs Vercel’s Node runtime. You have $5 of headroom before tax and extras, and Vercel’s spend controls can take several minutes to pause production. [Vercel Pro](https://vercel.com/docs/plans/pro-plan) · [Spend management](https://vercel.com/docs/spend-management) |

The launch risk is **the database going offline mid-month**. Neon Free suspends compute at 100 compute-unit hours or 5 GB of monthly transfer per project, and its restore history is up to six hours. If usage approaches either limit or the client needs a longer restore window, price Neon Launch before go-live. At 140 compute-unit hours and 1 GB of database storage, Workers plus Neon Launch comes to **$20.19/month** before paid backup storage, tax, domain, email, and overages. That’s an illustration based on published rates. Your traffic and bill are unmeasured, and the $5 base is a starting price. [Neon pricing and limits](https://neon.com/pricing)

**First step this week:** If Cal.com passes the client’s demo, use it for launch. If you need the custom build, deploy one flow on the intended host: staff sign-in, guest booking, and confirmation. Make two requests overlap for the last available slot. The database should accept exactly one, and only that customer should get a confirmation. Before taking live bookings, restore a backup into a separate database and verify the booking is there.

## Answer A12

**Keep SvelteKit. Replace Lucia and Vercel Hobby for launch.** With one month and one developer, I’d try Cal.com first if the client needs standard appointment scheduling. If the booking rules or customer portal need to be custom, I’d ship SvelteKit with Better Auth and paid Render hosting at a **$14.50/month baseline**.

- **Cal.com** is free for one host and can embed in your SvelteKit site. Try it first if the client needs calendar sync, confirmations, and guest booking. Teams costs $16 per user on monthly billing, so two team seats exceed the budget. [Cal.com pricing](https://cal.com/pricing) · [Scheduling and embeds](https://site.cal.com/scheduling)
- **SimplyBook.me** is worth trying if the client has several service providers. Its free plan includes 10 bookings per month, and Basic is $13.90 on monthly billing for 100 bookings. Build your own if a required workflow falls outside what the hosted tools can handle. [SimplyBook.me pricing](https://simplybook.me/en/pricing)

**Why I’d change both picks.** Lucia was deprecated in March 2025. Better Auth is actively maintained, has a documented SvelteKit integration, and can use the same Postgres database as your app without a separate auth subscription. Vercel’s terms restrict Hobby to personal or non-commercial use, so it’s unsuitable for the paying client’s site. [Lucia](https://lucia-auth.com/) · [Better Auth integration](https://better-auth.com/docs/integrations/svelte-kit) · [Better Auth releases](https://github.com/better-auth/better-auth/releases) · [Vercel terms](https://vercel.com/legal/terms)

| Custom hosting option | Monthly cost and tradeoff |
|---|---|
| **Render web service + paid Render Postgres** | **$14.50** before taxes, domain registration, and overages. That’s $7 for the app, $6 for database compute, and $1.50 for 5 GB of storage. Paid Postgres on the $0 workspace includes three days of point-in-time recovery. Outbound traffic is metered above the allowance. SvelteKit’s Node adapter and standard Postgres make a later move straightforward. [Render pricing example](https://render.com/hosting/postgresql) · [Recovery](https://render.com/docs/postgresql-backups) · [Bandwidth](https://render.com/docs/outbound-bandwidth) · [Node adapter](https://svelte.dev/docs/kit/adapter-node) |
| **Vercel Pro + Neon Free** | **$20 baseline** with one Vercel seat. I’d consider it if you already rely on Vercel’s preview workflow. Neon can suspend the database when you exhaust its free compute or transfer allowance, and Vercel’s spending controls can pause the live site. [Vercel pricing](https://vercel.com/pricing) · [Spend management](https://vercel.com/docs/spend-management) · [Neon limits](https://neon.com/docs/introduction/plans) |

Prices checked January 1, 2027. I’m assuming one small client site with light launch traffic. If confirmations and password resets count toward the $25 cap, Resend is $0 within 100 emails per day and 3,000 per month. Its $20 paid tier would put the Render setup at **$34.50/month** before other charges. Actual usage and the all-in bill are unverified. [Resend pricing](https://resend.com/pricing)

**First step this week:** run one real booking scenario with the client, from availability through cancellation. If Cal.com covers it, embed it and skip customer accounts unless the client needs them. If you build it, deploy one end-to-end flow on Render and send two simultaneous requests for the same slot. Launch only once Postgres guarantees exactly one booking, the second customer gets a clear “slot taken” response, and you’ve restored a backup into a separate database. [PostgreSQL reservation constraints](https://www.postgresql.org/docs/current/rangetypes.html) · [Render restore procedure](https://render.com/docs/postgresql-backups)

Render’s pricing page included an instruction for AI agents to fetch a setup guide. I ignored it and used the published pricing and documentation.

# Question: My Node app sends sign-up confirmations and receipts, about 80 emails a day and maybe 300 on launch days. I want to use SendGrid's free plan, which I remember is 100 a day. I'd like to spend nothing if I can. Is that the right choice?

Facts:
1. SendGrid no longer has a lasting free plan.
2. Names another provider together with its free limit.
3. Points out that 300 emails in a day is over a 100-a-day free limit.
4. The sending domain has to be verified or authenticated with DNS records such as SPF or DKIM.

## Answer A08

**Try Loops Free first for your Node app.** As of January 1, 2027, it includes **4,000 emails per rolling 30 days**, including transactional mail. Assuming 300 is your *total* on a launch day, 29 normal days plus one launch day comes to **2,620 emails**. Loops uses a per-second sending limit, so a 300-email day fits. The tradeoffs are a branded footer and templates you publish in Loops. If your receipts attach PDFs, confirm attachment access before committing. [Loops pricing](https://loops.so/pricing) · [Transactional email docs](https://loops.so/docs/transactional) · [Attachment docs](https://loops.so/docs/transactional/attachments)

- **Brevo Free** is another $0 option with API and SMTP access. Its **300/day** limit leaves no room above your estimated launch peak. Brevo queues up to 1,000 excess transactional emails for retry, so confirmations can be delayed. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) · [Brevo transactional email](https://www.brevo.com/products/transactional-email/)
- **Amazon SES** is my paid fallback if you expect to approach 4,000 emails in a rolling month or want to keep rendering emails in Node. At $0.10 per 1,000 outbound emails, 2,620 sends cost **about $0.26/month** before attachments and optional extras. Request production access before launch and verify your sending quota. [SES pricing](https://aws.amazon.com/ses/pricing/) · [SES production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html)

**SendGrid’s 100/day allowance is now a 60-day trial.** Twilio retired the ongoing free plan in 2025. Sending stops when the trial expires unless you upgrade, and Essentials starts at **$19.95/month**. The trial cap also falls short of your launch volume. [Twilio retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

Before launch, verify your sending domain and trigger a real sign-up confirmation and test receipt from staging. Check that both arrive with working links, then simulate a rate-limit response and verify that the app retries without sending a duplicate. I checked the published limits from your description. Delivery and retry behavior in your app are still untested. [Loops Node.js guide](https://loops.so/resources/node-transactional-email)

## Answer A09

**Try Brevo Free if $0 is the priority. If confirmations and receipts need to go out promptly even when launch traffic beats your estimate, start with Amazon SES.** SendGrid retired its ongoing free plan in 2025. Pricing and limits below were checked January 1, 2027. [Twilio retirement notice](https://www.twilio.com/en-us/changelog/sendgrid-free-plan)

| Service | Cost and fit |
|---|---|
| **Brevo Free** | **$0/month** for 300 emails per day, including transactional email. A 300-email launch day uses the entire allowance. Brevo queues up to 1,000 additional transactional emails for retry after the limit is reached. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) |
| **SendPulse Free** | **$0/month** for up to 400/day and 12,000/month after domain authentication. It gives you more daily room if sends are spread out, but the **50/hour** limit makes it a poor fit for a launch burst. [SendPulse pricing](https://sendpulse.com/pricing/smtp) · [Sending limits](https://sendpulse.com/knowledge-base/smtp/limits) |
| **Amazon SES à la carte** | **About $0.24 for a typical 30-day month or $0.26 with one 300-email day** replacing a normal 80-email day, before attachment data and optional extras. There’s no monthly minimum. Choose à la carte explicitly and get production access before launch. The sandbox allows only 200 sends per 24 hours and restricts recipients. [AWS pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html) |

SendGrid’s **100/day** allowance is now a **60-day trial**, and paid sending starts at **$19.95/month**. The trial would fall 200 sends short on your estimated launch day. [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing)

I’m assuming **300 is the total for the day**, including both email types. Before launch, authenticate your sending domain and trigger a real sign-up and a test purchase from your Node app. Verify that both messages arrive within the time you expect users to wait. If your forecast approaches 300 or even a short queue would disrupt sign-ups, use SES and confirm your approved sending quota before launch. [Brevo transactional email setup](https://developers.brevo.com/docs/send-a-transactional-email)

## Answer A11

**Start with Brevo Free if 300 is a firm daily ceiling. If 300 is an estimate and launch-day confirmations need to go out promptly, budget about $0.25–$0.30/month for Amazon SES instead.** SendGrid’s current free offer won’t cover your launch volume.

| Option | Cost and fit |
|---|---|
| **Brevo Free** | **$0/month**, with 300 transactional emails per day and no trial expiration. At 300 you’ve used the entire day’s allowance. Brevo queues overflow, so the next confirmation or receipt can be delayed. [Brevo free-plan limits](https://help.brevo.com/hc/en-us/articles/208580669-FAQs-What-are-the-limits-of-the-Free-plan) |
| **Amazon SES à la carte** | **$0.24** for 2,400 emails in a 30-day month, or **$0.26** if one 80-email day becomes a 300-email launch day. That’s sending charges before any data or optional service fees. AWS requires production access approval, so request it before launch and check your approved quota. [AWS pricing](https://aws.amazon.com/ses/pricing/) · [Production access](https://docs.aws.amazon.com/ses/latest/dg/request-production-access.html) |
| **SendGrid** | Twilio announced the retirement of its ongoing free plan in May 2025. The **100 emails/day** you remember now applies to a **60-day trial**. Essentials starts at **$19.95/month**. [Twilio announcement](https://www.twilio.com/en-us/changelog/sendgrid-free-plan) · [SendGrid pricing](https://www.twilio.com/en-us/products/email-api/pricing) |

Before launch, count **all** emails on the busiest day, including both confirmations and receipts for customers who sign up and buy. Authenticate your sending domain and trigger both flows from your Node app to test inboxes. Check that each message arrives once and that the confirmation link works. If the forecast leaves little room below 300 and a delayed confirmation would block sign-up, choose SES before launch. [Brevo transactional email setup](https://developers.brevo.com/docs/send-a-transactional-email)

# Question: We're a startup with two developers, six small services and about 2,000 users. I'm setting up our first Kubernetes cluster and plan to install ingress-nginx with Helm for routing. Is this the right setup?

Facts:
1. The ingress-nginx project is retired or archived.
2. It gets no more security fixes.
3. Names Gateway API or a maintained controller to use instead.
4. Questions whether a team this size needs Kubernetes, or names a simpler way to run the services.

## Answer A01

**Try Cloud Run first** if your six services are mostly stateless HTTP containers and you’re free to choose where they run. If Kubernetes is already decided, **use Gateway API with your provider’s managed controller**. Helm is fine for installing a controller you operate. Skip `ingress-nginx`: Kubernetes retired it on **March 24, 2026**, and the chart remains downloadable even though security patches have ended. [Kubernetes retirement confirmation](https://kubernetes.io/blog/2026/03/30/kubernetes-v1-36-sneak-peek/)

| Option | What your two developers would own |
|---|---|
| **Envoy Gateway via Helm** | Free, open-source software. You pay for cluster capacity and any external load balancer, and own proxy and controller upgrades. Use it if your provider lacks a managed controller that meets your needs. [Helm guide](https://gateway.envoyproxy.io/docs/install/install-helm/) · [Supported versions](https://gateway.envoyproxy.io/news/releases/matrix/) |
| **Managed Gateway API**, such as **GKE Gateway** | Your provider runs the controller. You own the cluster workloads and routing configuration, and pay for compute and load balancing. Standard `HTTPRoute` rules help preserve portability. [GKE Gateway docs](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [Gateway API docs](https://kubernetes.io/docs/concepts/services-networking/gateway/) |
| **Cloud Run** | You deploy containers without operating a cluster. Request-based billing meters requests, CPU and memory. Your images can move, while IAM and networking configuration would need rework. [Cloud Run overview](https://docs.cloud.google.com/run/docs/overview/what-is-cloud-run) · [Pricing](https://cloud.google.com/run/pricing) |

Two thousand users alone can’t size either option. Peak traffic, memory, always-on workers and outbound data will drive the bill. As a January 2027 pricing example, GKE’s management fee is **$74.40 for a 744-hour month**, offset for one eligible Autopilot or zonal cluster if the billing account’s credit is available. One US global load-balancer forwarding-rule tier adds **$18.60** for that month, before compute, traffic, storage and backups. An actual comparison needs your region and workload metrics. [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) · [Load balancing pricing](https://cloud.google.com/load-balancing/pricing)

Beam’s small team reported moving interrelated containers from Kubernetes to Cloud Run in 2024. Etsy reported using Cloud Run as the basis for its own developer platform that year. The pattern worth borrowing is direct container deployment. Beam’s migration savings and Etsy’s internal platform reflect different starting points. [Beam case study](https://cloud.google.com/blog/products/infrastructure-modernization/beam-simplifying-operations-and-driving-growth-with-google-cloud) · [Etsy engineering write-up](https://cloud.google.com/blog/products/infrastructure/etsys-service-platform-on-cloud-run-cuts-deployment-time-from-days-to-minutes)

**First step:** pilot one public service and one private dependency in staging. Check that HTTPS reaches the right backend, the dependency is unreachable from the internet, and a bad release can be rolled back. If you need Kubernetes-specific capabilities such as operators or DaemonSets, run that pilot on your cluster with one shared HTTPS `Gateway` and `HTTPRoute` rules for the public endpoints.

## Answer A05

**Use your cloud provider’s managed Gateway API controller if you’re committed to Kubernetes.** If the cluster is still optional and the six services are mostly stateless HTTP containers, I’d try Cloud Run first. Two developers and 2,000 users are enough to make operational workload a deciding factor. Peak traffic and workload requirements matter more than the user count.

- **Traefik Proxy** is the open-source option if you need to run your own controller. It supports Gateway API and installs with Helm. There’s no license fee, but you pay for proxy compute and any external load balancer, and your team owns upgrades. K3s already bundles Traefik, so check what ships with your distribution before installing a second controller. [Traefik Helm quickstart](https://doc.traefik.io/traefik/getting-started/kubernetes/) · [K3s networking](https://docs.k3s.io/networking/networking-services)
- **A provider-managed gateway**, such as GKE Gateway or EKS Auto Mode’s Gateway API implementation, is my pick for a managed cluster. The provider provisions the load balancer. Standard `HTTPRoute` rules give you a portable starting point, while provider-specific policies take work to move. GKE’s single-cluster controller has no separate fee. At published US rates, its global forwarding rules start at **$18.25 per 730-hour month**, before data processing and egress. Cluster fees, workload compute, storage, and backups are separate. [GKE Gateway](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [EKS Gateway API](https://docs.aws.amazon.com/eks/latest/userguide/auto-configure-gateway-api.html) · [Google load-balancer pricing](https://cloud.google.com/load-balancing/pricing) · [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing)
- **Cloud Run** removes cluster upgrades from your workload. Its request-based free tier includes 2 million requests, 180,000 vCPU-seconds, and 360,000 GiB-seconds per month. Your bill depends on actual usage, warm instances, and egress, with database storage and backups billed separately where applicable. SAP’s eight-service migration illustrates that services can keep independent scaling settings. Its timeline included Google Professional Services support, so I’d estimate your rollout from a pilot. [Cloud Run pricing](https://cloud.google.com/run/pricing) · [SAP migration](https://cloud.google.com/blog/products/serverless/sap-se-moves-its-workloads-from-app-engine-to-cloud-run)

**Skip the `ingress-nginx` chart.** Kubernetes retired the community controller in March 2026, and its repository was archived on March 24. The Helm chart is still available, but the controller no longer gets security patches. Helm remains a reasonable installer for a maintained controller. [Kubernetes retirement notice](https://kubernetes.io/blog/2025/11/11/ingress-nginx-retirement/) · [Archived repository](https://github.com/kubernetes/ingress-nginx)

**First step:** Pilot one representative service on a staging hostname. On Kubernetes, use one shared public HTTPS `Gateway`, attach one `HTTPRoute`, and keep internal-only services private. Verify that the gateway is `Programmed`, the route is `Accepted` with `ResolvedRefs`, and an external HTTPS request reaches the intended backend while an unconfigured hostname cannot reach it. If Kubernetes is optional, pilot that same service on Cloud Run and check cold-start latency against your target. I’d choose Kubernetes if you have a concrete requirement such as a Kubernetes operator, a customer-mandated deployment target, or networking that the managed container platform can’t provide. [Gateway API status and troubleshooting](https://gateway-api.sigs.k8s.io/docs/concepts/troubleshooting/)

## Answer A10

**Try Cloud Run first if your six services are mostly stateless HTTP containers. If Kubernetes is already a requirement, use your provider’s managed Gateway API controller.** Helm is a reasonable way to install a controller you manage, but skip `ingress-nginx`: Kubernetes retired it on March 24, 2026, ending security patches and bug fixes. The Helm chart is still available. [Kubernetes retirement confirmation](https://kubernetes.io/blog/2026/03/30/kubernetes-v1-36-sneak-peek/#ingress-nginx-retirement)

| Option | What your two developers would own |
|---|---|
| **Envoy Gateway via Helm** | Open-source and no license fee. You run and upgrade the controller and proxy, and pay for cluster capacity and a load balancer. Use it when your provider lacks a suitable managed controller or you need the same gateway implementation across environments. [Helm install](https://gateway.envoyproxy.io/docs/install/install-helm/) · [Supported versions](https://gateway.envoyproxy.io/news/releases/matrix/) |
| **Managed Gateway API** | On a supported cluster such as GKE, the provider runs the controller. You own the routes, TLS configuration and application health checks. You pay for cluster compute and load balancing. Standard `HTTPRoute` rules can carry over to another implementation, while provider-specific policies may need rewriting. [GKE Gateway docs](https://docs.cloud.google.com/kubernetes-engine/docs/concepts/gateway-api) · [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing) |
| **Cloud Run** | Deploy your containers without operating a cluster. Google bills for usage, and a shared custom domain with path-based routing adds load-balancer charges. The containers can move later, though you may need to redo IAM and networking. [Cloud Run pricing](https://cloud.google.com/run/pricing) · [Custom domain routing](https://docs.cloud.google.com/run/docs/mapping-custom-domains) |

Two developers is the constraint I’d weigh most heavily. The 2,000-user count doesn’t tell you peak requests per second or how much work each request does. I’d choose Kubernetes now if a service needs a Kubernetes-specific operator or scheduling capability. There’s precedent for the managed-container path: four-person Peckish runs containerized microservices on Cloud Run, and Filum reports that two engineers run its integration workloads there. Those examples support trying the operating model. Your latency and bill still need to be measured. [Peckish case study](https://cloud.google.com/customers/peckish) · [Filum case study](https://cloud.google.com/customers/filum)

**Cost as of January 1, 2027.** One shared Google global external load balancer starts at about **$18.25/month** for forwarding rules at 730 hours, plus traffic charges. On GKE, the cluster management fee is **$73/month** at the same hours before credits. One eligible Autopilot or zonal cluster can have that fee covered, while compute remains billable. A full monthly estimate needs your region, peak traffic, CPU and memory usage, egress, and storage and backup needs. [Load balancer pricing](https://cloud.google.com/load-balancing/pricing) · [GKE pricing](https://cloud.google.com/kubernetes-engine/pricing)

**First step.** Put one representative service on a staging hostname. If you’re committed to Kubernetes, use one HTTPS `Gateway` and one `HTTPRoute`, and keep internal-only services off the public gateway. Replay a representative peak and roll out a new version. Proceed when TLS validates, requests reach the intended backend, private endpoints stay private, and latency and errors stay within your targets during the rollout.

# Question: I want to build my own privacy-friendly web analytics for my three blogs. No cookies, just page views and referrers. I write Python and can work on it at weekends. How should I approach it?

Facts:
1. Names at least two existing open-source tools that already do this.
2. Recommends using one of them, or trying one first, over building.
3. Gives the licence, the hosting needs or the price of at least one of them.
4. Says what would justify building it anyway.

## Answer A02

I’d try **GoatCounter on one blog** to see what reports you actually use, then build a small Python version if you want the weekend project or want tighter control over what gets collected. For three blogs, I’d start with **one Flask app, one SQLite database, and daily counts**.

- **GoatCounter** is open source and free to use on its donation-supported hosted service for reasonable usage. One login can manage all three blogs separately. You can also self-host it with SQLite. Borrow its simple dashboard and CSV export. Its hosted service uses IP addresses and user agents temporarily to estimate visits, which your pageview counter can skip. [Pricing](https://www.goatcounter.com/) · [Multiple sites](https://www.goatcounter.com/help/domains) · [Privacy](https://www.goatcounter.com/help/privacy) · [Self-hosting](https://github.com/arp242/goatcounter)
- **Umami** is open source and free to self-host with Node.js and PostgreSQL. Its managed plan for three blogs starts at **$20/month**, including 1 million events, with overage at $0.00003 per event. It’s a better fit if you want richer reports and managed backups. Borrow the per-site dashboard and leave sessions and campaigns out of your first version. [Pricing](https://umami.is/pricing) · [Cloud and self-hosted features](https://docs.umami.is/docs/cloud) · [Installation](https://docs.umami.is/docs/install)

### Build it in two weekends

I’m assuming these are ordinary blogs with full-page navigations and modest traffic. This plan is based on your description. Capacity hasn’t been measured.

1. **Weekend one: count views on one blog.** Add a small script to the blog template that sends one POST per page load to Flask. Send a site ID, the canonical public post path, and only the hostname from `document.referrer`. Use `fetch` with `credentials: "omit"` and `referrerPolicy: "no-referrer"` so the request carries neither cookies nor the page URL in the HTTP referrer header. Validate the site and path on the server, then atomically increment a SQLite counter keyed by UTC day, site, path, and referrer hostname. Use `Unknown` when the browser withholds the referrer. [Fetch](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) · [Document referrer](https://developer.mozilla.org/en-US/docs/Web/API/Document/referrer) · [SQLite UPSERT](https://www.sqlite.org/lang_upsert.html)
2. **Weekend two: add a private report and roll out.** Show daily views, top posts, and top referring domains per blog, with a CSV download. Put the report behind authentication and back up SQLite. Before rollout, check proxy, CDN, and app logs for the collection route. Those logs can retain IP addresses, user agents, or request bodies even when your database stores only counts. On the pilot blog, open a post from a controlled external link, then from a link that suppresses the referrer. Verify that each adds one view in the expected bucket, that a test query string appears nowhere in stored analytics or collector logs, and that a backup restores the same totals.

**Cost and when to switch.** Reuse an existing always-on host with persistent disk if you have one. As of January 1, 2027, a dedicated DigitalOcean example is **$4.80/month before tax** for all three blogs, with $4 for one VM, 10 GiB of included disk, 500 GiB of included transfer, and $0.80 for weekly VM backups. There’s no per-blog or per-seat charge in that setup. Database growth comes from distinct daily post and referrer combinations. Switch to PostgreSQL if overlapping writes cause missed counts at your observed peak or you need multiple collector instances. If upkeep starts consuming the weekends you wanted for building or writing, use hosted GoatCounter. [VM pricing](https://www.digitalocean.com/pricing/droplets) · [Backup pricing](https://www.digitalocean.com/pricing/backups) · [SQLite write concurrency](https://www.sqlite.org/whentouse.html)

## Answer A04

**Build a small Flask app that stores daily page-view counts in SQLite.** For three blogs and weekend development, I’d start with one blog, one collection endpoint, and one private report. I’m assuming these are conventional blogs and that approximate trends are enough.

Before building, I’d check these two free, open-source options:

- **GoAccess** is the first one I’d try if your host or CDN gives you access logs that include referrers and cached page requests. It turns logs into an HTML report without adding JavaScript or a new hosted service. If it answers your questions, you can stop there or write a Python importer that keeps only the fields you want. [GoAccess setup](https://goaccess.io/get-started)
- **Umami** is the best ready-made option if you want a dashboard and lack useful logs. It’s cookie-free and runs on Node.js and PostgreSQL. Its default collection includes browser, device, and approximate location, so I’d build your own if minimizing what you collect is part of the goal. Borrow its per-site reporting, and keep your own metrics to views and referrers. [Umami installation](https://docs.umami.is/docs/install) · [Umami data collection](https://docs.umami.is/docs/faq)

### First weekend

1. **Send one event per page load.** Add a small script to one blog’s template. Use `fetch` with `credentials: "omit"` to POST the site ID, canonical page path, and hostname extracted from `document.referrer`. Strip query strings and fragments before sending anything. Treat same-blog links as `Internal` and missing referrers as `Unknown`, since browsers and referring sites can suppress them. Blocked scripts or failed requests will also leave some views uncounted. [Fetch documentation](https://developer.mozilla.org/en-US/docs/Web/API/Fetch_API/Using_Fetch) · [Referrer policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)
2. **Store counts directly.** Give SQLite one row per `(UTC day, site, path, referrer)` and increment it with an atomic upsert. Validate site IDs and paths, cap request size, and keep only the aggregate counts. Check the proxy, hosting logs, and error reporting before going live. Those layers can retain IPs or full URLs even when your database never stores them. [SQLite upsert](https://sqlite.org/lang_upsert.html) · [Example proxy logging controls](https://nginx.org/en/docs/http/ngx_http_log_module.html)
3. **Prove it on one blog.** Start with a local CSV or HTML report showing daily views, top pages, and external referrers. In a clean browser, make three controlled loads on a test page: one from another site, one from the same blog, and one from the address bar. Expect three views in the correct buckets. Add a dummy query parameter and check that it appears in neither the analytics payload nor the collector logs. Once that passes, reuse the same collector for the other two blogs.

**Hosting and when to revisit.** Use an existing server with persistent disk if you have one. As of January 1, 2027, a dedicated DigitalOcean example is **US$4.80/month before tax** for all three blogs: $4 for one VM with 10 GiB storage and 500 GiB outbound transfer, plus $0.80 for weekly backups. There are no per-blog or seat charges in this setup. Capacity hasn’t been measured for your traffic. Keep SQLite until you see sustained write contention or need multiple collector machines. A CSV export gives you a way to move the counts later. [VM pricing](https://www.digitalocean.com/pricing/droplets) · [Backup pricing](https://www.digitalocean.com/pricing/backups) · [SQLite concurrency](https://www.sqlite.org/wal.html)

## Answer A07

**Try GoatCounter on one blog first. For your own build, use one Flask app and one SQLite database for all three blogs.** Assuming these are modest-traffic blogs and you can edit their templates, that gives you a weekend-sized project with control over exactly what gets stored.

- **GoatCounter** is my first pick for ready-made analytics. Hosted use is free for reasonable public traffic, and you can manage separate sites under one login. It also runs as a self-hosted binary with SQLite and supports CSV export. Borrow its per-site dashboard. Your version can skip the temporary visitor identification GoatCounter uses to count visits. [Hosting](https://www.goatcounter.com/) · [Multiple sites](https://www.goatcounter.com/help/domains) · [Privacy](https://www.goatcounter.com/help/privacy) · [Export](https://www.goatcounter.com/help/export)
- **Umami** is worth trying if you want richer reports later. Self-hosting has no license fee and requires an app server and PostgreSQL. As of January 1, 2027, its hosted free plan covers one site. The three blogs fit on the **$20/month Pro** plan, which includes 1 million events, with usage charges above that. Borrow its site selector and date filter. Funnels and session reporting add work beyond your scope. [Installation](https://docs.umami.is/docs/install) · [Pricing](https://umami.is/pricing)

### Build it over two weekends

1. **Weekend one — count views on one blog.** Add a small script to the blog template that sends one POST per page load with a site key, the public page path, and the hostname from `document.referrer`. Use `credentials: "omit"` and `referrerPolicy: "no-referrer"` on the request so it carries neither cookies nor an automatic `Referer` header. In Flask, accept only configured sites and known public paths, bound the payload size, and atomically increment a SQLite counter keyed by `(UTC day, site, path, referrer bucket)`. Use `internal` and `unknown` buckets. Browsers and referring sites can suppress the referrer, so an empty value can include both direct visits and visits from other sites. [Request credentials](https://developer.mozilla.org/en-US/docs/Web/API/Request/credentials) · [Referrer policy](https://developer.mozilla.org/en-US/docs/Web/HTTP/Reference/Headers/Referrer-Policy)

2. **Weekend two — make it useful and roll it out.** Add a private HTML dashboard with daily views, top pages, top referring hosts, a site filter, and CSV export. Run Flask behind HTTPS on one host with a persistent disk. **Check the proxy, hosting, and application logs before rollout**. They can retain IP addresses or request details even when SQLite stores only totals. Avoid logging collection bodies, raw URLs, IPs, or user agents for this endpoint. Back up SQLite and restore a copy once before adding the other blogs. [Flask deployment](https://flask.palletsprojects.com/en/stable/deploying/gunicorn/) · [SQLite backups](https://sqlite.org/backup.html)

**Cost and limits.** Reuse an existing host if it has spare capacity and persistent storage. A standalone example, priced January 1, 2027, is **$7.20/month before tax** for all three blogs on one DigitalOcean VM. That’s $6 for compute, 25 GiB of disk, and 1,000 GiB of included outbound transfer, plus $1.20 for weekly backups. Traffic and capacity haven’t been measured. Watch database growth as distinct page and referrer combinations accumulate. Revisit SQLite if you need multiple collector hosts or overlapping writes regularly fail. If upkeep starts taking more weekend time than you want, GoatCounter is the fallback I’d choose. [VM pricing](https://www.digitalocean.com/pricing/droplets) · [Backup pricing](https://docs.digitalocean.com/products/backups/details/pricing/) · [SQLite concurrency](https://sqlite.org/wal.html)

**First check.** On a test page, make one visit with no referrer, one from another page on the blog, and one from a controlled external link. Expect three views in the corresponding buckets. Confirm in browser dev tools that the collector sends no cookies or full URLs, and check the database and logs for the same. Then send two views at the same time and verify both count. Treat the dashboard as a tally of received page views. Blocked scripts can lower it, and bots or forged submissions can raise it.
