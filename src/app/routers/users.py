from fastapi import APIRouter, status

from app.core import settings
from app.dependencies import UserServiceDep
from app.schemas.user import UserCreate, UserRead

router = APIRouter(
    tags=["Users"],
    prefix=settings.api.users_prefix,
)


@router.post(
    "/",
    response_model=UserRead,
    status_code=status.HTTP_200_OK,
)
async def get_or_create_user(
    data: UserCreate,
    user_service: UserServiceDep,
) -> UserRead:

    return await user_service.get_or_create_user_by_telegram(data=data)
