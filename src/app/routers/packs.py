from fastapi import APIRouter, status

from app.core.config import settings
from app.dependencies import PackServiceDep
from app.schemas.pack import AddPackRequest, PackChildrenResponse, PackStatusRead
from app.schemas.translation_card import TranslationCardRead

router = APIRouter(
    tags=["Packs"],
    prefix=settings.api.packs_prefix,
)


@router.get(
    "/",
    response_model=PackChildrenResponse,
    status_code=status.HTTP_200_OK,
)
async def get_root_packs(
    user_id: int,
    pack_service: PackServiceDep,
):
    return await pack_service.open_pack(user_id=user_id)


@router.get(
    "/{pack_id}",
    response_model=PackChildrenResponse | list[PackStatusRead],
    status_code=status.HTTP_200_OK,
)
async def open_pack(
    pack_id: int,
    user_id: int,
    pack_service: PackServiceDep,
):
    return await pack_service.open_pack(
        user_id=user_id,
        pack_id=pack_id,
    )


@router.get(
    "/{pack_id}/cards",
    response_model=list[TranslationCardRead],
    status_code=status.HTTP_200_OK,
)
async def get_cards_by_pack(
    pack_id: int,
    pack_service: PackServiceDep,
) -> list[TranslationCardRead]:
    return await pack_service.get_cards_by_pack(pack_id=pack_id)


@router.post(
    "/{pack_id}/add",
    status_code=status.HTTP_204_NO_CONTENT,
)
async def add_pack(
    pack_id: int,
    data: AddPackRequest,
    pack_service: PackServiceDep,
) -> None:
    await pack_service.add_pack(
        pack_id=pack_id,
        data=data,
    )
