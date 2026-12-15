"""Smoke tests for the H9046 Python 3 port of the pwbib crefmatch pipeline.

Covers [`pw_ls/pwbib/crefmatch.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch.py)
(ported to Python 3 15-12-2026) and
[`pw_ls/pwbib/pwbib1.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib1.py)
(ported, but execution-blocked — see the last test).

crefmatch.py is exercised twice:

1. on the small committed fixtures under ``tests/fixtures/pwbib/`` —
   synthetic minimal records modeled on the real ``pw_ls/pwbib`` formats
   (see the fixture README for provenance), run as a subprocess with
   ``cwd=tmp_path`` so the script's hard-named side outputs
   (pwbib_abbrv_all.txt, bibminuscref.txt, crefminusbib.txt,
   crefbibintersect.txt) land in the sandbox;
2. on the REAL committed chain inputs (pwbib1.txt, sortedcrefs.txt,
   pwbib_new.txt, pwbib_unused.txt — the redo.sh invocation), locking the
   current summary counts and the key SETS of the side outputs against the
   committed files.

Documented state (H9046, 15-12-2026): the committed sidecar
[`pw_ls/pwbib/crefmatch_log.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch_log.txt)
(2016-02-16) is byte-identical to a fresh rerun EXCEPT 18 "Case NN" lines
of adjust_bibrecs whose titleunicode column changed when pwbib1.txt was
regenerated 2016-08-05 (title amalgamation, commit c8a15be) — input drift,
not port drift (proven by comparing the titles against pwbib1.txt as of
the log's commit 72700eb). The sidecar is therefore NOT regenerated.
Side files differ only in line order (py2 dict hash order vs py3 insertion
order); the key sets are identical.
"""
import py_compile
import subprocess
import sys
from pathlib import Path

from conftest import REPO

PWBIB = REPO / "pw_ls" / "pwbib"
CREFMATCH = PWBIB / "crefmatch.py"
PWBIB1 = PWBIB / "pwbib1.py"
SORTEDCREFS = REPO / "pw_ls" / "pw_dhaval" / "abbrvwork" / "abbrvoutput" / "sortedcrefs.txt"
FIX = Path(__file__).resolve().parent / "fixtures" / "pwbib"


def _run(script, args, cwd):
    return subprocess.run(
        [sys.executable, str(script)] + [str(a) for a in args],
        cwd=str(cwd), capture_output=True, text=True, encoding="utf-8")


def test_ported_scripts_parse_under_py3():
    # pw_ls/ is a declared-py2 dir excluded from the repo-wide py3-parse
    # gate (tests/test_repo_py_compile.py), so the two ported scripts
    # carry their own gate here.
    for script in (CREFMATCH, PWBIB1):
        py_compile.compile(str(script), doraise=True)


def test_crefmatch_fixture_smoke(tmp_path):
    """End-to-end run on synthetic minimal records; locks the abbrvadj
    adjustments (changes-list KAP.(BALL.) -> KAP, MBH/xx -> MBH.ed.Vardh,
    trailing-period strip RV. -> RV), new-abbrv removal from crefrecs,
    unused-key removal from bibrecs, and the three gap files."""
    r = _run(CREFMATCH, [FIX / "pwbib1_fixture.txt",
                         FIX / "crefs_fixture.txt",
                         tmp_path / "crefmatch.txt",
                         FIX / "pwbib_new_fixture.txt",
                         FIX / "pwbib_unused_fixture.txt"], tmp_path)
    assert r.returncode == 0, r.stderr
    s = r.stdout
    # input counting
    assert "28 Records from" in s
    assert "2 new resources read from" in s
    assert "31 records from" in s        # 28 unused-key + 3 kept records
    assert "5 records from" in s
    # new-abbreviation removal (adjust_crefrecs)
    assert ("adjust_crefrecs: 1 records with known NEW abbreviations "
            "removed from crefrecs for purposes of matching") in s
    assert "Case 01: NEW1@new1@new1@444@1" in s
    assert "4 records kept from" in s
    # unused removal (adjust_bibrecs)
    assert "All of pwbib_unusedkeys are accounted for" in s
    assert ("adjust_bibrecs: 28 known unused records removed from pwbib "
            "for purposes of matching") in s
    assert "Case 12: BÜHLER,Rep.1872-73 : Unused 12" in s  # utf-8 stdout
    assert "3 After adjustment for unused records" in s
    # gap files — exact content, proving the abbrvadj adjustments:
    # MBH/xx adjusted key does not match the raw MBH cref; KAP and RV do.
    assert (tmp_path / "bibminuscref.txt").read_text(
        encoding="utf-8") == "MBH.ed.Vardh\n"
    assert (tmp_path / "crefminusbib.txt").read_text(
        encoding="utf-8") == "MBH\nGHOST\n"
    assert (tmp_path / "crefbibintersect.txt").read_text(
        encoding="utf-8") == "KAP\nRV\n"
    # all-abbreviations side file: 28 unused + KAP + MBH.ed.Vardh + RV
    # + NEW1 + NEW2 = 33 keys (set compare; order is dict insertion order)
    abbrvs = set((tmp_path / "pwbib_abbrv_all.txt").read_text(
        encoding="utf-8").splitlines())
    assert len(abbrvs) == 33
    assert {"KAP", "MBH.ed.Vardh", "RV", "NEW1", "NEW2"} <= abbrvs
    # final tallies: 2 matches; 11 kept cref instances; 8 matched
    assert "3 pwbib records, after removing duplicates" in s
    assert "2 matching abbreviations" in s
    assert "11 total abbreviation instances from crefs" in s
    assert "8 of these accounted for by matching abbreviations" in s


