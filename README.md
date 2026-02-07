# ToDo Bot — Telegram бот для управления задачами
Тестовое задание по созданию ТГ бота с бекендом на Django.

## Возможности
- Создание задач через диалоговый интерфейс с inline-календарём
- Просмотр списка задач с датой создания, приоритетом и категориями
- Категоризация задач
- Уведомления о наступлении срока задачи (Celery + Telegram Bot API)
- REST API для полного CRUD задач и категорий
- Django Admin для управления данными
- Авто-регистрация пользователей при первом обращении к боту

## Установка и запуск

### Требования
- Docker и Docker Compose
- Telegram Bot Token (получить у [@BotFather](https://t.me/BotFather))

### Шаги
1. Клонировать репозиторий:

    ```bash
    git clone git@github.com:ncgordeev/todobot.git
    cd todobot

2. Создать файл .env в корне проекта:
    SECRET_KEY='your-secret-key'
    DEBUG=True
    ALLOWED_HOSTS=localhost,127.0.0.1,backend

    POSTGRES_DB=todobot
    POSTGRES_USER=todobot_user
    POSTGRES_PASSWORD=your-password

    TELEGRAM_BOT_TOKEN=your-bot-token

    CELERY_BROKER_URL=redis://redis:6379/0
    CELERY_RESULT_BACKEND=redis://redis:6379/0

    LOG_LEVEL=WARNING

3. Запустить все сервисы:

    docker compose up --build -d

4. Создать суперпользователя для Django Admin:
    docker compose exec backend uv run python manage.py createsuperuser

### Доступ к сервисам
    Django Admin  http://localhost:8000/admin/
    REST API      http://localhost:8000/api/
    Telegram Bot  через Telegram по имени бота

### Команды бота
    /start       Приветствие и авто-регистрация
    /new         Создание задачи (диалог с календарём)
    /tasks       Список задач
    /categories  Список категорий

### Настройки
- TIME_ZONE: America/Adak (Django и Celery)
- Уведомления: Celery Beat проверяет просроченные задачи каждую минуту
- Логирование: WARNING и выше (минимальное)
