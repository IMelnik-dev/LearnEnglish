from typing import Protocol


class Translator(Protocol):
    async def translate(self, russian: str) -> str: ...
