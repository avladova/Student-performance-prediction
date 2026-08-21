#!/usr/bin/env python3
"""Validate the repository structure without executing notebooks.

The check ensures that the required documentation exists, notebooks are valid JSON,
legacy raw-GitHub links are absent, and referenced local CSV files are present.
"""

from __future__ import annotations

import json
import re
import sys
from pathlib import Path

REQUIRED_PATHS = (
    "README.md",
    "requirements.txt",
    "docs/data_catalog.md",
    "docs/literature_review_ru.md",
    "docs/methodology_ru.md",
    "docs/sources_manifest.md",
    "reports/README.md",
)
DATA_PATH_PATTERN = re.compile(r"data/legacy/[A-Za-z0-9_\-]+\.csv")
LEGACY_URL = "raw.githubusercontent.com/avladova/Student-performance-prediction/main"


def main() -> int:
    root = Path(__file__).resolve().parents[1]
    errors: list[str] = []

    for relative_path in REQUIRED_PATHS:
        if not (root / relative_path).is_file():
            errors.append(f"Missing required file: {relative_path}")

    notebooks = sorted((root / "notebooks").glob("*.ipynb"))
    if not notebooks:
        errors.append("No notebooks found in notebooks/")

    referenced_data: set[str] = set()
    for notebook_path in notebooks:
        try:
            text = notebook_path.read_text(encoding="utf-8")
            json.loads(text)
        except (OSError, json.JSONDecodeError) as exc:
            errors.append(f"Invalid notebook JSON: {notebook_path.name}: {exc}")
            continue
        if LEGACY_URL in text:
            errors.append(f"Legacy raw-GitHub URL remains in {notebook_path.name}")
        referenced_data.update(DATA_PATH_PATTERN.findall(text))

    for relative_path in sorted(referenced_data):
        if not (root / relative_path).is_file():
            errors.append(f"Notebook references missing data file: {relative_path}")

    print(f"Notebooks checked: {len(notebooks)}")
    print(f"Local data paths checked: {len(referenced_data)}")
    if errors:
        print("Validation failed:")
        print("\n".join(f"- {error}" for error in errors))
        return 1
    print("Repository validation passed.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
