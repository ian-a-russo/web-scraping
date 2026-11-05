import csv
import json
from collections.abc import Iterable
from dataclasses import asdict
from pathlib import Path
from typing import Protocol

from quote_scraper.models import Quote

CSV_FIELDS = ("text", "author", "tags")


class QuoteExporter(Protocol):
    def export(self, quotes: Iterable[Quote], destination: Path) -> None: ...


class JsonQuoteExporter:
    def export(self, quotes: Iterable[Quote], destination: Path) -> None:
        payload = [asdict(quote) for quote in quotes]
        destination.write_text(
            json.dumps(payload, ensure_ascii=False, indent=2), encoding="utf-8"
        )


class CsvQuoteExporter:
    def export(self, quotes: Iterable[Quote], destination: Path) -> None:
        with destination.open("w", encoding="utf-8", newline="") as file:
            writer = csv.DictWriter(file, fieldnames=CSV_FIELDS)
            writer.writeheader()
            for quote in quotes:
                writer.writerow({**asdict(quote), "tags": ",".join(quote.tags)})


EXPORTERS_BY_SUFFIX: dict[str, QuoteExporter] = {
    ".json": JsonQuoteExporter(),
    ".csv": CsvQuoteExporter(),
}


def exporter_for(destination: Path) -> QuoteExporter:
    exporter = EXPORTERS_BY_SUFFIX.get(destination.suffix.lower())
    if exporter is None:
        supported = ", ".join(EXPORTERS_BY_SUFFIX)
        raise ValueError(f"Formato não suportado: use {supported}")
    return exporter
