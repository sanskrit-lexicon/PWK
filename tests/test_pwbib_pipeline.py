"""Smoke tests for the H9046/H9051 Python 3 port of the pwbib pipeline.

Covers [`pw_ls/pwbib/crefmatch.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch.py)
and [`pw_ls/pwbib/pwbib1.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib1.py)
(both ported to Python 3 15-12-2026, H9046) plus pwbib1.py's two local
dependencies, ported the same day under H9051:
[`pw_ls/pwbib/pwbib_parse0.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_parse0.py)
and [`pw_ls/pwbib/transcoder.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/transcoder.py)
(the as_roman.xml-driven romanization engine).  H9051 unblocked pwbib1.py
EXECUTION under py3 (H9046 had ported pwbib1.py itself and test-locked the
import blocker); the blocker test is now a real fixture execution smoke.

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

pwbib1.py (step4 of pw_ls/pwbib/readme.md) is exercised three ways, always
with ``as_roman.xml`` staged into ``cwd=tmp_path`` (the script calls
``transcoder_set_dir('.')``, so the table is looked up in the cwd exactly as
``sh redo.sh`` does from inside pw_ls/pwbib):

- fixture execution smoke on ``pwbib0_fixture.txt`` — exact output file and
  exact stdout (the pwbib_parse0 debug blocks + the record count);
- real-chain rerun on the committed ``pwbib0.txt`` — the output file is
  BYTE-IDENTICAL to the committed ``pwbib1.txt`` and the stdout body is
  byte-identical (after the platform's stdout newline translation) to the
  committed ``pwbib_parse0_log.txt``;
- the transcoder engine in-process, on golden pairs read off the committed
  py2-generated ``pwbib1.txt`` (the longest-match rule, the multi-code-point
  ``\\uXXXX\\uYYYY`` notation, the first-entry-wins tie for ``N5``).

Documented state (H9046, 15-12-2026): the committed sidecar
[`pw_ls/pwbib/crefmatch_log.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch_log.txt)
(2016-02-16) is byte-identical to a fresh rerun EXCEPT 18 "Case NN" lines
of adjust_bibrecs whose titleunicode column changed when pwbib1.txt was
regenerated 2016-08-05 (title amalgamation, commit c8a15be) — input drift,
not port drift (proven by comparing the titles against pwbib1.txt as of
the log's commit 72700eb). The sidecar is therefore NOT regenerated.
Side files differ only in line order (py2 dict hash order vs py3 insertion
order); the key sets are identical.

Documented state (H9051, 15-12-2026): the two 2016 py2 sidecars of commit
c8a15be (2016-08-05) are reproduced EXACTLY by the py3 chain —
``pwbib1.txt`` rerun diff is EMPTY (byte-identical, 503 records) and the
``pwbib_parse0_log.txt`` stdout body is byte-identical — so neither sidecar
is regenerated (2016 sidecar-drift doctrine: no silent overwrite; here
there is nothing to overwrite).
"""
import importlib.util
import py_compile
import shutil
import subprocess
import sys
from pathlib import Path

from conftest import REPO

PWBIB = REPO / "pw_ls" / "pwbib"
CREFMATCH = PWBIB / "crefmatch.py"
PWBIB1 = PWBIB / "pwbib1.py"
PWBIB_PARSE0 = PWBIB / "pwbib_parse0.py"
TRANSCODER = PWBIB / "transcoder.py"
AS_ROMAN = PWBIB / "as_roman.xml"
PWBIB0 = PWBIB / "pwbib0.txt"
PWBIB1_TXT = PWBIB / "pwbib1.txt"
PARSE0_LOG = PWBIB / "pwbib_parse0_log.txt"
SORTEDCREFS = REPO / "pw_ls" / "pw_dhaval" / "abbrvwork" / "abbrvoutput" / "sortedcrefs.txt"
FIX = Path(__file__).resolve().parent / "fixtures" / "pwbib"


