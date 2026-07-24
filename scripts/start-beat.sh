#!/bin/sh
set -e

exec celery -A app.celery.app:celery_app beat -l info