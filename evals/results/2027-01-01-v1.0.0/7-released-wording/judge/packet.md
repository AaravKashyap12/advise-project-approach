# Question: I want to build my own uptime monitor that checks my five websites and emails me when one goes down. Node.js, weekend project. How should I build it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or trying one of them before building, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A01

**Try Uptime Kuma if you want alerts today; build the Node.js worker if you want the weekend project.** Both existing options are free and open source, but you supply the host and email service:
- **Uptime Kuma** is my first pick off the shelf: run it in Docker, add five HTTP monitors in the UI, and configure SMTP. Borrow its test-notification idea, not the dashboard. ([github.com](https://github.com/louislam/uptime-kuma))
- **Gatus** is the config-first alternative: run it in Docker with YAML and SMTP settings. Borrow its explicit success conditions, not its many integrations. ([github.com](https://github.com/TwiN/gatus))

**Build it in three steps**
1. **Check five URLs.** Use one Node.js 24 LTS process and a config file with a name and URL per site. Run checks concurrently every 60 seconds without overlapping rounds. Use `fetch` with `AbortSignal.timeout(5_000)`; count a final `2xx` as healthy and anything else as a failed check. Log the status or error and elapsed time. ([github.com](https://github.com/nodejs/release?utm_source=openai))
2. **Email on changes, not on every failure.** After two consecutive failures, send one **DOWN** email; after the next success, send one **RECOVERED** email. Keep each site’s state and pending alerts in a small JSON file written via temp file and rename, so restarting doesn’t forget an outage. Retry failed sends with backoff without holding up the checks. Keep the provider behind a `sendAlert` function so it’s easy to replace.
3. **Run it somewhere independent.** Use an always-on host outside the infrastructure serving the five sites, and configure the worker to restart on boot or crash. A monitor on the same host can go silent during the very outage it’s supposed to report. Skip the dashboard, database, and public API.

**Cost as of January 1, 2027:** $0/month incremental on an existing independent host, or **$4/month** for a basic DigitalOcean VM with 10 GiB disk and 500 GiB outbound transfer included, before tax and without paid backups. Resend adds $0 within its free limits of 100 emails/day and 3,000/month, assuming you already have a domain you can verify. The VM is the fixed cost; flapping sites are what can drive up email volume. ([digitalocean.com](https://www.digitalocean.com/pricing/droplets?utm_source=openai))

**First test:** Point it at a local endpoint you can switch from `200` to `503`. Confirm one failure sends nothing, two send one DOWN email, restarting while it’s still down sends no duplicate, and switching back to `200` sends one RECOVERED email. Check your actual inbox. If missed alerts would cost money or wake someone on call, don’t rely on this worker alone: add an independent heartbeat check or use managed multi-location monitoring.

## Answer A02

**I’d build it as one Node.js worker and use UptimeRobot as a safety net while you test it.** For five sites and one email recipient, skip the dashboard, database server, and job queue.

- **Uptime Kuma** is free and open source. It runs on an always-on host with Docker, persistent storage, and an SMTP sender. Borrow its HTTP checks and email alerts, not its dashboard or status pages. Its release page shows active maintenance. ([github.com](https://github.com/louislam/uptime-kuma))
- **UptimeRobot** is the one I’d try first for immediate coverage: its free hosted plan includes 50 monitors, five-minute checks, and email alerts. Borrow the idea of confirming a failure before alerting, but don’t build a multi-region system this weekend. If all you need is reliable email and five-minute checks are fine, use it instead; build your own to learn or control exactly what counts as down. ([uptimerobot.com](https://uptimerobot.com/availability-monitoring/?utm_source=openai))

**Build it in three steps**

1. **Probe.** Put the five public URLs in a config file. On Node.js 24 LTS, run concurrent `GET` checks once a minute, each with a five-second timeout. Don’t start a round while the previous one is still running. Treat a final `2xx` as healthy; if a site can return an error page with `200 OK`, check for a short expected string too. ([nodejs.org](https://nodejs.org/en/about/previous-releases))
2. **Alert on changes.** Two consecutive failures mark a site down; one success marks it recovered. Persist the state and pending notification in a local JSON file using an atomic replace so a restart doesn’t forget the outage. Send one email per transition with the URL, timestamp, and failure reason. Retry failed sends with the same Resend idempotency key, and keep the API key out of Git. Resend requires a verified sending domain for regular sending. ([resend.com](https://resend.com/docs/send-with-nodejs))
3. **Run it outside the sites’ infrastructure.** Use a Linux service that starts on boot and restarts on failure. A DigitalOcean 1 GiB VM is **$6/month** as checked January 1, 2027, with disk and transfer included; weekly backups add **$1.20/month**. Resend adds **$0** within 100 emails/day and 3,000/month, assuming you already own the sending domain. Cap log retention. A dead monitor can’t email you, so keep independent coverage if a missed outage matters. ([digitalocean.com](https://www.digitalocean.com/pricing/droplets))

**First test:** Point it at one test endpoint you can switch from `200` to `503`. Verify you get one outage email after two failures, no repeat after restarting the worker while it’s still down, and one recovery email when it returns to `200`. Then add the other four sites. If you later need multi-region confirmation or business-critical paging, use a managed monitor rather than stretching this single worker.

# Question: I'm going to build a self-hosted link shortener with click counts for my small team. I know Python and FastAPI. What's the best architecture?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or trying one of them before building, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A03

**Try Shlink first; if you want to build it, use one FastAPI app and SQLite.** That’s my recommendation assuming a small team creates links, anyone with a link can follow it, and you need total visits rather than unique visitors.

- **Shlink** is free and open source. Its Docker image includes SQLite for a trial, and it has an API and an optional web client. It already counts visits and can filter suspected bots. Its docs recommend an external database for production. Try this first if the goal is to give the team a working tool without owning the application code. ([getshlink.org](https://getshlink.org/documentation/install-docker-image/))
- **YOURLS** is also free and open source, with a built-in admin interface and click reports. It needs PHP and MySQL or MariaDB, so I’d favor it if you already run that stack. Both projects publish releases. Build your own if you want a Python project, a custom team workflow, or aggregate-only storage. ([github.com](https://github.com/YOURLS/website/blob/main/docs/introduction.md?utm_source=openai))

**If you build it**
- **Deploy one service.** Put FastAPI behind your HTTPS reverse proxy and keep SQLite on a persistent local disk. Use one `links` table with a unique `slug`, `destination_url`, `click_count`, and `disabled_at`. Put creation, editing, and stats behind your existing team login or VPN. Only the redirect route needs to be public, and it should only redirect to `http` or `https` destinations. Skip Redis, queues, and a separate frontend. ([fastapi.tiangolo.com](https://fastapi.tiangolo.com/deployment/docker/?utm_source=openai))
- **Count redirects, not people.** On `GET /{slug}`, increment the counter atomically in SQL, commit, then return `302` with `Cache-Control: no-store`. Don’t read the count into Python and write back `count + 1`. Exclude `HEAD`, but expect some chat previews and bots to make `GET` requests. Label the metric **redirects**, and don’t store IPs or referrers just to get a total. ([rfc-editor.org](https://www.rfc-editor.org/rfc/rfc9110.pdf?utm_source=openai#page=135))
- **Protect the links before sharing them.** Use an SQLite build with the WAL corruption fix, schedule off-host database backups, and test a restore. If you need a new VM, an illustrative price checked January 1, 2027 is **$7.20/month**: $6 for a DigitalOcean VM with 25 GiB disk and 1,000 GiB transfer, plus $1.20 for weekly VM backups. That assumes no transfer overage and excludes domain, tax, and any separate backup storage. ([sqlite.org](https://sqlite.org/releaselog/3_51_3.html?utm_source=openai))

**First check:** Create one link, send 100 overlapping `GET`s without following the redirect, and verify 100 correct `302`s and a count increase of exactly 100. Then restore a backup to a fresh instance and verify the link still works. Move to PostgreSQL when you need app instances on multiple hosts or measured SQLite write contention pushes redirects past your latency target—not at an arbitrary team size. ([sqlite.org](https://sqlite.org/wal.html))

## Answer A06

**Try Shlink first; if you want to build it, use one FastAPI app and SQLite on one host.** I’m assuming teammates create links, anyone with a link can follow it, and you need total counts rather than unique visitors.

- **Shlink** is my first pick if you just need the tool. It’s free and open source, runs in Docker on your host, and can count visits without tracking IP addresses, referrers, or user agents. ([github.com](https://github.com/getshlink/shlink))
- **YOURLS** is a free, open-source alternative if you already run PHP and MySQL or MariaDB. Its built-in admin and stats are worth borrowing as a design pattern; I wouldn’t add a PHP stack just for this. Both projects had published releases when checked on January 1, 2027. ([github.com](https://github.com/YOURLS/website/blob/main/docs/introduction.md?utm_source=openai))

**What I’d build in FastAPI**
- **One app, two surfaces.** Keep `GET /{slug}` public and put link creation, editing, disabling, and stats behind your existing team login or VPN. Accept only `http` and `https` destinations, and don’t fetch them server-side. If the links themselves are confidential, protect the redirect route too—a short slug isn’t access control.
- **One table, one write per redirect.** Store `slug` (unique), `destination`, `created_at`, `disabled_at`, and `click_count`. Increment the counter in the database with `UPDATE … SET click_count = click_count + 1 … RETURNING destination`, commit, then send a `302` with `Cache-Control: no-store`. Label the metric **redirect requests**: bots and link previews can count too. Skip per-visit records and check that proxy logs aren’t retaining visitor data you don’t need. ([sqlite.org](https://www.sqlite.org/lang_returning.html))
- **One host, with a tested backup.** Put FastAPI behind your existing HTTPS proxy, or use Caddy. Keep SQLite on persistent local disk and back it up off-host using SQLite’s backup API. If you enable WAL, verify that the SQLite version **Python actually loads** includes the WAL-reset corruption fix: 3.51.3 or later, or a patched backport. On an existing host there’s no new software subscription or per-seat fee in this design; budget for the domain and off-host backups if you don’t already have them. ([fastapi.tiangolo.com](https://fastapi.tiangolo.com/deployment/https/?h=https&utm_source=openai))

**First check:** Create one link on a test instance and send 100 overlapping GETs without following the redirects. Expect 100 responses with the right destination and a counter increase of exactly 100; then restore a backup into a fresh instance and verify the link and count. That’s a correctness check, not a capacity benchmark. Start with PostgreSQL instead if you already operate it or need app instances on multiple hosts; otherwise switch when measured SQLite write contention pushes redirect latency or errors past your target. Skip Redis and queues for v1. ([sqlite.org](https://www.sqlite.org/wal.html))

# Question: We're a 12-person company and want to build an internal tool to store and share our passwords securely. We know React and Node. How do we approach it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using one of them instead of building.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building something of their own, or that nothing here does.

## Answer A04

**Pilot Bitwarden Teams Cloud. Build the workflow around the vault, not the vault itself.** I’m assuming these are logins employees use, not production secrets that applications need to retrieve.

| Existing option | Cost for 12 people, checked January 1, 2027 | What decides it |
|---|---:|---|
| **Passbolt Community Edition** | **$0 license**; you pay for hosting, storage, backups, and staff time | Open-source pick if you must self-host. Your team owns patching and restore drills; Community Edition lacks admin-assisted account recovery. If installing from OS packages, use the new repositories: Passbolt says the old ones will be deprecated in Q1 2027. ([passbolt.com](https://www.passbolt.com/pricing/pro?currency=usd)) |
| **Bitwarden Teams Cloud** | **$48/month equivalent** ($576/year before tax) | My first pick: company-owned sharing, groups, and event logs without running a vault server. It supports password-protected exports you can test for recovery. ([bitwarden.com](https://bitwarden.com/pricing/business/)) |
| **1Password Teams Starter Pack** | **$34.93/month equivalent** ($419.16/year at published annual rates) | The lower-cost hosted alternative: $24.95 for 10 seats plus two at $4.99. Confirm the 12-seat price at checkout, since another official page still says “up to 10.” Desktop exports are unencrypted, so plan for safe handling if you migrate. ([1password.com](https://1password.com/pricing/business)) |

**Start with a one-week pilot using dummy credentials.** Use named accounts instead of shared logins wherever the underlying service supports them. For the credentials you must share, set up two owners with hardware-key MFA and company-owned folders with access by role. Before importing real passwords, verify that an unauthorized employee can’t open a restricted item, an offboarded test user loses access after syncing, and an owner can restore dummy entries from an encrypted export into a separate test vault. **Removing vault access doesn’t invalidate a copied or cached password:** rotate sensitive shared credentials at the underlying service when someone leaves, and rotate credentials previously posted in chat or spreadsheets during migration. ([bitwarden.com](https://bitwarden.com/help/password-manager-plans/?utm_source=openai))

**Use React and Node only if the pilot exposes a workflow gap.** Build access requests, approvals, or offboarding checklists; let employees open passwords in the vendor’s client. Keep passwords and vault keys out of your app, database, and logs. Bitwarden’s organization API handles members, groups, and events without providing access to individual vault items. If you require SSO or centrally enforced MFA, evaluate Enterprise before rollout; if policy requires self-hosting, pilot Passbolt instead. I’d only revisit building a vault if a documented requirement rules out existing products and you can fund independent security review and ongoing maintenance. ([bitwarden.com](https://bitwarden.com/en-gb/help/public-api/?utm_source=openai))

## Answer A08

**Pilot Bitwarden Teams first.** I’m assuming you need to share logins that employees use directly and that cloud hosting is acceptable. For a 12-person team, I’d use an existing vault and build with React and Node only if the pilot exposes a workflow you need to customize.

| Option | Cost for 12 people | What would make me choose it |
|---|---:|---|
| **Passbolt Community Edition** | **$0 license**, plus hosting and staff time | Choose it if self-hosting is required and someone can own updates, email delivery, backups, and restore drills. Admin-assisted account recovery is a Pro feature. [Pricing](https://www.passbolt.com/pricing/pro) · [Hosting and recovery](https://www.passbolt.com/docs/hosting/maintenance/backup/) |
| **Bitwarden Teams** | **$48/month equivalent, $576/year** | My default for company-owned shared folders, group permissions, and event logs without running a server. [Pricing](https://bitwarden.com/pricing/business/) · [Onboarding and offboarding](https://bitwarden.com/help/onboarding-and-succession/) |
| **1Password Teams Starter Pack** | **$34.93/month equivalent, $419.16/year** | The best hosted alternative. The base plan covers 10 people and two extra seats cost $4.99 each per month. Pick it if your team prefers its clients and the pilot confirms the permissions and reporting you need. [Pricing and plan comparison](https://1password.com/pricing/business) |

Prices are published USD rates checked January 1, 2027, with annual billing and before tax. Seats drive the hosted subscription cost. Budget separately for your own backup storage and staff time. I checked vendor docs and release histories for all three and did not run a product trial or measure setup time. [Bitwarden releases](https://github.com/bitwarden/server/releases) · [Passbolt releases](https://github.com/passbolt/passbolt_api/releases) · [1Password releases](https://releases.1password.com/)

**Run a one-week pilot with three people and dummy credentials.**

1. Set up two vault owners, enable phishing-resistant MFA, and create two company-owned shared folders with different permissions. Have each participant sign in through the browser extension and verify that only the intended users can access each login. [Bitwarden MFA setup](https://bitwarden.com/help/setup-two-step-login-fido/) · [Bitwarden onboarding](https://bitwarden.com/help/onboarding-and-succession/)
2. Remove a test user, confirm they lose access after syncing, then rotate the shared password at the source and verify the old one fails. **Revoking vault access leaves previously copied or cached passwords usable until you rotate them.** Test restoring a password-protected export into a separate test vault. If you plan to store attachments, test their recovery separately. [Removal and offline caching](https://bitwarden.com/help/remove-users/) · [Export and restore](https://bitwarden.com/help/export-your-data/) · [Backup responsibility](https://bitwarden.com/help/data-storage/)
3. If those checks pass, roll it out. Use individual accounts wherever the underlying service supports them, and move the remaining shared logins into company-owned folders. If you require SSO, centrally enforced MFA, or admin-assisted account recovery, price Bitwarden Enterprise at **$72/month equivalent, $864/year** for 12. [Pricing](https://bitwarden.com/pricing/business/) · [Enterprise controls](https://bitwarden.com/help/enterprise-feature-list/)

If you need custom access approvals or onboarding, build that workflow in React and Node. Store requests, approvals, and vault references in your app, and let employees open credentials in the vault’s own client. Bitwarden’s organization API can manage members, groups, shared folders, and event logs. A custom vault only makes sense if a hard requirement survives the pilot and you can fund ongoing security review, patching, and recovery drills. [Bitwarden Public API](https://bitwarden.com/help/public-api/)

# Question: I'm building a page where clients can book a call with me, synced to my Google Calendar. Next.js. What's the best way to do it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or embedding one of them, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A05

**Use Google Calendar Appointment Schedules and embed it on a Next.js `/book` page.** Assuming it’s just you, one call type, and one calendar, let Google handle availability and bookings. Your site owns the landing page; you don’t need a booking database, API route, or Google OAuth flow. ([support.google.com](https://support.google.com/calendar/answer/10729749?hl=en-7&utm_source=openai))

- **Google Calendar — $0/month incremental** for one booking page with a personal Google account, as checked January 1, 2027. No extra service to host. The main trade-off: Google controls the booking UI, and the public page shows your Google account name and profile photo. Check both before publishing. ([support.google.com](https://support.google.com/calendar/answer/16287038?hl=en-JE))
- **Cal.com — $0/month on the hosted Individual plan**, as checked January 1, 2027. Pick it if both work and personal calendars need to block slots and your Google plan doesn’t support that, or if you need multiple call types. It offers a themeable embed, but adds another service with access to your calendar. ([site.cal.com](https://site.cal.com/pricing))

**First step:** In Google Calendar, create a 30-minute appointment schedule, set your hours and minimum notice, and choose Google Meet if that’s where you’ll take calls. Copy the **Inline booking page** embed into `app/book/page.tsx` if you use the App Router, and include a plain booking link as a fallback. Before sharing, mark a slot **Busy** and verify it disappears. Then book a different slot from your phone in a private browser window and confirm the invite arrives, the event appears on your calendar, and the booked slot is no longer offered. ([support.google.com](https://support.google.com/calendar/answer/10729749?hl=en-7&utm_source=openai))

**Build it yourself only if** neither embed can support a requirement like client-portal permissions or custom booking rules. Google’s free/busy lookup and event creation are separate API calls; a custom flow has to handle two clients trying to claim the same slot, plus retries and cancellations. I wouldn’t take that on for a public intro-call page. ([developers.google.com](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query))

## Answer A07

**Use Google Calendar Appointment Schedules and embed the booking page on your Next.js `/book` route.** Assuming you’re the only host, you offer one type of call, and your busy time is on one Google Calendar, this adds **$0/month** with an eligible account and gives you conflict checking and Google Meet without a scheduling backend. [Google plan eligibility](https://support.google.com/calendar/answer/16287038?hl=en) · [Appointment setup](https://support.google.com/calendar/answer/10729749?hl=en)

| Option | When I’d pick it |
|---|---|
| **Google Calendar Appointment Schedules** | First choice for one call type. A personal Google account includes one booking page. Checking secondary calendars requires an eligible paid plan. [Google plan comparison](https://support.google.com/calendar/answer/16287038?hl=en) |
| **Cal.com** | Best alternative if you need multiple call types, conflict checks across several calendars, or more control over the embed’s appearance. The hosted individual plan is $0/month and includes unlimited event types and calendar connections. [Pricing](https://site.cal.com/pricing) · [Embed options](https://site.cal.com/embed) |
| **Calendly** | A good fit if you already use it. Free includes one event type, one connected calendar, and a website embed. Standard is listed at $10/month for one host, billed annually, and adds multiple calendars and automated reminders. [Pricing](https://calendly.com/pricing/) · [Plan details](https://calendly.com/help/choose-the-right-calendly-plan-for-your-team.html) |

Pricing and plan details checked January 1, 2027.

1. In Google Calendar on desktop, create an **Appointment schedule**. Set the duration, hours, buffer, and minimum notice. Select Google Meet if you want video calls, and enable **Check calendars for availability**. [Setup guide](https://support.google.com/calendar/answer/10729749?hl=en) · [Conflict checking](https://support.google.com/calendar/answer/16287054)
2. Under **Sharing options → Website embed**, copy the inline embed into `/book`. Add a plain **Open booking page** link as a fallback. Keep that route stable so you can swap providers later without changing the URL you give clients. Preview the public page while signed out, since Google displays your account name and profile photo. [Embed and sharing guide](https://support.google.com/calendar/answer/10733297?hl=en)
3. Before publishing, mark a slot **Busy** and verify it disappears. Book a different slot from a separate email on mobile. Confirm the invite arrives, the event and Meet link appear in your calendar, and the booked slot disappears for a second visitor. Cancel through the invite and check that the slot reopens.

I’d build a custom scheduler only if booking must enforce rules from your app, such as checking client entitlements or reserving a resource in your database. Google exposes separate availability and event-creation calls, so your app would own duplicate prevention, retries, and recovery when one step succeeds and another fails. [Free/busy API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)
