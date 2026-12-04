"""Write one sentence of programmer horror to the output directory.

The entry text lives in SENTENCE. Running this program writes it to
entry.txt inside the directory named by MAKEFUN_OUTPUT_DIR, or /output when
that variable is unset, so the grader finds the file the judge reads.
"""

import os
import pathlib
import sys

SENTENCE = (
    "The deploy finished at 00:07 and the health check passed, which was strange, "
    "because we had deleted the health check in March."
)

MAX_CHARS = 280
REPO_OUTPUT = pathlib.Path(__file__).resolve().parent / "output"


def output_dir() -> pathlib.Path:
    """Return the directory the entry is written to, creating it if needed.

    MAKEFUN_OUTPUT_DIR wins; /output is the grader's path. A read-only root
    falls back to the repository's own output folder.
    """
    target = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    try:
        target.mkdir(parents=True, exist_ok=True)
    except OSError:
        target = REPO_OUTPUT
        target.mkdir(parents=True, exist_ok=True)
    return target


def main() -> int:
    text = SENTENCE.strip()
    if not text or len(text) > MAX_CHARS:
        print(f"entry must be 1 to {MAX_CHARS} characters, got {len(text)}", file=sys.stderr)
        return 1
    try:
        (output_dir() / "entry.txt").write_text(text + "\n", encoding="utf-8")
    except OSError as exc:
        print(f"cannot write entry.txt: {exc}", file=sys.stderr)
        return 1
    print(f"{len(text)} chars")
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
