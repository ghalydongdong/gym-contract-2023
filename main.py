#!/usr/bin/env python3
"""Worst advice followed: specific detail, cost last."""
from pathlib import Path
PARTS = ("Dad said sign contracts without reading them, so the gym ",
         "has billed me $19 monthly since I moved away in 2023.")
def emit():
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text("".join(PARTS), encoding="utf-8")
if __name__ == "__main__":
    emit()
