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