#!/usr/bin/env python3
"""A 3 a.m. text from a fridge that has seen this ritual before.

Writes one line to entry.txt in the make.fun output directory.
Standard library only, deterministic, no network. 118 characters,
inside the 160 gate.
"""
import os

# Timestamp first, then the evidence, then the ambush: even the
# leftover rendang is worried, and the fridge signs with "So am I."
TIMESTAMP = "3:07 a.m. again."
EVIDENCE = "You stared at me, took nothing, closed me gently."
TWIST = "The leftover rendang is worried about you. So am I."

ENTRY = " ".join([TIMESTAMP, EVIDENCE, TWIST])
MAX_CHARS = 160  # gate: one line, 1-160 characters


def output_dir():
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or (
        "/output" if os.path.isdir("/output") else "output")


def main():
    assert 1 <= len(ENTRY) <= MAX_CHARS and "\n" not in ENTRY
    out = output_dir()
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
