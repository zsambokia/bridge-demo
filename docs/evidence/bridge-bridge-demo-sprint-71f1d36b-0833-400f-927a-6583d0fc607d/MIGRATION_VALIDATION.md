# Migration validation

On the clean Factory workspace, Django applied all built-in migrations and `stories.0001_initial`; `showmigrations` reported it as applied. `makemigrations --check --dry-run` then reported no pending model changes. Automated tests create the schema and confirm the idempotent seed behavior.
