import asyncio
import logging
from random import choice

from src.domain.dtos.word.word import FeedbackDTO, Level
from src.domain.policy.sentence import check_sentence
from src.infrastructure.repository.sentence import SentenceRepository
from src.infrastructure.vocabulary.sentences import Sentence, levels, sentences
from src.infrastructure.vocabulary.tutor import Tutor


class Sentences:
    def __init__(self, history: SentenceRepository, tutor: Tutor | None):
        self.history = history
        self.tutor = tutor
        self.pending: asyncio.Task | None = None

    async def random(self, level: Level, previous: int | None) -> Sentence:
        available = await self.history.available(level, previous)
        if self.tutor and len(available) < 3 and (not self.pending or self.pending.done()):
            self.pending = asyncio.create_task(self._generate(self.tutor, level))
        if available:
            return choice(available)
        return sentences[choice([item for item in levels[level] if item != previous])]

    async def _generate(self, tutor: Tutor, level: Level) -> None:
        try:
            generated = await tutor.generate(level)
            if not generated:
                return
            item, hint = generated
            if all(item.russian != s.russian for s in sentences.values()):
                await self.history.save(level, item.russian, item.english, hint)
        except Exception:
            logging.exception("Ошибка генерации предложения")

    async def get(self, sentence_id: int) -> Sentence | None:
        if -2147483647 <= sentence_id < 0:
            return await self.history.find(sentence_id)
        return sentences.get(sentence_id)

    async def check(self, sentence: Sentence, answer: str) -> FeedbackDTO:
        feedback = check_sentence(answer, sentence.translations)
        if feedback.status != "correct" and self.tutor:
            feedback = await self.tutor.review(sentence, answer) or feedback
        await self.history.record(sentence.russian, feedback.status == "correct")
        return feedback
