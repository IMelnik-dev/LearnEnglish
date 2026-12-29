from sqlalchemy import func, select, update
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncEngine

from src.domain.dtos.word.word import Level, WordDTO
from src.domain.exception.base import DuplicateWord
from src.infrastructure.db.table.word import WordTable


class WordRepository:
    def __init__(self, engine: AsyncEngine):
        self.engine = engine

    async def _one(self, query) -> WordDTO | None:
        async with self.engine.connect() as connection:
            row = (await connection.execute(query)).mappings().one_or_none()
            return WordDTO(**row) if row else None

    async def find(self, word_id: int) -> WordDTO | None:
        return await self._one(
            select(WordTable.id, WordTable.russian, WordTable.english).where(WordTable.id == word_id)
        )

    async def random(self, level: Level, previous: int | None) -> WordDTO | None:
        query = select(WordTable.id, WordTable.russian, WordTable.english).where(WordTable.level == level)
        if previous is not None:
            query = query.order_by(WordTable.id == previous)
        return await self._one(query.order_by(WordTable.learned, func.random()).limit(1))

    async def mark_learned(self, word_id: int) -> None:
        async with self.engine.begin() as connection:
            await connection.execute(
                update(WordTable).where(WordTable.id == word_id, ~WordTable.learned).values(learned=True)
            )

    async def add(self, russian: str, english: str) -> WordDTO:
        query = (
            insert(WordTable).values(russian=russian, english=english)
            .on_conflict_do_nothing(index_elements=[WordTable.russian])
            .returning(WordTable.id)
        )
        async with self.engine.begin() as connection:
            word_id = (await connection.execute(query)).scalar_one_or_none()
            if word_id is None:
                raise DuplicateWord("Такое слово уже есть.")
            return WordDTO(word_id, russian, english)
