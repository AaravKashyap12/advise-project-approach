- **Gourmand Recipe Manager** is a free, open-source desktop app. Try it first if it installs on your OS and its JSON export preserves the fields you care about. [Gourmand](https://github.com/GourmandRecipeManager/gourmand)
- **Mealie** is free to self-host. It requires a local server and an account, which makes it a poor fit for your setup. [Mealie](https://github.com/mealie-recipes/mealie)

**If Gourmand falls short, build a Python desktop app with Tkinter and `sqlite3`.** Use one database file with `recipes`, `tags`, and `recipe_tags` tables. For 1,000 recipes, start with case-folded substring search over titles, ingredients, and instructions, plus a tag filter. Search performance is unmeasured. If you need ranked results or find search sluggish on your machine, revisit SQLite FTS5.

**Weekend 1.** Build storage, search, and versioned JSON import/export. Give recipes stable IDs. Validate imports before writing, use one transaction, and skip existing IDs with a count. Keep a dated export outside the app’s data folder so you can recover from accidental edits or deletion.

**Weekend 2.** Build one window with a searchable recipe list, tag filter, and editor. Skip photos and web clipping. Budget $0 in service fees using your existing computer.

**First check.** Import 1,000 sample recipes, export them, and restore into an empty database. Verify that IDs, text, and tags survive and that malformed imports leave the database unchanged.

This is provisional advice from your description. External research was unavailable, so current project maintenance and Gourmand’s JSON support were unverified.
