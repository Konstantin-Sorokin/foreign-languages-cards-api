#!/bin/sh
set -e

exec celery -A app.celery_app worker -l info