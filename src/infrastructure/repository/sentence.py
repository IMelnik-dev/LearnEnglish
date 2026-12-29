from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncEngine

from src.domain.dtos.word.word import Level, StatsDTO
from src.infrastructure.db.table.word import GeneratedSentence, SentenceAttempt
from src.infrastructure.vocabulary.sentences import Sentence


class SentenceRepository:
    def __init__(self, engine: AsyncEngine):
        self.engine = engine

    async def record(self, russian: str, correct: bool) -> None:
        query = insert(SentenceAttempt).values(russian=russian, first_correct=correct)
        async with self.engine.begin() as connection:
            await connection.execute(query.on_conflict_do_nothing())

    async def stats(self) -> StatsDTO:
        first = SentenceAttempt.first_correct
        query = select(func.count(), func.count().filter(first.is_(True))).select_from(SentenceAttempt)
        async with self.engine.connect() as connection:
            return StatsDTO(*(await connection.execute(query)).one())

    async def save(self, level: Level, russian: str, english: str, hint: str) -> None:
        query = insert(GeneratedSentence).values(level=level, russian=russian, english=english, hint=hint)
        async with self.engine.begin() as connection:
            await connection.execute(query.on_conflict_do_nothing(index_elements=["russian"]))

    async def find(self, sentence_id: int) -> Sentence | None:
        query = select(GeneratedSentence).where(GeneratedSentence.id == -sentence_id)
        async with self.engine.connect() as connection:
            row = (await connection.execute(query)).one_or_none()
            return Sentence(-row.id, row.russian, (row.english,), row.hint) if row else None

    async def available(self, level: Level, previous: int | None) -> list[Sentence]:
        table = GeneratedSentence
        query = (
            select(table)
            .outerjoin(SentenceAttempt, table.russian == SentenceAttempt.russian)
            .where(table.level == level, SentenceAttempt.russian.is_(None))
            .order_by(table.id).limit(3)
        )
        if previous is not None and previous < 0:
            query = query.where(table.id != -previous)
        async with self.engine.connect() as connection:
            rows = await connection.execute(query)
            return [Sentence(-row.id, row.russian, (row.english,), row.hint) for row in rows]
