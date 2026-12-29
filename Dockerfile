FROM python:3.14-slim AS build
WORKDIR /app
RUN pip install --no-cache-dir poetry==2.5.3
COPY poetry.lock pyproject.toml ./
RUN POETRY_VIRTUALENVS_IN_PROJECT=true poetry install --only main --no-root --no-interaction

FROM python:3.14-slim
WORKDIR /app
ENV PATH="/app/.venv/bin:$PATH" PYTHONDONTWRITEBYTECODE=1
COPY --from=build /app/.venv .venv
COPY main.py alembic.ini ./
COPY src ./src
USER nobody
CMD ["sh", "-c", "alembic upgrade head && exec uvicorn main:app --host 0.0.0.0 --port 8017"]