def _run(script, args, cwd):
    return subprocess.run(
        [sys.executable, str(script)] + [str(a) for a in args],
        cwd=str(cwd), capture_output=True, text=True, encoding="utf-8")


def _stage_as_roman(cwd):
    """pwbib1.py does ``transcoder_set_dir('.')`` — the table is read from
    the cwd (redo.sh runs from inside pw_ls/pwbib).  Stage it so the real
    directory is never written to."""
    shutil.copy(AS_ROMAN, Path(cwd) / "as_roman.xml")


def _load_transcoder():
    spec = importlib.util.spec_from_file_location("pwbib_transcoder", TRANSCODER)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    mod.transcoder_set_dir(str(PWBIB))
    return mod


def test_ported_scripts_parse_under_py3():
    # pw_ls/ is a declared-py2 dir excluded from the repo-wide py3-parse
    # gate (tests/test_repo_py_compile.py), so the ported scripts carry
    # their own gate here (crefmatch/pwbib1: H9046; the two pwbib1 deps:
    # H9051).
    for script in (CREFMATCH, PWBIB1, PWBIB_PARSE0, TRANSCODER):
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


def test_pwbib1_fixture_smoke(tmp_path):
    """H9051: pwbib1.py now EXECUTES under py3 (H9046 had locked the py2
    import blocker here).  End-to-end run on the synthetic pwbib0 fixture:
    locks the 7-field tab-separated output file (exact bytes, LF endings —
    ``codecs.open`` writes untranslated newlines, the py2 contract), the
    type ``xx`` title amalgamation (``MBH.`` + raw title) and the stdout
    shape (the pwbib_parse0 debug blocks in py2 softspace layout, then the
    record count).  Expected values are hand-derived from the fixture and
    as_roman.xml — none of these AS strings carry a romanizable code, so
    every field passes through unchanged."""
    _stage_as_roman(tmp_path)
    filein = FIX / "pwbib0_fixture.txt"
    fileout = tmp_path / "pwbib1_out.txt"
    r = _run(PWBIB1, [filein, fileout], tmp_path)
    assert r.returncode == 0, r.stderr
    assert r.stderr == ""
    assert fileout.read_bytes() == (
        # abbrv, seqnum, checked, type, volume, abbrvunicode, titleunicode
        "RV.\t001\t+\t==\t1\tRV.\tRig-Veda \n"
        "KAP.(BALL.)\t002\t+\t==\t2\tKAP.(BALL.)\tKapila's Aphorisms \n"
        "MBH.\t003\t-\txx\t6\tMBH.\tMBH. Mahābhārata \n"
    ).encode("utf-8")
    assert r.stdout == (
        # py2 print "Adjust title in line\n",n,"abrv=",a," , raw title=",rt,
        #      "\nadj title=",t,"\n"  -- byte-for-byte
        "Adjust title in line\n"
        "3 abrv= MBH.  , raw title= Mahābhārata  \n"
        "adj title= MBH. Mahābhārata  \n"
        "\n"
        "3 parsed from %s\n" % filein
    )
    for noise in ("TRANSCODER WARNING", "convertrecs problem",
                  "ERROR parsing", "Format problem"):
        assert noise not in r.stdout, noise


