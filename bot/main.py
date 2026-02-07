import asyncio
import logging

from aiogram import Bot, Dispatcher
from aiogram.client.default import DefaultBotProperties
from aiogram.enums import ParseMode
from aiogram_dialog import setup_dialogs
from dialogs.task_dialog import task_create_dialog
from handlers.start import router as start_router
from handlers.tasks import router as tasks_router
from middlewares.user_registration import UserRegistrationMiddleware

from config import settings

logging.basicConfig(level=getattr(logging, settings.LOG_LEVEL))


async def main():
    bot = Bot(
        token=settings.TELEGRAM_BOT_TOKEN,
        default=DefaultBotProperties(parse_mode=ParseMode.HTML),
    )
    dp = Dispatcher()

    middleware = UserRegistrationMiddleware(api_base_url=settings.DJANGO_API_URL)
    dp.message.middleware(middleware)
    dp.callback_query.middleware(middleware)

    dp.include_router(start_router)
    dp.include_router(tasks_router)

    dp.include_router(task_create_dialog)
    setup_dialogs(dp)

    await dp.start_polling(bot)


if __name__ == "__main__":
    asyncio.run(main())
