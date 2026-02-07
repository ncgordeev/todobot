from rest_framework import serializers

from .models import User


class UserSerializer(serializers.ModelSerializer):
    """Сериализатор для отображения информации о пользователе."""

    class Meta:
        model = User
        fields = ["id", "username", "telegram_id", "telegram_username", "timezone"]
        read_only_fields = ["id"]


class RegisterSerializer(serializers.Serializer):
    """
    Сериализатор для регистрации через Telegram.
    """

    telegram_id = serializers.IntegerField()
    username = serializers.CharField(max_length=150)
    telegram_username = serializers.CharField(max_length=255, required=False, default="")
