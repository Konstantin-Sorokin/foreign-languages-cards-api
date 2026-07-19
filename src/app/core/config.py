import logging
from pathlib import Path
from typing import Literal

from pydantic import AmqpDsn, BaseModel, PostgresDsn
from pydantic_settings import (
    BaseSettings,
    SettingsConfigDict,
)

BASE_DIR = Path(__file__).resolve().parents[3]


LOG_DEFAULT_FORMAT = (
    "[%(asctime)s.%(msecs)03d] %(module)10s:%(lineno)-3d %(levelname)-7s - %(message)s"
)


class LoggingConfig(BaseModel):
    log_level: Literal[
        "debug",
        "info",
        "warning",
        "error",
        "critical",
    ] = "info"
    log_format: str = LOG_DEFAULT_FORMAT
    date_format: str = "%Y-%m-%d %H:%M:%S"

    @property
    def log_level_value(self) -> int:
        return logging.getLevelNamesMapping()[self.log_level.upper()]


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
    logging: LoggingConfig = LoggingConfig()
    rabbit: RabbitConfig
    db: DatabaseConfig


settings = Settings()
