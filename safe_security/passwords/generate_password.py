"""Generate a random password locally with Python's secure random source."""

from __future__ import annotations

import argparse
import secrets
import string

GROUPS = (
    string.ascii_lowercase,
    string.ascii_uppercase,
    string.digits,
    "!#$%&()*+,-./:;=?@[]^_{|}~",
)


def generate_password(length: int = 20) -> str:
    """Create a password with at least one character from each group."""
    if length < 16:
        raise ValueError("Choose at least 16 characters for this example.")

    alphabet = "".join(GROUPS)
    rng = secrets.SystemRandom()
    characters = [rng.choice(group) for group in GROUPS]
    characters.extend(rng.choice(alphabet) for _ in range(length - len(characters)))
    rng.shuffle(characters)
    return "".join(characters)


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--length", type=int, default=20, help="password length (16 or more; default: 20)")
    args = parser.parse_args()

    try:
        password = generate_password(args.length)
    except ValueError as error:
        parser.error(str(error))

    print(password)
    print("Save it directly in a password manager. Do not reuse it or share it in chat.")


if __name__ == "__main__":
    main()
