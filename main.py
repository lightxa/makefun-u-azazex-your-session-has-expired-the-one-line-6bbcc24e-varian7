"""Write the expired-session one-liner to /output/entry.txt.

Deterministic and stdlib only. The joke is a single concrete betrayal:
the Remember me box kept the card, the address and the tracking
cookies, and dropped only the person.
"""

from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

LINE = (
    "Your session has expired, please log in again: 'Remember me' "
    "remembered your card, your address and 14 tracking cookies, "
    "just not you."
)


def checked(line: str) -> str:
    """Return the line only if it satisfies the one-line gate."""
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if not 1 <= len(line) <= 199:
        raise ValueError("entry must be 1 to 199 characters")
    if not line.strip():
        raise ValueError("entry must not be only whitespace")
    return line


def main() -> None:
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(checked(LINE), encoding="utf-8")


if __name__ == "__main__":
    main()
