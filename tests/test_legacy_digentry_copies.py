"""Regression tests for the legacy digentry copies (PR #180 + GTD ZV2, 21-12-2026).

The twenty legacy copies under the declared-py2 prefixes ``pwkvn/``
(3) and ``pwkissues/`` (17) were fixed to match the canonical [`abbrev/digentry.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/digentry.py)
(PR #179 fixes, propagated 21-12-2026):

- plain-str diagnostics under forced utf-8 stdout (no ``b'...'`` repr);
- ``Entry.Ldict`` class-level registry reset per ``init()`` parse, so a
  second parse in one process no longer exits 1 on keys from the first
  file — genuine in-file duplicates still exit 1;
- dead ``from __future__ import print_function`` removed.

``pwkvn/step0/final/digentry.py`` and ``pwkvn/step1/althws/digentry.py``
are byte-identical to the canonical module (they were byte-identical to
its pre-fix form). ``pwkvn/step0/meta/digentry.py`` keeps its variant:
the meta line carries ``<n>`` instead of ``<L>`` (``metad['n']``), used
by ``pwkvn/step0/meta/meta2_analyze1.py``.

The copies are tested in-process via importlib with per-copy module
names (the sibling scripts import them as ``import digentry`` from
their own directory, so the on-disk contract is ``init`` / ``Entry`` /
``parseheadline`` — locked by the success-path assertions).
"""
import importlib.util
import sys
import tempfile
import unittest
from pathlib import Path

from conftest import REPO

COPIES = [
    # (path, meta-tag, meta-key)
    (REPO / "pwkvn" / "step0" / "final" / "digentry.py", "L", "L"),
    (REPO / "pwkvn" / "step1" / "althws" / "digentry.py", "L", "L"),
    (REPO / "pwkvn" / "step0" / "meta" / "digentry.py", "n", "n"),
]
# The 17 frozen copies under pwkissues/ (GTD ZV2 pass, 21-12-2026):
# byte-census showed ALL of them standard pre-fix (0617e8cc..., no
# <n>-style variants — unlike pwkvn/step0/meta), each wholesale-copied
# from the canonical post-fix abbrev/digentry.py.
for _rel in sorted(_p for _p in (REPO / "pwkissues").rglob("digentry.py")
                   if "__pycache__" not in _p.parts):
    COPIES.append((_rel, "L", "L"))


def _load(path, tag):
    name = "digentry_copy_%s" % path.parent.name
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod  # unique name per copy; keep the loader honest
    spec.loader.exec_module(mod)
    return mod


def _entry_file(tag, lnum):
    tmp = Path(tempfile.mkdtemp(prefix="digentry-copy-test-"))
    path = tmp / "in.txt"
    path.write_text(
        "<%s>%s<pc>292-3<k1>visarga<k2>visarga<h>1<e>2\n"
        "data line\n"
        "<LEND>\n" % (tag, lnum),
        encoding="utf-8")
    return path


class TestPwkvnDigentryCopies(unittest.TestCase):
    def test_second_init_same_key_is_not_a_duplicate(self):
        # The Ldict-leak fix: before it, the second init exited 1 with
        # "Entry init error: duplicate L <key>" carried over from the
        # first parse.
        for path, tag, key in COPIES:
            with self.subTest(copy=str(path.relative_to(REPO))):
                mod = _load(path, tag)
                first = _entry_file(tag, "16850")
                second = _entry_file(tag, "16850")
                recs1 = mod.init(str(first))
                self.assertEqual(len(recs1), 1)
                recs2 = mod.init(str(second))
                self.assertEqual(len(recs2), 1)
                self.assertEqual(recs2[0].metad[key], "16850")

    def test_duplicate_key_within_one_file_exits_1(self):
        for path, tag, _key in COPIES:
            with self.subTest(copy=str(path.relative_to(REPO))):
                mod = _load(path, tag)
                tmp = Path(tempfile.mkdtemp(prefix="digentry-copy-test-"))
                dup = tmp / "dup.txt"
                dup.write_text(
                    "<%s>16850<pc>1<k1>a<k2>a<h>1<e>\n"
                    "data\n"
                    "<LEND>\n"
                    "<%s>16850<pc>2<k1>b<k2>b<h>1<e>\n"
                    "data\n"
                    "<LEND>\n" % (tag, tag),
                    encoding="utf-8")
                with self.assertRaises(SystemExit) as cm:
                    mod.init(str(dup))
                self.assertEqual(cm.exception.code, 1)

    def test_diagnostic_is_plain_utf8_not_bytes_repr(self):
        # Error 1 (second <L> while an entry is open) echoes the
        # offending line; under the py2-era encode-then-print idiom it
        # rendered as b'...' garbling the non-ASCII key.
        for path, tag, _key in COPIES:
            with self.subTest(copy=str(path.relative_to(REPO))):
                mod = _load(path, tag)
                tmp = Path(tempfile.mkdtemp(prefix="digentry-copy-test-"))
                bad = tmp / "bad.txt"
                bad.write_text(
                    "<{t}>16850<pc>1<k1>a<k2>a<h>1<e>\n"
                    "data\n"
                    "<{t}>999<k1>wörld<h>1<e>\n".format(t=tag),
                    encoding="utf-8")
                # digentry prints the plain line before exit(1); capture
                # via swapping stdout (the module reconfigured it to
                # utf-8 at import).
                import io
                buf = io.TextIOWrapper(io.BytesIO(), encoding="utf-8",
                                       write_through=True)
                old = sys.stdout
                sys.stdout = buf
                try:
                    with self.assertRaises(SystemExit) as cm:
                        mod.init(str(bad))
                finally:
                    sys.stdout = old
                self.assertEqual(cm.exception.code, 1)
                out = buf.detach().getvalue()
                self.assertIn("<k1>wörld".encode("utf-8"), out)
                self.assertNotIn(b"b'", out)


if __name__ == "__main__":
    unittest.main()
