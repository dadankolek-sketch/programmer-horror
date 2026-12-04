#!/usr/bin/env python3
"""Write one sentence of programmer horror to entry.txt.

Output contract:
- The judge passes an output directory in MAKEFUN_OUTPUT_DIR; entry.txt lands
  inside that directory.
- When MAKEFUN_OUTPUT_DIR is unset or empty, the conventional mount point
  /output is used instead.
- If the chosen directory cannot be created (no permission, read-only mount),
  the run falls back to <repo>/output so a file is still produced.
- entry.txt holds exactly one line: the sentence, stripped of surrounding
  whitespace, and 1..MAX_CHARS characters long.
"""

import os
import sys
from pathlib import Path

SENTENCE = (
    "The deploy finished at 00:07 and the health check passed, which was "
    "strange, because we had deleted the health check in March."
)

MAX_CHARS = 280
REPO_DIR = Path(__file__).resolve().parent
FALLBACK_DIR = REPO_DIR / "output"


def output_dir():
    """Return the directory to write into.

    Uses MAKEFUN_OUTPUT_DIR, or /output when it is unset, and falls back to
    FALLBACK_DIR when the directory cannot be created. The returned directory
    exists on disk.
    """
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
        return target
    except OSError as exc:
        print(f"warning: cannot use {target} ({exc}); falling back to {FALLBACK_DIR}")
        FALLBACK_DIR.mkdir(parents=True, exist_ok=True)
        return FALLBACK_DIR


def write_entry(text=SENTENCE):
    """Strip the sentence, validate its length, and write it to entry.txt.

    Returns the written path, or None when the text is empty or longer than
    MAX_CHARS.
    """
    text = text.strip()
    if len(text) < 1 or len(text) > MAX_CHARS:
        print(f"error: sentence length {len(text)} is outside 1..{MAX_CHARS}")
        return None
    entry = output_dir() / "entry.txt"
    entry.write_text(text + "\n", encoding="utf-8")
    return entry


def main():
    sentence = SENTENCE.strip()
    if len(sentence) < 1 or len(sentence) > MAX_CHARS:
        print(f"error: sentence length {len(sentence)} is outside 1..{MAX_CHARS}")
        return 1
    entry = write_entry(sentence)
    if entry is None:
        return 1
    print(len(sentence))
    print(sentence)
    return 0


if __name__ == "__main__":
    sys.exit(main())
