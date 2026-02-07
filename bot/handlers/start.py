from aiogram import Router
from aiogram.filters import Command, CommandStart
from aiogram_dialog import DialogManager, StartMode
from dialogs.states import TaskCreateStates
from services.api_client import TodoAPIClient

router = Router()


@router.message(CommandStart())
async def cmd_start(message, api_client: TodoAPIClient):
    """Обработчик команды /start."""
    await message.answer(
        f"👋 Привет, {message.from_user.first_name}!\n\n"
        "Я помогу управлять твоими задачами.\n\n"
        "📋 /tasks — список задач\n"
        "➕ /new — создать задачу\n"
        "🏷 /categories — категории"
    )


@router.message(Command("new"))
async def cmd_new_task(message, dialog_manager: DialogManager):
    """Запуск диалога создания задачи."""
    await dialog_manager.start(
        TaskCreateStates.waiting_title,
        mode=StartMode.RESET_STACK,
    )
