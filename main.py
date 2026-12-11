#!/usr/bin/env python3
"""Write the crispy-rice recipe entry to /output/entry.txt.

The bounty gate accepts exactly one UTF-8 text of 1 to 160
characters that is not only whitespace. This module keeps the
recipe line in one place, checks every gate condition explicitly
(blankness, length, single-line shape, UTF-8 encodability), and
only then writes the file, creating /output first if needed.
"""

from pathlib import Path

ENTRY_LINE = (
    "Crispy rice: 2 cups leftover rice, 2 eggs, 1 tbsp soy — "
    "press flat in a hot oiled pan, don't touch for 6 minutes, "
    "flip once: shattering crust, custardy middle."
)

OUTPUT_PATH = Path("/output/entry.txt")
MIN_LENGTH = 1
MAX_LENGTH = 160


def validate_entry(text: str) -> str:
    """Return ``text`` unchanged if it passes the gate, else raise.

    Checks, in order: the text is not blank, it is a single line
    with no surrounding whitespace to trim, its character count
    is within the allowed range, and it encodes cleanly as UTF-8.
    """
    if not text.strip():
        raise ValueError("entry must not be blank or only whitespace")
    if text != text.strip() or "\n" in text or "\r" in text:
        raise ValueError("entry must be one line with no outer whitespace")
    if not MIN_LENGTH <= len(text) <= MAX_LENGTH:
        raise ValueError(
            f"entry must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(text)}"
        )
    text.encode("utf-8")  # raises UnicodeEncodeError if not encodable
    return text


def write_entry(text: str, destination: Path = OUTPUT_PATH) -> Path:
    """Validate ``text`` and write it to ``destination`` as UTF-8."""
    line = validate_entry(text)
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    return destination


def main() -> None:
    write_entry(ENTRY_LINE)


if __name__ == "__main__":
    main()
