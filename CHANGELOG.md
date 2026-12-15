_Created: 13-06-2026 · Last updated: 15-12-2026_

# Changelog

All notable changes to PWK are documented here.

This repository does not currently publish versioned release notes. Entries use
dated maintenance snapshots; keep upcoming work under [Unreleased] until it is
ready for a dated entry.

## [Unreleased]

### Changed
- Performance: [`abbrev/updateByLine.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/updateByLine.py) (the universal correction-loop transaction tool) now reads/writes via builtin `open` + single join instead of per-line `codecs` streams, with precompiled change-line regexes. Semantics preserved exactly — including the codecs line-boundary fallback for exotic boundaries and the H8842 line-number `< 1` refusal carried over from local `main`; new [`abbrev/test_updateByLine.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/test_updateByLine.py) locks exit codes, output bytes and no-output-on-error. Measured on the canonical 643,112-line `pw.txt` (interleaved medians): 2.1× with 5,000 changes, 2.8× with 50,000 changes; output byte-identical in both cases. The 17 per-issue historical copies under `pwkissues/`/`pwkvn/`/`vn-sch/`/`pw_ls/` are unchanged.
- Copy-refresh (GTD `ZKG`): the 17 frozen per-issue `updateByLine.py` copies are now byte-identical to the optimized [`abbrev/updateByLine.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/updateByLine.py) — 12 plain copies verbatim, 5 copies (issue88/ablists, issue91, issue93, issue95, issue111) keeping their `sys.stdout.reconfigure(encoding='utf-8')` variant line. Verified per copy: mixed `new`/`ins`/`del`, CRLF and exotic-boundary inputs, and mismatch exit behaviour all match the canonical script, and a 5,000-change run on canonical `pw.txt` is byte-identical from plain and variant copies alike.

### Added
- Parity wave 5 from PWG (epic E038, H9049): baseline gates for the maintained surface. [`tests/test_shellcheck_maintained.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_shellcheck_maintained.py) runs shellcheck at error severity over tracked `.sh` minus the six declared prefixes — census 15-12-2026: exactly one file, [`abbrev1/redo_dev.sh`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev1/redo_dev.sh), which shipped shebang-less; SC2148 fixed by adding a POSIX `#!/bin/sh` header (no other lines touched). [`tests/test_ruff_legacy_baseline.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_ruff_legacy_baseline.py) + committed [`tests/fixtures/ruff_legacy_baseline.json`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/fixtures/ruff_legacy_baseline.json) run `ruff --isolated --select E9,F821` over the 18-file maintained `.py` walk and diff against the baseline — a new finding (new crash path) or a retired row goes red; regenerate with `PWK_RUFF_BASELINE_UPDATE=1`. Baseline at landing: 0 findings — an empty pin that still guards every future undefined-name landing. Both gates skip cleanly when the binary is missing.
- Parity wave 2 (H9046, E038): [`pw_ls/pwbib/crefmatch.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch.py) and [`pw_ls/pwbib/pwbib1.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib1.py) ported from Python 2 to Python 3 with semantics preserved (print calls, `xrange`→`range`, `iteritems`→`items`, stdout reconfigured to utf-8 so `print()` emits the bytes the py2 `.encode('utf-8')` prints wrote). New [`tests/test_pwbib_pipeline.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_pwbib_pipeline.py) + fixtures smoke the port as subprocesses: a synthetic-fixture run (locks the abbrvadj changes list, the MBH/`xx` special case, new/unused removals and the three gap files) and a real-chain rerun on the committed pwbib inputs (all summary counts byte-identical to the 2016 py2 log; side outputs key-set-identical, line order only differs by py2-dict-hash vs py3-insertion order). The committed [`crefmatch_log.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/crefmatch_log.txt) sidecar is intentionally NOT regenerated: a fresh run differs in 18 `Case` lines whose `titleunicode` column changed when `pwbib1.txt` was regenerated 2016-08-05 (after the log) — input drift, not port drift. pwbib1.py parses under py3 but still cannot execute: its deps `pwbib_parse0.py`/`transcoder.py` remain py2-only (blocker locked by a test; porting them was out of scope).
- Parity wave 1 from PWG (epic E038, import map I5/I6): org [`data-validate`](https://github.com/sanskrit-lexicon/PWK/blob/main/.github/workflows/data-validate.yml) reusable-gate opt-in; repo gates [`tests/test_repo_py_compile.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_repo_py_compile.py) (every maintained `.py` parses under Python 3, prefixes mirror `ruff.toml` exclusions exactly) and [`tests/test_repo_utf8_no_bom.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_repo_utf8_no_bom.py) (strict no-BOM census 1/1,323, the one frozen step0 workfile baselined by exact path); `tracked_files()` helper in [`tests/conftest.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/conftest.py); operator [`RUNBOOK.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/RUNBOOK.md) (maintained-vs-legacy surface, gates, regen commands, session discipline).
- Preface smoke suite ported from PWG ([`tests/`](https://github.com/sanskrit-lexicon/PWK/tree/main/tests), H5799 pattern): locks the 5-page × DE/EN/RU front-matter contract, the combined [`pwpref_all.{de,en,ru}.md`](https://github.com/sanskrit-lexicon/PWK/tree/main/prefaces) completeness (TOC, section headings, scan-source notes) and exact build reproducibility; new CI job `smoke-tests`. Fixed [`prefaces/build_combined.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/build_combined.py) so it reads the YAML block when a dated header precedes it (the 05-09-2026 header pass had silently broken regeneration) and keeps the per-file header/byline out of the combined body.
- [`docs/PW_SCAN_SOURCES_QUALITY.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PW_SCAN_SOURCES_QUALITY.md): scan-source inventory for PW front matter (Cologne vol. 1 only; IA uoft vols. 1–7; Google vol. 1; DLI Theil 1; Meyer body only) with a same-page OCR quality measurement (*Vorwort*, Tesseract 5.5.3 `deu`): IA uoft 10.3 % WER after grayscale + background division, Google 13.1 %, DLI 16.4 %, Cologne 17.3 %. Recommendation for R4: IA uoft is the only all-volume source and measures best.

## [1.0.1] - 2026-08-30
### Added
- Front-matter OCR methods note and cite path: [`prefaces/METHODS.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/METHODS.md) (scan source, engines A/B, translation policy, BibTeX); root [`CITATION.cff`](https://github.com/sanskrit-lexicon/PWK/blob/main/CITATION.cff) expanded with OCR identifiers and dual-cite message (H1558).
- METHODS.md: documented the join between this repo's pref pages and the csl-guides legend store (`pw_legend.json`) + naming-authority ruling; spot-checked 16 sampled legend keys against `prefaces/pwpref03–05.md` — all match exactly, no key rewrite warranted ([`prefaces/PW_LEGEND_SPOTCHECK_2026-07-27.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/PW_LEGEND_SPOTCHECK_2026-07-27.md), H1597).

## [1.0.0] - 2026-06-13

### Added
- Added this changelog so repository-level changes have a stable home.
- Recorded the current repository purpose: Böhtlingk, Otto; Sanskrit-Wörterbuch in kürzerer Fassung, 7 Bände.

### Recent Git History
- 2026-05-29 ai-wip: add .pre-commit-config.yaml (yaml-only)
- 2026-05-29 ai-wip: add CodeQL SAST workflow (php)
- 2026-05-29 ai-wip: add .github/dependabot.yml for GitHub Actions auto-updates
- 2026-05-29 fix(ci): smarter change-file validator + per-repo excludes

_Dr. Mārcis Gasūns_
