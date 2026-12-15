"""No tracked text file carries a UTF-8 BOM (except baselined paths).

Parity port of PWG tests/test_repo_utf8_no_bom.py (bughunt 14-12-2026 V6),
landed for PWK 15-12-2026 under epic E038 wave 1 (import map I5). The
changefile contract mandates UTF-8 no BOM and the post-write hook enforces
it for agent writes only — this gate guards the repo itself. BOM only:
full decode is deliberately NOT checked here (cp1252-era originals are
legitimately non-UTF-8).

Census 15-12-2026 (origin/main): exactly 1 of 1,323 tracked text files
carries a BOM — baselined below by exact path. A new BOM anywhere else
fails CI; a baselined entry that disappears also fails (retire the row).
"""
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]
BOM = b"\xef\xbb\xbf"
TEXT_SUFFIXES = (".txt", ".tsv", ".md", ".py", ".sh", ".yml", ".yaml", ".xml", ".json", ".csv")

#: path -> dated reason. Census 15-12-2026: the sole BOM carrier is a
#: frozen step0 german workfile (Thomas's utf8_v1 staging output), not a
#: maintained correction file; rewriting it would silently alter a frozen
#: historical artefact. Retire this row when the file is regenerated.
BASELINED_BOM = {
    "pwkvn/step0/german/thomas/utf8_v1/unknown_x.txt":
        "frozen step0 staging workfile, census 15-12-2026 (E038 wave 1)",
}


def _tracked_text_files():
    out = subprocess.run(["git", "-C", str(REPO), "ls-files"],
                         capture_output=True, text=True, check=True).stdout.splitlines()
    for rel in out:
        if rel.endswith(TEXT_SUFFIXES):
            yield REPO / rel


def test_no_tracked_text_file_starts_with_bom():
    bad = []
    seen_baselined = set()
    for path in _tracked_text_files():
        with open(path, "rb") as f:
            if f.read(3) == BOM:
                rel = path.relative_to(REPO).as_posix()
                if rel in BASELINED_BOM:
                    seen_baselined.add(rel)
                else:
                    bad.append(rel)
    assert not bad, "%d tracked text file(s) start with a UTF-8 BOM: %s" % (len(bad), bad[:10])
    retired = set(BASELINED_BOM) - seen_baselined
    assert not retired, "baselined BOM path(s) no longer carry a BOM — retire the row: %s" % sorted(retired)
