from src.domain.exception.base import ExternalServiceError, TranslationError
from src.domain.port.transport.http_client import HttpClientInterface


class LibreTranslateClient:
    def __init__(self, http: HttpClientInterface, url: str, api_key: str):
        self.http = http
        self.url = url
        self.api_key = api_key

    async def translate(self, russian: str) -> str:
        if not self.url:
            raise TranslationError("Укажи перевод вручную или настрой TRANSLATE_URL.")
        payload = {"q": russian, "source": "ru", "target": "en"}
        if self.api_key:
            payload["api_key"] = self.api_key
        try:
            response = await self.http.request("POST", self.url, json=payload, follow_redirects=False)
            if response.status != 200:
                raise TranslationError("Переводчик отклонил запрос. Укажи перевод вручную.")
            result = response.json()
        except (ExternalServiceError, ValueError) as error:
            raise TranslationError("Переводчик недоступен. Укажи перевод вручную.") from error
        if not isinstance(result, dict) or not isinstance(result.get("translatedText"), str):
            raise TranslationError("Переводчик не вернул перевод.")
        return result["translatedText"]
