from pathlib import Path

from pydantic import AmqpDsn, BaseModel, PostgresDsn
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

BASE_DIR = Path(__file__).resolve().parent.parent.parent


class RunConfig(BaseModel):
    """Конфигурация для запуска сервера приложения.

    Определяет параметры хоста и порта для запуска FastAPI приложения.
    """

    host: str = "0.0.0.0"
    port: int = 8000
    reload: bool = False


class ApiConfig(BaseModel):
    """Конфигурация API маршрутов.

    Определяет префиксы для различных секций API.
    """

    prefix: str = "/api"

    learning_prefix: str = "/learning"
    users_prefix: str = "/users"
    packs_prefix: str = "/packs"
    cards_prefix: str = "/cards"


class DatabaseConfig(BaseModel):
    """Конфигурация подключения к базе данных."""

    url: PostgresDsn
    echo: bool = False
    echo_pool: bool = False
    pool_size: int = 5
    max_overflow: int = 10

    naming_convention: dict[str, str] = {
        "ix": "ix_%(table_name)s_%(column_0_N_name)s",
        "uq": "uq_%(table_name)s_%(column_0_N_name)s",
        "ck": "ck_%(table_name)s_%(constraint_name)s",
        "fk": "fk_%(table_name)s_%(column_0_name)s_%(referred_table_name)s",
        "pk": "pk_%(table_name)s",
    }


class IrregularVerbConfig(BaseModel):
    """Конфигурация для неправильных глаголов."""

    limit_by_group: int = 15


class RabbitConfig(BaseModel):
    url: AmqpDsn


class Settings(BaseSettings):
    """Основные настройки приложения.

    Загружает конфигурацию из переменных окружения и файлов .env.
    Использует pydantic-settings для валидации и парсинга настроек.
    """

    model_config = SettingsConfigDict(
        env_file=BASE_DIR / ".env",
        case_sensitive=False,
        env_nested_delimiter="__",
        extra="ignore",
    )
    run: RunConfig = RunConfig()
    api: ApiConfig = ApiConfig()
    iv: IrregularVerbConfig = IrregularVerbConfig()
    rabbit: RabbitConfig
    db: DatabaseConfig


settings = Settings()
