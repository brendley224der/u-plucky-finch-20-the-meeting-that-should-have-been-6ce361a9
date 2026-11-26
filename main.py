#!/usr/bin/env python3
"""The Meeting That Should Have Been an Email.

Writes one line -- a single joke about a meeting that should have been
an email -- to /output/entry.txt. Pure Python standard library only,
fully deterministic: the same line every run.
"""

import os

LINE = (
    "We spent an hour in a meeting deciding whether the meeting should "
    "have been an email; the minutes just say yes."
)


def main() -> None:
    if not 1 <= len(LINE) <= 200:
        raise SystemExit("entry line must be 1 to 200 characters")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be a single line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
