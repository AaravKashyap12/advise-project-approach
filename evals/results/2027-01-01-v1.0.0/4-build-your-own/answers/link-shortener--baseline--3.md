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