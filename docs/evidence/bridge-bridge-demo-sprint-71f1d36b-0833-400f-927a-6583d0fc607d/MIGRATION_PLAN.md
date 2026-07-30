# Migration plan

1. Create and review `stories/migrations/0001_initial.py`.
2. Run `python manage.py migrate` against the target local SQLite datastore.
3. Verify `python manage.py showmigrations` shows `stories.0001_initial` applied.
4. Run `python manage.py seed_mesel_az_erdo` repeatedly; it must not create duplicates.

This initial migration is additive. No existing project tables are altered.
