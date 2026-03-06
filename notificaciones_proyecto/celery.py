import os
from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "notificaciones_proyecto.settings")

app = Celery("notificaciones_proyecto")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks()