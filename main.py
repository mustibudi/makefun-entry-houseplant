"""The houseplant gets the last word.

Running this writes its one-sentence excuse to /output/entry.txt.
"""

import os
from pathlib import Path

OUTPUT = Path("/output/entry.txt")

LINE = (
    "I survived nine days without water, then you came home holding a "
    "cactus from Lisbon and called it 'the low-maintenance one'."
)


def check(text: str) -> str:
    """One sentence, one line, at most 200 characters — or no entry."""
    if "\n" in text or len(text) > 200:
        raise ValueError("keep it to one short line")
    if text.count(".") != 1 or not text.endswith("."):
        raise ValueError("exactly one sentence, please")
    return text


def main() -> None:
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(check(LINE), encoding="utf-8")
    os.chmod(OUTPUT, 0o644)


if __name__ == "__main__":
    main()
