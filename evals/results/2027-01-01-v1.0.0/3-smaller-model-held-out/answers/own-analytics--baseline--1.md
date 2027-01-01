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