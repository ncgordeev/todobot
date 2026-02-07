from django.db import models

from .id_generator import generate_snowflake_id


class BaseModel(models.Model):
    """
    Абстрактная модель для всех модулей
    """

    id = models.BigIntegerField(
        primary_key=True,
        default=generate_snowflake_id,
        editable=False,
        help_text="Уникальный ID",
    )
    created_at = models.DateTimeField(auto_now_add=True, help_text="Дата и время создания")
    updated_at = models.DateTimeField(auto_now=True, help_text="Дата и время последнего обновления")

    class Meta:
        abstract = True
        ordering = ["-created_at"]

    def __str__(self):
        return f"{self.__class__.__name__} #{self.id}"

    def __repr__(self):
        return f"<{self.__class__.__name__} id={self.id}>"
