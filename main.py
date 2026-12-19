"""Emit the cold brew concentrate formula as entry.txt.

The recipe is a single line sized for the competition gate:
exact brew weights up front, one steep instruction, the
anti-bitterness filtering rule with its reason, then the
serving dilution in grams and the fridge life.
"""

import os
from pathlib import Path

FORMULA = (
    "100g breadcrumb-coarse coffee + 800g 20C water; stir once, steep 16h. "
    "Paper-filter, never squeeze: pressure pushes bitter fines. "
    "Serve 100g + 100g milk/water; keeps 7d fridge."
)


def output_path() -> Path:
    """Resolve where entry.txt belongs for this run."""
    configured = os.environ.get("MAKEFUN_OUTPUT_DIR")
    folder = Path(configured) if configured else Path("/output")
    folder.mkdir(parents=True, exist_ok=True)
    return folder / "entry.txt"


def main() -> None:
    # Gate self-check: the entry must stay within 1-180 characters.
    assert 1 <= len(FORMULA) <= 180, f"formula is {len(FORMULA)} chars"
    destination = output_path()
    destination.write_text(FORMULA, encoding="utf-8")
    print(f"wrote {destination} ({len(FORMULA)} chars)")


if __name__ == "__main__":
    main()
