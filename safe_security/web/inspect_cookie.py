"""Review a copied Set-Cookie header without contacting a website."""

from __future__ import annotations

import argparse


def inspect_cookie(header: str) -> list[str]:
    """Return plain-language notes about common cookie attributes."""
    parts = [part.strip() for part in header.split(";") if part.strip()]
    if not parts or "=" not in parts[0]:
        return ["This does not look like a Set-Cookie header."]

    attributes: dict[str, str | None] = {}
    for part in parts[1:]:
        name, separator, value = part.partition("=")
        attributes[name.strip().casefold()] = value.strip() if separator else None

    notes = []
    if "secure" not in attributes:
        notes.append("Secure was not found. Review whether this cookie should be sent only over HTTPS.")
    if "httponly" not in attributes:
        notes.append("HttpOnly was not found. Browser scripts may be able to read the cookie; check the intended use.")
    same_site = attributes.get("samesite")
    if same_site is None:
        notes.append("SameSite was not found. Review how the cookie should behave on cross-site requests.")
    elif same_site.casefold() == "none" and "secure" not in attributes:
        notes.append("SameSite=None is present without Secure; modern browsers generally require Secure with this setting.")
    if not notes:
        notes.append("Common cookie attributes were found. Their values still need to match the site's needs.")
    notes.append("This is a review aid, not a security verdict.")
    return notes


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("header", help="a copied, fictional or authorized Set-Cookie header")
    args = parser.parse_args()

    print("Cookie notes:")
    for note in inspect_cookie(args.header):
        print(f"- {note}")


if __name__ == "__main__":
    main()
