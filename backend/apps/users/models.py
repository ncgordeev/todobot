from django.contrib.auth.models import AbstractUser
from django.db import models

from apps.core.id_generator import generate_snowflake_id


class User(AbstractUser):
    """
    Кастомная модель пользователя
    """

    id = models.BigIntegerField(primary_key=True, default=generate_snowflake_id, editable=False)
    telegram_id = models.BigIntegerField(
        unique=True,
        null=True,
        blank=True,
        help_text="Telegram User ID",
    )
    telegram_username = models.CharField(
        max_length=255,
        null=True,
        blank=True,
        help_text="Telegram Username",
    )
    timezone = models.CharField(
        max_length=50,
        default="America/Adak",
        help_text="Часовой пояс пользователя",
    )

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.username
