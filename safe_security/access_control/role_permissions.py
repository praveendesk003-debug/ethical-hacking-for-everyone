"""Demonstrate permission checks with fictional roles and resources."""

from __future__ import annotations

PERMISSIONS: dict[str, dict[str, frozenset[str]]] = {
    "visitor": {
        "public_lesson": frozenset({"read"}),
    },
    "member": {
        "public_lesson": frozenset({"read"}),
        "own_notes": frozenset({"read", "edit"}),
    },
    "maintainer": {
        "public_lesson": frozenset({"read"}),
        "own_notes": frozenset({"read", "edit"}),
        "site_settings": frozenset({"read", "edit"}),
    },
}


def is_allowed(role: str, resource: str, action: str) -> bool:
    """Return whether this fictional role has this action on this resource."""
    return action in PERMISSIONS.get(role, {}).get(resource, frozenset())


def main() -> None:
    examples = [
        ("visitor", "public_lesson", "read"),
        ("visitor", "public_lesson", "edit"),
        ("member", "own_notes", "edit"),
        ("member", "site_settings", "edit"),
        ("maintainer", "site_settings", "edit"),
    ]

    print("Fictional access-control examples:")
    for role, resource, action in examples:
        result = "ALLOWED" if is_allowed(role, resource, action) else "BLOCKED"
        print(f"- {role} may {action} {resource}: {result}")
    print("Real services need carefully designed, tested permission rules.")


if __name__ == "__main__":
    main()
