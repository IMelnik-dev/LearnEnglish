from typing import Annotated

from fastapi import APIRouter, Depends, HTTPException, Request
from pydantic import Field

from src.application.use_case.sentence.training import Sentences
from src.domain.dtos.word.word import FeedbackDTO, Level, StatsDTO
from src.infrastructure.vocabulary.sentences import Sentence
from src.presentation.http.schemas.word import Answer, Attempt, Question

router = APIRouter(prefix="/sentences", tags=["Предложения"])


class Translation(Attempt):
    answer: str = Field(min_length=1, max_length=512)


async def service(request: Request) -> Sentences:
    return request.app.state.sentences


Training = Annotated[Sentences, Depends(service)]


async def get_sentence(sentence_id: int, training: Training) -> Sentence:
    sentence = await training.get(sentence_id)
    if sentence is None:
        raise HTTPException(404, "Предложение не найдено.")
    return sentence


Task = Annotated[Sentence, Depends(get_sentence)]


@router.get("/random")
async def random_sentence(training: Training, level: Level = "A1", previous: int | None = None) -> Question:
    sentence = await training.random(level, previous)
    return Question(id=sentence.id, russian=sentence.russian)


@router.get("/stats")
async def stats(training: Training) -> StatsDTO:
    return await training.history.stats()


@router.post("/{sentence_id}/hint")
async def hint(sentence: Task, training: Training) -> dict[str, str]:
    await training.history.record(sentence.russian, False)
    return {"message": sentence.hint}


@router.post("/{sentence_id}/answer")
async def reveal(sentence: Task, training: Training) -> Answer:
    await training.history.record(sentence.russian, False)
    return Answer(id=sentence.id, russian=sentence.russian, english=sentence.translations[0])


@router.post("/{sentence_id}/check")
async def check(sentence: Task, attempt: Translation, training: Training) -> FeedbackDTO:
    return await training.check(sentence, attempt.answer)
