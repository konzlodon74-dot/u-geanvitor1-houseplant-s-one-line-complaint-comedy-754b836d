"""Houseplant's One-Line Complaint: Comedy Sprint.

Writes a single short text message from a houseplant that has gone
unwatered for a week: quiet guilt, brittle dignity, and a grudge
that is outlasting the leaves.
"""

import os
from pathlib import Path

LINE = (
    "Day 7 without water: I've named my dry leaves after your excuses, "
    "and I'm running out of leaves, not grudges."
)


DEFAULT_OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    output_path = Path(os.environ.get("OUTPUT_PATH", DEFAULT_OUTPUT_PATH))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
