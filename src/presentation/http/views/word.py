from typing import Annotated

from fastapi import APIRouter, Path, Query

from src.domain.dtos.word.word import Level, WordDTO, WordFeedbackDTO, WordStatsDTO
from src.presentation.http.dependencies.word import Service
from src.presentation.http.schemas.word import Answer, Attempt, NewWord, Question, WordAnswer

router = APIRouter(prefix="/words", tags=["Слова"])
WordId = Annotated[int, Path(gt=0, le=2147483647)]


@router.get("/random")
async def random_word(
    words: Service,
    level: Level = "A1",
    previous: Annotated[int | None, Query(gt=0, le=2147483647)] = None,
) -> Question:
    word = await words.random(level, previous)
    return Question(id=word.id, russian=word.russian)


@router.post("/{word_id}/check")
async def check(word_id: WordId, attempt: Attempt, words: Service) -> WordFeedbackDTO:
    return await words.check(word_id, attempt.answer)


@router.get("/stats")
async def stats(words: Service) -> WordStatsDTO:
    return await words.stats()


@router.post("/{word_id}/answer", response_model=WordAnswer)
async def reveal(word_id: WordId, words: Service) -> WordDTO:
    return await words.reveal(word_id)


@router.get("/{word_id}/answer", response_model=WordAnswer)
async def answer(word_id: WordId, words: Service) -> WordDTO:
    return await words.get(word_id)


@router.post("", status_code=201, response_model=Answer)
async def add_word(data: NewWord, words: Service) -> WordDTO:
    return await words.add(data.russian, data.english)
