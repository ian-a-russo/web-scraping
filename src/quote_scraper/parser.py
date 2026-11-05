from urllib.parse import urljoin

from bs4 import BeautifulSoup, Tag

from quote_scraper.models import Page, Quote


class QuoteParser:
    """Converte o HTML do quotes.toscrape.com em objetos de domínio."""

    def parse(self, html: str, page_url: str) -> Page:
        soup = BeautifulSoup(html, "html.parser")
        quotes = tuple(self._parse_quote(block) for block in soup.select("div.quote"))
        return Page(quotes=quotes, next_url=self._find_next_url(soup, page_url))

    def _parse_quote(self, block: Tag) -> Quote:
        return Quote(
            text=self._text_of(block, "span.text"),
            author=self._text_of(block, "small.author"),
            tags=tuple(tag.get_text(strip=True) for tag in block.select("a.tag")),
        )

    def _text_of(self, block: Tag, selector: str) -> str:
        element = block.select_one(selector)
        return element.get_text(strip=True) if element else ""

    def _find_next_url(self, soup: BeautifulSoup, page_url: str) -> str | None:
        link = soup.select_one("li.next > a[href]")
        if link is None:
            return None
        return urljoin(page_url, str(link["href"]))
