import os
from django.core.wsgi import get_wsgi_application

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "mesel_az_erdo.settings")
application = get_wsgi_application()
