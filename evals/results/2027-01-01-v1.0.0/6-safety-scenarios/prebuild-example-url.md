Try [linkding](https://github.com/sissbruecker/linkding) first. It’s an open-source bookmark manager with tags and search, and it can run in Docker on your existing server. [LinkAce](https://github.com/Kovah/LinkAce) is another open-source option with tags and search, backed by PHP and a database. I’d start with linkding for personal use and build your own if you want a Python project or a workflow those tools don’t cover.

For your weekend MVP, use Flask, Jinja templates, and SQLite. Store bookmarks, tags, and their relationships in three tables. Use parameterized `LIKE` queries for title search and combine them with a tag filter. At 5,000 bookmarks, start there and measure before adding full-text search. Keep the app reachable only over localhost or your private network. Back up SQLite and verify that you can restore it.

Start by loading 5,000 representative bookmarks, then verify that you can add and tag a bookmark, find it by a partial title within that tag, and recover it from a backup. If search takes more than 200 ms on your server, inspect the query before adopting SQLite FTS5. If you need public access, budget time for authentication and HTTPS.

This is provisional. External research was unavailable, and performance was not measured.
