from collections.abc import Iterator

from quote_scraper.fetcher import PageFetcher
from quote_scraper.models import Quote
from quote_scraper.parser import QuoteParser

BASE_URL = "https://quotes.toscrape.com/"


class QuoteScraper:
    """Percorre as páginas seguindo o link "Next" até acabar ou atingir o limite."""

    def __init__(
        self,
        fetcher: PageFetcher,
        parser: QuoteParser,
        start_url: str = BASE_URL,
    ) -> None:
        self._fetcher = fetcher
        self._parser = parser
        self._start_url = start_url

    def scrape(self, max_pages: int | None = None) -> Iterator[Quote]:
        url: str | None = self._start_url
        pages_read = 0
        while url and not self._limit_reached(pages_read, max_pages):
            page = self._parser.parse(self._fetcher.fetch(url), url)
            yield from page.quotes
            url = page.next_url
            pages_read += 1

    def _limit_reached(self, pages_read: int, max_pages: int | None) -> bool:
        return max_pages is not None and pages_read >= max_pages
