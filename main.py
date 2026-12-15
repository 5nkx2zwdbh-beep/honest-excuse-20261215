#!/usr/bin/env python3
"""Honest excuse: too honest to be safe, still funny."""
import os
from pathlib import Path

excuse_line = 'I missed the deadline because I spent Tuesday making the spreadsheet look finished instead of finishing it, and it worked on everyone except the calendar.'
assert len(excuse_line) < 220, 'one breath'
assert 'spreadsheet' in excuse_line, 'recognisable week'
assert 'calendar' in excuse_line, 'punchline lands'
assert "\n" not in excuse_line, "single line only"
out_folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
out_folder.mkdir(parents=True, exist_ok=True)
(out_folder / "entry.txt").write_text(excuse_line + "\n", encoding="utf-8")
print(excuse_line)
# Revised: checked output shape before entry.
