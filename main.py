#!/usr/bin/env python3
"""Your Houseplant's One-Line Review of You — make.fun entry.

Writes one line (at most 199 characters) to /output/entry.txt: the
performance review a houseplant would give its caretaker, in the
plant's own voice — honest about the watering, the light, the neglect.

Pure Python standard library only; no third-party packages, no network.
"""

import os
import sys

LINE = (
    "Performance review: he waters me like he's defusing a bomb — rarely, "
    "nervously, and only after Googling whether I'm already dead. Two stars. "
    "Nice window, though."
)

OUTPUT_PATH = "/output/entry.txt"


MAX_CHARS = 199


def validate(line: str) -> str | None:
    """Return an error message when the line breaks the gate, else None."""
    if not 1 <= len(line) <= MAX_CHARS:
        return f"line is {len(line)} characters, must be 1-{MAX_CHARS}"
    if line != line.strip() or not line.strip():
        return "line must not be only whitespace"
    if "\n" in line or "\r" in line:
        return "line must be a single line"
    return None


def main() -> int:
    error = validate(LINE)
    if error is not None:
        print(error, file=sys.stderr)
        return 1

    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE)

    print(f"Wrote {len(LINE)} characters to {OUTPUT_PATH}:")
    print(LINE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
