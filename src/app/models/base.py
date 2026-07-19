from sqlalchemy import MetaData
from sqlalchemy.orm import DeclarativeBase, declared_attr

from app.utils.case_converter import camel_case_to_snake_case
from app.utils.naming import NAMING_CONVENTION


class Base(DeclarativeBase):
    """Базовый класс для всех моделей базы данных.

    Определяет общую конфигурацию для всех ORM-моделей приложения:
    - Абстрактный базовый класс (не создает собственную таблицу)
    - Настраивает именование таблиц и ограничений через MetaData
    - Автоматически генерирует имена таблиц на основе имени класса
    """

    __abstract__ = True

    metadata = MetaData(
        naming_convention=NAMING_CONVENTION,
    )

    @declared_attr.directive
    def __tablename__(cls) -> str:
        """Автоматически генерирует имя таблицы на основе имени класса.

        Преобразует имя класса из CamelCase в snake_case и добавляет 's' в конце,
        если имя не заканчивается на 's'.
        """
        name = camel_case_to_snake_case(cls.__name__)
        return name if name.endswith("s") else f"{name}s"
