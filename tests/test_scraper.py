from quote_scraper.parser import QuoteParser
from quote_scraper.scraper import BASE_URL, QuoteScraper


class FakeFetcher:
    def __init__(self, pages: dict[str, str]) -> None:
        self._pages = pages
        self.requested: list[str] = []

    def fetch(self, url: str) -> str:
        self.requested.append(url)
        return self._pages[url]


def build_scraper(page_one_html: str, page_two_html: str) -> tuple[QuoteScraper, FakeFetcher]:
    fetcher = FakeFetcher({BASE_URL: page_one_html, f"{BASE_URL}page/2/": page_two_html})
    return QuoteScraper(fetcher, QuoteParser()), fetcher


def test_scrape_follows_pagination_until_last_page(
    page_one_html: str, page_two_html: str
) -> None:
    scraper, _ = build_scraper(page_one_html, page_two_html)

    authors = [quote.author for quote in scraper.scrape()]

    assert authors == ["Autor A", "Autor B", "Autor C"]


def test_scrape_respects_max_pages(page_one_html: str, page_two_html: str) -> None:
    scraper, fetcher = build_scraper(page_one_html, page_two_html)

    quotes = list(scraper.scrape(max_pages=1))

    assert len(quotes) == 2
    assert fetcher.requested == [BASE_URL]
