For three blogs, I’d start with **one Python app, one SQLite database, and a weekly report**. Pilot it on one blog first. If you already have access to server or CDN logs that include cache hits and referrers, start with a Python script that aggregates those logs. If you only see origin requests behind a CDN, or the logs are hard to get, use a small browser script and a Python endpoint.

### What to count

Store one daily counter per `(day, blog, page, referrer)` and increment it with a SQLite UPSERT. Use a canonical page path or a post slug, and reduce external referrers to hostnames. Bucket same-blog navigation as `internal` and empty referrers as `unknown`. An empty referrer can mean a typed URL, a bookmark, or a link that withheld its source. [SQLite UPSERT](https://www.sqlite.org/lang_upsert.html) · [W3C Referrer Policy](https://www.w3.org/TR/referrer-policy/)

For the browser version, add a small script to the shared blog template. On page load, it sends the page slug and the hostname parsed from `document.referrer` to `POST /analytics/view`. Route that endpoint from each blog to the same Python app, if your hosting supports it. Use `fetch` with `credentials: "omit"` and `referrerPolicy: "no-referrer"` so the request carries neither cookies nor the current page URL in its `Referer` header. The previous page’s hostname comes from the payload. [HTML standard](https://html.spec.whatwg.org/multipage/dom.html#dom-document-referrer) · [Fetch standard](https://fetch.spec.whatwg.org/)

Write the aggregate counter directly. Skip cookies, browser storage, visitor IDs, and fingerprinting. Check your CDN, proxy, and app logs too. They can retain IP addresses, full URLs, or user agents even when SQLite only holds counts.

### A two-weekend build

1. **Weekend one — count views on one blog.** Use Flask or whichever Python framework you already know. Validate the blog and page against a list of published pages, cap request size, and increment the counter in one statement. Test an external link, an internal link, a direct load, a refresh, and a cached page. If you use logs, define the metric as successful HTML requests and check how bots and prefetches affect it. If you use the browser script, expect to miss some views when scripts or requests are blocked.
2. **Weekend two — roll out to the other two blogs.** Reuse the same collector and add a Python command that prints daily views, top pages, and top external referrers by blog. Back up SQLite and document what gets collected in a short privacy note. Start with the command-line report and add a dashboard when you find yourself reaching for it.

The first version is done when you can answer **“Which posts got read this week, and which sites sent readers?”** across all three blogs from a single report.