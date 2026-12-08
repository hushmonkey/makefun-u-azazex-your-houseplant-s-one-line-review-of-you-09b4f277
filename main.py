#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "Two stars: you water me by rumor, chase the light for photos, call my survival low-maintenance — I stay alive mainly to embarrass you at dinner parties."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
