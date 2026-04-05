"""Export normalized records to XLSX."""

from __future__ import annotations

from pathlib import Path
from tempfile import NamedTemporaryFile

from openpyxl import Workbook
from openpyxl.utils import get_column_letter

from .config import OUTPUT_HEADERS
from .models import CompanyRecord


def _autosize_columns(headers: list[str], rows: list[list[str]], *, max_width: int = 80) -> list[float]:
    widths: list[float] = []
    for idx, header in enumerate(headers):
        content_lengths = [len(header)]
        content_lengths.extend(len(str(row[idx])) for row in rows)
        widths.append(float(min(max(content_lengths) + 2, max_width)))
    return widths


def export_records_to_xlsx(
    records: list[CompanyRecord],
    output_path: Path,
    sheet_name: str,
) -> Path:
    """Write records to XLSX with stable formatting and atomic save."""
    output_path.parent.mkdir(parents=True, exist_ok=True)

    workbook = Workbook()
    worksheet = workbook.active
    worksheet.title = sheet_name

    worksheet.append(OUTPUT_HEADERS)
    row_values = [[r.company, r.category, r.website_url, r.linkedin_url] for r in records]
    for values in row_values:
        worksheet.append(values)

    worksheet.freeze_panes = "A2"

    widths = _autosize_columns(OUTPUT_HEADERS, row_values)
    for index, width in enumerate(widths, start=1):
        worksheet.column_dimensions[get_column_letter(index)].width = width

    temp_path: Path | None = None
    try:
        with NamedTemporaryFile("wb", suffix=".xlsx", dir=output_path.parent, delete=False) as tmp_file:
            temp_path = Path(tmp_file.name)
        workbook.save(temp_path)
        temp_path.replace(output_path)
    finally:
        if temp_path and temp_path.exists():
            temp_path.unlink()

    return output_path