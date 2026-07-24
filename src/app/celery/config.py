from celery.schedules import crontab

CELERY_CONFIG = {
    "timezone": "Europe/Moscow",
    "enable_utc": True,
    "task_serializer": "json",
    "accept_content": ["json"],
    "worker_disable_rate_limits": True,
    "worker_cancel_long_running_tasks_on_connection_loss": True,
    "worker_enable_remote_control": False,
    "imports": ("app.celery.tasks.notifications",),
    "beat_schedule": {
        "daily-learning-reminder": {
            "task": "app.celery.tasks.notifications.send_learning_reminders",
            "schedule": crontab(
                hour=12,
                minute=0,
            ),
        },
    },
}
