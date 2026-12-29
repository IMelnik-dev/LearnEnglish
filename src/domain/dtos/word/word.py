from dataclasses import dataclass
from typing import Literal

Level = Literal["A1", "A2", "B1", "B2", "C1", "C2"]

@dataclass(frozen=True)
class FeedbackDTO:
    status: Literal["correct", "typo", "wrong"]
    message: str


@dataclass(frozen=True)
class WordDTO:
    id: int
    russian: str
    english: str
