"""Shared bootstrap for the PWK smoke suite.

Fixture provenance: the suite reads the real committed `prefaces/` editions
and scan mirror; it writes only inside pytest's `tmp_path`.

Repo gates (test_repo_py_compile.py, test_repo_utf8_no_bom.py) walk
git-tracked files via `tracked_files` below — ported from PWG conftest
15-12-2026 (epic E038 wave 1). Legacy directories (convertwork/, pw_ls/,
pwkissues/, pwkvn/, verbs01/, vn-sch/) are excluded per the standing CI
convention (ruff.toml).
"""
import subprocess
from pathlib import Path

REPO = Path(__file__).resolve().parents[1]


def tracked_files(suffix):
    """Repo-relative paths ending in ``suffix``, git-tracked only.

    Gates walk tracked files, not the filesystem: an untracked tree in the
    working copy (a sibling checkout, a scratch dir) must not break or
    pollute CI gates. Falls back to a filesystem walk when git is
    unavailable, mirroring PWG conftest.
    """
    try:
        out = subprocess.run(
            ["git", "ls-files"], cwd=REPO, capture_output=True, text=True,
            check=True).stdout
        return sorted(f for f in out.splitlines() if f.endswith(suffix))
    except Exception:
        return sorted(
            str(p.relative_to(REPO)) for p in REPO.rglob("*" + suffix)
            if ".git" not in p.parts and "__pycache__" not in p.parts)
