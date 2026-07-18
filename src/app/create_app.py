import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core import db_helper, settings
from app.routers import router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application started")

    yield

    logger.info("Shutting down")
    await db_helper.dispose()


def create_app() -> FastAPI:
    app = FastAPI(
        lifespan=lifespan,
    )

    app.include_router(router, prefix=settings.api.prefix)

    @app.get("/health", include_in_schema=False)
    async def health():
        return {"status": "ok"}

    return app
