from typing import Annotated

from fastapi import Depends

from app.dependencies.uow import UOW_Dep
from app.services import (
    IrregularVerbService,
    LearningService,
    PackService,
    TranslationCardService,
    UserService,
)


async def get_irregular_verb_service(
    uow: UOW_Dep,
) -> IrregularVerbService:
    return IrregularVerbService(uow=uow)


async def get_learning_service(
    uow: UOW_Dep,
) -> LearningService:
    return LearningService(uow=uow)


async def get_pack_service(
    uow: UOW_Dep,
) -> PackService:
    return PackService(uow=uow)


async def get_translation_card_service(
    uow: UOW_Dep,
) -> TranslationCardService:
    return TranslationCardService(uow=uow)


async def get_user_service(
    uow: UOW_Dep,
) -> UserService:
    return UserService(uow=uow)


IrregularVerbServiceDep = Annotated[
    IrregularVerbService, Depends(get_irregular_verb_service)
]
LearningServiceDep = Annotated[LearningService, Depends(get_learning_service)]
PackServiceDep = Annotated[PackService, Depends(get_pack_service)]
TranslationCardServiceDep = Annotated[
    TranslationCardService, Depends(get_translation_card_service)
]
UserServiceDep = Annotated[UserService, Depends(get_user_service)]
