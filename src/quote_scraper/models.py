from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    """Citação extraída de uma página."""

    text: str
    author: str
    tags: tuple[str, ...]


@dataclass(frozen=True)
class Page:
    """Resultado do parse de uma página: as citações e o link da próxima."""

    quotes: tuple[Quote, ...]
    next_url: str | None
