#!/usr/bin/env python3
"""Create a non-destructive structural inventory of LMS XLSX workbooks.

Example:
    python scripts/profile_lms_workbooks.py \
        --input-dir /path/to/lms-analytics/data \
        --pattern '*_correct.xlsx' \
        --output-dir reports/data_profile
"""

from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path
from typing import Any

from openpyxl import load_workbook


def normalise(value: Any) -> str:
    """Return a compact, single-line representation for a spreadsheet value."""
    if value is None:
        return ""
    return " ".join(str(value).replace("\n", " ").split())


def first_populated_row(sheet, max_rows: int) -> tuple[int | None, list[str]]:
    """Return the first non-empty row in the first ``max_rows`` rows of a sheet."""
    for row_number, row in enumerate(
        sheet.iter_rows(min_row=1, max_row=max_rows, values_only=True), start=1
    ):
        values = [normalise(value) for value in row]
        if any(values):
            return row_number, values
    return None, []


def profile_workbook(path: Path, header_scan_rows: int) -> list[dict[str, Any]]:
    """Read structural metadata from each worksheet without writing to the source."""
    workbook = load_workbook(path, read_only=True, data_only=True)
    profiles: list[dict[str, Any]] = []
    try:
        for sheet in workbook.worksheets:
            header_row, header_values = first_populated_row(sheet, header_scan_rows)
            profiles.append(
                {
                    "file": path.name,
                    "sheet": sheet.title,
                    "max_rows": sheet.max_row,
                    "max_columns": sheet.max_column,
                    "first_populated_row": header_row,
                    "header_preview": " | ".join(header_values[:12]),
                }
            )
    finally:
        workbook.close()
    return profiles


def write_outputs(profiles: list[dict[str, Any]], errors: list[dict[str, str]], output_dir: Path) -> None:
    """Write JSON, CSV and Markdown inventories."""
    output_dir.mkdir(parents=True, exist_ok=True)
    payload = {"profiles": profiles, "errors": errors}
    (output_dir / "workbooks_profile.json").write_text(
        json.dumps(payload, ensure_ascii=False, indent=2) + "\n", encoding="utf-8"
    )

    fieldnames = ["file", "sheet", "max_rows", "max_columns", "first_populated_row", "header_preview"]
    with (output_dir / "workbooks_profile.csv").open("w", encoding="utf-8", newline="") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(profiles)

    workbook_count = len({profile["file"] for profile in profiles})
    markdown = [
        "# Structural inventory of LMS workbooks",
        "",
        f"Processed **{workbook_count}** workbooks and **{len(profiles)}** worksheets.",
        "",
        "| File | Sheet | Rows | Columns | First populated row | Header preview |",
        "| --- | --- | ---: | ---: | ---: | --- |",
    ]
    for profile in profiles:
        preview = profile["header_preview"].replace("|", "\\|")
        markdown.append(
            f"| {profile['file']} | {profile['sheet']} | {profile['max_rows']} | "
            f"{profile['max_columns']} | {profile['first_populated_row']} | {preview} |"
        )
    if errors:
        markdown.extend(["", "## Read errors", ""])
        markdown.extend(f"- `{error['file']}`: {error['error']}" for error in errors)
    (output_dir / "workbooks_profile.md").write_text("\n".join(markdown) + "\n", encoding="utf-8")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input-dir", type=Path, required=True, help="Directory containing XLSX files.")
    parser.add_argument("--output-dir", type=Path, required=True, help="Directory for generated inventories.")
    parser.add_argument("--pattern", default="*_correct.xlsx", help="Glob pattern for input files.")
    parser.add_argument("--header-scan-rows", type=int, default=20, help="Rows scanned for a header preview.")
    return parser.parse_args()


def main() -> None:
    args = parse_args()
    if not args.input_dir.is_dir():
        raise SystemExit(f"Input directory does not exist: {args.input_dir}")

    profiles: list[dict[str, Any]] = []
    errors: list[dict[str, str]] = []
    workbook_paths = sorted(args.input_dir.glob(args.pattern))
    if not workbook_paths:
        raise SystemExit(f"No files matching {args.pattern!r} in {args.input_dir}")

    for workbook_path in workbook_paths:
        try:
            profiles.extend(profile_workbook(workbook_path, args.header_scan_rows))
        except Exception as exc:  # retain a complete audit even if one file cannot be read
            errors.append({"file": workbook_path.name, "error": str(exc)})

    write_outputs(profiles, errors, args.output_dir)
    print(f"Profiled {len(workbook_paths)} workbooks; read errors: {len(errors)}")


if __name__ == "__main__":
    main()
