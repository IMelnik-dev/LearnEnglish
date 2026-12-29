import logging
import ssl
from pathlib import Path
from typing import Any

import aiohttp

from src.domain.dtos.transport.http_dto import HttpResponseDTO
from src.domain.exception.base import ExternalServiceError
from src.domain.port.transport.http_client import HttpClientInterface


class HttpClient(HttpClientInterface):

    def __init__(
        self,
        timeout: float = 10,
        connect_timeout: float = 3,
        pool_size: int = 100,
        cert_path: Path | None = None,
    ) -> None:
        self._timeout = aiohttp.ClientTimeout(total=timeout, connect=connect_timeout)
        self._pool_size = pool_size
        self._ssl: ssl.SSLContext | bool = True if cert_path is None else self._trusting(cert_path)
        self._session: aiohttp.ClientSession | None = None

    @staticmethod
    def _trusting(cert_path: Path) -> ssl.SSLContext:
        context = ssl.create_default_context()
        context.load_verify_locations(cafile=cert_path)
        return context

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
        request_timeout = self._timeout if timeout is None else aiohttp.ClientTimeout(total=timeout)
        try:
            async with self._get_session().request(
                method,
                url,
                params=params,
                headers=headers,
                json=json,
                data=data,
                timeout=request_timeout,
                allow_redirects=follow_redirects,
            ) as response:
                return HttpResponseDTO(
                    status=response.status,
                    headers=dict(response.headers),
                    body=await response.read(),
                    set_cookies=tuple(response.headers.getall("Set-Cookie", ())),
                )
        except (aiohttp.ClientError, TimeoutError, ssl.SSLError) as exc:
            logging.warning("HTTP request failed: %s", type(exc).__name__)
            raise ExternalServiceError() from exc

    async def aclose(self) -> None:
        if self._session is not None and not self._session.closed:
            await self._session.close()

    def _get_session(self) -> aiohttp.ClientSession:
        if self._session is None or self._session.closed:
            self._session = aiohttp.ClientSession(
                connector=aiohttp.TCPConnector(limit=self._pool_size, ssl=self._ssl),
                timeout=self._timeout,
                cookie_jar=aiohttp.DummyCookieJar(),
            )
        return self._session
