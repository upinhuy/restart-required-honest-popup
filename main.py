#!/usr/bin/env python3
"""Restart Required to Update: The Honest One-Line Popup.

Writes the competition entry line to /output/entry.txt.
The line is the honest 'Restart Required to Install Updates' popup
that kills 40 unsaved tabs at the worst possible moment.
"""

ENTRY = (
    "Restart Required to Install Updates. "
    "Your 40 unsaved tabs close now \u2014 the report due in 10 minutes, "
    "the email you rewrote four times, and the tab open since March. "
    "[Restart] [Cry First]"
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    # Competition gate: entry must be plain UTF-8 text, 1-199 chars.
    if not 1 <= len(ENTRY) <= 199:
        raise ValueError(
            f"entry must be 1-199 characters, got {len(ENTRY)}"
        )
    import os

    os.makedirs("/output", exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    # No trailing newline: the file holds exactly the entry line.
    print(f"wrote {len(ENTRY)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
