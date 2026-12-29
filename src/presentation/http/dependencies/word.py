from typing import Annotated

from fastapi import Depends, Request

from src.application.use_case.word.training import Words


async def get_words(request: Request) -> Words:
    return request.app.state.words


Service = Annotated[Words, Depends(get_words)]
