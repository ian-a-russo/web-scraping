from typing import Protocol

import requests

DEFAULT_TIMEOUT_SECONDS = 10.0


class PageFetchError(Exception):
    """Falha ao baixar uma página (rede, timeout ou status HTTP de erro)."""


class PageFetcher(Protocol):
    """Contrato de download. Permite trocar o cliente HTTP (ex.: fake nos testes)."""

    def fetch(self, url: str) -> str: ...


class HttpPageFetcher:
    def __init__(
        self,
        session: requests.Session | None = None,
        timeout: float = DEFAULT_TIMEOUT_SECONDS,
    ) -> None:
        self._session = session or requests.Session()
        self._timeout = timeout

    def fetch(self, url: str) -> str:
        try:
            response = self._session.get(url, timeout=self._timeout)
            response.raise_for_status()
        except requests.RequestException as error:
            raise PageFetchError(f"Erro ao acessar {url}: {error}") from error
        return response.text
