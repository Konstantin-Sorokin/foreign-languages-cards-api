from celery import Celery

from app.celery.config import CELERY_CONFIG
from app.core.config import settings

celery_app = Celery(
    "backend",
    broker=str(settings.rabbit.url),
)


celery_app.conf.update(**CELERY_CONFIG)
