import httpx


class TodoAPIClient:
    """
    HTTP-клиент для Django REST API.
    """

    def __init__(self, base_url: str):
        self.base_url = base_url
        self.token = None

    def _headers(self):
        """Заголовки с токеном авторизации."""
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Token {self.token}"
        return headers

    async def register_user(self, telegram_id: int, username: str, telegram_username: str = "") -> dict:
        """
        Регистрация пользователя.
        Вызывается при первом сообщении от пользователя.
        """
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/api/users/register/",
                json={
                    "telegram_id": telegram_id,
                    "username": username,
                    "telegram_username": telegram_username,
                },
            )
            response.raise_for_status()
            data = response.json()
            self.token = data["token"]
            return data

    async def get_tasks(self, **filters) -> list:
        """Получить список задач текущего пользователя."""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/api/tasks/",
                headers=self._headers(),
                params=filters,
            )
            response.raise_for_status()
            return response.json()

    async def create_task(self, task_data: dict) -> dict:
        """Создать новую задачу."""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/api/tasks/",
                headers=self._headers(),
                json=task_data,
            )
            response.raise_for_status()
            return response.json()

    async def get_categories(self) -> list:
        """Получить список всех категорий."""
        async with httpx.AsyncClient() as client:
            response = await client.get(
                f"{self.base_url}/api/categories/",
                headers=self._headers(),
            )
            response.raise_for_status()
            return response.json()

    async def mark_task_done(self, task_id: int) -> dict:
        """Отметить задачу как выполненную."""
        async with httpx.AsyncClient() as client:
            response = await client.post(
                f"{self.base_url}/api/tasks/{task_id}/mark_done/",
                headers=self._headers(),
            )
            response.raise_for_status()
            return response.json()
