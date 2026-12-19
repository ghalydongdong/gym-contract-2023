#!/usr/bin/env python3
"""Worst advice followed: specific detail, cost last."""
from pathlib import Path
PARTS = ("Dad said sign contracts without reading them, so the gym ",
         "has billed me $19 monthly since I moved away in 2023.")
def build_line():
    line = "".join(PARTS).strip()
    assert line.endswith("2023."), line
    assert "$19" in line
    assert "\n" not in line
    assert len(line) <= 140, len(line)
    return line
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(build_line(), encoding="utf-8")
if __name__ == "__main__":
    emit()
