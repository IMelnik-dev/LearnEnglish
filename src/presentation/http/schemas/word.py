from pydantic import BaseModel, ConfigDict, Field


class Question(BaseModel):
    id: int
    russian: str


class Attempt(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True)

    answer: str = Field(min_length=1, max_length=128)


class NewWord(BaseModel):
    model_config = ConfigDict(str_strip_whitespace=True, str_to_lower=True)

    russian: str = Field(pattern=r"^[а-яёА-ЯЁ]{1,64}$")
    english: str | None = Field(default=None, pattern=r"^[A-Za-z]{1,64}$")



class Answer(Question):
    english: str


class WordAnswer(Answer):
    ipa: str | None
