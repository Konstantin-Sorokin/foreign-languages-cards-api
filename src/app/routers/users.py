from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.controllers.progress_controllers import create_progress
from app.schemas.card import TranslationCardRead
from app.schemas.progress import ProgressUpdate
from app.schemas.user import UserCreate, UserResponse
from app.services import (
    ProgressService,
    UserService,
    get_progress_service,
    get_user_service,
)
from app.utils import settings

router = APIRouter(
    tags=["Users"],
    prefix=settings.api.users_prefix,
)


@router.post(
    "/",
    response_model=UserResponse,
    status_code=status.HTTP_200_OK,
)
async def get_or_create_user(
        request: UserCreate,
        user_service: Annotated[UserService, Depends(get_user_service)],
):
    """Получить существующего пользователя или создать нового.

    endpoint использует Telegram ID для идентификации пользователя. Если пользователь
    с таким ID уже существует, возвращаются его данные.
    Если нет - создается новый пользователь.

    Args:
        request: Объект UserCreate, содержащий:
            - telegram_id: Уникальный идентификатор пользователя в Telegram (целое число)

    Returns:
        UserResponse: Данные пользователя, включая ID, telegram_id и дату регистрации.

    Raises:
        HTTPException: Может быть выброшено при проблемах с сервисом или валидацией.
    """
    return await user_service.get_or_create_user(telegram_id=request.telegram_id)


@router.post("/{user_id}/progress/", status_code=status.HTTP_201_CREATED)
async def create_progress_for_user(
        user_id: Annotated[int, Path()],
        card_id: Annotated[int, Depends(create_progress)],
) -> int:
    """Создать запись о прогрессе для пользователя по указанной карточке.

    Создает новую запись прогресса, связывающую пользователя с карточкой.
    Изначальный прогресс устанавливается в значение по умолчанию (обычно 0).

    Args:
        user_id: Уникальный идентификатор пользователя (целое число).
        card_id: Уникальный идентификатор карточки (целое число),
        получается через зависимость.

    Returns:
        int: ID созданной карточки, для которой был записан прогресс.

    Raises:
        HTTPException: 404 - если пользователь или карточка не найдены.
            Может быть выброшено при проблемах с сервисом или зависимостями.
    """
    return card_id


@router.get(
    "/{user_id}/progress/",
    response_model=list[TranslationCardRead],
    status_code=status.HTTP_200_OK,
)
async def get_all_need_progress_for_user(
        user_id: Annotated[int, Path()],
        progress_service: Annotated[ProgressService, Depends(get_progress_service)],
):
    """Получить все карточки, требующие повторения для пользователя.

    Возвращает список карточек, которые пользователь должен повторить на основе
    его текущего прогресса и интервалов повторения. Карточки отбираются по критерию
    необходимости повторения (например, истекло время интервала).

    Args:
        user_id: Уникальный идентификатор пользователя (целое число).

    Returns:
        list[TranslationCardRead]: Список карточек, требующих повторения.
            Каждая карточка содержит необходимую информацию для изучения.

    Raises:
        HTTPException: 404 - если пользователь не найден.
            Может быть выброшено при проблемах с сервисом.
    """
    return await progress_service.get_all_need_card_by_progress(user_id)


@router.patch("/{user_id}/card/{card_id}/progress/", status_code=status.HTTP_200_OK)
async def update_progress_card_for_user(
        user_id: Annotated[int, Path(description="ID пользователя")],
        card_id: Annotated[int, Path(description="ID карточки")],
        request: ProgressUpdate,
        progress_service: Annotated[ProgressService, Depends(get_progress_service)],
):
    """Обновить прогресс пользователя по конкретной карточке.

    Обновляет статистику прогресса для указанной карточки пользователя на основе
    результата ответа (успешно/неуспешно). На основе этого результата пересчитываются
    интервалы повторения для карточки.

    Args:
        user_id: Уникальный идентификатор пользователя (целое число).
        card_id: Уникальный идентификатор карточки (целое число).
        request: Объект ProgressUpdate, содержащий:
            - success: Булево значение, указывающее, был ли ответ правильным (True) или
            нет (False)

    Returns:
        Результат обновления прогресса (зависит от реализации сервиса).

    Raises:
        HTTPException: 404 - если пользователь или карточка не найдены.
            Может быть выброшено при проблемах с сервисом или валидацией данных.
    """
    return await progress_service.update_progress(
        user_id=user_id,
        card_id=card_id,
        success=request.success,
    )
