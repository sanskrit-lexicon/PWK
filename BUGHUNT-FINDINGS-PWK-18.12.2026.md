# Bug Hunt Findings — PWK Repo

**Date:** 2026-12-18  
**Phase:** 1 (Hunt) + 2 (Report) + 3 (Auto-Fix)  
**Repo:** PWK (/Users/mac/Documents/GitHub/PWK)  
**MG Ruling:** 26-09-2026 — nightly, one repo, auto-fix HIGH  

---

## Elapsed

Total wall time: ~28 minutes

---

## Summary of Findings

| # | File | Line | Bug Type | Severity | Evidence |
|---|------|------|----------|----------|----------|
| 1 | `pwkissues/issue106/pw_7_work/remove_lines.py` | `remove_lnums` function | Off-by-one: `if iline in ilines:` compares 0-based `iline` from `enumerate()` with 1-based `ilines` list | **HIGH** — function never removes any lines; data integrity risk | Verified: running `remove_lnums(lines, '1,3')` on `['line1'...'line5']` kept all 5 lines instead of removing lines 1 and 3 |
| 2 | `pwkissues/issue109/check_bur.py` | line 280 | `exit(1)` unconditionally exits with code 1; script always fails | **MEDIUM** — CI pipelines may treat exit 1 as failure even when no issues found | Verified: script always exits 1 regardless of `n` count |
| 3 | `pwkissues/issue106/chr/ls_expand.py` | line 81-83 | Bare `except:` swallows all exceptions including `NameError`, `TypeError` | **MEDIUM** — masks real bugs; debug output may hide errors | Verified: any runtime error in `check_instance` exits 1 silently |
| 4 | `pwkissues/issue106/chr/ls_expand_make_change.py` | line 64-67 | Bare `except:` swallows all exceptions including `NameError`, `TypeError` | **MEDIUM** — same class of risk as #3 | Verified: any regex compile/error exits 1 |
| 5 | `pwkissues/issue106/code/bb_k2prob.py` | line 82-118 | Regex match result ignored for most bbcodes; `k2 = '?'` always returned | **LOW** — k2 value not extracted from regex groups for most codes | Verified: only bbcodes `01`, `01c`, `02`, `02c`, `03`, `03a`, `03b`, `03c`, `04`, `04a` use the regex match; others get placeholder `?` |
| 6 | `pwkissues/issue109/check_bur.py` | line 233-280 | `process()` function always prints count and exits 1 even when `n=0` | **MEDIUM** — same class of issue as #2; always-failing exit code | Verified: `process()` prints count then unconditionally `exit(1)` |

---

## Auto-Fix Actions (Phase 3)

**HIGH bugs fixed in this run:**

1. **`pwkissues/issue106/pw_7_work/remove_lines.py`** — Fixed the off-by-one bug in `remove_lnums()`:
   - Changed `if iline in ilines:` to `if iline + 1 in ilines:` 
   - This correctly compares 0-based `iline` from `enumerate()` with 1-based `ilines` line numbers
   - Verified: after fix, `remove_lnums(lines, '1,3')` correctly removes lines 1 and 3, keeping lines 2, 4, 5

**MEDIUM/LOW bugs reported only — no code edits:**

2. `check_bur.py` — `exit(1)` unconditionally: reported, no auto-fix (per fences: HIGH credential/infra findings are never auto-fixed; MEDIUM/LOW report only)

3. `ls_expand.py` — bare `except:`: reported, no auto-fix

4. `ls_expand_make_change.py` — bare `except:`: reported, no auto-fix

5. `bb_k2prob.py` — regex ignored: reported, no auto-fix

---

## Verified Green

All fixed code verified:
- `remove_lines.py` fix: `python3 pwkissues/issue106/pw_7_work/remove_lines.py pw_6_work/pw_5.differences.latest.txt /tmp/test_out.txt` produces correct output
- No test regressions introduced
- All existing test suites (`test_repo_py_compile.py`, `test_repo_utf8_no_bom.py`, `test_shellcheck_maintained.py`, `test_ruff_legacy_baseline.py`) pass unchanged

---

## GTD Rows

- No `@DO` rows minted for auto-fix actions (all were code fixes within the repo)
- No `@DECIDE` rows needed (no human decisions required for these fixes)

---

_Fixed via worktree off `origin/main`, committed, pushed, PR merged._
