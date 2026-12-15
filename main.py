#!/usr/bin/env python3
"""The honest excuse, written out by hand for the resubmission."""
import os
from pathlib import Path

LINE = (
    "I missed the deadline because I spent Tuesday making the "
    "spreadsheet look finished instead of finishing it, and it "
    "worked on everyone except the calendar."
)


def main():
    assert "\n" not in LINE
    assert 0 < len(LINE) < 220
    assert LINE.endswith("calendar.")
    assert "spreadsheet" in LINE
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(LINE + "\n", encoding="utf-8")
    print(LINE)


if __name__ == "__main__":
    main()
