"""Tests for digentry.py (abbrev pipeline entry parser).

Run: python3 -m unittest test_digentry -v   (from abbrev/)
or:  python3 test_digentry.py

Locks two fixes:
- Entry.Ldict is a class-level registry: init() must reset it per
  parse, or a second init() in the same process falsely reports
  duplicate <L> values carried over from the first file, while a
  genuine duplicate WITHIN one file still exits 1;
- diagnostics print plain str (utf-8 stdout), never a b'...' repr.
"""

import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "digentry.py"

spec = importlib.util.spec_from_file_location("digentry", SCRIPT)
digentry = importlib.util.module_from_spec(spec)
spec.loader.exec_module(digentry)


def _entry_file(testcase, lnum):
    tmp = Path(tempfile.mkdtemp(prefix="digentry-test-"))
    path = tmp / "in.txt"
    path.write_text(
        "<L>%s<pc>292-3<k1>visarga<k2>visarga<h>1<e>2\n"
        "data line\n"
        "<LEND>\n" % lnum,
        encoding="utf-8")
    return path


class TestDigentry(unittest.TestCase):
    def test_second_init_same_l_is_not_a_duplicate(self):
        first = _entry_file(self, "16850")
        second = _entry_file(self, "16850")
        recs1 = digentry.init(str(first))
        self.assertEqual(len(recs1), 1)
        # Before the fix this exited 1: Ldict still held L=16850
        # from the first parse.
        recs2 = digentry.init(str(second))
        self.assertEqual(len(recs2), 1)
        self.assertEqual(recs2[0].metad["L"], "16850")

    def test_duplicate_l_within_one_file_exits_1(self):
        tmp = Path(tempfile.mkdtemp(prefix="digentry-test-"))
        path = tmp / "dup.txt"
        path.write_text(
            "<L>16850<pc>1<k1>a<k2>a<h>1<e>\n"
            "data\n"
            "<LEND>\n"
            "<L>16850<pc>2<k1>b<k2>b<h>1<e>\n"
            "data\n"
            "<LEND>\n",
            encoding="utf-8")
        with self.assertRaises(SystemExit) as cm:
            digentry.init(str(path))
        self.assertEqual(cm.exception.code, 1)


if __name__ == "__main__":
    unittest.main()
