import argparse
from collections.abc import Sequence
from pathlib import Path

from quote_scraper.exporters import exporter_for
from quote_scraper.fetcher import HttpPageFetcher, PageFetchError
from quote_scraper.models import Quote
from quote_scraper.parser import QuoteParser
from quote_scraper.scraper import QuoteScraper


def build_argument_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(description="Extrai citações de quotes.toscrape.com")
    parser.add_argument("--pages", type=int, default=None, help="limite de páginas (padrão: todas)")
    parser.add_argument("--output", type=Path, default=None, help="arquivo .json ou .csv de saída")
    return parser


def main(argv: Sequence[str] | None = None) -> int:
    args = build_argument_parser().parse_args(argv)
    scraper = QuoteScraper(HttpPageFetcher(), QuoteParser())
    try:
        quotes = list(scraper.scrape(max_pages=args.pages))
    except PageFetchError as error:
        print(error)
        return 1
    return _deliver(quotes, args.output)


def _deliver(quotes: list[Quote], output: Path | None) -> int:
    if output is None:
        for quote in quotes:
            print(f"{quote.text} — {quote.author}")
        return 0
    exporter_for(output).export(quotes, output)
    print(f"{len(quotes)} citações salvas em {output}")
    return 0
