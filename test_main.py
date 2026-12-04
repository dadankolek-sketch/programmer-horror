"""Tests for the entry program: it must write a valid entry.txt, not just print."""

import os
import pathlib
import subprocess
import sys
import tempfile
import unittest

HERE = pathlib.Path(__file__).resolve().parent
MAIN = HERE / "main.py"


class EntryTest(unittest.TestCase):
    def test_writes_entry_to_output_dir(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            done = subprocess.run(
                [sys.executable, str(MAIN)], capture_output=True, text=True, env=env
            )
            self.assertEqual(done.returncode, 0, done.stderr)
            entry = pathlib.Path(tmp) / "entry.txt"
            self.assertTrue(entry.is_file(), "entry.txt was not written")
            text = entry.read_text(encoding="utf-8").strip()
            self.assertTrue(text)
            self.assertLessEqual(len(text), 280)
            self.assertEqual(len(text.splitlines()), 1)

    def test_exit_code_is_zero(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            done = subprocess.run([sys.executable, str(MAIN)], capture_output=True, env=env)
            self.assertEqual(done.returncode, 0)

    def test_entry_fits_the_gate(self):
        with tempfile.TemporaryDirectory() as tmp:
            env = dict(os.environ, MAKEFUN_OUTPUT_DIR=tmp)
            subprocess.run([sys.executable, str(MAIN)], capture_output=True, env=env)
            text = (pathlib.Path(tmp) / "entry.txt").read_text(encoding="utf-8")
            self.assertGreaterEqual(len(text.strip()), 1)
            self.assertLessEqual(len(text.strip()), 280)


if __name__ == "__main__":
    unittest.main()
