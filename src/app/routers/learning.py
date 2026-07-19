from fastapi import APIRouter, status

from app.core.config import settings
from app.dependencies import IrregularVerbServiceDep, LearningServiceDep
from app.models import IrregularVerbGroup
from app.schemas.irregular_verb import IrregularVerbRead
from app.schemas.progress import ProgressUpdateRequest
from app.schemas.translation_card import TranslationCardRead

router = APIRouter(
    tags=["Learning"],
    prefix=settings.api.learning_prefix,
)


@router.get(
    "/{user_id}/due",
    response_model=list[TranslationCardRead],
    status_code=status.HTTP_200_OK,
)
async def get_due_cards(
    user_id: int,
    learning_service: LearningServiceDep,
) -> list[TranslationCardRead]:
    return await learning_service.get_due_cards(user_id)


@router.patch(
    "/cards/{card_id}",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def update_progress(
    card_id: int,
    data: ProgressUpdateRequest,
    learning_service: LearningServiceDep,
):
    await learning_service.update_progress(card_id=card_id, data=data)


@router.get(
    "/irregular-verbs",
    response_model=list[IrregularVerbRead],
    status_code=status.HTTP_200_OK,
)
async def get_iv_by_group(
    group: IrregularVerbGroup,
    irregular_verb_service: IrregularVerbServiceDep,
) -> list[IrregularVerbRead]:
    return await irregular_verb_service.get_by_group(group)


@router.get(
    "/irregular-verbs/random",
    response_model=list[IrregularVerbRead],
    status_code=status.HTTP_200_OK,
)
async def get_random_iv(
    irregular_verb_service: IrregularVerbServiceDep,
) -> list[IrregularVerbRead]:
    return await irregular_verb_service.get_random()
