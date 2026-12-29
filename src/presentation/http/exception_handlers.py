import logging

from fastapi import Request
from fastapi.responses import JSONResponse

from src.domain.exception.base import DuplicateWord, TranslationError, WordNotFound


async def handle_errors(request: Request, call_next):
    try:
        return await call_next(request)
    except WordNotFound as error:
        return JSONResponse({"detail": str(error)}, status_code=404)
    except DuplicateWord as error:
        return JSONResponse({"detail": str(error)}, status_code=409)
    except TranslationError as error:
        return JSONResponse({"detail": str(error)}, status_code=400)
    except Exception:
        logging.exception("Ошибка обработки запроса")
        return JSONResponse({"detail": "Не удалось выполнить запрос."}, status_code=400)
