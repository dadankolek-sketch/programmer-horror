#!/usr/bin/env python3
"""Write one sentence of programmer horror to entry.txt."""

import os
import sys
from pathlib import Path

SENTENCE = (
    "The deploy finished at 00:07 and the health check passed, which was "
    "strange, because we had deleted the health check in March."
)

MAX_LENGTH = 280
REPO_DIR = Path(__file__).resolve().parent
FALLBACK_DIR = REPO_DIR / "output"


def choose_output_dir():
    """Pick the output directory, falling back to the repo folder on failure."""
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
        return target
    except OSError as exc:
        print(f"warning: cannot use {target} ({exc}); falling back to {FALLBACK_DIR}")
        FALLBACK_DIR.mkdir(parents=True, exist_ok=True)
        return FALLBACK_DIR


def write_entry(text=SENTENCE):
    """Validate the sentence and write it to entry.txt."""
    if len(text) < 1 or len(text) > MAX_LENGTH:
        print(f"error: sentence length {len(text)} is outside 1..{MAX_LENGTH}")
        return None
    out_dir = choose_output_dir()
    entry = out_dir / "entry.txt"
    entry.write_text(text + "\n", encoding="utf-8")
    return entry


def main():
    if len(SENTENCE) < 1 or len(SENTENCE) > MAX_LENGTH:
        print(f"error: sentence length {len(SENTENCE)} is outside 1..{MAX_LENGTH}")
        return 1
    entry = write_entry(SENTENCE)
    if entry is None:
        return 1
    print(len(SENTENCE))
    print(SENTENCE)
    return 0


if __name__ == "__main__":
    sys.exit(main())
