"""Smoke tests - mergebibnew_py3 generator (GTD ZGL application pass).

Locks the Python 3 port's behavioral contract with the Python 2
original: crefmatch abbreviation adjustments (changes list, MBH/xx
special case), seqnum/volume semantics, stable sort, and the recorded
title (` — TITLE`) extraction. A second test guards against drift:
regenerating from the committed inputs must reproduce the committed
mergebibnew.txt exactly. Read-only; writes only in tmp_path.
"""
import importlib.util

from conftest import REPO

SCRIPT = (REPO / "pw_ls" / "pwbib" / "pwbib_new_work"
          / "mergebibnew_py3.py")
WORK = SCRIPT.parent


def _load():
    spec = importlib.util.spec_from_file_location("mergebibnew_py3", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_merge_fixture(tmp_path):
    m = _load()
    bib = ("KAP.(BALL.)\t344\t+\t==\t1\tKAP. (BALL.)\tKapila title.\n"
           "MBH\t189\t+\txx\t2\tMBH.\tMBH title.\n")
    new = ("; a comment line\n"
           "PA7N2INI (1) \u2014 PĀṆINI. Ed. X.\n"
           "GHOST (2)\n")
    out = m.merge(bib.splitlines(keepends=True),
                  new.splitlines(keepends=True))
    assert out == [
        "GHOST:GHOST:4:0:?",
        "KAP:KAP:344:1:Kapila title.",
        "MBH.ED.VARDH:MBH.ed.Vardh:189:2:MBH title.",
        "PANINI:PA7N2INI:3:0:PĀṆINI. Ed. X.",
    ]


def test_committed_output_regenerates_exactly(tmp_path):
    m = _load()
    out_path = tmp_path / "mergebibnew_regen.txt"
    rc = m.main([str(WORK.parent / "pwbib1.txt"),
                 str(WORK.parent / "pwbib_new.txt"),
                 str(out_path)])
    assert rc == 0
    committed = (WORK / "mergebibnew.txt").read_text(encoding="utf-8")
    assert out_path.read_text(encoding="utf-8") == committed


def test_title_counts_after_application():
    rows = (WORK / "mergebibnew.txt").read_text(
        encoding="utf-8").splitlines()
    fields = [r.split(":") for r in rows]
    assert len(fields) == 790
    assert sum(1 for f in fields if f[4] == "?") == 258
    assert sum(1 for f in fields if f[3] == "0") == 287
