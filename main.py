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


def main() -> int:
    if not 1 <= len(LINE) <= 199:
        print(f"line is {len(LINE)} characters, must be 1-199", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or not LINE.strip():
        print("line must not be only whitespace", file=sys.stderr)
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
