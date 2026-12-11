"""Restart Required to Update: the honest one-line popup."""

from pathlib import Path

LINE = 'Restart required: I found your 40 unsaved tabs, a half-written resignation letter, and the one spreadsheet cell holding the company together — shall I close them all for a font update?'

assert 1 <= len(LINE) <= 199
assert "\n" not in LINE and "\r" not in LINE

out = Path("/output/entry.txt")
out.parent.mkdir(parents=True, exist_ok=True)
out.write_text(LINE, encoding="utf-8")
print(f"Wrote {len(LINE)} chars to /output/entry.txt")
