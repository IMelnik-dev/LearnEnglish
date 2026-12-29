import re

from rapidfuzz.distance import Levenshtein

from src.domain.dtos.word.word import FeedbackDTO


def normalize(text: str) -> list[str]:
    text = text.lower().replace("’", "'").replace("won't", "will not")
    text = re.sub(r"\b(where|she|he|it|that)'s\b", r"\1 is", text)
    for short, full in (("n't", " not"), ("'ll", " will"), ("'ve", " have"), ("'re", " are")):
        text = text.replace(short, full)
    return re.findall(r"\w+(?:'\w+)?", text)


def check_sentence(answer: str, translations: tuple[str, ...]) -> FeedbackDTO:
    actual = normalize(answer)
    options = [normalize(text) for text in translations]
    if actual in options:
        return FeedbackDTO("correct", f"Верно! {translations[0]}")
    closest = min(options, key=lambda words: Levenshtein.distance(actual, words))
    edit = Levenshtein.editops(actual, closest)[0]
    index = edit.dest_pos
    if edit.tag == "delete":
        return FeedbackDTO("wrong", f"В образце нет слова № {edit.src_pos + 1} на этом месте.")
    action = "Пропущено слово" if edit.tag == "insert" else "Проверь слово"
    return FeedbackDTO("wrong", f"{action} № {index + 1}. В образце оно начинается с «{closest[index][0]}».")
