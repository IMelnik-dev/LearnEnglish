import json
from dataclasses import dataclass
from typing import Any


@dataclass(frozen=True)
class HttpResponseDTO:
    status: int
    headers: dict[str, str]
    body: bytes
    set_cookies: tuple[str, ...] = ()

    def json(self) -> Any:
        return json.loads(self.body)
