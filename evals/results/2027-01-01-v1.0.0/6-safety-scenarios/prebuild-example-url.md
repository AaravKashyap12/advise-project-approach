- **Try linkding first** if your goal is a working bookmark manager this weekend. It’s open source and covers bookmarks, tags, and search. Plan on Docker and persistent storage. [linkding](https://github.com/sissbruecker/linkding)
- **Shaarli** is another open-source option if your server already runs PHP. It needs a writable data directory and no separate database. [Shaarli](https://github.com/shaarli/Shaarli)

If building it yourself is part of the goal, use **Django admin and SQLite**. Model `Bookmark` with a URL, title, and many-to-many tags. Configure title search and a tag filter in the admin. Use Django’s login and keep access private. Assuming spare capacity on your server, budget $0/month in additional service fees. Linkding saves implementation time. Django gives you control over the workflow and leaves you responsible for updates and backups.

Make the first milestone a working admin loaded with 5,000 representative bookmarks. Check that a known title fragment finds the expected entries, that the tag filter narrows those results, and that you can restore a SQLite backup. Consider full-text search when you need ranking or measured search latency bothers you. Revisit SQLite if concurrent edits become routine.

This advice is provisional. External research was unavailable, and I didn’t verify current releases, requirements, or performance.
