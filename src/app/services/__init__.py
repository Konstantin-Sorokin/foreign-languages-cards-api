from typing import Annotated

from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from app.services.card import CardService
from app.services.pack import PackService
from app.services.progress import ProgressService
from app.services.user import UserService
from app.utils import db_helper


def get_card_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> CardService:
    """Зависимость для получения сервиса работы с карточками.

    Создает и возвращает экземпляр CardService с использованием сессии базы данных,
    полученной через зависимость FastAPI. Используется для внедрения зависимости
    в endpoint'ы и контроллеры.

    Args:
        session: Асинхронная сессия базы данных (внедряется через Depends).

    Returns:
        CardService: Экземпляр сервиса для работы с карточками.
    """
    return CardService(session=session)


def get_progress_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> ProgressService:
    """Зависимость для получения сервиса работы с прогрессом.

    Создает и возвращает экземпляр ProgressService с использованием сессии базы данных,
    полученной через зависимость FastAPI. Используется для внедрения зависимости
    в endpoint'ы и контроллеры.

    Args:
        session: Асинхронная сессия базы данных (внедряется через Depends).

    Returns:
        ProgressService: Экземпляр сервиса для работы с прогрессом изучения.
    """
    return ProgressService(session=session)


def get_pack_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> PackService:
    """Зависимость для получения сервиса работы с упаковками.

    Создает и возвращает экземпляр PackService с использованием сессии базы данных,
    полученной через зависимость FastAPI. Используется для внедрения зависимости
    в endpoint'ы и контроллеры.

    Args:
        session: Асинхронная сессия базы данных (внедряется через Depends).

    Returns:
        PackService: Экземпляр сервиса для работы с упаковками карточек.
    """
    return PackService(session=session)


def get_user_service(
    session: Annotated[AsyncSession, Depends(db_helper.session_getter)],
) -> UserService:
    """Зависимость для получения сервиса работы с пользователями.

    Создает и возвращает экземпляр UserService с использованием сессии базы данных,
    полученной через зависимость FastAPI. Используется для внедрения зависимости
    в endpoint'ы и контроллеры.

    Args:
        session: Асинхронная сессия базы данных (внедряется через Depends).

    Returns:
        UserService: Экземпляр сервиса для работы с пользователями.
    """
    return UserService(session=session)
