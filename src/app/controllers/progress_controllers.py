from typing import Annotated

from fastapi import Depends, HTTPException, Path, status

from app.schemas.card import TranslationCardCreate
from app.services import (
    CardService,
    ProgressService,
    get_card_service,
    get_progress_service,
)


async def create_progress(
    user_id: Annotated[int, Path()],
    card_service: Annotated[CardService, Depends(get_card_service)],
    progress_service: Annotated[ProgressService, Depends(get_progress_service)],
    request: TranslationCardCreate,
) -> int:
    """Создать запись о прогрессе для пользователя и карточки.

    Контроллер создает или получает существующую карточку на основе переданных данных,
    а затем создает запись о прогрессе, связывающую пользователя с этой карточкой.
    Все операции выполняются в рамках одной транзакции базы данных для обеспечения
    целостности данных.

    Args:
        user_id: Уникальный идентификатор пользователя (целое число).
        card_service: Сервис для работы с карточками (внедряется через зависимость).
        progress_service: Сервис для работы с прогрессом (внедряется через зависимость).
        request: Объект TranslationCardCreate, содержащий данные
        для создания/получения карточки.

    Returns:
        int: Уникальный идентификатор созданной или полученной карточки.
    """
    session = card_service.session

    try:
        async with session.begin():
            card = await card_service.get_or_create_card(request)
            await progress_service.create_progress(user_id, card.id)
        return card.id

    except Exception as err:
        raise HTTPException(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            detail="Не удалось сохранить данные. Попробуйте позже.",
        ) from err
