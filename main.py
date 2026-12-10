#!/usr/bin/env python3
"""Session-expired one-liner entry.

Writes exactly one line (at most 199 characters) to /output/entry.txt:
the 'your session has expired, please log in again' notice, rewritten
to be as funny and as painful as possible.

Stdlib only. Paths are resolved from this file, never from the
working directory.
"""

import os

LINE = (
    "Your session expired while you were reading this sentence: "
    "your cart, your unsaved draft, and forty minutes of your life are gone. "
    "Please log in again and do it all twice."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    if not 1 <= len(LINE) <= 199:
        raise SystemExit("entry line must be 1-199 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
