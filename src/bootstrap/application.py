import asyncio
from contextlib import asynccontextmanager, suppress

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine

from src.application.use_case.word.training import Words
from src.bootstrap.settings.base import Settings
from src.infrastructure.http.client import HttpClient
from src.infrastructure.libretranslate.client import LibreTranslateClient
from src.infrastructure.repository.word import WordRepository
from src.infrastructure.vocabulary.refill import Vocabulary
from src.presentation.http.exception_handlers import handle_errors
from src.presentation.http.views.word import router


@asynccontextmanager
async def lifespan(app: FastAPI):
    settings = Settings()
    engine = create_async_engine(settings.database_url, pool_pre_ping=True)
    http = HttpClient()
    try:
        translator = LibreTranslateClient(
            http, settings.translate_url, settings.translate_api_key.get_secret_value()
        )
        app.state.words = Words(WordRepository(engine), translator)
        vocabulary = Vocabulary(engine)
        await vocabulary.refill()
        task = asyncio.create_task(vocabulary.run())
        try:
            yield
        finally:
            task.cancel()
            with suppress(asyncio.CancelledError):
                await task
    finally:
        await http.aclose()
        await engine.dispose()


def create_app() -> FastAPI:
    app = FastAPI(title="LearnEnglish", lifespan=lifespan)
    app.middleware("http")(handle_errors)
    app.include_router(router)
    return app
