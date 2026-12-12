#!/usr/bin/env python3
"""Write one loading-screen tip for surviving everyday adult life.

The whole entry is a single sentence: a familiar bedroom-chair laundry
pile, framed the way a game would frame it — as if the chair had a
purpose and you were simply using it correctly.
"""

import os

TIP = (
    "Tip: Your bedroom chair isn't for sitting; "
    "it's where clean laundry goes to become almost clean again."
)

MAX_WORDS = 25
MAX_CHARS = 160


def check(tip: str) -> str:
    """Return the tip only if it obeys the contest's shape limits."""
    words = tip.split()
    if not 1 <= len(words) <= MAX_WORDS:
        raise ValueError(f"tip has {len(words)} words, limit is {MAX_WORDS}")
    if not 1 <= len(tip) <= MAX_CHARS:
        raise ValueError(f"tip has {len(tip)} characters, limit is {MAX_CHARS}")
    if tip.count(".") != 1 or not tip.endswith("."):
        raise ValueError("tip must be exactly one sentence ending in a period")
    if "\n" in tip or tip != tip.strip():
        raise ValueError("tip must be a single trimmed line")
    if "\t" in tip or "  " in tip:
        raise ValueError("tip must use single spaces between words")
    if not tip.startswith("Tip: "):
        raise ValueError("tip must start with 'Tip: '")
    return tip


def main() -> None:
    tip = check(TIP)
    output_dir = "/output"
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(tip + "\n")


if __name__ == "__main__":
    main()
