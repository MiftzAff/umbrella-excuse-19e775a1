#!/usr/bin/env python3
"""Write the umbrella's one-sentence excuse to /output/entry.txt.

Push line chosen from 48 fresh variants by tournament vs the bombed
blind1 line and generic controls: a three-dollar checkout umbrella
expected to win a duel with a thunderstorm.

For local testing, set ENTRY_OUTPUT to an alternate path; the grader
environment leaves it unset, so the default /output/entry.txt is used.
"""

import os
from pathlib import Path

SENTENCE = (
    "You held me like a sword, ran like a fugitive, and expected a "
    "three-dollar checkout umbrella to win a duel with a thunderstorm."
)


def main() -> None:
    output = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(SENTENCE, encoding="utf-8")


if __name__ == "__main__":
    main()
