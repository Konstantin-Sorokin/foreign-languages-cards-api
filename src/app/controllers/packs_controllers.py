from typing import Annotated

from fastapi import Depends, HTTPException, Path

from app.models import IrregularVerbCard
from app.services import (
    CardService,
    PackService,
    get_card_service,
    get_pack_service,
)
from app.utils.card_types import CardType


async def get_cards(
    pack_id: Annotated[int, Path()],
    card_service: Annotated[CardService, Depends(get_card_service)],
    pack_service: Annotated[PackService, Depends(get_pack_service)],
) -> list[IrregularVerbCard]:
    """Получить список карточек для указанной упаковки.

    Контроллер проверяет существование упаковки и её тип, затем возвращает
    соответствующие карточки. В текущей реализации поддерживаются только
    карточки с неправильными глаголами (IrregularVerbCard).

    Args:
        pack_id: Уникальный идентификатор упаковки (целое число).
        card_service: Сервис для работы с карточками (внедряется через зависимость).
        pack_service: Сервис для работы с упаковками (внедряется через зависимость).

    Returns:
        list[IrregularVerbCard]: Список карточек неправильных глаголов
        из указанной упаковки.
    """
    pack = await pack_service.get_pack_by_id(pack_id=pack_id)

    if pack is None:
        raise HTTPException(status_code=404, detail="Пак не найден")

    match pack.card_type:
        case CardType.IRREGULAR_VERB:
            return await card_service.get_irregular_verb_cards_by_pack_id(
                pack_id=pack_id
            )
        case _:
            raise HTTPException(
                status_code=400, detail=f"Не поддерживаемый тип карт: {pack.card_type}"
            )
