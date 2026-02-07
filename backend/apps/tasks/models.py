from django.conf import settings
from django.db import models

from apps.core.models import BaseModel


class Category(BaseModel):
    """Категория для группировки задач"""

    name = models.CharField(max_length=100, unique=True, help_text="Название категории")
    color = models.CharField(max_length=7, default="#808080", help_text="Цвет в формате HEX (#RRGGBB)")
    description = models.TextField(blank=True, help_text="Описание категории")

    class Meta:
        db_table = "categories"
        verbose_name = "Категория"
        verbose_name_plural = "Категории"
        ordering = ["name"]

    def __str__(self):
        return self.name


class Task(BaseModel):
    """Задача (ToDo item)"""

    class Status(models.TextChoices):
        TODO = "TODO", "К выполнению"
        IN_PROGRESS = "IN_PROGRESS", "В процессе"
        DONE = "DONE", "Выполнено"
        CANCELLED = "CANCELLED", "Отменено"

    class Priority(models.IntegerChoices):
        LOW = 1, "Низкий"
        MEDIUM = 2, "Средний"
        HIGH = 3, "Высокий"
        URGENT = 4, "Срочный"

    title = models.CharField(max_length=255, help_text="Заголовок задачи")
    description = models.TextField(blank=True, help_text="Подробное описание задачи")
    status = models.CharField(
        max_length=20,
        choices=Status.choices,
        default=Status.TODO,
        help_text="Статус выполнения",
    )
    priority = models.IntegerField(choices=Priority.choices, default=Priority.MEDIUM, help_text="Приоритет задачи")
    due_date = models.DateTimeField(null=True, blank=True, help_text="Срок выполнения")
    user = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.CASCADE,
        related_name="tasks",
        help_text="Владелец задачи",
    )
    categories = models.ManyToManyField(Category, related_name="tasks", blank=True, help_text="Категории задачи")
    completed_at = models.DateTimeField(null=True, blank=True, help_text="Дата и время выполнения")
    notification_sent = models.BooleanField(default=False, help_text="Отправлено ли уведомление")

    class Meta:
        db_table = "tasks"
        verbose_name = "Задача"
        verbose_name_plural = "Задачи"
        ordering = ["-created_at"]
        indexes = [
            models.Index(fields=["user", "status"]),
            models.Index(fields=["due_date", "notification_sent"]),
            models.Index(fields=["created_at"]),
        ]

    def __str__(self):
        return f"{self.title} ({self.get_status_display()})"
