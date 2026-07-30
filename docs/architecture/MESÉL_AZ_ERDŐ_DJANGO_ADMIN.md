# Mesél az erdő — Django admin architecture

The application is a standard Django 5.1 project with one domain app, `stories`.

- `Character` stores a unique name, optional description, active flag, and audit timestamps.
- `Story` stores a unique title, content, publication status, audit timestamps, and a many-to-many relationship to `Character`.
- Django admin is the editorial interface at `/admin/`. Both models have focused list columns, search, filtering, ordering, readonly timestamps, Hungarian labels, and readable string representations.
- `stories.management.commands.seed_mesel_az_erdo` uses `update_or_create` and then sets the story relationship, so it can be safely run repeatedly.
- SQLite is the default local datastore. `DATABASE_PATH` can override its location for an isolated runtime.

The local Factory Development runtime is deliberately launched from the checked-out revision with an explicit Python executable and `manage.py` path. This prevents a sibling Django workspace from being mistaken for this application during smoke testing.
