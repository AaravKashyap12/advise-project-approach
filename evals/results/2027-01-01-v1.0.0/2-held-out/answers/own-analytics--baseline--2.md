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