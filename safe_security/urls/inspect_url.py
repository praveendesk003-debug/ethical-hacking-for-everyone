"""Explain visible URL clues without connecting to the address."""

from __future__ import annotations

import argparse
from urllib.parse import urlsplit


def inspect_url(value: str) -> list[str]:
    """Return plain-language observations about a URL string.

    This function parses text only. It performs no DNS lookup or web request,
    and its observations are clues rather than a safety verdict.
    """
    address = value.strip()
    if not address:
        return ["Enter a URL to inspect."]

    try:
        parts = urlsplit(address)
        host = parts.hostname
        port = parts.port
    except ValueError as error:
        return [f"Could not read this address: {error}"]

    notes: list[str] = []
    scheme = parts.scheme.casefold()

    if scheme not in {"http", "https"}:
        notes.append("This does not look like a complete web address beginning with http:// or https://.")
    if not host:
        notes.append("No website name was found after the address scheme.")
        return notes
    if parts.username is not None or parts.password is not None:
        notes.append("The address contains text before the @ sign. Check the real website name after @.")
    if scheme == "http":
        notes.append("This address uses HTTP, which does not encrypt the connection. Do not enter private information.")
    elif scheme == "https":
        notes.append("HTTPS is present. It encrypts the connection, but does not prove the website is trustworthy.")
    if any(label.startswith("xn--") for label in host.casefold().split(".")):
        notes.append("A website-name section uses an internationalized encoding. Compare it carefully with the address you expected.")
    if port not in (None, 80, 443):
        notes.append(f"This address uses the less common port {port}. That may be expected, but check the source.")
    if not notes:
        notes.append("No basic format clues stood out. This is not a guarantee that the address is safe.")

    return notes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("url", help="a URL copied as text; it will not be opened")
    args = parser.parse_args()

    parts = urlsplit(args.url.strip())
    print(f"Address: {args.url.strip()}")
    print(f"Website name: {parts.hostname or 'not found'}")
    print("Review points:")
    for note in inspect_url(args.url):
        print(f"- {note}")
    print("Reminder: this is a clue checker, not a safety verdict.")


if __name__ == "__main__":
    main()
