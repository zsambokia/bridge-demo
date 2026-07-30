# Mesél az erdő

Sprint 2 provides a small Django foundation for managing forest-story characters and stories through `/admin/`.

## Local development

```powershell
python -m venv .venv
.\.venv\Scripts\python -m pip install -r requirements.txt
.\.venv\Scripts\python manage.py migrate
.\.venv\Scripts\python manage.py seed_mesel_az_erdo
.\.venv\Scripts\python manage.py createsuperuser
.\.venv\Scripts\python manage.py runserver
```

`createsuperuser` uses Django's normal interactive password prompt; no password is stored in this repository. For non-interactive local development, set `DJANGO_SUPERUSER_USERNAME`, `DJANGO_SUPERUSER_EMAIL`, and `DJANGO_SUPERUSER_PASSWORD` only in your environment before invoking `createsuperuser --noinput`.

The seed command is idempotent and can safely be rerun.
