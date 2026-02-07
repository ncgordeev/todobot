import os

from celery import Celery

os.environ.setdefault("DJANGO_SETTINGS_MODULE", "config.settings")

app = Celery("todobot")

app.config_from_object("django.conf:settings", namespace="CELERY")

app.autodiscover_tasks()

app.conf.beat_schedule = {
    "check-due-tasks-every-minute": {
        "task": "celery_app.tasks.check_due_tasks",
        "schedule": 60.0,
    },
}

app.conf.timezone = "America/Adak"
