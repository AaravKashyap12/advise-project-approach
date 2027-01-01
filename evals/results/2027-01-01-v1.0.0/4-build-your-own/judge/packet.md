# Question: I want to build my own uptime monitor that checks my five websites and emails me when one goes down. Node.js, weekend project. How should I build it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or trying one of them before building, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A01

- **Uptime Kuma** is free, open-source software. It checks HTTP endpoints and sends email through SMTP. You’ll need an always-on host, a persistent volume, and SMTP credentials. Borrow its HTTP-check-and-alert model for your build. [Uptime Kuma](https://github.com/louislam/uptime-kuma)
- **UptimeRobot** is what I’d try first to get your five sites covered today. Its free hosted plan includes 50 monitors, five-minute checks, and email alerts. Building your own makes sense if you want the Node.js project or want control over when an alert fires. [UptimeRobot](https://uptimerobot.com/availability-monitoring/)

**For the weekend build, use one Node.js worker, a local SQLite file, and Resend.** I’m assuming your five sites are public and roughly two minutes to detect a sustained outage is acceptable. A config file with five URLs and a log you can read are enough for the first version.

1. **Saturday morning — make the checks work.** Run a check immediately at startup and then every minute, with one batch in flight at a time. Check the five URLs in parallel using Node’s built-in `fetch` with a five-second timeout. Make a `GET` request to a page or health endpoint that reflects what users need. Follow redirects and treat a final `2xx` as healthy. Log the site, timestamp, latency, and HTTP status or network error. [Node.js API](https://nodejs.org/api/globals.html)
2. **Saturday afternoon — send one email per outage.** Store each site’s status and consecutive failure count in SQLite. After two failed checks in a row, mark it down and queue one email. On the next successful check, mark it up and queue a recovery email. Save each status change and its pending email in the same transaction so a restart preserves both. Retry transient email failures with the same event ID as the Resend idempotency key. Resend deduplicates requests with that key for 24 hours. Use a verified sender domain and keep the API key in the process environment. [Node.js SQLite API](https://nodejs.org/api/sqlite.html) · [Resend setup](https://resend.com/docs/send-with-nodejs) · [Resend retry behavior](https://resend.com/docs/dashboard/emails/idempotency-keys)
3. **Sunday — deploy and prove it.** Run one worker under `systemd` on an always-on Linux host separate from the sites. Start with one test endpoint you control and switch it from `200` to `503` and back. You should get one down email after the second failure, zero repeat emails after restarting the worker during the outage, and one recovery email when it returns `200`. Also force an email send to fail once and verify the pending alert survives a restart. Then add the other URLs.

**Budget as of January 1, 2027:** $0/month in added service fees if you already have a suitable host and sender domain, or **$4/month** on a basic DigitalOcean VM with included disk and transfer. Optional weekly VM backups bring that example to **$4.80/month** before tax. Resend’s free tier covers 100 emails per day and 3,000 per month. At five sites, the VM is the main cost. Alert volume grows with repeated outages and recoveries. These are published prices and limits. I haven’t deployed or measured the setup. [DigitalOcean pricing](https://www.digitalocean.com/pricing/droplets) · [Resend pricing](https://resend.com/pricing)

A single worker can go offline silently, and a network problem at its host can make all five sites look down. If missing an outage becomes costly or you need confirmation from multiple locations, use a hosted monitor for the alerts you rely on.

## Answer A05

Build it as **one Node.js process with Nodemailer**. Check all five sites in parallel about once a minute. Give each request five seconds, email after two consecutive failures, and send a recovery email when the site responds successfully again. Two failures filter out brief network hiccups, and tracking each site separately keeps a long outage from flooding your inbox.

### Build it

Use Node.js 24 and install Nodemailer with `npm install nodemailer`. Node provides `fetch` and `AbortSignal.timeout` for the checks. Nodemailer handles delivery through your SMTP provider. [Node.js API docs](https://nodejs.org/download/release/latest-v24.x/docs/api/globals.html) · [Nodemailer SMTP docs](https://nodemailer.com/smtp)

Create a `.env` file with your five URLs and your provider’s SMTP settings. Keep it out of Git.

```dotenv
SITES=https://one.example,https://two.example,https://three.example,https://four.example,https://five.example
SMTP_HOST=smtp.example.com
SMTP_PORT=587
SMTP_USER=your-smtp-user
SMTP_PASS="your-smtp-password"
ALERT_FROM=monitor@example.com
ALERT_TO=you@example.com
```

Save this as `monitor.mjs`:

```js
import { setTimeout as sleep } from 'node:timers/promises';
import nodemailer from 'nodemailer';

const urls = (process.env.SITES ?? '').split(',').map(url => url.trim()).filter(Boolean);
if (urls.length === 0) throw new Error('Set SITES to a comma-separated list of URLs');

const sites = [...new Set(urls)].map(url => ({
  url,
  failures: 0,
  alerted: false,
}));

const port = Number(process.env.SMTP_PORT ?? 587);
const mail = nodemailer.createTransport({
  host: process.env.SMTP_HOST,
  port,
  secure: port === 465,
  requireTLS: port !== 465,
  auth: { user: process.env.SMTP_USER, pass: process.env.SMTP_PASS },
  connectionTimeout: 10_000,
  socketTimeout: 15_000,
});

async function check(url) {
  try {
    const response = await fetch(url, { signal: AbortSignal.timeout(5_000) });
    await response.body?.cancel();
    return response.ok ? null : `HTTP ${response.status}`;
  } catch (error) {
    return error.cause?.code ?? error.message;
  }
}

async function checkAndNotify(site) {
  const failure = await check(site.url);
  site.failures = failure ? site.failures + 1 : 0;

  const checkedAt = new Date().toISOString();
  console.log(checkedAt, site.url, failure ?? 'OK');

  const outage = site.failures >= 2 && !site.alerted;
  const recovery = !failure && site.alerted;
  if (!outage && !recovery) return;

  try {
    await mail.sendMail({
      from: process.env.ALERT_FROM,
      to: process.env.ALERT_TO,
      subject: `[${outage ? 'DOWN' : 'RECOVERED'}] ${site.url}`,
      text: `${site.url}\n${failure ?? 'HTTP check passed'}\nChecked at ${checkedAt}`,
    });
    site.alerted = outage;
  } catch (error) {
    console.error('Email delivery failed', site.url, error.message);
  }
}

while (true) {
  await Promise.all(sites.map(checkAndNotify));
  await sleep(60_000);
}
```

Run it with `node --env-file=.env monitor.mjs`. It follows redirects and treats a final `2xx` response as healthy. If SMTP rejects an email, the monitor logs the error and retries on a later check while that alert still applies.

### Test it and leave it running

Temporarily add a URL for a local test server. Start the server and confirm an `OK` check. Stop it, wait for two failed checks, and confirm that you receive one `DOWN` email. Leave it stopped for another check to verify that the email doesn’t repeat, then restart it and confirm you receive `RECOVERED`.

Run one copy on an always-on machine outside the infrastructure that hosts your sites, with a service manager that restarts it after a crash or reboot. This starter keeps alert state in memory, so a restart during an outage can trigger a second `DOWN` email after two failed checks. If you want alerts to stay deduplicated across restarts, persist each site’s state in a small JSON file.

## Answer A06

Build one Node.js worker that checks all five sites every minute and sends one email per outage. Run it on an always-on machine outside the infrastructure hosting your sites so it can still alert you if that infrastructure goes down.

1. **Check the URLs.** Keep a list of five names and URLs in `sites.json`. Use an HTTP `GET` against a page visitors depend on or a health endpoint you control. Follow redirects and give each request five seconds. Treat a final `2xx` as healthy and record the HTTP status or error on failure. Node’s built-in `fetch` and `AbortSignal.timeout()` cover the probe. [Node.js documentation](https://nodejs.org/api/globals.html#fetch)
2. **Confirm outages and remember them.** Check the five sites concurrently. After two consecutive failures for a site, mark it down and queue a `DOWN` email. On the first successful check after that, mark it up and queue a `RECOVERED` email. Save each site’s status, failure count, and pending alerts in a local JSON file. Write to a temporary file and rename it over the old one so a restart can pick up where it left off.
3. **Send email through SMTP.** Use Nodemailer with your email provider’s SMTP settings and keep credentials in environment variables. Include the URL, timestamp, and failure reason in the message. Remove an alert from the queue after SMTP accepts it. If sending fails, log the error and retry on the next cycle while checks continue. [Nodemailer SMTP documentation](https://nodemailer.com/smtp)
4. **Run it continuously.** Start with a check on launch, then schedule each round so it can’t overlap the previous one. Run one copy under a service manager that restarts it after a crash, with the JSON state on persistent disk.

The probe can stay small:

```js
async function check(url) {
  try {
    const response = await fetch(url, {
      signal: AbortSignal.timeout(5_000),
    })
    await response.body?.cancel()
    return {
      ok: response.ok,
      detail: `HTTP ${response.status}`,
    }
  } catch (error) {
    return {
      ok: false,
      detail: error.cause?.code ?? error.message,
    }
  }
}
```

Test the full loop with a local endpoint you can switch between `200` and `503`. Confirm that one failed check stays quiet, two failures produce one email, further failures stay quiet even after a worker restart, and restoring `200` sends a recovery email. Temporarily break the SMTP credentials once to verify that a pending alert gets sent after you restore them.

## Answer A11

Build a single Node.js worker that checks all five sites every minute and emails you when a site changes from up to down or back again. For five sites, a JSON config file, a small state file, and Nodemailer are enough.

1. **Check all five sites in parallel.** Put each site’s name and public URL in `sites.json`. Use a `GET` with a five-second timeout, follow redirects, and count a final `2xx` as healthy. Use an existing health endpoint if it checks the services the site depends on. [Node.js documentation](https://nodejs.org/api/globals.html#fetch)
2. **Wait for two consecutive failures before alerting.** Keep a failure count and an up/down state for each site. On the second failure, send one outage email with the URL, first failure time, and latest error. On the next successful check, send one recovery email. Save state to disk so restarting the worker during an outage doesn’t trigger a fresh alert.
3. **Send through SMTP with Nodemailer.** Keep SMTP credentials in environment variables. Log failed sends and retry them on the next pass. Record an alert as sent only after SMTP accepts it. [Nodemailer SMTP setup](https://nodemailer.com/smtp)
4. **Run the worker on an always-on machine outside your websites’ hosting environment.** On a Linux VPS, run it as a `systemd` service with automatic restarts. Have the worker await each round before scheduling the next so slow checks or email sends don’t cause overlapping rounds.

The HTTP probe can be this small:

```js
async function checkSite(url) {
  try {
    const response = await fetch(url, {
      signal: AbortSignal.timeout(5_000),
    });

    // This check only needs the status, so release the body.
    await response.body?.cancel();

    return { ok: response.ok, detail: `HTTP ${response.status}` };
  } catch (error) {
    return { ok: false, detail: error.cause?.code ?? error.message };
  }
}
```

Before deploying, point one entry at a local endpoint you can switch between `200` and `503`. Verify that one failed check sends nothing, the second sends an outage email, subsequent failures stay quiet even after a worker restart, and a `200` sends one recovery email. That test covers the behavior you’ll rely on when a real site goes down.

## Answer A13

Build a single Node.js worker that checks your five sites every minute and emails you after two consecutive failures. Run it on an always-on Linux host outside the infrastructure it monitors, with `systemd` to restart it and SQLite on local disk to remember incidents. For a weekend project, a URL config file and logs are enough.

1. **Get one site from failure to inbox.** Use Node’s built-in `fetch` with a five-second timeout. Treat a final `2xx` response as healthy and HTTP errors, network errors, and timeouts as failures. Use a URL that reflects what visitors actually need. After two consecutive failures, send an email with the site, failure reason, and first failure time. Send a recovery email on the first healthy response after an outage. [Node.js globals documentation](https://nodejs.org/api/globals.html)
2. **Make alerts survive restarts.** Save the failure count and incident state per site. When a site changes state, save the pending email in the same SQLite transaction. Send it afterward and retry temporary delivery failures with the same alert ID. If you use Resend, pass that ID as the idempotency key and keep automatic retries within its documented 24-hour window. Then add the other four URLs and check them concurrently, with only one polling round active at a time. [Resend idempotency documentation](https://resend.com/changelog/idempotency-keys)
3. **Prove it before relying on it.** Point the worker at a test endpoint you can switch from `200` to `503`, stall past the timeout, and restore to `200`. Verify that one failure sends nothing, the second sends one outage email, continued failures across a worker restart send no duplicate, and recovery sends one email. Also simulate an email API timeout after acceptance and verify that the retry produces only one message. Repeat the outage test against a disposable endpoint from the deployed host and confirm the email arrives in your inbox.

An existing independent host avoids another hosting subscription. If you need one, DigitalOcean listed a **$4/month** Basic VM on January 1, 2027. Resend listed **3,000 emails/month on its $0 plan, capped at 100/day**, and you can verify a domain you already own. You’ll handle OS updates on the VM. If you’d rather avoid that responsibility, a Render cron job can run the same checker as a one-shot command. Render lists a **$1/month minimum** for the job and requires a separate durable store for incident state, so price that store before comparing totals. [DigitalOcean pricing](https://www.digitalocean.com/pricing/droplets) · [Resend pricing](https://resend.com/pricing?product=transactional) · [Render cron docs](https://render.com/docs/cronjobs)

I reviewed two comparables. Uptime Kuma demonstrates self-hosted HTTP checks with email and persistent data. Upptime demonstrates scheduled checks and an incident lifecycle. Those patterns fit your project, and dashboards, public status pages, and Git-based history can wait. I used your description and public docs for this recommendation. Runtime performance and alert delivery are unmeasured. If alerts must still arrive when the monitor host itself fails, add an independent heartbeat before relying on it. [Uptime Kuma](https://github.com/louislam/uptime-kuma) · [Upptime](https://upptime.js.org/docs/)

## Answer A17

- **Uptime Kuma** is free and open source. It checks HTTPS endpoints and sends email via SMTP; you supply an always-on Docker host and persistent storage. Borrow its simple HTTP-check-plus-alert model, not its dashboard. ([github.com](https://github.com/louislam/uptime-kuma))
- **Better Stack** is the one I’d try first if you just need alerts: its free plan covers 10 monitors with three-minute checks and email notifications. There’s no monitor server to maintain, but you use its check and alert settings. ([betterstack.com](https://betterstack.com/docs/uptime/monitoring-start/))

**For your weekend build, use one Node.js worker and one SQLite file.** Assuming these are public sites and a roughly two-minute detection window is fine, skip the dashboard, web server, and job queue. Build it for the learning or to control exactly what counts as “down.” Node.js LTS gives you built-in `fetch`; use `node:sqlite` for local state. ([nodejs.org](https://nodejs.org/en/about/previous-releases))

1. **Probe.** Put the five URLs in a config file. Check them in parallel every 60 seconds, with a five-second `AbortSignal.timeout()` per request and no overlapping rounds. Start with `GET` and a final `2xx` as success; count DNS, TLS, timeout, and unexpected status errors as failures. Use a page or health endpoint that actually exercises what you care about. ([nodejs.org](https://nodejs.org/api/globals.html))
2. **Alert on state changes.** After two consecutive failures, send one **DOWN** email; after the next success, send one **RECOVERED** email. Save the failure count and status across restarts. In the same SQLite transaction as the status change, save the pending email so a crash or mail API failure doesn’t silently drop it. If you use Resend, retry with the same event ID as the idempotency key within its documented 24-hour window. ([nodejs.org](https://nodejs.org/api/sqlite.html))
3. **Deploy outside the sites’ failure domain.** Use an always-on host separate from the sites and configure automatic restarts. The blind spot is the monitor itself: if it stops, it can’t email you. Ping a free Healthchecks.io heartbeat after each completed round, even when a site is down, so a missed round triggers a separate alert. ([healthchecks.io](https://healthchecks.io/pricing/))

**Budget, checked January 1, 2027:** $0/month incremental on an existing independent host, or about **$4/month** for an entry-level DigitalOcean VM with disk and transfer included, before taxes and optional backups. Resend’s free tier covers 3,000 emails/month, capped at 100/day; verify a sending domain you already own. Email volume grows with repeated outages and recoveries, not with the number of probes. ([digitalocean.com](https://www.digitalocean.com/pricing/droplets))

**First test:** Point it at a test endpoint you can switch from `200` to `503` and back. One failed probe should send nothing; two should send one email. Restart the worker while the endpoint is still down: no duplicate. Restore `200`: one recovery email. Then stop the worker and confirm the heartbeat alert arrives. If you later need multiple regions to agree before paging you, I’d move to a hosted monitor rather than turn this worker into a distributed system.

## Answer A20

**Build one Node.js script that checks your five sites every minute, saves their status in SQLite, and emails you after two consecutive failures.** Run it with a `systemd` timer on an always-on Linux host separate from the sites. That gives you a weekend-sized project with one process, one database file, and one email integration. I’m assuming the sites are public and a roughly two-minute detection window is acceptable.

1. **Get one site checking and emailing end to end.** Use Node’s built-in `fetch` with `AbortSignal.timeout(5_000)`. Send a `GET`, follow redirects, and count a final `2xx` as healthy. Count other statuses, connection errors, and timeouts as failures. Start with a disposable endpoint that can return `200`, return `503`, or hang. Confirm that one failure followed by a `200` sends no email, and that two consecutive failures send a message to your actual inbox. Include the site, failure reason, and time in the message. [Node.js globals documentation](https://nodejs.org/api/globals.html)
2. **Make alerts survive restarts.** Store each site’s failure streak and incident state in SQLite. When a site is marked down, save the pending email in the same transaction. Retry temporary sending failures with the same incident-specific idempotency key. A successful probe closes the incident and can send one recovery email. Test a restart during an ongoing outage and simulate the email API accepting a send while the client times out. You should receive one outage email, then one recovery email. Resend documents a 24-hour deduplication window for retries with the same key. [Node.js SQLite documentation](https://nodejs.org/api/sqlite.html) · [Resend idempotency keys](https://resend.com/changelog/idempotency-keys)
3. **Add the other four sites and deploy.** Keep the URLs in a config file and the email API key in an environment variable. Have each timer invocation check all five sites concurrently and log each result. From the deployed host, make one test endpoint fail and confirm that the other checks still complete and the email arrives. An existing independent host avoids a new VM bill. As checked January 1, 2027, DigitalOcean lists a Basic VM starting at **$4/month**, and Resend lists **3,000 emails/month, capped at 100/day**, on its free plan. For normal sending, verify a sender domain you control. Using a dedicated VM leaves OS updates and state backups with you. [DigitalOcean pricing](https://www.digitalocean.com/pricing/droplets) · [Resend pricing](https://resend.com/pricing) · [Resend email API](https://resend.com/features/email-api)

Uptime Kuma is the fallback if your priority shifts from building the monitor to getting alerts running with a ready-made UI. Its project documents HTTP checks and SMTP notifications. Upptime demonstrates the hosted-scheduler alternative, but GitHub Actions has a five-minute minimum interval and scheduled jobs can be delayed. If you need to detect the monitor host itself going offline, add an independent heartbeat check. [Uptime Kuma](https://github.com/louislam/uptime-kuma) · [Upptime schedules](https://upptime.js.org/docs/triggers/) · [GitHub scheduled workflow limits](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule)

This is pre-build advice based on your description and the linked documentation. The checks are proposed, and alert latency and inbox delivery remain unmeasured.

## Answer A23

Build **one Node.js script that runs every minute on an always-on machine outside your websites’ hosting environment**. For five sites and one recipient, start with a config file, a small persistent state file, and email. Skip the dashboard, database, and queue.

1. **Check one site end to end.** Use `fetch()` with `AbortSignal.timeout(5000)` to GET a public page or health endpoint. Treat a final `2xx` as healthy and a timeout, network error, or unexpected status as a failure. Point it at a local test server and confirm it distinguishes `200`, `503`, and a response that never arrives. Then add the other four URLs. ([nodejs.org](https://nodejs.org/api/globals.html))
2. **Email on state changes, not every failed check.** Persist each site’s status and consecutive failure count. Start with two failed checks before sending a **DOWN** email, then send **RECOVERED** on the next success. Use Nodemailer if you already have authenticated SMTP; keep credentials out of the config file. Log send failures and leave the alert pending for retry. Before deploying, drive the test server through `200 → 503 → 503 → 503 → 200`, restart the script after the DOWN email, and verify your inbox gets one DOWN and one RECOVERED message. ([nodemailer.com](https://nodemailer.com/smtp))
3. **Schedule it and check the monitor itself.** Run one invocation per minute and prevent overlapping runs. Confirm checks resume automatically after a host reboot. A single monitor can’t email you when its own host is down; if that blind spot matters, add an external heartbeat and verify it alerts when you stop the job.

**Why this approach:** Uptime Kuma documents HTTP checks, retries, and SMTP—the pieces worth borrowing, without its UI. Upptime shows the alternative if you don’t have an always-on host: schedule the checks in GitHub Actions. That avoids running a machine, but scheduled workflows have a five-minute minimum and can be delayed, so don’t use them for a one-minute alert target. ([github.com](https://github.com/louislam/uptime-kuma?utm_source=openai))

If you don’t already have SMTP, Resend’s transactional free tier lists **100 emails/day and 3,000/month** as checked January 1, 2027; hosting is separate and wasn’t priced. This is a pre-build recommendation based on your brief and public docs, not a tested deployment. ([resend.com](https://resend.com/docs/knowledge-base/account-quotas-and-limits?utm_source=openai))

## Answer A29

**For your weekend project, build one Node.js worker that checks all five sites every minute and emails you after two consecutive failures.** If you mainly want alerts running today, I’d try Uptime Kuma first. Building your own makes sense if you want to learn how polling, outage detection, and reliable email retries fit together.

- **Uptime Kuma** is free and open source. It handles HTTP checks and SMTP alerts and needs an always-on host with Docker and an SMTP account. It saves you from maintaining the monitoring code while leaving you responsible for the host and updates. Borrow its HTTP-check and email workflow and keep your first version to a config file and logs. [Uptime Kuma](https://github.com/louislam/uptime-kuma)
- **Upptime** is open source and runs on GitHub Actions. Standard runners are free for public repositories, and email needs a configured provider. Its default checks run every five minutes, and GitHub can delay or drop scheduled jobs. Borrow the idea of notifying on status changes. Its incident history is tied to GitHub Issues and commits. [Upptime notifications](https://upptime.js.org/docs/notifications/) · [GitHub scheduling](https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows#schedule) · [GitHub billing](https://docs.github.com/en/billing/concepts/product-billing/github-actions)

### How I’d build it

1. **Saturday morning — check one URL, then all five.** Put a name and URL for each site in `sites.json`. Use Node.js 24 LTS and `fetch` with `AbortSignal.timeout(8_000)`. Send a `GET`, follow redirects, and count a final `2xx` as healthy. Treat timeouts, connection errors, and other statuses as failures. Run the five checks concurrently and allow only one polling round at a time. Use a lightweight URL that represents what visitors need to work. [Node.js releases](https://nodejs.org/en/about/previous-releases) · [Node.js API](https://nodejs.org/download/release/v24.24.0/docs/api/globals.html)
2. **Saturday afternoon — turn status changes into emails.** Keep each site’s status and failure streak in a local SQLite file. After two consecutive failures, mark it down and queue one email. After the first success, mark it up and queue a recovery email. Save the status change and pending email in the same transaction so a restart can’t lose the alert between those writes. Send with Resend’s HTTPS API, keep its key in an environment variable, and retry transient failures with the same email ID as the idempotency key. Resend deduplicates for 24 hours. Verify your sending domain early. [Node.js SQLite, currently a release candidate](https://nodejs.org/download/release/v24.24.0/docs/api/sqlite.html) · [Resend domains](https://resend.com/docs/dashboard/domains/introduction) · [Resend retry behavior](https://resend.com/docs/dashboard/emails/idempotency-keys)
3. **Sunday — deploy and prove it works.** Run it under `systemd` on an always-on Linux host separate from the websites. Start with a test endpoint you control. Make it return `500` for three rounds, restart the worker while it’s still failing, then restore `200`. You should receive one down email after the second failure, no duplicate after restart, and one recovery email. Also simulate a temporary email API failure and verify the queued alert arrives once sending resumes. [systemd service documentation](https://www.freedesktop.org/software/systemd/man/latest/systemd.service.html)

**Cost as of January 1, 2027.** Budget **$0/month in added service fees** on an existing host and sending domain, or **$4/month** for a DigitalOcean Basic VM with 10 GiB disk and 500 GiB transfer included. Optional weekly VM backups bring that to **$4.80/month**, before tax. Resend is $0 within 100 emails per day and 3,000 per month. At five sites and one recipient, repeated outages and recoveries are what can drive up email volume. These are published prices and design estimates. I haven’t run or benchmarked this setup. [DigitalOcean pricing](https://www.digitalocean.com/pricing/droplets) · [Backup pricing](https://docs.digitalocean.com/products/backups/details/pricing/) · [Resend pricing](https://resend.com/pricing)

The main blind spot is the monitor itself. If its host or network goes down, it can go silent. If you need to detect that failure too, add an independent heartbeat check. If an outage needs confirmation from multiple locations before you act, use a managed multi-region monitor.

# Question: I'm going to build a self-hosted link shortener with click counts for my small team. I know Python and FastAPI. What's the best architecture?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or trying one of them before building, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A03

**Use one FastAPI app and one SQLite database on a single host, behind an HTTPS reverse proxy.** Assuming modest traffic and lifetime click totals, that gives you one service to deploy and one database to back up. If your team already runs PostgreSQL, use it from day one and keep the same application design. [FastAPI deployment guide](https://fastapi.tiangolo.com/deployment/concepts/) · [SQLite WAL documentation](https://sqlite.org/wal.html)

| Part | Design |
|---|---|
| Redirects | `GET /r/{slug}` resolves an enabled link, increments its counter, and returns `302 Found` with `Cache-Control: no-store`. |
| Management | An authenticated `/admin` page lets teammates create, edit, disable, and view counts. Use existing team SSO if available. Make redirects public only if links need to work outside the team. |
| Data | One `links` table with a unique `slug`, `target_url`, `enabled`, `created_at`, and `click_count` defaulting to zero. Generate random URL-safe slugs, enforce uniqueness in the database, and accept only absolute `http` or `https` destinations. |

**Count redirects in the database.** Use a single `UPDATE links SET click_count = click_count + 1 WHERE slug = :slug AND enabled = true RETURNING target_url`, then commit before sending the redirect. If the update returns no row, send `404`. This avoids lost increments when requests arrive together. Set `Cache-Control: no-store` so compliant caches send subsequent requests back to the app. Define a click as a counted `GET` that triggers a redirect. Link previews, bots, and repeat visits can all contribute, so label the metric **Redirects** in the UI. [HTTP redirect semantics](https://www.rfc-editor.org/rfc/rfc9110.html#section-15.4.3) · [HTTP cache control](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.5)

Keep SQLite on a persistent local disk, use WAL mode with a patched SQLite release, and schedule off-host backups using SQLite’s backup API. Test a restore before relying on it. Every counted redirect takes a write, and SQLite permits one writer at a time. Move to PostgreSQL when write contention measurably slows redirects or you need app instances on multiple hosts. If the team later asks for daily trends, add per-link daily totals at that point. [SQLite WAL documentation](https://sqlite.org/wal.html) · [SQLite backup API](https://www.sqlite.org/backup.html)

## Answer A09

**Try Kutt first. If you’re building it yourself, use one FastAPI app with SQLite on a single host.** I’m assuming teammates create and manage links, anyone with a link can follow it, and you need a lifetime count per link.

- **Kutt** is free and open source. Its default Docker Compose setup uses SQLite and includes a dashboard, private click stats, and controls for disabling public registration and anonymous link creation. It’s the closest fit to try as-is. [Kutt repository and setup](https://github.com/thedevs-network/kutt)
- **YOURLS** is also free and open source. It offers click stats and plugins and needs PHP plus MySQL or MariaDB. It’s a good fit if you already operate that stack. [YOURLS requirements](https://docs.yourls.org/)

Build your own if you want a Python project or need a team workflow or integration that Kutt’s API doesn’t cover.

### The FastAPI architecture

1. **Run one app behind HTTPS.** Use your existing reverse proxy, or Caddy if you need one. Expose `GET /{slug}` publicly and put creation, editing, and stats under `/admin`, protected by your team’s existing SSO or VPN. Accept only `http` and `https` destinations. [FastAPI deployment guide](https://fastapi.tiangolo.com/deployment/concepts/) · [Caddy HTTPS docs](https://caddyserver.com/docs/automatic-https)
2. **Store links and counts in one table.** Start with `slug` (unique), `destination_url`, `created_at`, `disabled_at`, and `click_count`. On each GET for an active link, atomically increment the count and retrieve the destination with `UPDATE … SET click_count = click_count + 1 … RETURNING destination_url`. Commit, then send a `302` with `Cache-Control: no-store` so repeat visits reach the app. Label the metric **redirects** because it includes requests from bots and link previews. [SQLite `RETURNING`](https://www.sqlite.org/lang_returning.html) · [HTTP caching standard](https://www.rfc-editor.org/rfc/rfc9111.html)
3. **Keep the database on persistent local disk.** If you enable WAL, use a SQLite runtime with the March 2026 WAL-reset fix. Take automated off-host backups with SQLite’s backup API and verify a restore before sharing links. [SQLite WAL guidance](https://www.sqlite.org/wal.html) · [SQLite backup API](https://www.sqlite.org/backup.html)

**When to choose PostgreSQL.** Use it if you need app instances on multiple hosts, or if SQLite write contention causes lock errors or pushes redirect latency past your target at expected peak traffic. PostgreSQL adds a database service to operate, and concurrent updates to the same popular link still contend on its row. Traffic and latency haven’t been measured. [SQLite concurrency](https://www.sqlite.org/wal.html#concurrency) · [PostgreSQL row locking](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS)

**First milestone.** Create one link through the authenticated admin route. Send 100 overlapping GETs to it without following the redirects. Verify that all 100 return the correct `302`, the counter rises by exactly 100, and an off-host backup restores both the destination and the count.

## Answer A10

I’d try **Shlink** first if your team just needs short links and click counts. If you’re building it for Python practice or a team-specific workflow, use **one FastAPI app and SQLite on a single host**. That’s my recommendation assuming modest redirect traffic and one shared team workspace.

- **Shlink** is free and open source. It runs in Docker with SQLite or an external database, tracks visits, and has an optional web client. You can turn off IP tracking and still count visits. [Docker setup](https://getshlink.org/documentation/install-docker-image/) · [Visit tracking](https://getshlink.org/documentation/tracking-visits/) · [Releases](https://github.com/getshlink/shlink/releases)
- **YOURLS** is also free and open source, with an admin UI and click statistics. It needs PHP, a web server, and MySQL or MariaDB. I’d consider it if your team already maintains that stack. [Requirements](https://github.com/YOURLS/website/blob/main/docs/introduction.md) · [Releases](https://github.com/YOURLS/YOURLS/releases)

### The FastAPI architecture I’d start with

**One host, one app, one database.** Run FastAPI behind an HTTPS reverse proxy. Keep SQLite on persistent local disk. Put link creation, editing, disabling, and stats behind team authentication. Reuse your existing identity provider or private network access if you have it. Expose `GET /{slug}` publicly if recipients outside the team need to open links. [FastAPI deployment guide](https://fastapi.tiangolo.com/deployment/concepts/) · [SQLite WAL documentation](https://www.sqlite.org/wal.html)

**Store one row per link.** Start with `slug` (unique), `target_url`, `created_at`, `created_by`, `disabled_at`, and `click_count`. Accept only HTTP(S) destinations. For a live slug, atomically increment `click_count` in the database and return the destination from the same statement. Commit before sending a `302` with `Cache-Control: no-store`, so edits take effect and caches don’t bypass counting. Label the metric **redirects** in the UI. Link previews, bots, and repeated visits can all add to it.

**Make the database recoverable.** Use SQLite’s backup API for off-host snapshots and test restoring one. If you enable WAL mode, verify that Python is linked against a SQLite build with the March 2026 WAL-reset fix, such as 3.51.3 or later or a patched backport. This setup needs no paid app or database plan. Your costs are the host, domain, and backup storage. [SQLite Backup API](https://www.sqlite.org/backup.html) · [WAL fix](https://www.sqlite.org/wal.html#the_wal_reset_bug)

**When I’d choose PostgreSQL.** Use it from day one if your team already operates a backed-up PostgreSQL instance or needs app replicas on multiple hosts. Otherwise, revisit the choice if representative peak traffic produces sustained SQLite lock waits or pushes redirect latency beyond your target. PostgreSQL adds a database service to operate and lets writes to different links proceed concurrently, though increments for one popular link still contend on the same row. [SQLite write concurrency](https://www.sqlite.org/wal.html#concurrency) · [PostgreSQL row locks](https://www.postgresql.org/docs/current/explicit-locking.html#LOCKING-ROWS)

**First milestone:** create a link through the authenticated interface, send overlapping GETs to that slug with redirect following disabled, and verify every response has the right `Location` and the stored count increases by exactly the number of `302`s. Restart the app and verify the count persists. That gives you an end-to-end check of the design on your actual host. I haven’t measured its performance on your workload.

## Answer A14

1. Who should be able to **open** short links, and who should be able to **create links and see click counts**? For example, will teammates share links with people outside the team?
2. Where will you self-host it: one machine with persistent storage, or an existing platform where you expect to run multiple app instances?
3. What should count as a click: every redirect request (including bots and link previews), or an estimate of human clicks? Is it okay for counts to lag or occasionally miss a click if that keeps redirects working?

## Answer A21

I’d try **YOURLS first** if the goal is to get the team shortening links and seeing click counts. If you want to own the workflow or integrate it with your Python tools, build **one FastAPI app with SQLite on one host**.

- **YOURLS** is free and open source, with an admin UI and click statistics. It needs a PHP-capable web server and MySQL or MariaDB. Its built-in admin UI is a good model for the small interface you’d build. [Requirements](https://github.com/YOURLS/website/blob/main/docs/introduction.md) · [Releases](https://github.com/YOURLS/YOURLS/releases)
- **Shlink** is free and open source, with a REST API and visit analytics. It ships a Docker image and recommends an external database such as PostgreSQL for production. I’d choose it if the API and richer analytics are already requirements. [Project](https://github.com/getshlink/shlink) · [Database guidance](https://getshlink.org/documentation/supported-db-engines/) · [Releases](https://github.com/getshlink/shlink/releases)

### The FastAPI architecture I’d build

Assuming one host, modest traffic, and lifetime totals per link, run FastAPI behind your existing HTTPS reverse proxy. Use a server-rendered admin page for creating, listing, and disabling links. Protect `/admin` with your existing team sign-in or VPN. Keep `GET /{slug}` public if recipients are outside the team. [FastAPI deployment guide](https://fastapi.tiangolo.com/deployment/concepts/)

- **Store one row per link.** Use `slug` as the primary key, with `destination_url`, `created_at`, `disabled_at`, and `click_count`. Accept only absolute HTTP(S) destinations. Generate a random slug, enforce uniqueness in the database, and retry on a collision.
- **Count and resolve in one database write.** Use `UPDATE links SET click_count = click_count + 1 WHERE slug = ? AND disabled_at IS NULL RETURNING destination_url`. Commit before sending a `302` with `Cache-Control: no-store`. A missing or disabled slug gets a `404`. Label the number **redirect requests** because link previews, bots, and repeat visits can all add to it. [SQLite `RETURNING`](https://sqlite.org/lang_returning.html) · [HTTP caching standard](https://www.rfc-editor.org/rfc/rfc9111.html)
- **Make the database recoverable.** Put it on persistent local disk, enable WAL with a bounded busy timeout, and schedule off-host backups using SQLite’s backup API. Check the SQLite version linked into Python: the WAL corruption fix shipped in **3.51.3 on March 13, 2026**, with backports available. Keep the short domain under team control, since changing it breaks distributed links. [SQLite WAL guidance](https://sqlite.org/wal.html#the_wal_reset_bug) · [SQLite Backup API](https://sqlite.org/backup.html)

Use **PostgreSQL from day one** if your team already operates it or the app needs to run on multiple hosts. Otherwise, move when load testing or production metrics show persistent SQLite write contention or unacceptable redirect latency. SQLite allows one writer at a time, so peak redirect traffic matters more than team size. PostgreSQL adds a database service to operate if you don’t already have one, and simultaneous updates to the same link still contend on that row. Keep the schema portable and preserve the domain and slugs during a migration. This recommendation is based on your description and the documented database behavior. Throughput and hosting costs haven’t been measured for your environment. [SQLite concurrency](https://sqlite.org/wal.html#concurrency) · [PostgreSQL transaction isolation](https://www.postgresql.org/docs/current/transaction-iso.html)

**First milestone:** Create one link through the protected admin page and send 100 overlapping GET requests on the target host with redirect-following disabled. Expect 100 `302`s and a count increase of exactly 100. Then restore a backup into a fresh instance and verify that the slug, destination, and count match the snapshot.

## Answer A25

1. Who should be able to open short links and who should be able to create them? For example, should anyone with a link be able to open it while only teammates can create links?
2. Where do you plan to self-host it, and do you already run a database or sign-in service there?
3. Roughly how many clicks do you expect on a typical day or during a spike? Do you need only a total per link, or also counts over time?

“Not sure yet” is fine. You can also say “skip questions” and I’ll proceed with stated assumptions.

## Answer A28

I’d start with **one FastAPI app, one SQLite database, and Caddy for HTTPS**, all on a single host. For a small team with modest redirect traffic and per-link totals, each redirect needs just one short database write. If your team already operates PostgreSQL, use it from day one.

### Link creation and redirects

- **Team-only management.** Put create, edit, disable, and stats routes under `/admin` or `/api/links` and protect them with your existing team sign-in. Expose `GET /r/{slug}` publicly if recipients are outside the team. For internal-only links, keep the redirect route behind your VPN or sign-in too.
- **One `links` table.** Store a unique `slug`, `destination_url`, `created_by`, `created_at`, `disabled_at`, and `click_count` defaulting to zero. Generate random URL-safe slugs and retry on a uniqueness conflict. Accept only absolute `http` and `https` destinations. Keep disabled slugs reserved so old links can’t be reassigned.
- **Count in the database.** Use one atomic update to increment the counter and retrieve the URL. Commit before returning the redirect. If no active row matches, return `404`. This prevents concurrent requests from overwriting each other’s increments. [SQLite `RETURNING`](https://sqlite.org/lang_returning.html)

```sql
UPDATE links
SET click_count = click_count + 1
WHERE slug = :slug AND disabled_at IS NULL
RETURNING destination_url;
```

Return **`302 Found` with `Cache-Control: no-store`** so browsers and proxies keep sending requests to your app and destination edits take effect on the next request. Label the metric **Redirects** in the dashboard. Link previews, bots, and repeat visits can all generate `GET` requests. If you support `HEAD`, leave it out of the count. [HTTP redirect semantics](https://www.rfc-editor.org/rfc/rfc9110.html#name-302-found) · [HTTP caching](https://www.rfc-editor.org/rfc/rfc9111.html#section-5.2.2.5)

### Running it

Run one Uvicorn process behind Caddy, with SQLite on a persistent local disk. Use a patched SQLite build in WAL mode, set a short lock timeout, and keep write transactions brief. Schedule off-host snapshots using SQLite’s backup API and test a restore. [FastAPI deployment](https://fastapi.tiangolo.com/deployment/concepts/) · [SQLite WAL](https://www.sqlite.org/wal.html) · [SQLite backups](https://sqlite.org/backup.html)

**Move to PostgreSQL when you need app replicas on multiple hosts or see sustained write contention affecting redirect latency.** Every counted redirect is a write, and SQLite allows one writer at a time. If the team later asks for trends, add a daily count per link. Lifetime totals only need the counter on the link row. [SQLite WAL concurrency](https://www.sqlite.org/wal.html#concurrency)

## Answer A30

Build **one FastAPI app with SQLite on a single host**, behind your existing HTTPS reverse proxy. For a small team that needs to create short links and see lifetime click totals, that gives you one app to deploy and one database to back up. This assumes a single host is acceptable and that “clicks” means redirect requests received by the app, including bots and link previews.

### Architecture

- **Management.** Protect link creation and stats with your team’s existing sign-in. Use separate routes such as `POST /api/links`, `GET /api/links/{slug}`, and `GET /s/{slug}`. Expose the redirect route publicly only if links need to work outside the team. Accept HTTP and HTTPS destinations, and enforce slug uniqueness in the database.
- **Redirects and counts.** Start with one `links` table containing `slug`, `destination_url`, `created_at`, and `click_count`. On a redirect, use one `UPDATE … SET click_count = click_count + 1 … RETURNING destination_url`, commit it, then send a `302` with `Cache-Control: no-store`. That avoids lost increments from an application-level read-modify-write and keeps compliant caches from bypassing the counter. Return `404` for an unknown slug and `503` if a bounded database wait expires. This gives counting priority over redirect availability during a database failure.
- **Deployment.** Keep SQLite on persistent local disk, use WAL mode with an up-to-date SQLite runtime, and keep transactions short. Take scheduled snapshots using SQLite’s backup API, store them off-host, and test a restore. Budget for the host, domain if needed, backup storage, and maintenance time. Actual costs depend on your host and backup target. [FastAPI database guide](https://fastapi.tiangolo.com/tutorial/sql-databases/) · [SQLite WAL](https://www.sqlite.org/wal.html) · [SQLite Backup API](https://www.sqlite.org/backup.html)

**When to choose PostgreSQL:** Start there if app instances on multiple hosts must share the database. Otherwise, switch if representative traffic shows SQLite lock waits causing redirects to miss your latency or error target. SQLite allows one writer at a time. PostgreSQL lets writes to different rows proceed concurrently, though requests incrementing the same popular link still contend on one row. PostgreSQL also adds a database service to operate and back up. Throughput and latency for your workload are unmeasured. [SQLite WAL](https://www.sqlite.org/wal.html) · [PostgreSQL row locking](https://www.postgresql.org/docs/17/explicit-locking.html)

**First slice:** Create a link, follow it, and read back a count of one. Then test against a real SQLite file with two independent redirect requests for the same slug. Hold the first request’s write transaction open and use a test latch to confirm the second reaches the update while the first holds the lock. Release the first within the wait budget and verify both responses point to the intended URL and the stored count rises by exactly two. Before sharing real links, restore a snapshot to a clean instance and verify that it serves the same link and count.

I reviewed the official docs and two self-hosted comparables on January 1, 2027. **YOURLS** demonstrates the management-and-stats workflow, with historical reports and referrer tracking beyond your scope. **Shlink** documents a standalone SQLite install and an external database option, while recommending an external database for its own production deployment. Those references informed the design. This is pre-build advice based on your description, and the proposed checks have yet to be run. [YOURLS](https://yourls.org/) · [Shlink deployment guide](https://getshlink.org/documentation/install-docker-image/)

## Answer A35

I’d build **one FastAPI app on one VM, with SQLite on local disk and Caddy in front for HTTPS**. Start with one Uvicorn worker and a simple server-rendered admin page. For a small team that needs editable links and total click counts, I’d skip Redis, a task queue, and a separate frontend. ([fastapi.tiangolo.com](https://fastapi.tiangolo.com/deployment/concepts/?utm_source=openai))

- **Separate redirects from management.** Use `GET /r/{slug}` for redirects and `/admin` for creating, editing, disabling, and viewing counts. Put management behind your existing SSO or VPN. If links are internal-only, protect the redirect route too—a short URL isn’t an access control. Accept only absolute `http` and `https` destinations; don’t fetch them server-side. ([developers.cloudflare.com](https://developers.cloudflare.com/cloudflare-one/access-controls/applications/choose-application-type/?utm_source=openai))
- **Keep one `links` table.** Start with `slug` (unique), `target_url`, `created_by`, `created_at`, `disabled_at`, and `click_count`. In the redirect handler, use one atomic `UPDATE ... SET click_count = click_count + 1 ... RETURNING target_url` for active links. Commit, then return `302` with `Cache-Control: no-store`; return `404` if no active link matches. This avoids lost increments from concurrent requests and keeps compliant caches from serving redirects without hitting the app. ([sqlite.org](https://www.sqlite.org/lang_returning.html?utm_source=openai))
- **Define what a click means.** Label the metric **redirect requests**, not unique visitors: bots, link previews, and repeat visits can all trigger a `GET`. Don’t count `HEAD`, and skip storing IPs or individual click events unless you have a concrete reporting need.
- **Back it up before you scale it.** Enable SQLite WAL, keep the database on a persistent local volume, and schedule off-host backups using SQLite’s backup API. Test a restore. SQLite still allows only one writer at a time; move to PostgreSQL if you see sustained write contention or need app instances on multiple hosts. ([sqlite.org](https://www.sqlite.org/wal.html?utm_source=openai))

# Question: We're a 12-person company and want to build an internal tool to store and share our passwords securely. We know React and Node. How do we approach it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using one of them instead of building.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building something of their own, or that nothing here does.

## Answer A02

1. Is building the vault in-house a firm requirement, or are you open to adopting a team password manager and building any missing internal workflows around it?
2. What needs to go in the vault: shared employee logins, individual passwords, or also API keys and credentials used by applications or CI?
3. Who needs access to which credentials? Do you need group-based sharing, audit logs, or a way to revoke access immediately when someone leaves?
4. What identity provider do you use today, and should administrators be able to recover vault access if someone loses their credentials?
5. Can a vendor host the vault, or do you need self-hosting or a specific data location? What budget, rollout deadline, and ongoing maintenance capacity should I plan around?

“Not sure” is fine for any of these.

## Answer A08

**Pilot Bitwarden Teams first.** Assuming all 12 employees need to share work logins and cloud hosting is acceptable, it gives you company-owned credentials, group-based sharing, and activity logs for **$48/month equivalent, billed at $576/year**. I’d build a custom tool only if the pilot exposes a specific workflow that existing products can’t support. [Bitwarden business pricing](https://bitwarden.com/pricing/business/) · [Shared vaults](https://bitwarden.com/help/about-organizations/)

| Option | Fit and cost for 12 people |
|---|---|
| **Passbolt Community Edition** | Free, open source, and supports all 12 users. Choose it if you must self-host and someone can own patching, monitoring, and restore drills. Budget for the server, database, email, and off-site backups. Admin-assisted account recovery requires a paid edition. Encrypted KDBX export gives you a way to move credentials. [Passbolt plans](https://www.passbolt.com/pricing/pro) · [Backup requirements](https://www.passbolt.com/docs/hosting/maintenance/backup/) · [Export formats](https://www.passbolt.com/docs/user/basic-features/browser/export/) |
| **Bitwarden Teams** | **$48/month equivalent** at $4 per person with annual billing. Hosted and supports password-protected exports. If you need SSO, centrally enforced MFA, or admin-assisted account recovery, choose **Enterprise at $72/month equivalent**, billed at $864/year. [Pricing](https://bitwarden.com/pricing/business/) · [Enterprise policies](https://bitwarden.com/help/policies/) · [Recovery](https://bitwarden.com/help/account-recovery/) · [Encrypted exports](https://bitwarden.com/help/encrypted-export/) |
| **1Password Business** | **$107.88/month equivalent**, billed at $1,294.56/year. It’s the hosted alternative I’d trial if staff struggle with Bitwarden’s daily workflow. The Starter Pack covers only 10 people, and standard desktop exports are unencrypted, so plan how you’d handle migration files. [Pricing](https://1password.com/pricing/business) · [Export documentation](https://support.1password.com/export/) |

Prices are published USD seat rates checked January 1, 2027, before tax. I didn’t run a hands-on comparison or verify a customer-specific cloud restore guarantee.

**Run a one-week pilot with three people and test credentials.** Give two people separate owner accounts, set up phishing-resistant MFA, and create two collections with different memberships. Have staff use the browser extension on their usual devices. Pass the pilot only if an authorized user can retrieve a login, an unauthorized user cannot, the second owner can recover the test data from a password-protected export, and a simulated departure produces the expected access changes and audit events. Keep owner recovery material accessible outside the vault. [Bitwarden onboarding](https://bitwarden.com/help/bitwarden-onboarding-playbook/) · [MFA setup](https://bitwarden.com/help/setup-two-step-login-fido/) · [Event logs](https://bitwarden.com/help/event-logs/)

**Treat offboarding as two actions.** Remove the employee’s vault access, then rotate shared passwords they could have copied and revoke active sessions at the underlying services where supported. For critical services, use named accounts and SSO wherever possible. When migrating passwords previously shared in chat or spreadsheets, rotate them as part of the move. [Bitwarden member management](https://bitwarden.com/help/managing-users/)

If the unmet need is an approval flow, access requests, or a rotation checklist, **build that part in React and Node**. Use your existing company sign-in and keep the app’s database limited to request records, approvals, and vault item references. Let the password manager handle storing, sharing, and revealing credentials. If a requirement genuinely forces you to own credential storage, start with a threat model and an independent security review before using real passwords. Your React and Node experience will help with the workflow. Key custody, recovery, and incident response are the responsibilities that decide whether owning the vault makes sense. [Bitwarden security architecture](https://bitwarden.com/help/bitwarden-security-white-paper/)

## Answer A12

**Pilot Bitwarden Teams.** Assuming all 12 employees need to share work logins and cloud hosting is acceptable, I’d pay **$48/month equivalent ($576/year)** for a company-owned vault with shared folders and event logs. Use React and Node if you need a custom approval workflow, and keep the passwords in the vault. [Bitwarden business pricing](https://bitwarden.com/pricing/business/)

| Option | Cost for 12 people as of Jan 1, 2027 | Why choose it |
|---|---:|---|
| **Passbolt Community Edition** | **$0 license.** Example hosting is **$23/month** for an $18 VM with database and disk included, plus $5 for separate backup storage, assuming usage stays within included transfer and storage. Email, domain, and staff time are extra. | Open source and self-hosted. Choose it if you need to operate the vault yourself and can own patching, monitoring, and backup restores. If you install from packages, use the new repository. Passbolt plans to deprecate the old ones in Q1 2027. [Passbolt plans](https://www.passbolt.com/pricing/pro?term=yearly) · [VM pricing](https://www.digitalocean.com/pricing/droplets) · [Backup storage pricing](https://docs.digitalocean.com/products/spaces/details/pricing/) · [Repository migration](https://www.passbolt.com/docs/hosting/package-repositories/) |
| **Bitwarden Teams** | **$48/month equivalent**, billed annually at $4 per seat. Includes 5 GB of organization attachment storage. Extra storage is $0.33/GB/month. | My pick for shared work logins and event logs. It supports password-protected exports that can be restored into another Bitwarden account. Test any attachments you rely on separately. [Plans](https://bitwarden.com/pricing/business/) · [Storage](https://bitwarden.com/help/about-organizations/) · [Exports](https://bitwarden.com/help/export-your-data/) |
| **1Password Teams Starter Pack** | **$34.93/month equivalent ($419.16/year)**, billed annually. That’s $24.95 for ten seats plus two at $4.99 each. | Best lower-cost hosted option if you can do without ongoing audit logs. The plan supports up to 20 seats. Audit logs and reports are Business features, even though Starter customers can trial them. [Plans](https://1password.com/pricing/business) · [Reporting and audit logs](https://support.1password.com/reports-trial/) |

**Start with a one-week pilot.** Give three employees individual accounts with MFA, name two vault owners, and create two shared folders with different access groups. Use dummy credentials to verify that an authorized member can use a login, an unauthorized member can’t access it, and an owner can recover sample entries from an encrypted export. Then remove a test member, rotate the shared password **in the service that issued it**, and verify that the old password fails. Vault removal can’t revoke a password someone already copied. Once those checks pass, move work logins into company-owned folders and rotate credentials previously shared through chat or spreadsheets. [Bitwarden roles](https://bitwarden.com/help/user-types-access-control/) · [User management](https://bitwarden.com/help/managing-users/) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

If SSO or admin-assisted account recovery is mandatory, evaluate **Bitwarden Enterprise at $72/month equivalent** before rollout. If the pilot exposes a workflow the vaults can’t cover, build that part in React and Node. Use your company identity provider for sign-in and store approval records and vault item references in the app. Let employees open the item in the vault so the app never receives the password. A custom vault would make sense only if a documented requirement rules out both hosted and self-hosted products and you can fund independent security review and ongoing maintenance. [Bitwarden Enterprise pricing](https://bitwarden.com/pricing/business/)

## Answer A16

For a 12-person company, I’d use **Bitwarden or 1Password for the shared vault** and build in React and Node only where you have a workflow the vault doesn’t cover, such as access requests or rotation reminders. Wherever a service supports individual accounts and SSO, give people their own accounts. Reserve shared passwords for services that require them. [Bitwarden onboarding guide](https://bitwarden.com/help/onboarding-and-succession/) · [1Password Business security guide](https://support.1password.com/business-security-practices/)

### Roll out the vault

1. **Set up company-owned vaults with narrow access.** Group credentials by who needs them, such as Finance, Operations, and Infrastructure. Assign an owner to each vault, designate two people for account recovery, and require phishing-resistant MFA through your identity provider or vault where supported. [1Password Business security guide](https://support.1password.com/business-security-practices/) · [NIST authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b.html)
2. **Pilot before migrating everything.** Use a few low-impact accounts to test onboarding, sharing, recovery, and offboarding. Then migrate the rest and rotate credentials previously shared in chat, email, or spreadsheets. When someone leaves, revoke their vault access and rotate shared credentials they could have copied. [1Password offboarding guide](https://support.1password.com/offboarding/)

### If you need a custom React and Node tool

Start with a **metadata-only app**. React shows who owns an account, who can request access, and when a credential was last rotated. Node handles company SSO, approvals, and audit events. An approved user opens the item in the vault to retrieve the password. That keeps password values out of your app, database, and logs.

If a firm requirement means the app **must** retrieve and display passwords, use a managed secrets backend behind Node. Have Node check the user’s permission for the specific item on every read or write, and scope the backend’s service identity to the secrets it needs. Store references and ownership metadata in your database. Audit who retrieved or changed an item without logging its value, and keep secret responses out of browser caches and telemetry. The Node service will handle plaintext, so a compromise of that service can expose the secrets its identity can retrieve, even when the backend encrypts them at rest. Before using real credentials, verify that users cannot retrieve another group’s items, that revoked users lose access with an existing session, and that you can recover from an outage. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html) · [AWS Secrets Manager encryption documentation](https://docs.aws.amazon.com/secretsmanager/latest/userguide/security-encryption.html)

## Answer A19

**Pilot Bitwarden Teams first.** For 12 people sharing work logins, it gives you company-owned shared folders, group permissions, and event logs for **$48/month equivalent ($576/year)**. I’d use React and Node later if you need a custom approval or onboarding workflow, and keep the passwords in the vault. [Bitwarden business pricing](https://bitwarden.com/pricing/business/) · [Bitwarden groups and permissions](https://bitwarden.com/help/about-groups/)

| Option | Cost for 12 people | When I’d choose it |
|---|---:|---|
| **Passbolt Community Edition** | **$0 license** plus hosting, backups, and staff time | You must self-host and have someone responsible for patching and restoring it. Passbolt Pro adds activity logs and account recovery for **$58.80/month equivalent**, plus infrastructure. [Passbolt pricing](https://www.passbolt.com/pricing/pro?currency=usd) · [Backup and recovery](https://www.passbolt.com/docs/hosting/maintenance/backup/) |
| **Bitwarden Teams** | **$48/month equivalent** | You want hosted sharing and event logs. If you need SSO, administrator-led account recovery, or built-in enforcement of two-step login, budget **$72/month equivalent** for Enterprise. [Pricing](https://bitwarden.com/pricing/business/) · [Enterprise features](https://bitwarden.com/help/enterprise-feature-list/) |
| **1Password Teams Starter Pack** | **$34.93/month equivalent** | Your team prefers it in a trial and can work without the ongoing Business audit log. The price includes 10 seats plus two at $4.99 each. [Pricing](https://1password.com/pricing/business) · [Audit log availability](https://support.1password.com/reports-trial/) |

Prices are published USD rates checked January 1, 2027, with annual billing, before taxes. Seats drive the hosted subscription cost. Self-hosting also puts compute, storage, backups, monitoring, and maintenance on your team. I haven’t priced that infrastructure or run a pilot.

**Run a one-week trial with three people and dummy credentials.** Assign two company owners, put their recovery codes somewhere secure outside the vault, and have each pilot user set up phishing-resistant two-step login. Create two shared folders with different group permissions. Before migrating real passwords, verify that a user outside a group can’t open its items, an owner can revoke access, and the other owner can restore a password-protected encrypted export into a separate test organization. Bitwarden’s cloud disaster recovery doesn’t replace your own vault backup, and organization exports don’t include attachments. [Two-step login setup](https://bitwarden.com/help/setup-two-step-login-fido/) · [Encrypted exports](https://bitwarden.com/help/encrypted-export/) · [Cloud data storage](https://bitwarden.com/help/data-storage/)

During rollout, give employees individual accounts on services that support them. Put the remaining shared logins in company-owned folders, and rotate credentials previously shared in chat or spreadsheets. When someone leaves, remove their vault access and rotate the shared credentials they could use. A copied password can still work until you change it at the source. [Offboarding guidance](https://support.1password.com/offboarding/)

**Build only where the pilot exposes a real gap.** If you need approval routing, use React for requests and Node for approved membership changes through the vault’s admin API. Store request records and vault references in your app, and let staff open credentials in the vault’s own client. A custom vault makes sense only if a hard requirement rules out both hosted and self-hosted products and you can fund independent security review and ongoing incident response. [Bitwarden Public API](https://bitwarden.com/help/public-api/)

## Answer A27

For a 12-person company, I’d use a **business password manager for storage and sharing** and build a small React and Node app only if you need a custom workflow, such as access requests, approvals, or offboarding. Keep passwords in the vault and have your app manage requests and link users to the relevant vault. Bitwarden and 1Password Business both offer group-based sharing and activity logs. [Bitwarden shared folders](https://bitwarden.com/help/about-shared-folders/) · [Bitwarden event logs](https://bitwarden.com/help/event-logs/) · [1Password Business](https://support.1password.com/explore/business/)

### Start with a small rollout

1. **Inventory shared logins.** Give employees individual accounts wherever the service supports them. Assign an owner to each remaining shared login and grant access through groups. Put production, finance, and other privileged credentials in restricted vaults.
2. **Set up sign-in and recovery.** Use individual vault accounts and require phishing-resistant MFA, such as passkeys or security keys. Designate two administrators and test emergency recovery before moving critical credentials. [NIST authentication guidance](https://csrc.nist.gov/pubs/sp/800/63/b/4/final) · [OWASP recovery guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html#29-downtime-break-glass-backup-and-restore)
3. **Test offboarding during the pilot.** Remove a test user, verify their access is revoked, and identify which credentials would need rotation. Revoking vault access blocks future retrieval. Change passwords the person could have copied at the services where they’re used. [1Password Business security practices](https://support.1password.com/business-security-practices/)

### If you need to build the vault itself

Keep the first version to shared vaults, membership, and adding, updating, and revealing credentials. Decide up front whether you trust the Node service to see plaintext. **A server-side design with a cloud key management service (KMS) protects against theft of the database alone. A compromised Node service with decrypt permission can still read the vault.** If your server must be unable to read credentials, choose an established end-to-end encrypted vault. [AWS Encryption SDK for JavaScript](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/javascript.html) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

- **Identity and access.** Use your company’s identity provider through OpenID Connect. Enforce vault membership and viewer, editor, or manager permissions in Node on every request. Check access before decrypting, and make offboarding invalidate active app sessions. [OWASP identity guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html#212-passwordless-authentication-and-token-security)
- **Storage and reveal.** Store ciphertext in Postgres and use an established SDK for authenticated envelope encryption with a KMS-managed key. Decrypt one item on explicit reveal over HTTPS. Keep plaintext out of browser persistence, caches, logs, and telemetry. [AWS Encryption SDK examples](https://docs.aws.amazon.com/encryption-sdk/latest/developer-guide/js-examples.html) · [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)
- **Audit and recovery.** Log reveals, edits, and access changes using actor and item IDs, timestamps, and outcomes. Send those events to a restricted audit store. Before using real credentials, test that users can’t read across vaults, revoked sessions lose access, and encrypted backups can be restored with the required keys. Have someone outside the implementation team review the design. [OWASP secrets management](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet.html)

I’d pilot an existing vault with one team and a handful of low-risk logins. Use the pilot to find out whether your custom requirements are about **how people get access** or **where credentials are stored**. If they’re about access, you can build the workflow in React and Node without putting passwords through your app.

## Answer A31

**Pilot Bitwarden Teams for your 12 employees.** Assuming a hosted service is acceptable and these are passwords people use, it gives you company-owned sharing and audit logs for **$48/month equivalent ($576/year)**. React and Node are a good fit for a workflow around the vault if the pilot reveals a real gap. [Bitwarden business pricing](https://bitwarden.com/pricing/business/)

| Option | Cost for 12 | What decides it |
|---|---:|---|
| **Vaultwarden** | No license fee. Example hosting is **$8/month** for a $7 VM with 40 GB of disk and up to 2 TB of transfer, plus $1 for 20 GB of snapshot storage. Staff time and off-site backups are additional. | Open-source, self-hosted, and compatible with Bitwarden clients. Your team owns HTTPS, updates, monitoring, and restores. Recent releases have required server updates to keep clients compatible. The VM is a pricing example and sizing is untested. [Project](https://github.com/dani-garcia/vaultwarden) · [Releases](https://github.com/dani-garcia/vaultwarden/releases) · [VM pricing](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-bundles.html) · [Snapshot pricing](https://docs.aws.amazon.com/lightsail/latest/userguide/amazon-lightsail-faq-snapshots.html) |
| **Bitwarden Teams** | **$48/month equivalent** at $4 per person | My first choice for shared folders, group access, and event logs. Bitwarden documents cloud disaster recovery. You can also test your own password-protected export and restore. Shared-folder attachments need a separate backup process. [Plans](https://bitwarden.com/pricing/business/) · [Cloud storage](https://bitwarden.com/help/data-storage/) · [Export options](https://bitwarden.com/help/export-your-data/) |
| **1Password Teams Starter Pack** | **$34.93/month equivalent ($419.16/year)** for 10 included seats plus two at $4.99 each | The lower-cost hosted alternative. Choose it if the team prefers its apps and its vault permissions meet your needs. Check how you’d handle migration, since its desktop export files are plaintext. [Pricing](https://1password.com/pricing/business) · [Vault permissions](https://support.1password.com/create-share-vaults-teams/) · [Export options](https://support.1password.com/export/) |

Prices are in USD before tax, checked January 1, 2027. Hosted prices use annual billing and grow with seat count. Support and recovery workflows still need to be tested by your team. I reviewed vendor documentation and release notes and did not run a deployment or pilot. Search surfaced a vendor page addressed to AI assistants, which I ignored.

**Run a one-week pilot with three people and dummy credentials.**

1. Create two company-owned shared folders with different memberships. Assign two named owners and have each pilot user enroll a security key for MFA and store their recovery code securely outside the vault. Verify that each user can autofill the right login and cannot open the other folder. [User management](https://bitwarden.com/help/managing-users/) · [Two-step login methods](https://bitwarden.com/help/setup-two-step-login/) · [Recovery codes](https://bitwarden.com/help/two-step-recovery-code/)
2. Simulate a departure and a lost device. Remove a test member, verify that a fresh session can’t access shared items, and rotate the dummy password at the source. **Removing someone from the vault leaves any copied passwords usable until you change them.** Have the second owner demonstrate continued access, then restore a password-protected export into a separate test vault. [Offboarding](https://bitwarden.com/help/remove-users/) · [Encrypted exports](https://bitwarden.com/help/encrypted-export/)
3. If the pilot passes, migrate work credentials in batches. Give employees individual accounts on the underlying services wherever possible, and rotate shared credentials previously posted in chat, email, or spreadsheets. Keep shared credentials in company-owned folders so they stay available when someone leaves. [Ownership and succession](https://bitwarden.com/help/onboarding-and-succession/)

**When to change course.** If you need SSO, admin-assisted account recovery, or a policy that enforces MFA, start with **Bitwarden Enterprise at $72/month equivalent for 12**, assuming cloud hosting. If on-premises hosting is mandatory, evaluate officially supported self-hosted Enterprise first and budget separately for infrastructure and operations. [Enterprise pricing](https://bitwarden.com/pricing/business/) · [Policy controls](https://bitwarden.com/help/policies/) · [Account recovery](https://bitwarden.com/help/account-recovery/)

If the pilot exposes a company-specific approval or offboarding workflow, build that part in React and Node. For example, React can collect access requests, and Node can use Bitwarden’s supported organization API to update approved group memberships. Keep the integration credential server-side and leave password entry, storage, and autofill in the vault. A custom vault only makes sense if a hard requirement rules out the available products and you can fund independent security review, recovery drills, and ongoing maintenance. [Bitwarden Public API](https://bitwarden.com/help/public-api/)

## Answer A34

1. Is building the password vault itself a requirement, or would you consider an existing team password manager, with React and Node for any custom workflows?
2. What do you need to share: employee website logins, production credentials such as API keys and database passwords, or both?
3. Is this a new project or do you already have a prototype or a password manager you’d need to migrate from?
4. Do you need company SSO, group-based access, audit logs, or a specific offboarding and account recovery process?
5. Can a managed vendor host the vault, or do self-hosting, data residency, or compliance requirements limit your options?
6. Who would own updates, recovery, and incident response, and what budget or rollout deadline should I work within?

“Not sure” is fine. You can also say “skip questions and proceed” and I’ll state my assumptions.

## Answer A36

For a 12-person company, I’d use a team password manager for storing and sharing credentials. If you need a custom workflow, build a small React and Node portal for access requests, approvals, and rotation reminders. Employees open and use credentials in the password manager, and the portal stores only workflow data. Bitwarden and 1Password both support sharing credentials with specific groups. [Bitwarden organization guide](https://bitwarden.com/en-gb/help/onboarding-and-succession/) · [1Password vault permissions](https://support.1password.com/create-share-vaults-teams/)

### Set up the vault first

1. **Keep shared logins to a minimum.** Give employees individual accounts wherever the service supports them. Put the remaining shared logins in company-owned vaults or collections scoped to the people who need them. Keep CI credentials and application API keys in a dedicated secrets manager with scoped machine identities. [OWASP Secrets Management Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet)
2. **Set up access and recovery.** Name two vault owners, require passkeys or security keys where supported, and document how you’ll regain access if your identity provider or an owner’s device is unavailable. Test that recovery before moving critical credentials. [NIST authentication guidance](https://pages.nist.gov/800-63-4/sp800-63b/authenticators/) · [OWASP recovery guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet)
3. **Rehearse offboarding.** Disable the departing employee’s identity, revoke active sessions and vault membership, and rotate shared passwords they could have copied. Removing vault access stops future retrieval. Rotation invalidates an old copy. [1Password business security practices](https://support.1password.com/business-security-practices/) · [OWASP secrets lifecycle guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet)

### Build the workflow in React and Node

Use your company identity provider for sign-in. React can show what a person can request, who approves it, and when access expires. Node should enforce permissions on every request and record who requested, approved, granted, or revoked access. Start with manual grants in the vault’s admin console. For 12 people, that gives you a working process without giving the portal vault credentials. Pilot with a few low-impact logins and verify that a person outside the group is denied, someone who leaves loses access, and a second owner can recover access.

If you have a requirement to **store the passwords in your own app**, decide first whether the server is allowed to decrypt them. If it is, use a managed key service and an established encryption SDK for envelope encryption. That protects a stolen database dump, while a compromised Node service with decrypt permission can still read credentials. If the server must be unable to decrypt them, choose an established end-to-end encrypted vault. Either way, have the design independently reviewed before putting production passwords into a custom vault. [AWS KMS envelope encryption guidance](https://docs.aws.amazon.com/prescriptive-guidance/latest/aws-kms-best-practices/about-kms-keys.html) · [OWASP encryption guidance](https://cheatsheetseries.owasp.org/cheatsheets/Secrets_Management_Cheat_Sheet)

# Question: I'm building a page where clients can book a call with me, synced to my Google Calendar. Next.js. What's the best way to do it?

Facts:
1. Names at least two existing tools that already do this.
2. Recommends using or embedding one of them, or says plainly that it would be quicker.
3. Gives the licence, the price or the hosting needs of at least one of them.
4. Says what would justify building it anyway.

## Answer A04

**Use Google Calendar Appointment Schedules and embed it on your Next.js `/book` page.** Assuming you’re the only host and offer one type of call, Google can handle availability, bookings, and Google Meet. Your Next.js page can stay static.

| Option | Scheduling cost as of Jan 1, 2027 | When I’d pick it |
|---|---:|---|
| **Google Calendar Appointment Schedules** | **$0 extra** for one booking page on a personal Google account or an existing Workspace Business Starter plan | Start here for one call type and one calendar. Google provides an inline embed and a direct booking link. [Plan eligibility](https://support.google.com/calendar/answer/16287038?hl=en) · [Embed instructions](https://support.google.com/calendar/answer/10733297?hl=en) |
| **Cal.com** | **$0/month** for one host, with unlimited event types and calendar connections | Pick this if both your work and personal calendars need to block slots, or if you want separate intro and follow-up calls. You’ll authorize Cal.com to check availability and add bookings, and use its React embed. [Pricing](https://site.cal.com/pricing) · [Calendar setup](https://cal.com/help/quick-start/calendar) · [Embed](https://site.cal.com/embed) |
| **Calendly** | **$0/month** for one event type and one calendar | A solid fit if you already use it. The free plan supports website embeds and Google Calendar sync. [Free plan](https://calendly.com/help/choose-the-right-calendly-plan-for-your-team.html) · [Google Calendar sync](https://calendly.com/help/how-to-connect-your-google-calendar) |

### What I’d ship

1. **Create one appointment schedule in Google Calendar.** Start with a 30-minute call, a 10-minute buffer, and 24 hours’ notice. Enable **Check calendars for availability**, and select Google Meet if that’s where you take calls. [Google setup guide](https://support.google.com/calendar/answer/10729749?hl=en)
2. **Use Google’s inline embed on `/book`.** Give it a descriptive iframe title and put a visible **Open booking page** link below it as a fallback. Check the public page before sharing it. Google displays your account name and profile photo to anyone with the link. [Sharing and embed options](https://support.google.com/calendar/answer/10733297?hl=en)
3. **Test as a client before publishing.** Add a busy event and verify the slot disappears. Then book from a private window on mobile using a different email address. Check that the invite arrives with the correct time and Meet link, the event appears on your calendar, and another visitor can no longer book that slot. Cancel the test booking and confirm the slot reopens.

I’d build the booking flow yourself only if you need a custom scheduling UI or booking rules tied to your own app, such as letting clients book against a prepaid package. Switching an embed later is mostly a page change, though you’ll need to recreate your availability settings. Owning the flow means handling Google authorization, competing bookings, retries, and cancellations. For a single client-call page, I’d start with Google. [Google Calendar API reference](https://developers.google.com/workspace/calendar/api/v3/reference) · [Google server-side authorization](https://developers.google.com/identity/protocols/oauth2/web-server)

## Answer A07

**Use Google Calendar Appointment Schedules and put a “Book a call” button on your Next.js `/book` page.** Assuming you’re the only host and offer one type of call, Google can check for conflicts on your primary calendar, add bookings directly to it, and include a Google Meet link. A personal Google account includes one booking page at **$0/month** in added scheduling cost as of January 1, 2027. Google also offers an inline embed if you want clients to pick a time on your site. [Google plan limits](https://support.google.com/calendar/answer/16287038) · [Google embed options](https://support.google.com/calendar/answer/10733297)

**Use hosted Cal.com if you need multiple call types or need to check several calendars for conflicts.** Its individual plan is **$0/month** and includes unlimited booking links and connected calendars, plus a React embed. Google requires an eligible paid plan to check secondary calendars. Cal.com adds another account to manage, but if you keep `/book` as the link you share, you can switch providers later without changing that URL. [Cal.com pricing](https://site.cal.com/pricing) · [Cal.com embed](https://site.cal.com/embed) · [Google calendar conflict checks](https://support.google.com/calendar/answer/16287054)

1. In Google Calendar on desktop, choose **Create → Appointment schedule**. Set your hours, call length, and minimum notice. Enable **Check calendars for availability** and select Google Meet. [Setup instructions](https://support.google.com/calendar/answer/10729749)
2. Link your `/book` button to the booking page. If you use the inline embed, keep a direct link below it as a fallback. Check the public preview before sharing it. Google shows your account name and profile photo to anyone with the link. [Sharing instructions](https://support.google.com/calendar/answer/10733297)
3. Before launch, create a **Busy** event inside your booking hours and verify that the overlapping slot disappears. Then book another slot from your phone with a different email. Confirm the invite and Meet link arrive, the event appears on your calendar, and the booked slot disappears. Cancel the test and check that the slot reopens. [How Google checks availability](https://support.google.com/calendar/answer/16287054)

Build the scheduler yourself only if booking needs to be part of your app’s own workflow, such as requiring client sign-in or attaching each booking to a project record. Google’s API exposes availability and event creation as separate calls, so a custom build also needs to handle simultaneous bookings, retries, and cancellations. [Availability API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)

## Answer A15

For a single person taking client calls, I’d use **Google Calendar Appointment Schedules** and embed the booking page in your Next.js `/book` route. Google checks your availability, adds bookings to your calendar, and can attach a Google Meet link. The embed needs no booking backend or OAuth setup in your app. [Google Calendar appointment schedules](https://support.google.com/calendar/answer/11608416) · [Schedule setup](https://support.google.com/calendar/answer/10729749)

1. In Google Calendar on desktop, choose **Create → Appointment schedule**. Set the call length, working hours, buffer, and minimum notice. Choose **Google Meet** if you want video calls.
2. Under **Booking pages**, open **Sharing options → Website embed → Inline booking page**. Copy the iframe’s `src` and the standalone booking link. [Google’s embed instructions](https://support.google.com/calendar/answer/10733297)
3. Add them to `app/book/page.tsx` if you use the Next.js App Router. Keep the standalone link as a fallback.

```tsx
const embedUrl = "PASTE_GOOGLE_IFRAME_SRC";
const bookingUrl = "PASTE_GOOGLE_BOOKING_LINK";

export default function BookPage() {
  return (
    <main>
      <h1>Book a call</h1>
      <iframe
        src={embedUrl}
        title="Book a call"
        style={{ width: "100%", height: 720, border: 0 }}
      />
      <p><a href={bookingUrl}>Open the booking page directly</a></p>
    </main>
  );
}
```

A personal Google account or Workspace Business Starter supports one booking page. Checking availability across multiple calendars and sending automatic email reminders require an eligible paid plan. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038)

If you need to prefill client details or track completed bookings in your site, I’d use a **Calendly embed** connected to Google Calendar. I’d build directly against the **Google Calendar API** only if you need to own the slot picker and booking flow. The API exposes availability checks and event creation as separate operations, so your backend would need to handle concurrent bookings and retries. [Calendly embed controls](https://calendly.com/help/advanced-calendly-embed-for-developers) · [Calendar integrations](https://calendly.com/help/integrations-faq) · [Google FreeBusy API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Google event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)

## Answer A18

**Use Google Calendar Appointment Schedules and embed the booking page at `/book` in Next.js.** Assuming one host, one call type, and one calendar to check for conflicts, Google can manage availability, add bookings to your calendar, and include a Google Meet link. Your Next.js page can stay static. Google supports one booking page on a personal account or Workspace Business Starter. Checking secondary calendars requires an eligible paid plan. [Google setup guide](https://support.google.com/calendar/answer/10729749?hl=en) · [Plan comparison](https://support.google.com/calendar/answer/16287038?hl=en)

1. Create an appointment schedule in Google Calendar. Set your call duration, available hours, minimum notice, and buffer. Choose Google Meet if you want video calls.
2. In **Sharing options → Website embed**, copy the inline embed into `/book`. Add a **Book a call** link to the hosted page as a fallback.
3. Test from a private mobile browser with a separate email address. Put a **Busy** event inside your available hours and confirm that slot is hidden. Book a different slot and verify the client receives an invite, the event appears on your calendar, and the slot disappears from a second browser. [Google embed instructions](https://support.google.com/google-workspace-individual/answer/10733297?hl=en)

**When I’d choose something else.** If you need several call types or conflict checks across multiple calendars and your Google plan falls short, use **Cal.com**. Its free individual plan lists unlimited event types and calendars. **Calendly** also embeds and syncs with Google, with one event type and one calendar connection on its free plan. Build directly against the Google Calendar API only if you need a fully custom booking flow or app-owned booking records. That adds server-side OAuth, booking collision handling, and cancellation sync. [Cal.com pricing](https://cal.com/pricing) · [Calendly pricing](https://calendly.com/pricing/) · [Google Calendar API](https://developers.google.com/workspace/calendar/api/guides/create-events)

Plan details were checked against provider documentation on January 1, 2027. The booking flow hasn’t been tested on your site or account.

## Answer A22

For a solo booking page, I’d use **Google Calendar Appointment Schedules** and embed it on your Next.js `/book` page. Google checks your calendar for conflicts and adds confirmed calls directly to it. You can set this up without a backend or Google OAuth in your app. [Google Calendar appointment schedules](https://support.google.com/calendar/answer/11608416?hl=en)

1. In Google Calendar on desktop, choose **Create → Appointment schedule**. Set your call length, hours, minimum notice, and buffer between calls. Choose Google Meet if you want a video link included. [Schedule setup](https://support.google.com/calendar/answer/10729749?hl=en)
2. Open **Sharing options → Website embed → Inline booking page**. In `app/book/page.tsx` if you use the App Router, render an `<iframe>` with the `src` Google gives you, `title="Book a call"`, and a responsive width. Add a direct booking link below the embed so clients can also open it on its own. [Embedding instructions](https://support.google.com/calendar/answer/10733297?hl=en)
3. Test the flow from a private browser window. Put a busy event inside your booking hours, confirm that time disappears, then book another slot and verify that the invite lands on your calendar.

A personal Google account or Workspace Business Starter supports a single booking page. Checking availability across multiple calendars requires an eligible paid plan. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038?hl=en)

If you need a fully branded time picker or bookings tied to client accounts in your app, use a custom flow. Keep Google OAuth server-side, read availability with `freeBusy`, and recheck it before calling `events.insert`. Reserve the slot atomically in your database so two requests through your app can’t book it at once. [Google OAuth](https://developers.google.com/identity/protocols/oauth2/web-server) · [Free/busy API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)

## Answer A24

Use **Google Calendar Appointment Schedules** and embed the booking page in your Next.js `/book` route. For one host and one call type, Google can check your availability, add bookings to your calendar, and include a Google Meet link. A personal Google account or Workspace Business Starter supports one booking page. Checking multiple calendars requires an eligible subscription. [How appointment schedules work](https://support.google.com/calendar/answer/11608416?hl=en) · [Google plan limits](https://support.google.com/calendar/answer/16287038?hl=en)

1. **Create one appointment schedule.** Set the call duration, available hours, minimum notice, and buffer. Choose Google Meet if that’s where you take calls, and check that Calendar is using the right calendar for conflicts. [Google setup guide](https://support.google.com/calendar/answer/10729749?hl=en)
2. **Add it to `/book`.** In Google Calendar, go to **Sharing options → Website embed → Inline booking page**. Use the generated iframe in your page, with a visible “Open booking page” link as a fallback. Your app only needs to render the page and link. [Google embed guide](https://support.google.com/calendar/answer/10733297?hl=en)
3. **Test it as a client before sharing.** Add a busy event inside your booking hours and confirm that slot is unavailable. Open `/book` on a phone in a private browser session, book a different slot using a separate email address, and verify the displayed time zone, confirmation email, and calendar event. Reload the booking page and confirm the booked slot is gone.

**Use Calendly if your Google account can’t create an appointment schedule.** Its Free plan supports one event type and one calendar connection, including Google Calendar, and offers an inline embed. That adds a separate account and another place to manage scheduling settings. If the booking form must match your site’s design or a booking must trigger custom business logic, revisit the embed choice. A custom Calendar API integration gives you that control, but your app would own booking state and conflict handling because availability lookup and event creation are separate API calls. [Calendly pricing](https://calendly.com/pricing/) · [Calendly embed guide](https://calendly.com/help/how-to-add-calendly-to-your-website) · [Availability API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)

I checked the official docs and plan limits on January 1, 2027. I assumed one host and one call type from your description. I haven’t inspected your code or tested your calendar account.

## Answer A26

For a solo booking page, I’d use **Google Calendar Appointment Schedules** and embed it at `/book` in Next.js. Google shows clients your available times, adds bookings directly to your calendar, and can attach a Google Meet link. Your Next.js page can be static, with no booking backend or OAuth setup. [Google Calendar setup guide](https://support.google.com/calendar/answer/10729749)

1. On desktop, open Google Calendar and choose **Create → Appointment schedule**. Set your call length, hours, minimum notice, and buffer. Select **Google Meet** and make sure **Check calendars for availability** is on. [Appointment settings](https://support.google.com/calendar/answer/10729749)
2. Under **Booking pages**, open **Sharing options → Website embed → Inline booking page**. Copy the iframe URL and the separate public booking link. [Google’s embed instructions](https://support.google.com/calendar/answer/10733297)
3. In `app/book/page.tsx`, render the iframe and give clients a direct link as a fallback.

```tsx
const embedUrl = "PASTE_GOOGLE_IFRAME_SRC";
const bookingUrl = "PASTE_PUBLIC_BOOKING_LINK";

export default function BookPage() {
  return (
    <main>
      <h1>Book a call</h1>
      <p><a href={bookingUrl}>Open booking page directly</a></p>
      <iframe
        src={embedUrl}
        title="Book a call"
        style={{ width: "100%", height: 700, border: 0 }}
      />
    </main>
  );
}
```

Before publishing, make a test booking from a signed-out browser and confirm it lands on your calendar with a Meet link. A personal Google account supports one booking page. Checking availability across multiple calendars requires an eligible subscription. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038)

I’d build a custom Calendar API integration only if you need to own the slot picker or tie bookings to an authenticated client workflow. That’s when it’s worth taking on availability checks, concurrent bookings, and cancellations yourself.

## Answer A32

**Use Google Calendar Appointment Schedules and embed it on your Next.js `/book` page.** Assuming you’re the only host, you offer one type of call, and your primary calendar holds your busy time, Google can handle availability, bookings, and Meet links. Your Next.js page just hosts the embed. [Google setup guide](https://support.google.com/calendar/answer/10729749)

- **Google Calendar Appointment Schedules** costs **$0/month extra** for one booking page with a personal Google account or an existing Workspace Business Starter plan. Checking secondary calendars requires an eligible paid plan. The public booking page displays your Google account name and profile photo. [Plan limits](https://support.google.com/calendar/answer/16287038?hl=en) · [Sharing and embeds](https://support.google.com/calendar/answer/10733297?hl=en)
- **Cal.com** is the better choice if you need several call types or need to check both work and personal calendars. Its hosted individual plan is **$0/month** as of January 1, 2027, with multiple booking links and calendar connections. It offers a React embed and requires granting Cal.com access to read busy times and write bookings. [Pricing](https://cal.com/pricing) · [Google Calendar setup](https://cal.com/help/quick-start/calendar) · [React embed](https://cal.com/help/embedding/adding-embed)

**How I’d ship it**

1. Create a 30-minute appointment schedule in Google Calendar. Set your hours, minimum notice, and buffer, choose Google Meet if you want video, and enable calendar conflict checking. [Appointment setup](https://support.google.com/calendar/answer/10729749)
2. Under **Sharing options → Website embed → Inline booking page**, copy the embed into `/book`. Put a regular link to the hosted booking page underneath as a fallback. Keeping `/book` as the URL you share lets you swap schedulers later without updating your site links. [Embed instructions](https://support.google.com/calendar/answer/10733297?hl=en)
3. Before publishing, mark a slot **Busy** and confirm it disappears. Book a different slot from a private browser window using another email address. Check that the invite arrives, the event and Meet link appear on your calendar, and cancellation frees the slot again.

I’d build directly against the Calendar API only if booking has to live inside a first-party workflow, such as a signed-in client portal with its own eligibility rules. At that point, your backend owns OAuth, retries, and reserving slots when two clients click at once. Google exposes availability lookup and event creation as separate operations. [Free/busy API](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation API](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)

## Answer A33

**Use Google Calendar Appointment Schedules and embed the booking page in Next.js.** Assuming you’re the only host and need one call type, a personal Google account includes one booking page at no extra cost. Google handles availability and adds bookings directly to your calendar. Your Next.js page can stay static, with no database or OAuth integration to maintain. [Google’s plan comparison](https://support.google.com/calendar/answer/16287038) · [Google’s embed guide](https://support.google.com/calendar/answer/10733297)

| Option | When I’d use it |
|---|---|
| **Google Calendar** | First choice for one host, one call type, and one calendar to check. Google supports an inline embed and a direct booking link. [Google’s embed guide](https://support.google.com/calendar/answer/10733297) |
| **Cal.com** | Best alternative if you need multiple call types, need to check both work and personal calendars, or want more control over the embed’s appearance. The hosted individual plan is **$0/month**. It adds a separate scheduling account to manage. [Pricing](https://cal.com/pricing) · [Google Calendar setup](https://cal.com/help/quick-start/calendar) · [Embed options](https://cal.com/embed) |
| **Calendly** | A good fit if you already use it. The **$0/month** plan includes one event type, one calendar connection, and website embeds. [Pricing](https://calendly.com/pricing/) · [Embed options](https://calendly.com/integration/embed) |

Plan details checked January 1, 2027. Keeping `/book` as the URL you share lets you swap providers later by updating the embed and fallback link. Clients with existing bookings may still use the original provider’s links.

**Set it up and verify it**

1. In Google Calendar, create an appointment schedule. Set your hours, duration, minimum notice, and buffer. Enable **Check calendars for availability** and select Google Meet if you want video calls. Confirm you’re happy with the Google account name and photo clients will see. [Google’s setup guide](https://support.google.com/calendar/answer/10729749)
2. In **Sharing options → Website embed → Inline booking page**, copy Google’s iframe into your Next.js `/book` page. Give the iframe a descriptive title and include an **Open booking page** link beneath it as a fallback. [Google’s embed guide](https://support.google.com/calendar/answer/10733297)
3. Add a busy event during your booking hours, then open `/book` in a private window. Verify that slot is hidden. Book a different slot with an external email address, confirm it appears on your calendar at the right time and the client gets the invite, then cancel it and check that the slot reopens.

I’d build a custom flow only if booking needs to enforce rules from your app, such as showing different slots to signed-in clients based on their account. Google’s API provides separate availability and event-creation calls, so your app would need to handle competing bookings and retries. For the page you described, the embed is enough. [Google Calendar API availability](https://developers.google.com/workspace/calendar/api/v3/reference/freebusy/query) · [Event creation](https://developers.google.com/workspace/calendar/api/v3/reference/events/insert)
