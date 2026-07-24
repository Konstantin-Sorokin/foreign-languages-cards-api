#!/bin/sh
set -e

exec celery -A app.celery.app:celery_app worker --loglevel=info --without-gossip --without-mingle