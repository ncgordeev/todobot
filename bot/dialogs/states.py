from aiogram.fsm.state import State, StatesGroup


class TaskCreateStates(StatesGroup):
    """Состояния диалога создания задачи."""

    waiting_title = State()
    waiting_description = State()
    waiting_priority = State()
    waiting_due_date = State()
    confirm = State()
