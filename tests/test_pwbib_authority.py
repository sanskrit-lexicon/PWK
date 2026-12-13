"""Smoke tests - pw_ls/pwbib/authority crosswalk builder (I1, 13-12-2026).

Fixture tests run the builder over tiny synthetic inventories in
``tmp_path`` (exact / normalized / folded tiers, collision drops, the PWK
``[unknown ...]`` classifier addition, duplicate preservation); one test
checks the committed generated outputs still parse and still cover every
mergebibnew stub. Read-only with respect to the tree.
"""
import importlib.util

from conftest import REPO

SCRIPT = (REPO / "pw_ls" / "pwbib" / "authority"
          / "pwbib6_authority_crosswalk.py")
AUTH_DIR = SCRIPT.parent


def _load_builder():
    spec = importlib.util.spec_from_file_location("pwbib6", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_normalize_and_fold():
    b = _load_builder()
    assert b.normalize_abbrv("AIT.  BR.") == "ait.br."
    assert b.normalize_abbrv("  MBH. ") == "mbh."
    assert b.fold_abbrv("ĀŚV. ŚR.") == "ASVSR"
    assert b.fold_abbrv("AINSLIE") == b.fold_abbrv("AINSLIE.")


def test_authority_class():
    b = _load_builder()
    assert b.authority_class("X. = SOME WORK, Berlin 1826.") == "real"
    assert b.authority_class("X. = ?") == "none"
    assert b.authority_class("X. = SOME WORK ?") == "tentative"
    assert b.authority_class("[unknown literary source]") == "none"
    assert b.authority_class("X. = (A different Number of previous"
                             " reference)") == "none"


def _write_fixtures(tmp_path):
    bib = tmp_path / "pwbib1.txt"
    bib.write_text(
        "SLP1A\t001\t+\t==\t1\tDUP.\tFIRST PRINT EXPANSION. \n"
        "SLP1B\t002\t+\txx\t2\tDUP.\tSECOND PRINT EXPANSION. \n"
        "SLP1C\t003\t+\t==\t1\tAIT. BR.\tAITAREYABRĀHMAṆA. \n"
        "SLP1D\t004\t+\t==\t1\tNOAUTH.\tUNJOINED. \n",
        encoding="utf-8")
    auth = tmp_path / "pwbib_input.txt"
    auth.write_text(
        "1001\tDUP.\tDup.\tDUP. = DHŪRTASAMĀGAMA. \n"
        "1003\tAIT.BR.\tAit. Br.\tAITAREYABRĀHMAṆA, Ausg. von HAUG. \n"
        "1004\tAINSLIE.\tAinslie.\tAINSLIE, Materia indica. \n"
        "X001\tPANINI\tPanini\t[unknown literary source] \n"
        "X002\tAMB.\tAmb.\tAMB. = ? \n"
        "X003\tamb.\tamb.\tamb. = AMBIGA. \n",
        encoding="utf-8")
    merge = tmp_path / "mergebibnew.txt"
    merge.write_text(
        "AINSLIE:AINSLIE.:307:2:AINSLIE, Materi indica. \n"
        "PANINI:PANINI:694:0:? \n"
        "AMB:AMB:700:0:? \n"
        "GHOST:GHOST:701:0:? \n",
        encoding="utf-8")
    jach = tmp_path / "jachertz_candidates.tsv"
    jach.write_text(
        "pwbib_abbrv\tpwbib_id\tmatch_how\tjachertz_head\teditions\n"
        "PANINI\t694\texact\tPa1n2ini\tEd. Boehtlingk. \n",
        encoding="utf-8")
    return bib, auth, merge, jach


def test_builder_end_to_end(tmp_path):
    b = _load_builder()
    bib, auth_file, merge, jach = _write_fixtures(tmp_path)
    bib_rows = b.read_pwbib1(str(bib))
    auth, auth_dups = b.read_authority(str(auth_file))
    stubs = b.read_mergebibnew_stubs(str(merge))
    cands = b.read_jachertz_candidates(str(jach))
    assert auth_dups == 0
    assert [s[0] for s in stubs] == ["PANINI", "AMB", "GHOST"]

    norm_idx, norm_coll = b.ambiguous_index(auth, b.normalize_abbrv)
    fold_idx, _fold_coll = b.ambiguous_index(auth, b.fold_abbrv)
    # AMB./amb. collide after normalization: dropped, never picked.
    assert "amb." in norm_coll

    rows = b.build_crosswalk(bib_rows, auth, norm_idx)
    joined = [r for r in rows if r[4] != "authority-only"]
    assert [(r[0], r[1], r[4], r[5]) for r in joined] == [
        ("DUP.", "001", "exact", 2),
        ("DUP.", "002", "exact", 2),
        ("AIT. BR.", "003", "normalized", 1),
    ]
    assert sum(1 for r in rows if r[4] == "authority-only") == 4

    cov = b.build_stub_coverage(stubs, auth, norm_idx, fold_idx, cands)
    by_code = {r[0]: r for r in cov}
    assert by_code["PANINI"][4] == "exact"
    assert by_code["PANINI"][5] == "none"          # [unknown ...] row
    assert by_code["PANINI"][6] == "exact"         # Jachertz, separate column
    assert by_code["AMB"][4] == "uncovered"        # collision dropped
    assert by_code["GHOST"][4] == "uncovered"

    out_x = tmp_path / "authority_crosswalk.tsv"
    out_s = tmp_path / "stub_coverage.tsv"
    rc = b.main(["--pwbib1", str(bib), "--authority", str(auth_file),
                 "--mergebibnew", str(merge), "--jachertz", str(jach),
                 "--out-crosswalk", str(out_x), "--out-stubs", str(out_s)])
    assert rc == 0
    assert out_x.read_text(encoding="utf-8").count("\n") == 8
    assert out_s.read_text(encoding="utf-8").count("\n") == 4
    # Missing registry fails closed, writes nothing.
    assert b.main(["--authority", str(tmp_path / "nope.txt")]) == 1


def test_committed_outputs_cover_all_stubs():
    b = _load_builder()
    stubs = b.read_mergebibnew_stubs(
        str(REPO / "pw_ls" / "pwbib" / "pwbib_new_work" / "mergebibnew.txt"))
    lines = (AUTH_DIR / "stub_coverage.tsv").read_text(
        encoding="utf-8").splitlines()
    assert lines[0].startswith("# stub_abbrv\t")
    assert len(lines) - 1 == len(stubs)
    xlines = (AUTH_DIR / "authority_crosswalk.tsv").read_text(
        encoding="utf-8").splitlines()
    assert xlines[0].startswith("# abbrev\t")
    for line in xlines[1:]:
        fields = line.split("\t")
        assert len(fields) == 6 and fields[2]  # every row carries an ID
