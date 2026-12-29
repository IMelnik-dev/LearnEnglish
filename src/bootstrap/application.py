import asyncio
from contextlib import asynccontextmanager, suppress

from fastapi import FastAPI
from sqlalchemy.ext.asyncio import create_async_engine

from src.application.use_case.sentence.training import Sentences
from src.application.use_case.word.training import Words
from src.bootstrap.settings.base import Settings
from src.infrastructure.http.client import HttpClient
from src.infrastructure.libretranslate.client import LibreTranslateClient
from src.infrastructure.repository.sentence import SentenceRepository
from src.infrastructure.repository.word import WordRepository
from src.infrastructure.vocabulary.refill import Vocabulary
from src.infrastructure.vocabulary.tutor import Tutor
from src.presentation.http.exception_handlers import handle_errors
from src.presentation.http.views.sentence import router as sentence_router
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
        vocabulary = Vocabulary(engine)
        app.state.words = Words(WordRepository(engine), translator, vocabulary.meanings, vocabulary.ipa)
        tutor = Tutor(http, settings.tutor_url) if settings.tutor_url else None
        app.state.sentences = Sentences(SentenceRepository(engine), tutor)
        await vocabulary.refill()
        task = asyncio.create_task(vocabulary.run())
        try:
            yield
        finally:
            if pending := app.state.sentences.pending:
                pending.cancel()
                with suppress(asyncio.CancelledError):
                    await pending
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
    app.include_router(sentence_router)
    return app
