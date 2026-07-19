from fastapi import APIRouter, status

from app.core.db_helper import settings
from app.dependencies import TranslationCardServiceDep
from app.schemas.translation_card import TranslationCardCreate

router = APIRouter(
    tags=["Cards"],
    prefix=settings.api.cards_prefix,
)


@router.post(
    "/",
    status_code=status.HTTP_201_CREATED,
)
async def create_translation_card(
    user_id: int,
    data: TranslationCardCreate,
    card_service: TranslationCardServiceDep,
) -> None:

    return await card_service.add_card(user_id=user_id, data=data)
