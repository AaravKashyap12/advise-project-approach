A good weekend project is a tiny **first-party event collector** that stores only aggregate counts. Since you want page views and referrers, you don’t need visitor IDs, sessions, fingerprinting, or a client-side analytics library.

## A simple shape

1. **Add one small beacon to each blog.** On page load, it sends the page path and the browser’s `document.referrer` to your analytics service. Include a fixed site identifier, or use a separate endpoint per blog.
2. **Validate and normalize at ingestion.** Accept only your three known site IDs. Strip query strings and fragments from page paths and referrers; cap lengths and reject malformed input. Treat referrers as untrusted text.
3. **Aggregate immediately.** Store counts by day, site, page path, and referrer domain. If you want full referrer URLs, decide whether their paths are useful: they can contain private or identifying information.
4. **Keep the dashboard small.** Start with daily page views, top pages, and top referrer domains. Add date filters and CSV export later if you need them.

A minimal table could be:

```text
daily_counts(
  day,
  site_id,
  page_path,
  referrer_domain,
  views
)
```

Use SQLite to start if the traffic is modest and you’re comfortable backing up a single database file. A small Python app can expose the beacon endpoint and a password-protected dashboard. Keep the collector independent from your blog rendering so a temporary analytics outage won’t break page loads.

## Privacy details to decide up front

- Don’t set cookies or create a stable visitor identifier.
- Don’t store IP addresses in your analytics table. Check your web server and proxy logs too; they may retain IPs and full URLs separately. OWASP recommends removing or de-identifying personal data when identity isn’t needed, and RFC 9110 cautions that request histories can expose browsing patterns. ([OWASP Logging Cheat Sheet](https://cheatsheetseries.owasp.org/cheatsheets/Logging_Cheat_Sheet.html), [RFC 9110](https://www.rfc-editor.org/rfc/rfc9110.html))
- Don’t collect user-agent strings unless you have a specific need. They add complexity and can make visitors more identifiable.
- Decide how to handle bots and your own visits. Start with basic exclusions for known crawlers and your own traffic; don’t add elaborate fingerprint-based bot detection.
- Set a retention period for any raw events. Better yet, discard raw events after aggregation or avoid keeping them at all.
- Explain the collection in a short privacy notice. Cookie-free does not automatically mean exempt from every privacy rule; requirements vary by jurisdiction and implementation. For example, the UK ICO says analytics cookies generally aren’t strictly necessary under PECR, while CNIL describes conditions for an audience-measurement exemption in France. Check the rules that apply where your blogs and readers are based. ([ICO guidance](https://ico.org.uk/for-organisations/direct-marketing-and-privacy-and-electronic-communications/guide-to-pecr/cookies-and-similar-technologies/), [CNIL guidance](https://www.cnil.fr/fr/node/677))

## Build it in weekend-sized steps

**Weekend 1:** Pick the hosting setup, define the fields and retention policy, and make a page that displays manually entered or sample aggregates.

**Weekend 2:** Add the beacon and collector, normalize inputs, and confirm each blog is counted separately.

**Weekend 3:** Add the dashboard and a database backup/restore routine. Check that logs aren’t quietly keeping more information than your analytics database.

Then run it for a few weeks and see whether the numbers answer your actual questions before expanding the feature set.