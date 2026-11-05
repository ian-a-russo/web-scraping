from typing import Any

import pytest
import requests

from quote_scraper.fetcher import HttpPageFetcher, PageFetchError


class FakeResponse:
    def __init__(self, text: str, status_error: bool = False) -> None:
        self.text = text
        self._status_error = status_error

    def raise_for_status(self) -> None:
        if self._status_error:
            raise requests.HTTPError("500")


class FakeSession:
    def __init__(self, response: FakeResponse | Exception) -> None:
        self._response = response
        self.timeout: float | None = None

    def get(self, url: str, timeout: float) -> FakeResponse:
        self.timeout = timeout
        if isinstance(self._response, Exception):
            raise self._response
        return self._response


def build_fetcher(session: FakeSession) -> HttpPageFetcher:
    typed_session: Any = session
    return HttpPageFetcher(session=typed_session, timeout=3.0)


def test_fetch_returns_body_and_applies_timeout() -> None:
    session = FakeSession(FakeResponse("<html/>"))

    assert build_fetcher(session).fetch("http://x") == "<html/>"
    assert session.timeout == 3.0


def test_fetch_wraps_http_status_errors() -> None:
    session = FakeSession(FakeResponse("", status_error=True))

    with pytest.raises(PageFetchError):
        build_fetcher(session).fetch("http://x")


def test_fetch_wraps_network_errors() -> None:
    session = FakeSession(requests.ConnectionError("sem rede"))

    with pytest.raises(PageFetchError):
        build_fetcher(session).fetch("http://x")
