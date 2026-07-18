FROM python:3.13-slim

WORKDIR /app

COPY --from=ghcr.io/astral-sh/uv:latest /uv /uvx /bin/

COPY pyproject.toml uv.lock ./

RUN uv sync --frozen --no-dev

COPY . .

RUN groupadd -r appuser && \
    useradd -m -r -g appuser appuser && \
    chown -R appuser:appuser /app

USER appuser

ENV PYTHONPATH=/app/src \
    PATH="/app/.venv/bin:$PATH"

CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]