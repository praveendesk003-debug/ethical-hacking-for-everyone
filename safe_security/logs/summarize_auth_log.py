"""Summarize a local CSV of fictional sign-in events."""

from __future__ import annotations

import argparse
import csv
from collections import Counter
from pathlib import Path

SAMPLE_FILE = Path(__file__).resolve().parents[1] / "examples" / "auth_events.csv"
REQUIRED_COLUMNS = {"timestamp", "user", "result", "source"}


def summarize(path: Path) -> tuple[int, Counter[str], Counter[str]]:
    """Count failed rows by source and user in a local CSV file."""
    by_source: Counter[str] = Counter()
    by_user: Counter[str] = Counter()
    total = 0

    with path.open(newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        if not reader.fieldnames or not REQUIRED_COLUMNS.issubset(reader.fieldnames):
            missing = sorted(REQUIRED_COLUMNS - set(reader.fieldnames or []))
            raise ValueError(f"CSV is missing required columns: {', '.join(missing)}")

        for row in reader:
            total += 1
            if row["result"].strip().casefold() in {"fail", "failed", "failure"}:
                by_source[row["source"].strip()] += 1
                by_user[row["user"].strip()] += 1

    return total, by_source, by_user


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?", type=Path, default=SAMPLE_FILE, help="local CSV file (default: fictional sample)")
    args = parser.parse_args()

    try:
        total, by_source, by_user = summarize(args.file)
    except (OSError, ValueError) as error:
        parser.error(str(error))

    print(f"Rows reviewed: {total}")
    print("Failed sign-ins by source:")
    for source, count in by_source.most_common():
        print(f"  {source or '(blank source)'}: {count}")
    print("Failed sign-ins by account:")
    for user, count in by_user.most_common():
        print(f"  {user or '(blank user)'}: {count}")
    print("Repeated failures are a clue to review, not proof of an attack.")


if __name__ == "__main__":
    main()
