from fastapi import APIRouter

from app.core.config import settings
from app.routers.cards import router as card_router
from app.routers.learning import router as learning_router
from app.routers.packs import router as pack_router
from app.routers.users import router as user_router

router = APIRouter(prefix=settings.api.prefix)

router.include_router(card_router)
router.include_router(learning_router)
router.include_router(pack_router)
router.include_router(user_router)
