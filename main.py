#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes a single brutally honest line — the 'Restart Required to
Install Updates' notification, saying out loud what it actually does
to your 40 unsaved tabs — to /output/entry.txt.

Deterministic, Python 3.13 standard library only, no network, no
input files. The line is 170 characters, one line, UTF-8.
"""

import os

# The entry: a popup that finally tells the truth. It names the exact
# stakes (40 unsaved tabs, the report due at 9, three hours of work),
# then admits the snooze button is a lie: it comes back at 3 a.m.,
# mid-save, the worst possible moment.
LINE = (
    "Restart required to install updates. Your 40 unsaved tabs, the "
    "report due at 9, and 3 hours of unsaved work will be gone. "
    "Snooze once \u2014 we'll be back at 3 a.m., mid-save."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 199
    # characters, not only whitespace, and exactly one line.
    if not 1 <= len(LINE) <= 199:
        raise SystemExit("entry line must be 1-199 characters")
    if not LINE.strip():
        raise SystemExit("entry line must not be only whitespace")
    if "\n" in LINE or "\r" in LINE:
        raise SystemExit("entry line must be exactly one line")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    # Self-check: read back what we wrote and confirm the gate holds.
    with open("/output/entry.txt", encoding="utf-8") as f:
        written = f.read()
    assert written == LINE, "entry.txt content differs from the line"
    assert 1 <= len(written) <= 199, "entry.txt fails the 1-199 char gate"
    print(LINE)


if __name__ == "__main__":
    main()
