from dataclasses import dataclass
from typing import Literal

Level = Literal["A1", "A2", "B1", "B2", "C1", "C2"]

@dataclass(frozen=True)
class FeedbackDTO:
    status: Literal["correct", "typo", "wrong"]
    message: str


@dataclass(frozen=True)
class WordFeedbackDTO(FeedbackDTO):
    ipa: str | None


@dataclass(frozen=True)
class WordDTO:
    id: int
    russian: str
    english: str
    ipa: str | None = None


@dataclass(frozen=True)
class StatsDTO:
    total: int
    correct: int


@dataclass(frozen=True)
class WordStatsDTO(StatsDTO):
    solved: int
