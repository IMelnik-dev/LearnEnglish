from abc import ABC, abstractmethod
from typing import Any

from src.domain.dtos.transport.http_dto import HttpResponseDTO


class HttpClientInterface(ABC):

    @abstractmethod
    async def request(
        self,
        method: str,
        url: str,
        *,
        params: dict[str, str] | None = None,
        headers: dict[str, str] | None = None,
        json: Any = None,
        data: bytes | None = None,
        timeout: float | None = None,
        follow_redirects: bool = True,
    ) -> HttpResponseDTO:
        raise NotImplementedError

    @abstractmethod
    async def aclose(self) -> None:
        raise NotImplementedError
