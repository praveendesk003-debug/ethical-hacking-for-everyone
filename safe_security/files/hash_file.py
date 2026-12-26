"""Calculate or compare a local file's SHA-256 digest."""

from __future__ import annotations

import argparse
import hashlib
import hmac
from pathlib import Path


def sha256_file(path: Path) -> str:
    """Return the SHA-256 digest for a local file, read in small chunks."""
    digest = hashlib.sha256()
    with path.open("rb") as file:
        for chunk in iter(lambda: file.read(1024 * 1024), b""):
            digest.update(chunk)
    return digest.hexdigest()


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", type=Path, help="path to a file on this computer")
    parser.add_argument("--expect", help="optional SHA-256 value to compare with")
    args = parser.parse_args()

    try:
        actual = sha256_file(args.file)
    except OSError as error:
        parser.error(f"could not read file: {error}")

    print(f"SHA-256: {actual}")
    if args.expect:
        matches = hmac.compare_digest(actual.casefold(), args.expect.strip().casefold())
        print(f"Matches expected value: {'yes' if matches else 'no'}")


if __name__ == "__main__":
    main()
