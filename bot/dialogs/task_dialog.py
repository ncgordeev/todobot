from operator import itemgetter

from aiogram.types import CallbackQuery, Message
from aiogram_dialog import Dialog, DialogManager, Window
from aiogram_dialog.widgets.input import MessageInput
from aiogram_dialog.widgets.kbd import Button, Calendar, Group, Row, Select
from aiogram_dialog.widgets.text import Const, Format
from services.api_client import TodoAPIClient

from .states import TaskCreateStates


async def on_title_input(message: Message, widget, dialog_manager: DialogManager):
    """Пользователь ввёл заголовок задачи."""
    dialog_manager.dialog_data["title"] = message.text
    await dialog_manager.next()


async def on_description_input(message: Message, widget, dialog_manager: DialogManager):
    """Пользователь ввёл описание."""
    dialog_manager.dialog_data["description"] = message.text
    await dialog_manager.next()


async def on_skip_description(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    """Пользователь пропустил описание."""
    dialog_manager.dialog_data["description"] = ""
    await dialog_manager.next()


async def on_priority_selected(callback: CallbackQuery, widget, dialog_manager: DialogManager, item_id: str):
    """Пользователь выбрал приоритет."""
    priorities = {"1": "Низкий", "2": "Средний", "3": "Высокий", "4": "Срочный"}
    dialog_manager.dialog_data["priority"] = int(item_id)
    dialog_manager.dialog_data["priority_display"] = priorities[item_id]
    await dialog_manager.next()


async def on_date_selected(callback: CallbackQuery, widget, dialog_manager: DialogManager, selected_date):
    """Пользователь выбрал дату."""
    dialog_manager.dialog_data["due_date"] = selected_date.isoformat()
    dialog_manager.dialog_data["due_date_display"] = selected_date.strftime("%d.%m.%Y")
    await dialog_manager.next()


async def on_skip_date(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    """Пользователь пропустил выбор даты."""
    dialog_manager.dialog_data["due_date"] = None
    dialog_manager.dialog_data["due_date_display"] = "Без срока"
    await dialog_manager.next()


async def on_confirm(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    """Подтверждение создания задачи."""
    data = dialog_manager.dialog_data
    api_client: TodoAPIClient = dialog_manager.middleware_data["api_client"]

    task_data = {
        "title": data["title"],
        "description": data.get("description", ""),
        "priority": data["priority"],
    }

    if data.get("due_date"):
        task_data["due_date"] = data["due_date"] + "T00:00:00"

    task = await api_client.create_task(task_data)
    await callback.message.answer(f"✅ Задача создана!\n\n" f"📝 {task['title']}\n" f"🆔 ID: {task['id']}")
    await dialog_manager.done()


async def on_cancel(callback: CallbackQuery, button: Button, dialog_manager: DialogManager):
    """Отмена создания задачи."""
    await callback.message.answer("❌ Создание задачи отменено.")
    await dialog_manager.done()


async def confirm_getter(dialog_manager: DialogManager, **kwargs):
    """Передаёт данные задачи."""
    data = dialog_manager.dialog_data
    return {
        "title": data.get("title", ""),
        "description": data.get("description", "") or "Нет",
        "priority_display": data.get("priority_display", ""),
        "due_date_display": data.get("due_date_display", "Без срока"),
    }


task_create_dialog = Dialog(
    Window(
        Const("📝 <b>Создание задачи</b>\n\nВведите заголовок:"),
        MessageInput(on_title_input),
        Button(Const("❌ Отмена"), id="cancel_1", on_click=on_cancel),
        state=TaskCreateStates.waiting_title,
    ),
    Window(
        Const("📄 Введите описание (или нажмите Пропустить):"),
        MessageInput(on_description_input),
        Row(
            Button(Const("⏭ Пропустить"), id="skip_desc", on_click=on_skip_description),
            Button(Const("❌ Отмена"), id="cancel_2", on_click=on_cancel),
        ),
        state=TaskCreateStates.waiting_description,
    ),
    Window(
        Const("🎯 Выберите приоритет:"),
        Group(
            Select(
                Format("{item[1]}"),
                id="priority_select",
                items=[
                    ("1", "🟢 Низкий"),
                    ("2", "🟡 Средний"),
                    ("3", "🟠 Высокий"),
                    ("4", "🔴 Срочный"),
                ],
                item_id_getter=itemgetter(0),
                on_click=on_priority_selected,
            ),
            width=2,
        ),
        Button(Const("❌ Отмена"), id="cancel_3", on_click=on_cancel),
        state=TaskCreateStates.waiting_priority,
    ),
    Window(
        Const("📅 Выберите дату дедлайна:"),
        Calendar(id="calendar", on_click=on_date_selected),
        Button(Const("⏭ Без срока"), id="skip_date", on_click=on_skip_date),
        Button(Const("❌ Отмена"), id="cancel_4", on_click=on_cancel),
        state=TaskCreateStates.waiting_due_date,
    ),
    Window(
        Format(
            "✅ <b>Подтвердите создание задачи:</b>\n\n"
            "📝 Заголовок: {title}\n"
            "📄 Описание: {description}\n"
            "🎯 Приоритет: {priority_display}\n"
            "📅 Срок: {due_date_display}"
        ),
        Row(
            Button(Const("✅ Создать"), id="confirm", on_click=on_confirm),
            Button(Const("❌ Отмена"), id="cancel_5", on_click=on_cancel),
        ),
        getter=confirm_getter,
        state=TaskCreateStates.confirm,
    ),
)
