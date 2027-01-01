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