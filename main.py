"""Houseplant Birthday: one tiny invented holiday for today.

Writes a name plus a one-line celebration, at most 140 characters,
to /output/entry.txt for the grader.
"""

import os

ENTRY = (
    "Houseplant Birthday: put one candle in its pot, sing quietly, "
    "and water the guest of honor before yourself."
)
MAX_CHARS = 140


def validated_entry() -> str:
    """Return the entry after checking the 1 to 140 character gate."""
    text = ENTRY.strip()
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 140 characters")
    if "\n" in text:
        raise ValueError("entry must be one line")
    return text


def write_entry(text: str) -> None:
    """Write the entry to the grader path, with a local fallback."""
    candidates = ["/output/entry.txt", "entry.txt"]
    last_error = None
    for path in candidates:
        try:
            directory = os.path.dirname(path)
            if directory:
                os.makedirs(directory, exist_ok=True)
            with open(path, "w", encoding="utf-8") as handle:
                handle.write(text)
            return
        except OSError as error:
            last_error = error
    raise OSError("could not write entry.txt") from last_error


def main() -> None:
    write_entry(validated_entry())


if __name__ == "__main__":
    main()
