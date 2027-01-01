Try **Gourmet Recipe Manager** first. It’s an open-source desktop recipe manager that runs locally. **Mealie** is another open-source option, with a self-hosted web interface that requires a local server and user accounts. External research was unavailable, so current maintenance and JSON compatibility are unverified. [Gourmet](https://github.com/thinkle/gourmet) · [Mealie](https://github.com/mealie-recipes/mealie)

**Recommendation:** Give Gourmet 30 minutes to check whether it runs on your machine and meets your tagging, search, and JSON round-trip needs. If it passes, use it. Otherwise, build a Python desktop app with Tkinter and SQLite. For one user and 1,000 recipes, start with case-insensitive substring search over titles, ingredients, and instructions, plus a tag filter. Measure search on your own data before adding SQLite FTS5.

- **Weekend 1:** Build the recipe list, editor, and search. Store recipes and tags in SQLite. Keep ingredients and instructions as editable text.
- **Weekend 2:** Add versioned JSON import/export with stable recipe IDs. Validate the whole import before writing, apply it in one transaction, and reject conflicting IDs to prevent accidental overwrites.

Start with ten representative recipes. Before relying on the app, export and restore them into an empty database, verify that their fields and tags match, and confirm that an invalid import leaves existing recipes intact. Check search responsiveness with 1,000 recipes. Revisit the desktop approach if access from multiple devices becomes a requirement.
