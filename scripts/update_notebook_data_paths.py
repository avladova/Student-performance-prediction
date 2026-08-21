#!/usr/bin/env python3
"""Update data-source paths in notebooks after the repository reorganisation.

The script performs literal, idempotent replacements without parsing and rewriting
notebook JSON, thereby preserving cell outputs and formatting. Execute it from any
working directory; notebook paths are resolved relative to the repository root.
"""

from __future__ import annotations

from pathlib import Path

REPLACEMENTS = {
    "https://raw.githubusercontent.com/avladova/Student-performance-prediction/main/Scores.csv": "data/legacy/scores.csv",
    "https://raw.githubusercontent.com/avladova/Student-performance-prediction/main/merged.csv": "data/legacy/merged_features.csv",
    "https://raw.githubusercontent.com/avladova/Student-performance-prediction/main/engl_groups.csv": "data/legacy/english_groups.csv",
    "https://raw.githubusercontent.com/avladova/Student-performance-prediction/main/rus_groups.csv": "data/legacy/russian_groups.csv",
    "../data/legacy/scores.csv": "data/legacy/scores.csv",
    "../data/legacy/merged_features.csv": "data/legacy/merged_features.csv",
    "../data/legacy/english_groups.csv": "data/legacy/english_groups.csv",
    "../data/legacy/russian_groups.csv": "data/legacy/russian_groups.csv",
}


def main() -> None:
    repository_root = Path(__file__).resolve().parents[1]
    total_replacements = 0
    for notebook_path in sorted((repository_root / "notebooks").glob("*.ipynb")):
        original = notebook_path.read_text(encoding="utf-8")
        updated = original
        replacements = 0
        for former, current in REPLACEMENTS.items():
            replacements += updated.count(former)
            updated = updated.replace(former, current)
        if replacements:
            notebook_path.write_text(updated, encoding="utf-8")
        print(f"{notebook_path.name}: {replacements} replacements")
        total_replacements += replacements
    print(f"Total replacements: {total_replacements}")


if __name__ == "__main__":
    main()
