#!/usr/bin/env python3
"""The Fridge Texts at 3AM: one text message from the fridge to its owner."""

import os
from pathlib import Path

TEXT = (
    "u up? you've opened me four times in ten minutes. nothing changed. "
    "i'm a fridge, not a slot machine."
)


def main() -> None:
    assert TEXT, "entry must be non-empty"
    assert "\n" not in TEXT and "\r" not in TEXT, "entry must be a single line"
    assert 1 <= len(TEXT) <= 160, "entry must be 1-160 characters"

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
