"""Smoke tests - Jachertz AS normalizer (GTD ZGL / D3).

Gold pairs are transliterations verified against the thesis text and
the approved candidate resolutions; unattested (letter, digit) pairs
must be flagged, never guessed. Read-only.
"""
import importlib.util

from conftest import REPO

SCRIPT = (REPO / "pw_ls" / "pwbib" / "jachertz" / "as_normalizer.py")
MATCHES = SCRIPT.parent / "as_normalizer_matches.tsv"


def _load():
    spec = importlib.util.spec_from_file_location("as_normalizer", SCRIPT)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def test_gold_pairs():
    n = _load()
    gold = {
        "Pa1n2ini": "Pāṇini",
        "Ka1tantra": "Kātantra",
        "Arjunasama1gama": "Arjunasamāgama",
        "Mas4aka Kalpasu1tra": "Maśaka Kalpasūtra",
        "As2t2a1vakra": "Aṣṭāvakra",
        "Can2d2akaus4ika": "Caṇḍakauśika",
        "Ra1jataran3gin2i1": "Rājataraṅgiṇī",
        "Pan5catantra": "Pañcatantra",
        "Alam2ka1ra": "Alaṃkāra",
        "Mita1ks2ara": "Mitākṣara",
        "Br2haspati": "Bṛhaspati",
        "S4KD": "ŚKD",
    }
    for src, expected in gold.items():
        text, flags = n.transliterate_as(src)
        assert text == expected, src
        assert flags == [], (src, flags)


def test_unmapped_flagged_not_guessed():
    n = _load()
    text, flags = n.transliterate_as("Harshak4.")
    assert text == "Harshak4."
    assert flags == ["unmapped:k4"]
    text, flags = n.transliterate_as("Pra1jac11k4.")
    assert "unmapped:c1" in flags and "unmapped:k4" in flags


def test_fold_key():
    n = _load()
    assert n.fold_key("Āpastamba.") == n.fold_key("APASTAMBA")
    assert n.fold_key("Bhagavadgītā") == "BHAGAVADGITA"


def test_build_matches_tiers():
    n = _load()
    heads = [("Xyz1", "Xyzā", ""), ("Qa1", "Qā", ""), ("Qb1", "Qī", "")]
    stubs = [("XYZĀ", "TOK1", "1"), ("XY", "TOK2", "2"),
             ("Q", "TOK3", "3"), ("SKIP", "TOK4", "4")]
    rows, ambiguous = n.build_matches(stubs, heads, {"SKIP"})
    by_stub = {r[0]: r for r in rows}
    assert by_stub["XYZĀ"][2] == "exact"
    assert by_stub["XY"][2] == "head-prefix"
    assert "Q" not in by_stub and ambiguous == 1
    assert "SKIP" not in by_stub


def test_committed_matches_snapshot():
    # Snapshot 13-12-2026: one new stub-prefix proposal beyond the
    # 37 candidates (Durgādāsa); regenerating updates this test.
    lines = MATCHES.read_text(encoding="utf-8").splitlines()
    assert lines[0].startswith("# stub_abbrv\t")
    rows = [l.split("\t") for l in lines[1:]]
    assert [(r[0], r[2]) for r in rows] == [("DURGADASA.ZU.VOP",
                                             "stub-prefix")]
