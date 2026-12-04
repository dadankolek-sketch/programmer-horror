#!/usr/bin/env python3
"""Tests for main.py: the entry must land in MAKEFUN_OUTPUT_DIR as one line."""

import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

REPO_DIR = Path(__file__).resolve().parent
MAIN = REPO_DIR / "main.py"


class MainTest(unittest.TestCase):
    def test_writes_single_line_entry(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            proc = subprocess.run(
                [sys.executable, str(MAIN)],
                env=env,
                cwd=str(REPO_DIR),
                capture_output=True,
                text=True,
            )
            self.assertEqual(proc.returncode, 0, proc.stderr)
            entry = Path(tmp) / "entry.txt"
            self.assertTrue(entry.is_file(), "entry.txt was not written")
            content = entry.read_text(encoding="utf-8")
            self.assertEqual(content.rstrip("\n").count("\n"), 0, "entry must be one line")
            length = len(content.rstrip("\n"))
            self.assertGreaterEqual(length, 1)
            self.assertLessEqual(length, 280)


if __name__ == "__main__":
    unittest.main()
