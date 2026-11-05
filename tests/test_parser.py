from quote_scraper.models import Quote
from quote_scraper.parser import QuoteParser

PAGE_URL = "https://quotes.toscrape.com/"


def test_parse_extracts_text_author_and_tags(page_one_html: str) -> None:
    page = QuoteParser().parse(page_one_html, PAGE_URL)

    assert page.quotes[0] == Quote("“Primeira citação.”", "Autor A", ("vida", "amor"))


def test_parse_returns_empty_tags_when_quote_has_none(page_one_html: str) -> None:
    page = QuoteParser().parse(page_one_html, PAGE_URL)

    assert page.quotes[1].tags == ()


def test_parse_resolves_relative_next_link(page_one_html: str) -> None:
    page = QuoteParser().parse(page_one_html, PAGE_URL)

    assert page.next_url == "https://quotes.toscrape.com/page/2/"


def test_parse_returns_no_next_url_on_last_page(page_two_html: str) -> None:
    page = QuoteParser().parse(page_two_html, PAGE_URL)

    assert page.next_url is None


def test_parse_returns_empty_page_for_html_without_quotes() -> None:
    page = QuoteParser().parse("<html></html>", PAGE_URL)

    assert page.quotes == ()
