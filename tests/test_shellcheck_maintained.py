"""shellcheck gate for the maintained shell surface.

Parity port of PWG tests/test_shellcheck_maintained.py (bughunt 14-12-2026
V4, H7788) landed for PWK 15-12-2026 under epic E038 wave 5 (H9049). The gate
keeps every maintained *.sh shellcheck-clean at error severity. The
maintained set is the walk of tracked *.sh outside the declared-py2/archive
prefixes (exactly the six ruff.toml exclusions, mirroring
tests/test_repo_py_compile.py); census at landing 15-12-2026: exactly ONE
file, abbrev1/redo_dev.sh, which shipped shebang-less (SC2148) — fixed in the
same landing by adding a POSIX `#!/bin/sh` header; the pre-fix red run is the
gate's negative test. Skipped on boxes without the shellcheck binary (CI
wiring is deferred — the local gate is the pin).
"""
import shutil
import subprocess
from pathlib import Path

import pytest

from conftest import REPO, tracked_files

#: Declared-py2 / archive prefixes — never walked. Keep in lockstep with
#: ruff.toml exclude and DECLARED_PY2_PREFIXES in tests/test_repo_py_compile.py.
DECLARED_PREFIXES = (
    "convertwork/",
    "pw_ls/",
    "pwkissues/",
    "pwkvn/",
    "verbs01/",
    "vn-sch/",
)

pytestmark = pytest.mark.skipif(shutil.which("shellcheck") is None, reason="shellcheck not installed")


def test_maintained_shell_scripts_shellcheck_clean():
    # Tracked files only (conftest.tracked_files): an untracked tree in the
    # working copy must not break or pollute the gate — ported verbatim from
    # PWG, where a filesystem walk went live-red in a dirty shared tree while
    # CI stayed green (14-12-2026 drain).
    sh_files = [str(REPO / rel) for rel in tracked_files(".sh")
                if not rel.startswith(DECLARED_PREFIXES)]
    assert sh_files, "maintained .sh walk came up empty — prefixes over-match?"
    proc = subprocess.run(["shellcheck", "-S", "error", *sh_files],
                          capture_output=True, text=True)
    assert proc.returncode == 0, proc.stdout + proc.stderr


def test_tracked_walk_ignores_untracked_files():
    """Pin: an untracked *.sh in the tree never enters the gate's walk."""
    try:
        subprocess.run(["git", "ls-files"], cwd=REPO, check=True,
                       capture_output=True)
    except Exception:
        pytest.skip("git unavailable — tracked_files falls back to rglob")
    probe = REPO / ".gate-probe-untracked.sh"
    try:
        probe.write_text("#!/bin/sh\ntrue\n", encoding="utf-8")
        assert ".gate-probe-untracked.sh" not in tracked_files(".sh")
    finally:
        probe.unlink(missing_ok=True)
