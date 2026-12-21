"""Tests for updateByLine.py (abbrev pipeline transaction tool).

Run: python3 -m unittest test_updateByLine -v   (from abbrev/)
or:  python3 test_updateByLine.py

These lock the observable contract of the pre-optimisation script:
exit codes, output bytes, and no-output-on-error. The fast reader
(read_lines) must reproduce the old codecs line splitting — \r, \n,
\r\n plus the exotic str.splitlines boundaries (\v, \f, \x1c-\x1e,
\x85, \u2028, \u2029) via its codecs fallback.
"""

import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

HERE = Path(__file__).resolve().parent
SCRIPT = HERE / "updateByLine.py"


def run_update(testcase, in_bytes, chg_bytes):
    tmp = Path(tempfile.mkdtemp(prefix="ubl-test-"))
    inp = tmp / "in.txt"
    chg = tmp / "change.txt"
    out = tmp / "out.txt"
    inp.write_bytes(in_bytes)
    chg.write_bytes(chg_bytes)
    proc = subprocess.run(
        [sys.executable, str(SCRIPT), str(inp), str(chg), str(out)],
        capture_output=True,
    )
    return proc, (out.read_bytes() if out.exists() else None)


class TestUpdateByLine(unittest.TestCase):
    def assert_run(self, in_bytes, chg_bytes, want_rc=0, want_out=None):
        proc, out = run_update(self, in_bytes, chg_bytes)
        self.assertEqual(proc.returncode, want_rc, proc.stdout + proc.stderr)
        self.assertEqual(out, want_out)

    def test_simple_new(self):
        self.assert_run(b"l1\nl2\n", b"1 old l1\n1 new X\n", 0, b"X\nl2\n")

    def test_mixed_new_ins_del(self):
        self.assert_run(
            b"l1\nl2\nl3\n",
            b"1 old l1\n1 new L1\n2 old l2\n2 ins INS\n3 old l3\n3 del \n",
            0,
            b"L1\nl2\nINS\n",
        )

    def test_crlf_input_and_change(self):
        self.assert_run(b"a\r\nb\r\nc\r\n", b"2 old b\r\n2 new B\r\n", 0, b"a\nB\nc\n")

    def test_cr_only_input(self):
        self.assert_run(b"a\rb\rc\r", b"2 old b\n2 new B\n", 0, b"a\nB\nc\n")

    def test_no_trailing_newline(self):
        self.assert_run(b"a\nb\nc", b"3 old c\n3 new C\n", 0, b"a\nb\nC\n")

    def test_empty_input_creates_empty_output(self):
        self.assert_run(b"", b"", 0, b"")

    def test_all_deleted_creates_empty_output(self):
        self.assert_run(b"l1\n", b"1 old l1\n1 del \n", 0, b"")

    def test_single_empty_line(self):
        self.assert_run(b"\n", b"1 old \n1 new \n", 0, b"\n")

    def test_comments_and_empty_new_text(self):
        self.assert_run(
            b"l1\nl2\n",
            b"; comment\n1 old l1\n1 new \n; mid\n2 old l2\n2 new Y\n",
            0,
            b"\nY\n",
        )

    def test_repeated_changes_same_line(self):
        # ins appends ("A"), then new pops the last element and
        # appends "B": output keeps the original line plus "B".
        self.assert_run(
            b"l1\nl2\n",
            b"1 old l1\n1 ins A\n1 old l1\n1 new B\n",
            0,
            b"l1\nB\nl2\n",
        )

    def test_old_mismatch_exits_1_no_output(self):
        self.assert_run(b"l1\nl2\n", b"1 old WRONG\n1 new X\n", 1, None)

    def test_old_mismatch_diagnostic_is_plain_utf8_not_bytes_repr(self):
        # py2-era print(out.encode('utf-8')) renders b'...' in py3,
        # garbling every non-ASCII diagnostic. The mismatch report
        # must carry the plain utf-8 text.
        proc, out = run_update(
            self,
            "héllo wörld\n".encode("utf-8"),
            "1 old WRONG\n1 new X\n".encode("utf-8"))
        self.assertEqual(proc.returncode, 1)
        self.assertIsNone(out)
        self.assertIn(b"Change old text:", proc.stdout)
        self.assertIn("héllo wörld".encode("utf-8"), proc.stdout)
        self.assertNotIn(b"b'Change", proc.stdout)
        self.assertNotIn(b"b'h", proc.stdout)

    def test_lnum_zero_exits_1_no_output(self):
        # H8842: line 0 must not silently edit the last line (recs[-1]).
        self.assert_run(b"l1\nl2\n", b"0 old l2\n0 new X\n", 1, None)

    def test_lnum_out_of_range_exits_1(self):
        self.assert_run(b"l1\n", b"9 old x\n9 new y\n", 1, None)

    def test_odd_change_lines_exit_1(self):
        proc, out = run_update(self, b"l1\n", b"1 old l1\n")
        self.assertEqual(proc.returncode, 1)
        self.assertIsNone(out)

    def test_exotic_boundary_in_input_uses_codecs_fallback(self):
        # \x85 is a line boundary for the old codecs reader: the input
        # is 3 lines ("a\x85", "b", "c"), so line 2 is "b".
        self.assert_run(
            "a\x85b\nc\n".encode("utf-8"),
            b"2 old b\n2 new B\n",
            0,
            "a\x85\nB\nc\n".encode("utf-8"),
        )

    def test_exotic_boundary_in_change_file(self):
        # Old reader splits the change file at \x85 too, so this
        # change record is malformed and must be refused.
        proc, out = run_update(
            self,
            "x\x85y\nsecond\n".encode("utf-8"),
            "1 old x\x85y\n1 new N\n".encode("utf-8"),
        )
        self.assertEqual(proc.returncode, 1)
        self.assertIsNone(out)

    def test_utf8_and_bom_preserved(self):
        self.assert_run(
            "héllo\nwörld\n".encode("utf-8"),
            "2 old wörld\n2 new WÖRLD\n".encode("utf-8"),
            0,
            "héllo\nWÖRLD\n".encode("utf-8"),
        )
        self.assert_run(
            b"\xef\xbb\xbfa\nb\n",
            "1 old \ufeffa\n1 new X\n".encode("utf-8"),
            0,
            b"X\nb\n",
        )


if __name__ == "__main__":
    unittest.main()
