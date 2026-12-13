"""Smoke tests - pw_ls/pwbib/authority registry refresh proposal (GTD ZGH).

Fixture tests classify synthetic [unknown] registry rows into the five
evidence tiers and check the print-quality flags that keep defective or
homograph-risk expansions out of the verbatim-ready set. The committed
proposal TSV is checked against the 13-12-2026 snapshot counts.
Read-only with respect to the tree.
"""
import importlib.util

from conftest import REPO

SCRIPT = (REPO / "pw_ls" / "pwbib" / "authority"
          / "registry_refresh_proposal.py")
PROPOSAL = SCRIPT.parent / "registry_refresh_proposal.tsv"


def _load_builder():
    spec = importlib.util.spec_from_file_location("regrefresh", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_print_flags():
    b = _load_builder()
    assert b.print_flags("X.", ", Benares 1921.") == "defective-leading-comma"
    assert b.print_flags("X.", "TEXT Bi?? in.") == "defective-garble"
    assert b.print_flags("M. K. S.", "MĀN. K. S.") == "weak-xref-only"
    assert b.print_flags("BHĀG.", "BHAGAVADGITĀ, Ausg. von SCHLEGEL.") \
        == "homograph-risk"
    assert b.print_flags("ŚĀŚVATA", "ŚĀŚVATA'S ANEKĀRTHASAMUCCAYA.") == ""


def _write_fixtures(tmp_path):
    auth = tmp_path / "pwbib_input.txt"
    auth.write_text(
        "1001\tCLEAN.\tClean.\t[unknown literary source] \n"
        "1002\tBROKEN.\tBroken.\t[unknown literary source] \n"
        "1003\tKAP. (BALL.)\tKap.\t[unknown literary source] \n"
        "1004\tBHĀG.\tBhag.\t[unknown literary source] \n"
        "1005\tPANINI\tPanini\t[unknown literary source] \n"
        "1006\tSTUBONLY\tStub.\t[unknown literary source] \n"
        "1007\tGHOST.\tGhost.\t[unknown literary source] \n"
        "1008\tKNOWN.\tKnown.\tKNOWN WORK, Berlin 1826. \n",
        encoding="utf-8")
    bib = tmp_path / "pwbib1.txt"
    bib.write_text(
        "SLP1A\t001\t+\t==\t1\tCLEAN.\tA CLEAN TITLE, Berlin 1826. \n"
        "SLP1B\t002\t+\t==\t1\tBROKEN.\t, defective start. \n"
        "SLP1C\t003\t+\t==\t1\tKAP. (BALL. )\tKapila Aphorisms, 1852. \n"
        "SLP1D\t004\t+\t==\t1\tBHAG.\tBHAGAVADGITĀ, Ausg. von SCHLEGEL. \n",
        encoding="utf-8")
    merge = tmp_path / "mergebibnew.txt"
    merge.write_text(
        "PANINI:PANINI:694:0:? \n"
        "STUBONLY:STUBONLY:700:0:? \n",
        encoding="utf-8")
    jach = tmp_path / "jachertz_candidates.tsv"
    jach.write_text(
        "pwbib_abbrv\tpwbib_id\tmatch_how\tjachertz_head\teditions\n"
        "PANINI\t694\texact\tPa1n2ini\tEd. Boehtlingk, Bonn, 1840. \n",
        encoding="utf-8")
    return auth, bib, merge, jach


def test_proposal_tiers(tmp_path):
    b = _load_builder()
    auth, bib, merge, jach = _write_fixtures(tmp_path)
    rows = b.build_proposal(
        b.read_unknown_rows(str(auth)), b.read_pwbib1(str(bib)),
        b.read_mergebibnew_stubs(str(merge)),
        b.read_jachertz_candidates(str(jach)))
    by_id = {r[0]: r for r in rows}
    assert len(rows) == 7  # the KNOWN row is not [unknown]
    assert by_id["1001"][2] == "print-exact" and by_id["1001"][5] == ""
    assert by_id["1002"][5] == "defective-leading-comma"
    assert by_id["1003"][2] == "print-folded"
    assert by_id["1004"][5] == "homograph-risk"
    assert by_id["1005"][2] == "jachertz" and by_id["1005"][3] == ""
    assert "Pa1n2ini" in by_id["1005"][4]
    assert by_id["1006"][2] == "stub-link"
    assert by_id["1007"][2] == "none"
    ready = [r for r in rows if r[2].startswith("print-") and not r[5]]
    assert [r[0] for r in ready] == ["1001", "1003"]

    out = tmp_path / "registry_refresh_proposal.tsv"
    rc = b.main(["--authority", str(auth), "--pwbib1", str(bib),
                 "--mergebibnew", str(merge), "--jachertz", str(jach),
                 "--out", str(out)])
    assert rc == 0
    assert len(out.read_text(encoding="utf-8").splitlines()) == 8
    assert b.main(["--authority", str(tmp_path / "nope.txt")]) == 1


def test_committed_proposal_snapshot():
    lines = PROPOSAL.read_text(encoding="utf-8").splitlines()
    assert lines[0].startswith("# authority_id\t")
    rows = [l.split("\t") for l in lines[1:]]
    # Post-csl-pywork#120 snapshot (13-12-2026): the 5 verbatim-ready rows
    # were filled in the registry, leaving 284 [unknown] rows and an
    # empty verbatim-ready set (only the 4 flagged print rows remain).
    assert len(rows) == 284
    ready = {r[0] for r in rows if r[2].startswith("print-") and not r[5]}
    assert ready == set()
