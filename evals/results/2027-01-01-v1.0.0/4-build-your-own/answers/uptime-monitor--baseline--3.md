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