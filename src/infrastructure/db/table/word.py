from sqlalchemy import Index, String, false
from sqlalchemy.orm import Mapped, mapped_column

from src.infrastructure.db.table.base import BaseTable


class WordTable(BaseTable):
    __tablename__ = "words"
    __table_args__ = (Index("ix_words_level_learned", "level", "learned"),)

    id: Mapped[int] = mapped_column(primary_key=True)
    russian: Mapped[str] = mapped_column(String(64), unique=True)
    english: Mapped[str] = mapped_column(String(64))
    level: Mapped[str] = mapped_column(String(2), server_default="A1")
    learned: Mapped[bool] = mapped_column(server_default=false())
