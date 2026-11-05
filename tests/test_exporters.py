import json
from pathlib import Path

import pytest

from quote_scraper.exporters import CsvQuoteExporter, JsonQuoteExporter, exporter_for
from quote_scraper.models import Quote

QUOTES = [Quote("Texto", "Autor", ("a", "b"))]


def test_json_exporter_writes_utf8_payload(tmp_path: Path) -> None:
    destination = tmp_path / "quotes.json"

    JsonQuoteExporter().export([Quote("Ação", "Autor", ("a",))], destination)

    assert json.loads(destination.read_text(encoding="utf-8")) == [
        {"text": "Ação", "author": "Autor", "tags": ["a"]}
    ]


def test_csv_exporter_joins_tags_with_comma(tmp_path: Path) -> None:
    destination = tmp_path / "quotes.csv"

    CsvQuoteExporter().export(QUOTES, destination)

    lines = destination.read_text(encoding="utf-8").splitlines()
    assert lines == ["text,author,tags", 'Texto,Autor,"a,b"']


def test_exporter_for_picks_exporter_by_suffix() -> None:
    assert isinstance(exporter_for(Path("saida.JSON")), JsonQuoteExporter)
    assert isinstance(exporter_for(Path("saida.csv")), CsvQuoteExporter)


def test_exporter_for_rejects_unknown_suffix() -> None:
    with pytest.raises(ValueError):
        exporter_for(Path("saida.xml"))
