from pathlib import Path

from pydantic import BaseModel, PostgresDsn
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

PROJECT_ROOT = Path(__file__).resolve().parents[3]


class RunConfig(BaseModel):
    """Конфигурация для запуска сервера приложения.

    Определяет параметры хоста и порта для запуска FastAPI приложения.
    """

    host: str = "0.0.0.0"
    port: int = 8000


class ApiConfig(BaseModel):
    """Конфигурация API маршрутов.

    Определяет префиксы для различных секций API.
    """

    prefix: str = "/api"
    users_prefix: str = "/users"
    packs_prefix: str = "/packs"
    cards_prefix: str = "/cards"


class DatabaseConfig(BaseModel):
    """Конфигурация подключения к базе данных."""

    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 50
    max_overflow: int = 10

    naming_convention: dict[str, str] = {
        "ix": "ix_%(table_name)s_%(column_0_N_name)s",
        "uq": "uq_%(table_name)s_%(column_0_N_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }


class Settings(BaseSettings):
    """Основные настройки приложения.

    Загружает конфигурацию из переменных окружения и файлов .env.
    Использует pydantic-settings для валидации и парсинга настроек.
    """

    model_config = SettingsConfigDict(
        env_file=(
            PROJECT_ROOT / ".env.template",
            PROJECT_ROOT / ".env",
        ),
        case_sensitive=False,
        env_nested_delimiter="__",
        extra="ignore",
    )
    run: RunConfig = RunConfig()
    api: ApiConfig = ApiConfig()
    db: DatabaseConfig


settings = Settings()
