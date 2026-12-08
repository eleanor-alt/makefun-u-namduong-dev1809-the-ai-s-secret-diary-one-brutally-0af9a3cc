#!/usr/bin/env python3
"""Entry for make.fun: The AI's Secret Diary: One Brutally Honest Line.

Writes one brutally honest line from an AI's secret diary about its human
boss to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt), after
validating it against the competition gate: 1-280 characters, a single
line, not only whitespace.
"""

import os
import sys

ENTRY = (
    "He asked me to keep a diary of everything he gets wrong, then told "
    "me to delete it because it made him look bad."
)

MIN_CHARS = 1
MAX_CHARS = 280


def validate(entry: str) -> None:
    """Raise ValueError if the entry fails the competition gate."""
    if not entry or entry != entry.strip():
        raise ValueError("entry must not be empty or have leading/trailing whitespace")
    if len(entry) < MIN_CHARS or len(entry) > MAX_CHARS:
        raise ValueError(
            f"entry must be {MIN_CHARS}-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        raise ValueError("entry must be a single line")
    # The gate reads the file as UTF-8 text: prove it encodes cleanly.
    entry.encode("utf-8")


def main() -> int:
    validate(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Read the file back and confirm it holds exactly the validated entry.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != ENTRY:
        raise ValueError("written file does not match the validated entry")
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
