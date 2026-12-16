# PWK Runbook

_Created: 15-12-2026 · Last updated: 16-12-2026_

_Dr. Mārcis Gasūns_

Operator runbook for PWK (Böhtlingk, *Sanskrit-Wörterbuch in kürzerer
Fassung* — Cologne corrections repo). Adapted from the PWG runbook
practice 15-12-2026 (epic E038 wave 1, import map I6 in
[`docs/PWG_PRACTICES_IMPORT_MAP_2026-12-13.md`](docs/PWG_PRACTICES_IMPORT_MAP_2026-12-13.md)).
The PWG runbook's GitHub issue-cleanup/labels/milestones phases live in
[`PWG/RUNBOOK.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/RUNBOOK.md)
and are referenced from §5, not duplicated here.

## 0. Terminology: maintained vs legacy surface

- **Maintained surface** — everything outside the six dirs declared
  legacy in [`ruff.toml`](ruff.toml): `convertwork/`, `pw_ls/`,
  `pwkissues/`, `pwkvn/`, `verbs01/`, `vn-sch/`. Census 15-12-2026:
  18 Python files (`tests/`, `abbrev/`, `prefaces/`, `scripts/`).
  New code lands here and is gated; new code in legacy dirs is one-off
  research artefacts by definition.
- **Legacy surface** — frozen pre-2020 pipeline scripts, many Python 2
  (census 15-12-2026: all 28 py3-parse failures sit inside legacy dirs).
  Historical evidence, not a place to add features. Strings inside
  legacy dirs are never silently regenerated; outputs record their
  source paths and hashes instead (see `pw_ls/pwbib/authority/`).

## 1. Daily verification (the gates)

```bash
python -m pytest tests/ -v        # smoke suite + repo gates
ruff check .                      # E9/F63/F7 on the maintained surface
```

CI ([`.github/workflows/ci.yml`](.github/workflows/ci.yml)) runs the
same plus: change-file format validator (`NNN old/new/ins/del`),
UTF-8 encoding check on active correction files, YAML lint,
changelog duplicate-entry guard, F821 undefined-name gate, CodeQL,
Semgrep, and the org [`data-validate`](.github/workflows/data-validate.yml)
reusable gate. Repo gates in `tests/`:

| Gate | Guards |
|---|---|
| `test_repo_py_compile.py` | every maintained `.py` parses under Python 3 |
| `test_repo_utf8_no_bom.py` | no tracked text file starts with a BOM (1 baselined frozen workfile, dated) |
| `test_prefaces.py` | pref edition contract + exact rebuild reproducibility |

## 2. Pipeline regeneration (from [`CLAUDE.md`](CLAUDE.md))

Assume `$BASE/sanskrit-lexicon/` layout with `csl-orig/v02/pw/pw.txt`
canonical. Line-level corrections:

```bash
python updateByLine.py <input_file> <changein_file> <output_file>
```

Rebuild + validate XML (from `csl-pywork/v02/`):

```bash
sh generate_dict.sh pw ../../pw
sh xmlchk_xampp.sh pw
```

Bibliography pipeline (from `pw_ls/pwbib/`) — **Python 3** since
H9046/H9051 (E038 wave 2): `crefmatch.py`, `pwbib1.py` and its local
deps `pwbib_parse0.py`/`transcoder.py` are ported, and `pwbib1.py`
executes end-to-end under py3 (locked by
[`tests/test_pwbib_pipeline.py`](tests/test_pwbib_pipeline.py)).
Real chain (`as_roman.xml` is read from the cwd, so run from inside
`pw_ls/pwbib/`):

```bash
python3 pwbib1.py pwbib0.txt pwbib1.txt
python3 crefmatch.py pwbib1.txt ../pw_dhaval/abbrvwork/abbrvoutput/sortedcrefs.txt crefmatch.txt pwbib_new.txt pwbib_unused.txt > crefmatch_log.txt
```

`sh redo.sh` runs exactly these two steps. The regenerated
`pwbib1.txt` is byte-identical to the committed 2016 file (503
records), so neither it nor `pwbib_parse0_log.txt` is regenerated;
rerun into a scratch output and diff before overwriting any
committed sidecar (`crefmatch_log.txt` drift is documented in the
H9046 [`CHANGELOG.md`](CHANGELOG.md) entry).

Maintained (py3, tested) bibliography tooling lives in
`pw_ls/pwbib/authority/` (authority crosswalk, registry refresh,
AS normalizer) with tests in `tests/test_pwbib_authority.py`,
`tests/test_registry_refresh.py`, `tests/test_as_normalizer.py`.

Abbreviation markup (from `abbrev/`):

```bash
python unmarked_ab.py pw.txt pwab_input.txt freq_ab.txt
python updateByLine.py temp_pw_0.txt change_1.txt temp_pw_1.txt
```

Prefaces (front matter, the PWK export-grade lane — see
[`docs/PIPELINE_MANUAL.md`](docs/PIPELINE_MANUAL.md)): rebuild the
combined editions with `python prefaces/build_combined.py`; the smoke
suite locks exact reproducibility.

## 3. Change discipline

- Corrections land as `NNN old/new/ins/del` change files, never as
  hand-edits to generated outputs (`pwbib1.txt`, `mergebibnew.txt`):
  record at source (`pwbib_new.txt`), regenerate.
- Every landing updates [`CHANGELOG.md`](CHANGELOG.md) `[Unreleased]`
  in the same PR; the duplicate-entry guard fails CI on copy-paste.
- Census before decisions: counts first (dated doc + totals that sum),
  classifications after. Issue-thread impressions are not evidence.

## 4. Session discipline

- Tracked state: [`.ai_state.md`](.ai_state.md) (WIP section names the
  live lane) + this runbook. Update both in the landing PR.
- `SESSION_NEXT.md` / `SESSION_LAST.md` / `SESSION_CLOSE.md` are
  **untracked local scratch**, as in PWG — useful inside a working
  tree, never committed; a session that ends without writing them
  into `.ai_state.md` has not handed over.
- Work lands via claimed worktree off `origin/main` + PR; the shared
  main tree is never edited directly.

## 5. Issue cleanup (reference)

Labels, milestones and project hygiene follow the PWG runbook phases
1–10 ([`PWG/RUNBOOK.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/RUNBOOK.md)):
audit → type/severity labels → milestones by type → CLAUDE.md/readme
truth-pass → final commit. PWK-specific: bibliography and markup
questions stay open until a census doc (§3) enumerates instances;
`needs-human-review` needs a named decision, not elapsed time.

## 6. Premortem pointers (standing failure modes)

- **Alias collisions** in bibliography matching (bare surnames are
  homograph-prone): volume-qualify before merging rows.
- **Registry drift** between `csl-pywork` and local `pwbib*.txt`:
  verified-only modes fail closed, never fall back to fuzzy.
- **Stale-copy counts**: any census must name its canonical input
  path + hash; temp copies double-count silently.
