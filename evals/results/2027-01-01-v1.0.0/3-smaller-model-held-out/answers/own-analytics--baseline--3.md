For a weekend-sized project, build a small first-party collector and a private dashboard. Keep the scope to **page views and referrers**, and avoid collecting identifiers or details you don’t need.

### A practical plan

1. **Decide what “no cookies” means for your setup.** Don’t set cookies, use local storage, or create persistent visitor IDs. A page view can be a simple event with a site name, page path, timestamp, and referrer. Don’t collect IP addresses or full user-agent strings unless you have a specific need and a retention plan.

2. **Add a lightweight tracker to each blog.** A tiny JavaScript snippet can send a page-view event to your Python service using `navigator.sendBeacon()` (with a `fetch()` fallback). Send only the allowed fields. Use a server-side allowlist of your three blog domains and validate paths and referrers so the endpoint can’t be used as an open data collector.

3. **Store aggregate-friendly data.** Start with SQLite and a table containing the site, normalized path, timestamp, and referrer host. If you want raw events for debugging or day-level reports, set a short deletion window; otherwise, aggregate counts by day, site, path, and referrer host and discard event-level records. Don’t retain query strings or fragments, which can contain personal or secret data.

4. **Build only the reports you’ll use.** A private dashboard with page views by day and page, plus top referrer hosts, is enough to start. Add a simple password-protected admin page or keep the dashboard behind a private network. Don’t expose the event endpoint’s data or dashboard publicly.

5. **Deploy and maintain it simply.** Put the collector behind HTTPS and a reverse proxy, keep secrets out of the repo, back up the database, and document how to delete data. Add basic rate limits and input-size limits. Since the tracker is first-party, test that each blog’s content security policy permits requests to the collector.

### A few privacy details to settle

Referrer headers can include full URLs, and URLs may contain search terms or tokens. Prefer storing only the referrer’s **host** (or a small set of useful categories), and drop it when it points to one of your own blogs if internal referrals aren’t useful. Also decide whether to honor `Referrer-Policy` behavior and how to classify direct visits when the browser sends no referrer.

“No cookies” does not automatically mean “no privacy or legal obligations.” Depending on where you and your readers are, analytics rules may still apply. Check the requirements that apply to your audience and hosting location before launch.

A good weekend milestone is: deploy a collector, instrument one blog, verify that it records only the intended fields, and add a daily page-view/referrer report. Then roll the same snippet out to the other two blogs.