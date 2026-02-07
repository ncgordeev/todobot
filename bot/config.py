from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    TELEGRAM_BOT_TOKEN: str = ""
    DJANGO_API_URL: str = "http://localhost:8000"
    LOG_LEVEL: str = "WARNING"

    class Config:
        env_file = ".env"


settings = Settings()
