import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.core.db_helper import db_helper
from app.routers import router

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Application started")

    yield

    logger.info("Shutting down")
    await db_helper.dispose()


def create_app() -> FastAPI:
    """Create and configure the FastAPI application."""
    app = FastAPI(
        lifespan=lifespan,
    )

    app.include_router(router)

    @app.get("/health", include_in_schema=False)
    async def health():
        return {"status": "ok"}

    return app
