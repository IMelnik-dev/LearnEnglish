from rapidfuzz.distance import Levenshtein

from src.domain.dtos.word.word import FeedbackDTO


def check_spelling(answer: str, expected: str) -> FeedbackDTO:
    actual = answer.strip().lower()
    if actual == expected:
        return FeedbackDTO("correct", "Верно!")

    edits = Levenshtein.editops(actual, expected)
    if len(edits) == 1:
        operation, index, _ = edits[0]
        message = {
            "insert": "Пропущена буква",
            "delete": "Лишняя буква",
            "replace": "Неверная буква",
        }[operation]
        return FeedbackDTO("typo", f"{message} на позиции {index + 1}.")

    if len(edits) == 2 and len(actual) == len(expected):
        i = next(i for i, char in enumerate(actual) if char != expected[i])
        if actual[:i] + actual[i:i+2][::-1] + actual[i+2:] == expected:
            return FeedbackDTO("typo", f"Поменяй местами буквы {i + 1} и {i + 2}.")

    return FeedbackDTO("wrong", f"Подсказка: первая буква «{expected[0]}», длина — {len(expected)}.")
