#!/usr/bin/env python3
"""3 a.m. fridge text: concern, with a rendang witness.

Stdlib only, deterministic, writes entry.txt to MAKEFUN_OUTPUT_DIR.
"""
import os

LINE = (
    "3:07 a.m. again. You stared at me, took nothing, closed me gently. "
    "The leftover rendang is worried about you. So am I."
)
LIMIT = 160  # gate one line 1-160; rendang is the witness


def emit(text):
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not folder:
        folder = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text + "\n")


def main():
    assert 1 <= len(LINE) <= LIMIT and "\n" not in LINE
    emit(LINE)
    print(f"{len(LINE)} chars: {LINE}")


if __name__ == "__main__":
    main()
