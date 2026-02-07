from rest_framework import status
from rest_framework.authtoken.models import Token
from rest_framework.decorators import api_view, permission_classes
from rest_framework.permissions import AllowAny
from rest_framework.response import Response

from .models import User
from .serializers import RegisterSerializer, UserSerializer


@api_view(["POST"])
@permission_classes([AllowAny])
def register(request):
    """
    Регистрация пользователя через Telegram.
    """

    serializer = RegisterSerializer(data=request.data)
    serializer.is_valid(raise_exception=True)

    user, created = User.objects.get_or_create(
        telegram_id=serializer.validated_data["telegram_id"],
        defaults={
            "username": serializer.validated_data["username"],
            "telegram_username": serializer.validated_data.get("telegram_username", ""),
        },
    )

    if not created:
        user.telegram_username = serializer.validated_data.get("telegram_username", user.telegram_username)
        user.save()

    token, _ = Token.objects.get_or_create(user=user)

    return Response(
        {
            "token": token.key,
            "user": UserSerializer(user).data,
            "created": created,
        },
        status=status.HTTP_200_OK,
    )
