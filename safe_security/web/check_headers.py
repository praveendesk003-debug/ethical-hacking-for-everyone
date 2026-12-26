"""Review a saved text copy of web response headers; no site is contacted."""

from __future__ import annotations

import argparse
from pathlib import Path

RECOMMENDED_HEADERS = {
    "content-security-policy": "Helps limit where a page can load scripts and other content from.",
    "strict-transport-security": "Tells browsers to use HTTPS for a site after HTTPS is correctly configured.",
    "x-content-type-options": "Helps stop browsers from guessing a different file type.",
    "referrer-policy": "Controls how much address information is shared when following links.",
    "permissions-policy": "Lets a site limit browser features such as camera or location access.",
}


def read_header_names(lines: list[str]) -> set[str]:
    """Get lowercase header names from copied header lines."""
    names: set[str] = set()
    for line in lines:
        name, separator, _value = line.partition(":")
        if separator and name.strip():
            names.add(name.strip().casefold())
    return names


def review_headers(lines: list[str]) -> list[str]:
    """Return educational notes about common defensive response headers."""
    present = read_header_names(lines)
    notes = []
    for name, purpose in RECOMMENDED_HEADERS.items():
        status = "found" if name in present else "not found in this sample"
        notes.append(f"{name}: {status}. {purpose}")
    notes.append("A missing header is a review prompt, not proof of a vulnerability.")
    notes.append("Header presence alone does not prove a site is secure.")
    return notes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="text file containing copied HTTP response headers")
    args = parser.parse_args()

    try:
        lines = args.file.read_text(encoding="utf-8").splitlines()
    except OSError as error:
        parser.error(f"could not read file: {error}")

    print(f"Header notes for local file: {args.file}")
    for note in review_headers(lines):
        print(f"- {note}")


if __name__ == "__main__":
    main()
