from typing import Annotated

from fastapi import APIRouter, Depends, Path, status

from app.controllers.packs_controllers import get_cards
from app.models import IrregularVerbCard
from app.schemas.card import (
    IrregularVerbCardRead,
)
from app.schemas.pack import PackCreate, PackRead
from app.services import PackService, get_pack_service
from app.utils import settings

router = APIRouter(
    tags=["Packs"],
    prefix=settings.api.packs_prefix,
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
    response_model=PackRead,
)
async def create_pack(
    request: PackCreate,
    pack_service: Annotated[PackService, Depends(get_pack_service)],
):
    """Создать новую упаковку карточек.

    Args:
        request: Объект PackCreate, содержащий данные для создания упаковки:
            - name: Название упаковки
            - description: Описание упаковки (опционально)
            - card_type: Тип карточек в упаковке

    Returns:
        PackRead: Созданная упаковка с присвоенным ID и всеми полями.

    Raises:
        HTTPException: Может быть выброшено при ошибках валидации или проблемах
        с сервисом.
    """
    return await pack_service.create_pack(
        name=request.name,
        description=request.description,
        card_type=request.card_type,
    )


@router.get(
    "/",
    status_code=status.HTTP_200_OK,
    response_model=list[PackRead],
)
async def get_all_packs(
    pack_service: Annotated[PackService, Depends(get_pack_service)],
):
    """Получить список всех упаковок карточек.

    Возвращает все упаковки, существующие в системе, независимо от их типа.

    Returns:
        list[PackRead]: Список всех упаковок с их полями (ID, название, описание, тип).

    Raises:
        HTTPException: Может быть выброшено при проблемах с сервисом.
    """
    return await pack_service.get_all_packs()


@router.get(
    "/{pack_id}/cards/",
    status_code=status.HTTP_200_OK,
    response_model=list[
        IrregularVerbCardRead
    ],  # В дальнейшем добавить другие типы карт
)
async def get_cards_by_pack(
    pack_id: Annotated[int, Path()],
    cards: Annotated[list[IrregularVerbCard], Depends(get_cards)],
):
    """Получить все карточки из указанной упаковки.

    Возвращает карточки определенной упаковки. В текущей реализации поддерживаются
    только карточки с неправильными глаголами (IrregularVerbCard). В будущем планируется
    поддержка других типов карточек.

    Args:
        pack_id: Уникальный идентификатор упаковки (целое число).

    Returns:
        list[IrregularVerbCardRead]: Список карточек из указанной упаковки.
            Каждая карточка содержит все необходимые поля для отображения.

    Raises:
        HTTPException: 404 - если упаковка с указанным ID не существует.
            Может быть выброшено при проблемах с сервисом или зависимостями.
    """
    return cards