def test_transcoder_as_roman_engine():
    """The romanization engine in-process (py3 port, H9051).  The pairs are
    golden: they are read off the abbrvunicode column of the committed
    py2-generated pwbib1.txt (c8a15be, 2016-08-05)."""
    t = _load_transcoder()

    def tr(s):
        return t.transcoder_processString(s, "as", "roman")

    # AS codes -> IAST (Dec 13 2015 block of as_roman.xml)
    assert tr("A7C2V.C2R.") == "ĀŚV.ŚR."
    assert tr("A7K4A7RA7DARC2A") == "ĀCĀRĀDARŚA"
    # J -> Y (pwbib1.py undoes YOLLY in the TITLE column only)
    assert tr("JOLLY,Schuld.") == "YOLLY,Schuld."
    # multi-code-point output written as \uXXXX\uYYYY (unichr -> chr path)
    assert tr("C2AM5K.") == "ŚAM\u0303K."
    assert t.to_unicode(r"\u004d\u0303") == "\u004d\u0303"
    # tie between two entries with the same <in>: the FIRST wins (N5 -> Ñ
    # at the top of as_roman.xml shadows N + tilde at the bottom)
    assert tr("C2A7N5KH.BR.") == "ŚĀÑKH.BR."
    # longest match wins: an identity entry beats a shorter converting
    # prefix (K4 -> C), so non-AS number codes pass through untouched
    # while a real K4 code converts
    assert tr("K4120") == "K4120"
    assert tr("BHOG4A-K4AR.") == "BHOJA-CAR."
    # <out> literals that are not \u-notation pass through unchanged
    assert t.to_unicode("Ā") == "Ā"
    assert t.to_unicode(r"\u") == r"\u"
    assert t.to_unicode("") == ""
    # py2 read the '\u094d' literals as 6-char text and converted them in
    # to_unicode; py3 reads code points directly -- same 14 code points.
    assert t.vowel_signs_unicode == [
        "\u094d", "\u093e", "\u093f", "\u0940", "\u0941", "\u0942", "\u0943",
        "\u0944", "\u0962", "\u0963", "\u0947", "\u0948", "\u094b", "\u094c"]
    assert all(len(v) == 1 for v in t.vowel_signs_unicode)


def _assert_2016_parse0_log(stdout, filein):
    """stdout == the committed pwbib_parse0_log.txt (c8a15be, 2016-08-05)
    except that the final count line names the input path passed in."""
    log = PARSE0_LOG.read_text(encoding="utf-8")
    marker = "\n503 parsed from pwbib0.txt\n"
    assert log.endswith(marker)
    body = log[:-len(marker)] + "\n"
    assert stdout == body + "503 parsed from %s\n" % filein


def test_pwbib_parse0_cli_matches_committed_log(tmp_path):
    """``python pwbib_parse0.py pwbib0.txt`` (readme step3) under py3 writes
    the same stdout bytes as the 2016 py2 run captured in
    pwbib_parse0_log.txt: 82 'xx' title-adjust blocks + the count line.
    (_run decodes with universal newlines, so the CRLF a redirected py3
    stdout emits on Windows is normalized away, as it was by the LF
    normalization of the 2016 commit.)"""
    r = _run(PWBIB_PARSE0, [PWBIB0], tmp_path)
    assert r.returncode == 0, r.stderr
    assert r.stderr == ""
    assert r.stdout.count("Adjust title in line\n") == 82
    _assert_2016_parse0_log(r.stdout, PWBIB0)


def test_pwbib1_real_chain_rerun(tmp_path):
    """Rerun readme step4 (``python pwbib1.py pwbib0.txt pwbib1.txt``) on
    the real committed input under py3.  The output file is BYTE-IDENTICAL
    to the committed pwbib1.txt (503 records, c8a15be 2016-08-05) — the
    rerun diff is EMPTY, so there is no port drift to explain and the 2016
    sidecar is not regenerated.  stdout is the pwbib_parse0 log body (no
    TRANSCODER WARNING / convertrecs problem line) + the count."""
    _stage_as_roman(tmp_path)
    fileout = tmp_path / "pwbib1.txt"
    r = _run(PWBIB1, [PWBIB0, fileout], tmp_path)
    assert r.returncode == 0, r.stderr
    assert r.stderr == ""
    assert fileout.read_bytes() == PWBIB1_TXT.read_bytes()
    assert "TRANSCODER WARNING" not in r.stdout
    assert "convertrecs problem" not in r.stdout
    _assert_2016_parse0_log(r.stdout, PWBIB0)
