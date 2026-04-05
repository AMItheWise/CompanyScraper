# CompanyScraper

A production-style Python scraper pipeline that fetches CRN MSP dataset rows and exports normalized company URL data to Excel.

This repository is designed as a portfolio project to showcase practical scraping skills:
- resilient HTTP fetching with retries and timeout control
- strict schema validation before transformation
- URL normalization and cleanup
- deterministic XLSX export with formatting
- test coverage for fetch, transform, and export layers

## Data Source
- Ranking page reference: `https://www.crn.com/rankings-and-lists/msp2026`
- JSON data endpoint: `https://www.crn.com/data-source/msp/msp-data.json`

## Exported Output
The generated spreadsheet contains one row per company with the columns:
- `Company`
- `Category`
- `Website_URL`
- `LinkedIn_URL`

Output is written to `output/msp2026_urls.xlsx` by default.

## Architecture
Code is split into focused modules:
- `src/company_scraper/fetcher.py`: HTTP session/retry strategy + payload retrieval + schema guards.
- `src/company_scraper/transform.py`: URL normalization and row-to-record conversion.
- `src/company_scraper/exporter.py`: XLSX generation with frozen header row, auto-sized columns, and atomic write.
- `src/company_scraper/cli.py`: end-to-end command entry point and run summary output.
- `src/company_scraper/models.py`: typed record model.
- `tests/`: unit tests across all pipeline stages.

## Quick Start
### Windows (PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
py -3 -m pip install --upgrade pip
py -3 -m pip install -r requirements-dev.txt
py -3 -m pip install -e .
```

### macOS / Linux (bash/zsh)
```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
python -m pip install -r requirements-dev.txt
python -m pip install -e .
```

## Usage
Run with defaults:
```powershell
py -3 -m company_scraper.cli
```

Run with explicit options:
```powershell
py -3 -m company_scraper.cli --year 2026 --output output/msp2026_urls.xlsx
```

CLI options:
- `--year`: dataset year key to export.
- `--output`: output XLSX path.
- `--source-url`: human reference URL for reporting.
- `--data-url`: JSON API endpoint to fetch from.
- `--timeout`: HTTP timeout in seconds.
- `--retries`: retry count for transient HTTP failures.

## Example Console Summary
After a successful run the CLI prints:
- source and data URLs
- selected year
- rows exported
- missing LinkedIn count
- output file path

For year `2026`, baseline guardrails are checked:
- expected rows: `500`
- expected missing LinkedIn values: `30`

## Development
Run all quality checks:
```powershell
py -3 -m pytest -q
py -3 -m ruff check .
py -3 -m mypy src
```

## Scraping Ethics and Legal Notes
- Use this project only for data collection that complies with applicable laws, terms of service, and robots directives.
- Respect rate limits and avoid disruptive traffic patterns.
- Do not use scraping to collect sensitive personal data without a valid legal basis.

## Roadmap Ideas
- export CSV/JSON in addition to XLSX
- add richer logging and observability
- extend tests with mocked network failures and retry assertions
- package a Docker image for reproducible runs

## License
This project is licensed under the MIT License. See `LICENSE`.