import asyncio

from alembic import context
from sqlalchemy import Connection
from sqlalchemy.ext.asyncio import create_async_engine

from src.bootstrap.settings.base import Settings
from src.infrastructure.db.table.word import WordTable


def migrate(connection: Connection) -> None:
    context.configure(connection=connection, target_metadata=WordTable.metadata)
    with context.begin_transaction():
        context.run_migrations()


async def run() -> None:
    engine = create_async_engine(Settings().database_url)
    try:
        async with engine.connect() as connection:
            await connection.run_sync(migrate)
    finally:
        await engine.dispose()


asyncio.run(run())
