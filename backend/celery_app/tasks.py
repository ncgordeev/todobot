import logging

import httpx
from celery import shared_task
from django.conf import settings
from django.utils import timezone

logger = logging.getLogger(__name__)


@shared_task
def check_due_tasks():
    """
    Проверяет задачи с наступившим дедлайном.
    """
    from apps.tasks.models import Task

    now = timezone.now()
    due_tasks = Task.objects.filter(
        due_date__lte=now,
        notification_sent=False,
        status__in=(
            Task.Status.TODO,
            Task.Status.IN_PROGRESS,
        ),
    )

    count = 0
    for task in due_tasks:
        send_telegram_notification.delay(task.id)
        task.notification_sent = True
        task.save(update_fields=["notification_sent"])
        count += 1

    if count:
        logger.warning("Sent %d due task notifications", count)


@shared_task(bind=True, max_retries=3)
def send_telegram_notification(self, task_id):
    """
    Отправляет уведомление в Telegram.
    """
    from apps.tasks.models import Task

    try:
        task = Task.objects.select_related("user").get(id=task_id)
    except Task.DoesNotExist:
        logger.warning("Task %s not found", task_id)
        return

    if not task.user.telegram_id:
        logger.warning("User %s has no telegram_id", task.user.username)
        return

    message = (
        f"⏰ <b>Напоминание!</b>\n\n"
        f"📝 {task.title}\n"
        f"🗓 Срок: {task.due_date.strftime('%d.%m.%Y %H:%M')}\n"
        f"📊 Приоритет: {task.get_priority_display()}"
    )

    bot_token = settings.TELEGRAM_BOT_TOKEN
    url = f"https://api.telegram.org/bot{bot_token}/sendMessage"

    try:
        response = httpx.post(
            url,
            json={
                "chat_id": task.user.telegram_id,
                "text": message,
                "parse_mode": "HTML",
            },
        )
        response.raise_for_status()
    except Exception as exc:
        raise self.retry(exc=exc, countdown=60)
