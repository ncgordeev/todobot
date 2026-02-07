from aiogram import Router
from aiogram.filters import Command
from services.api_client import TodoAPIClient

router = Router()


@router.message(Command("tasks"))
async def cmd_tasks(message, api_client: TodoAPIClient):
    """Список задач пользователя."""
    data = await api_client.get_tasks()

    tasks = data.get("results", data) if isinstance(data, dict) else data

    if not tasks:
        await message.answer("📭 У вас пока нет задач.\nСоздайте первую: /new")
        return

    status_emoji = {
        "TODO": "⏳",
        "IN_PROGRESS": "🔄",
        "DONE": "✅",
        "CANCELLED": "❌",
    }
    priority_emoji = {1: "🟢", 2: "🟡", 3: "🟠", 4: "🔴"}

    text = "📋 <b>Ваши задачи:</b>\n\n"

    for task in tasks:
        s_emoji = status_emoji.get(task["status"], "❓")
        p_emoji = priority_emoji.get(task["priority"], "⚪")

        categories = ", ".join(cat["name"] for cat in task.get("categories", []))

        text += f"{s_emoji} <b>{task['title']}</b>\n" f"   {p_emoji} {task.get('priority_display', '')}\n"

        if categories:
            text += f"   🏷 {categories}\n"

        created = task.get("created_at", "")[:16].replace("T", " ")
        text += f"   📅 Создана: {created}\n"

        if task.get("due_date"):
            due = task["due_date"][:16].replace("T", " ")
            text += f"   ⏰ Срок: {due}\n"

        text += "\n"

    await message.answer(text)


@router.message(Command("categories"))
async def cmd_categories(message, api_client: TodoAPIClient):
    """Список категорий."""
    data = await api_client.get_categories()
    categories = data.get("results", data) if isinstance(data, dict) else data

    if not categories:
        await message.answer("🏷 Категорий пока нет.")
        return

    text = "🏷 <b>Категории:</b>\n\n"
    for cat in categories:
        text += f"  • {cat['name']}\n"

    await message.answer(text)
