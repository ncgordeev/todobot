from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject
from services.api_client import TodoAPIClient


class UserRegistrationMiddleware(BaseMiddleware):
    """
    Middleware для автоматической регистрации пользователей.
    """

    def __init__(self, api_base_url: str):
        self.api_base_url = api_base_url
        self.clients: Dict[int, TodoAPIClient] = {}

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        user = data.get("event_from_user")
        if not user:
            return await handler(event, data)

        if user.id not in self.clients:
            client = TodoAPIClient(self.api_base_url)
            await client.register_user(
                telegram_id=user.id,
                username=user.username or f"user_{user.id}",
                telegram_username=f"@{user.username}" if user.username else "",
            )
            self.clients[user.id] = client

        data["api_client"] = self.clients[user.id]
        return await handler(event, data)
