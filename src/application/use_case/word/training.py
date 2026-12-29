import re

from src.domain.dtos.word.word import Level, WordDTO, WordFeedbackDTO, WordStatsDTO
from src.domain.exception.base import TranslationError, WordNotFound
from src.domain.policy.spelling import check_spelling
from src.domain.port.word.repository import WordRepositoryInterface
from src.domain.port.word.translator import Translator


class Words:
    def __init__(
        self, dictionary: WordRepositoryInterface, translator: Translator,
        meanings: dict[tuple[str, str], str], ipa: dict[str, str],
    ):
        self.dictionary = dictionary
        self.translator = translator
        self.meanings = meanings
        self.ipa = ipa

    async def random(self, level: Level, previous: int | None) -> WordDTO:
        word = await self.dictionary.random(level, previous)
        if word is None:
            raise WordNotFound("Нет слов для выбранного уровня.")
        prompt = self.meanings.get((word.english, word.russian), word.russian)
        return WordDTO(word.id, prompt, word.english)

    async def get(self, word_id: int) -> WordDTO:
        word = await self.dictionary.find(word_id)
        if word is None:
            raise WordNotFound("Слово не найдено.")
        return WordDTO(word.id, word.russian, word.english, self.ipa.get(word.english))

    async def add(self, russian: str, english: str | None) -> WordDTO:
        if english is None:
            english = (await self.translator.translate(russian)).strip().lower()
            if not re.fullmatch("[a-z]{1,64}", english):
                raise TranslationError("Укажи перевод вручную одним английским словом.")
        return await self.dictionary.add(russian, english)

    async def check(self, word_id: int, answer: str) -> WordFeedbackDTO:
        word = await self.get(word_id)
        feedback = check_spelling(answer, word.english)
        await self.dictionary.record_attempt(word_id, feedback.status == "correct")
        return WordFeedbackDTO(feedback.status, feedback.message, word.ipa if feedback.status == "correct" else None)

    async def reveal(self, word_id: int) -> WordDTO:
        word = await self.get(word_id)
        await self.dictionary.record_attempt(word_id, False)
        return word

    async def stats(self) -> WordStatsDTO:
        return await self.dictionary.stats()
