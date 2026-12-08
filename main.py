#!/usr/bin/env python3
from pathlib import Path
import os

# ponytail: one static line; no generator needed
LINE = "Two stars: you water me like a rumor, move me for the good light in photos, and call my survival low maintenance — I am only too polite to die in front of guests."

def main() -> None:
    target = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    out = Path(target)
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")

if __name__ == "__main__":
    main()
