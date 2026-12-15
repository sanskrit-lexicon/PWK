"""Every Python file outside the declared py2 dirs must parse under Python 3.

Parity port of PWG tests/test_repo_py_compile.py (bughunt 14-12-2026 O2),
landed for PWK 15-12-2026 under epic E038 wave 1 (import map
docs/PWG_PRACTICES_IMPORT_MAP_2026-12-13.md I5). The excluded prefixes are
exactly the dirs PWK ruff.toml declares Python-2/legacy — a new py2 file
ANYWHERE ELSE fails CI here instead of rotting until a bughunt finds it.
Census at landing: 18 maintained files walked (16 pre-existing + this gate
and its sibling); py3-parse failures repo-wide live only inside the
excluded dirs (convertwork 1, pw_ls 25, pwkvn 2 of 429 tracked .py).
"""
import py_compile
import warnings
from pathlib import Path

from conftest import tracked_files

REPO = Path(__file__).resolve().parents[1]

#: Declared-py2 / archive prefixes — never walked. DECLARED in ruff.toml
#: (exclude list, "Python 2 legacy scripts (pre-2020 research artifacts)").
#: KEEP THIS LIST EXACTLY AS WIDE AS THE DECLARATION — a new dir added here
#: must carry its own dated declaration in ruff.toml.
DECLARED_PY2_PREFIXES = (
    "convertwork/",
    "pw_ls/",
    "pwkissues/",
    "pwkvn/",
    "verbs01/",
    "vn-sch/",
)

SKIP_PARTS = {"__pycache__", ".git"}


def _maintained_py_files():
    # Tracked files only (conftest.tracked_files): untracked trees in a
    # working copy must not enter the gate — CI sees tracked files only.
    for rel in tracked_files(".py"):
        if SKIP_PARTS & set(Path(rel).parts):
            continue
        if rel.startswith(DECLARED_PY2_PREFIXES):
            continue
        yield rel, REPO / rel


def test_every_maintained_python_file_parses_under_py3():
    n = 0
    for rel, path in _maintained_py_files():
        # The gate's contract is hard SyntaxErrors; legacy-adjacent files may
        # emit benign invalid-escape SyntaxWarnings that are not ours to fix.
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            py_compile.compile(str(path), doraise=True)
        n += 1
    # The maintained surface is nonempty — guards against the walk silently
    # degenerating (e.g. a prefix typo excluding everything). Floor sized to
    # the PWK census at landing (18 files, 15-12-2026); PWG uses >= 40 for
    # its larger surface. Raise this floor as the surface grows.
    assert n >= 15, "only %d files walked — DECLARED_PY2_PREFIXES over-matches" % n
