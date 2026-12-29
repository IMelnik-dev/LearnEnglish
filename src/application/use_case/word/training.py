import re

from src.domain.dtos.word.word import FeedbackDTO, Level, WordDTO
from src.domain.exception.base import TranslationError, WordNotFound
from src.domain.policy.spelling import check_spelling
from src.domain.port.word.repository import WordRepositoryInterface
from src.domain.port.word.translator import Translator


class Words:
    def __init__(self, dictionary: WordRepositoryInterface, translator: Translator):
        self.dictionary = dictionary
        self.translator = translator

    async def random(self, level: Level, previous: int | None) -> WordDTO:
        word = await self.dictionary.random(level, previous)
        if word is None:
            raise WordNotFound("Нет слов для выбранного уровня.")
        return word

    async def get(self, word_id: int) -> WordDTO:
        word = await self.dictionary.find(word_id)
        if word is None:
            raise WordNotFound("Слово не найдено.")
        return word

    async def add(self, russian: str, english: str | None) -> WordDTO:
        if english is None:
            english = (await self.translator.translate(russian)).strip().lower()
            if not re.fullmatch("[a-z]{1,64}", english):
                raise TranslationError("Укажи перевод вручную одним английским словом.")
        return await self.dictionary.add(russian, english)

    async def check(self, word_id: int, answer: str) -> FeedbackDTO:
        word = await self.get(word_id)
        feedback = check_spelling(answer, word.english)
        if feedback.status == "correct":
            await self.dictionary.mark_learned(word_id)
        return feedback
