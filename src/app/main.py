import uvicorn

from app.core import configure_logging, settings
from app.create_app import create_app

configure_logging()

app = create_app()

if __name__ == "__main__":
    uvicorn.run(
        "main:app",
        host=settings.run.host,
        port=settings.run.port,
        reload=settings.run.reload,
    )
