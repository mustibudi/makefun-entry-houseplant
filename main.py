"""Houseplant excuse entry.

Running this file writes one sentence, spoken by the plant itself,
to /output/entry.txt. The checks below keep the line inside the
brief: a single sentence on a single line, within the length cap.
"""

import os
from pathlib import Path

OUTPUT_PATH = Path("/output/entry.txt")

ENTRY_TEXT = (
    "I did not die dramatically, I simply followed your care plan exactly: "
    "'water sometimes', delivered by a neighbour who watered the plastic "
    "plant twice and a cat using my pot as a litter tray."
)


def check_entry(text: str) -> str:
    """Return the entry unchanged, or raise if it breaks the brief."""
    if not text.strip():
        raise ValueError("entry text must not be empty")
    if "\n" in text or "\r" in text:
        raise ValueError("entry text must stay on one line")
    if len(text) > 200:
        raise ValueError("entry text must be at most 200 characters")
    if not text.endswith(".") or text.count(".") != 1:
        raise ValueError("entry text must be exactly one sentence")
    return text


def main() -> None:
    text = check_entry(ENTRY_TEXT)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(text, encoding="utf-8")
    os.chmod(OUTPUT_PATH, 0o644)


if __name__ == "__main__":
    main()