def test_crefmatch_real_chain_rerun(tmp_path):
    """Rerun the redo.sh chain on the real committed inputs. Anchors are
    the CURRENT input state (measured 15-12-2026); if pw_ls/pwbib inputs
    change, re-measure and update them. The order-insensitive comparisons
    against the committed side outputs must keep holding regardless."""
    r = _run(CREFMATCH, [PWBIB / "pwbib1.txt",
                         SORTEDCREFS,
                         tmp_path / "crefmatch.txt",
                         PWBIB / "pwbib_new.txt",
                         PWBIB / "pwbib_unused.txt"], tmp_path)
    assert r.returncode == 0, r.stderr
    s = r.stdout
    for anchor in (
        "28 Records from",
        "287 new resources read from",
        "774 records written to pwbib_abbrv_all.txt",
        "503 records from",
        "737 records from",
        "adjust_crefrecs: 278 records with known NEW abbreviations",
        "459 records kept from",
        "All of pwbib_unusedkeys are accounted for",
        "adjust_bibrecs: 28 known unused records removed",
        "475 After adjustment for unused records",
        "459 pwbib records, after removing duplicates",
        "459 matching abbreviations",
        "70124 total abbreviation instances from crefs",
        "70124 of these accounted for by matching abbreviations",
    ):
        assert anchor in s, anchor
    # gap files byte-empty, exactly as in the committed py2 run
    assert (tmp_path / "bibminuscref.txt").read_text(encoding="utf-8") == ""
    assert (tmp_path / "crefminusbib.txt").read_text(encoding="utf-8") == ""
    # side outputs: same key SETS as the committed py2-generated files
    # (line order differs — py2 dict hash order vs py3 insertion order)
    for name in ("crefbibintersect.txt", "pwbib_abbrv_all.txt"):
        committed = set((PWBIB / name).read_text(encoding="utf-8").splitlines())
        rerun = set((tmp_path / name).read_text(encoding="utf-8").splitlines())
        assert rerun == committed, name


def test_pwbib1_execution_blocked_by_py2_dependencies(tmp_path):
    """H9046 blocker lock: pwbib1.py parses under py3 (its own gate above)
    but cannot EXECUTE under py3 yet — its local imports pwbib_parse0.py
    (py2 print statement, line 60) and transcoder.py (py2 print statement
    line 55, unichr line 217) are still Python 2 only. The subprocess dies
    at the first local import, before reading any input. Porting those two
    files was outside H9046's owns_paths; when they are ported, replace
    this test with a real fixture smoke run (pwbib0_fixture.txt is ready).
    """
    r = _run(PWBIB1, [FIX / "pwbib0_fixture.txt",
                      tmp_path / "pwbib1_fixture_out.txt"], tmp_path)
    assert r.returncode != 0
    assert "pwbib_parse0.py" in r.stderr
    assert "SyntaxError" in r.stderr
