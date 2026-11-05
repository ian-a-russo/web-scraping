# Quote Scraper

Web scraper em Python que extrai as citações do [quotes.toscrape.com](https://quotes.toscrape.com/) (site feito para treinar scraping), seguindo a paginação automaticamente e exportando para JSON ou CSV.

## Destaques

- Paginação automática pelo link "Next", com limite opcional de páginas
- Tratamento de erros de rede, timeout e status HTTP (`PageFetchError`)
- Download, parse, orquestração e exportação separados em classes de responsabilidade única
- Dependências injetadas por contrato (`Protocol`): os testes rodam sem acessar a internet
- Tipagem estrita (`mypy --strict`), lint com `ruff` e testes com `pytest`

## Arquitetura

```
src/quote_scraper/
├── models.py     # Quote e Page (dataclasses imutáveis)
├── fetcher.py    # PageFetcher (contrato) + HttpPageFetcher (requests)
├── parser.py     # QuoteParser: HTML -> objetos de domínio
├── scraper.py    # QuoteScraper: percorre as páginas (generator)
├── exporters.py  # JsonQuoteExporter / CsvQuoteExporter
└── cli.py        # Interface de linha de comando
```

## Como executar

```bash
pip install -r requirements.txt

python main.py                              # imprime todas as citações
python main.py --pages 2                    # só as 2 primeiras páginas
python main.py --output quotes.json         # exporta em JSON
python main.py --pages 3 --output quotes.csv
```

## Desenvolvimento

```bash
pip install -e ".[dev]"
ruff check .
mypy src tests
pytest
```
