"""Command-line entry point for CRN MSP URL scraping."""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from .config import (
    DEFAULT_DATA_URL,
    DEFAULT_OUTPUT_PATH,
    DEFAULT_RETRIES,
    DEFAULT_SOURCE_URL,
    DEFAULT_TIMEOUT_SECONDS,
    DEFAULT_YEAR,
    DEFAULT_SHEET_NAME,
    EXPECTED_MISSING_LINKEDIN_2026,
    EXPECTED_ROW_COUNT_2026,
)
from .exporter import export_records_to_xlsx
from .fetcher import FetchError, fetch_year_rows
from .transform import to_company_records


def build_parser() -> argparse.ArgumentParser:
    """Build CLI parser."""
    parser = argparse.ArgumentParser(
        description=(
            "Scrape CRN MSP company website and LinkedIn URLs from the data endpoint and export XLSX."
        )
    )
    parser.add_argument("--year", type=int, default=DEFAULT_YEAR, help="Dataset year to export.")
    parser.add_argument(
        "--output",
        type=Path,
        default=DEFAULT_OUTPUT_PATH,
        help="Output XLSX file path.",
    )
    parser.add_argument(
        "--source-url",
        default=DEFAULT_SOURCE_URL,
        help="Human reference URL for the ranking page.",
    )
    parser.add_argument(
        "--data-url",
        default=DEFAULT_DATA_URL,
        help="JSON endpoint containing MSP data.",
    )
    parser.add_argument(
        "--timeout",
        type=int,
        default=DEFAULT_TIMEOUT_SECONDS,
        help="HTTP timeout in seconds.",
    )
    parser.add_argument(
        "--retries",
        type=int,
        default=DEFAULT_RETRIES,
        help="HTTP retry count for transient failures.",
    )
    return parser


def run(args: argparse.Namespace) -> int:
    """Execute scraper pipeline."""
    try:
        rows = fetch_year_rows(
            data_url=args.data_url,
            year=args.year,
            timeout=args.timeout,
            retries=args.retries,
        )
        records = to_company_records(rows)
        sheet_name = DEFAULT_SHEET_NAME if args.year == DEFAULT_YEAR else f"msp{args.year}"
        output_path = export_records_to_xlsx(
            records=records,
            output_path=args.output,
            sheet_name=sheet_name,
        )
    except (FetchError, ValueError, OSError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 1

    total_rows = len(records)
    missing_linkedin = sum(1 for item in records if not item.linkedin_url)

    print(f"Source URL: {args.source_url}")
    print(f"Data URL: {args.data_url}")
    print(f"Year: {args.year}")
    print(f"Rows exported: {total_rows}")
    print(f"Missing LinkedIn values: {missing_linkedin}")
    print(f"Output file: {output_path}")

    if args.year == DEFAULT_YEAR:
        if total_rows != EXPECTED_ROW_COUNT_2026:
            print(
                f"Warning: expected {EXPECTED_ROW_COUNT_2026} rows for 2026, got {total_rows}.",
                file=sys.stderr,
            )
        if missing_linkedin != EXPECTED_MISSING_LINKEDIN_2026:
            print(
                "Warning: expected around "
                f"{EXPECTED_MISSING_LINKEDIN_2026} missing LinkedIn values, got {missing_linkedin}.",
                file=sys.stderr,
            )

    return 0


def main() -> None:
    """CLI entry point."""
    parser = build_parser()
    args = parser.parse_args()
    raise SystemExit(run(args))


if __name__ == "__main__":
    main()
