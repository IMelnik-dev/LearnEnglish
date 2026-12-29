import asyncio
import logging
from collections import defaultdict
from pathlib import Path
from random import sample

from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncEngine

from src.infrastructure.db.table.word import WordTable


class Vocabulary:
    def __init__(self, engine: AsyncEngine):
        self.engine = engine
        self.ipa = dict(
            line.split("\t") for line in Path(__file__).with_name("ipa.tsv").read_text(encoding="utf-8").splitlines()
        )
        self.meanings = {}
        for line in Path(__file__).with_name("meanings.tsv").read_text(encoding="utf-8").splitlines():
            english, russian, prompt = line.split("\t")
            self.meanings[english, russian] = prompt
        self.catalog = defaultdict(list)
        for line in Path(__file__).with_name("catalog.tsv").read_text(encoding="utf-8").splitlines():
            level, ru, en = line.split("\t")
            self.catalog[level].append((ru, en))

    async def refill(self) -> None:
        async with self.engine.begin() as connection:
            await connection.execute(select(func.pg_advisory_xact_lock(func.hashtext("words.refill"))))
            counts = await connection.execute(
                select(WordTable.level, func.count()).where(~WordTable.learned).group_by(WordTable.level)
            )
            remaining = dict(counts.all())
            levels = [level for level in self.catalog if remaining.get(level, 0) < 50]
            if not levels:
                return
            rows = await connection.execute(select(WordTable.russian, WordTable.english))
            used = {value for row in rows for value in row}
            batch = []
            for level in levels:
                available = [(ru, en) for ru, en in self.catalog[level] if ru not in used and en not in used]
                for ru, en in sample(available, min(100, len(available))):
                    batch.append({"level": level, "russian": ru, "english": en})
            if batch:
                await connection.execute(insert(WordTable).values(batch).on_conflict_do_nothing())

    async def run(self) -> None:
        while True:
            await asyncio.sleep(60)
            try:
                await self.refill()
            except Exception:
                logging.exception("Не удалось пополнить словарь")
