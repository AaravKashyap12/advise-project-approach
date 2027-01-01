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