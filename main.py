#!/usr/bin/env python3
"""What an Empty Coffee Cup Would Text You at 3 PM.

Writes the mug's text message to $MAKEFUN_OUTPUT_DIR/entry.txt
(default /output/entry.txt). The gate accepts UTF-8 text of
1 to 160 characters, not only white space.

The joke: the human keeps lifting the empty mug hoping it has
refilled itself. Candidate lines and scoring are in SELECTION.md.
"""

import os
from pathlib import Path

LINE = (
    "You've lifted me four times hoping I'd refilled myself. "
    "I admire the faith, but I'm a mug, not a miracle. "
    "It's 3pm: kitchen, hot coffee, up to the chip."
)


def main() -> None:
    assert 1 <= len(LINE) <= 160, "outside the 160-character gate"
    assert LINE.strip() and "\n" not in LINE, "must be one message"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
