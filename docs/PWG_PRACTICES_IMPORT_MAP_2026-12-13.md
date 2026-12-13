# PWG best practices → PWK: import map where PWK is stuck

_Created: 13-12-2026 · Last updated: 13-12-2026_

_Dr. Mārcis Gasūns_

Question answered: which practices proven in the sister dictionary
[PWG](https://github.com/sanskrit-lexicon/PWG) (Böhtlingk–Roth, the large
*Sanskrit-Wörterbuch*) unblock which stuck lanes in PWK (Böhtlingk's
*Kurzfassung*), and what is already imported. Evidence probed live
13-12-2026: both repos' `main` trees, open issues, recent commits.

## Where PWK is stuck (evidence)

| # | Stuck lane | Evidence |
|---|---|---|
| S1 | Bibliography resolution in human-review limbo | [`.ai_state.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/.ai_state.md) (last triage 27-06-2026): #15 duplicate abbreviations and #65 `xx` titles marked `needs-human-review` — "no single old/new source rule"; #128 Jachertz wiring has 37/287 stubs resolved and waits on maintainer decisions (approve rows, recording mechanism, follow-ups) |
| S2 | Link-target indexes built, not shipped | `pwkissues/issue84/` (MBH Bombay) and `issue83fix/` (Gorresio) contain finished `index.js` / `make_js_index.py` / `lsfix2.py` artefacts; issues #84, #83, #109, #81 stay open on install/display, not on indexing |
| S3 | Link-splitting ready, parked on batch cadence | #145: 141 lines, +181 linkable addresses, validated change file parked in [csl-corrections#366](https://github.com/sanskrit-lexicon/csl-corrections/pull/366) "for the next consolidated batch" — technique done, cadence is the blocker |
| S4 | Markup questions with no census | #58 (`<sic/>`, 27 markers), #80 (LS sequences), #66 (`s.u.` display): `.ai_state.md` records "review-only / answer-only" verdicts with no enumerated instance table to decide from |
| S5 | Display layer built 2016, never deployed | `pw_ls/pwbib/displayprep/` idle since 2016 (flagged in #128 decision 3); #96 pw/pwg LS display and #97 basicdisplay revisions open |
| S6 | Pipeline code untested beyond prefaces | `tests/` on `main` holds only `test_prefaces.py` (ported in #158); the `pw_ls/pwbib` chain (`crefmatch.py`, `pwbib1.py`) has no smoke suite; no `data-validate` gate; `.ai_state.md` stale since 05-09-2026 |

Already imported from PWG (do not re-import): baseline ruff CI
(self-described in `.github/workflows/ci.yml` as "Pilot-tested on PWG"),
changelog duplicate guard (#152), preface smoke suite (#158), SC2164 cd-guards
(#156), PWG/PWK preface comparison docs (#157, #159).

## PWG practices worth importing (evidence)

| # | PWG practice | Evidence |
|---|---|---|
| P1 | **Authority-registry abbreviation resolution** in waves: W1 reconciliation census → W2 alias table + normalized matching → W3 opt-in secondary matching source + verified-only mode, resynced against the shared `csl-pywork` registry | PWG #260–#264 (09–11-12-2026), #286–#288; artefacts `abbrvaliases.tsv`, `abbrv6_authority_crosswalk.py`, `authority_crosswalk.tsv`, `matchcrefs_authority_verified.txt`; dated census `abbrv_source_ids_2026-12-12.md` names homograph risks (MANU, BHARATA, KAṆ./KAṆĀDA…) and a numbered Next list |
| P2 | **Full-auto diff censuses** before any hand decision | PWG #240: 674 added / 832 removed / 215 unknowns diffed mechanically; `abbrv_triage_2026-12-09.md` |
| P3 | **Scan-index campaign registry** outside the dict repo, consuming existing gospel files, never re-deriving counts | `csl-observatory` tracker (55/82 works indexed) over PWG `pwgbib_input.txt` + `sortedcrefs.txt`; `pwg-ls-counts` tables carry input hashes |
| P4 | **Bughunt → fix-wave → perf-wave loop** | `BUGHUNT-FINDINGS-PWG-05.11.2026.md` (#253) → fixes F1–F4 (#257) → change-lane perf (#258) |
| P5 | **Session/docs SLA**: RUNBOOK, SESSION_NEXT/LAST, CLAUDE.md freshness truth-passes | PWG `RUNBOOK.md`, `SESSION_NEXT.md`; truth-pass PRs #255, #256 |

## Import map (stuck lane → practice → concrete first step)

| Import | Unblocks | First step |
|---|---|---|
| I1. Port P1 to `pw_ls/pwbib`: alias table + authority crosswalk against the same `csl-pywork` registry, verified-only mode | S1 (#15, #65, #128) | Generate `pwbib` authority crosswalk; duplicates become volume-qualified IDs instead of hand merges; the 37 Jachertz rows become a second, tiered matching source (the AS-scheme normalizer in #128 is exactly PWG's alias table) |
| I2. Port P2: dated census docs with per-instance classification (keep / fix / human) | S4 (#58, #80, #66) | One census file for the 27 `<sic/>` markers + #80 sequences, counts first, decisions after — replaces issue-thread limbo |
| I3. Port P3: register PWK indexes/counts in the observatory tracker style with input hashes | S2 (#83, #84, #109, #81) | `pw-ls-counts` table from `pw.txt` via the gospel `sortedcrefs` path; ship built indexes with the next batch |
| I4. Ship S3 with I3's batch run | S3 (#145) | No new technique: the `ls_split` generator + its three refusals are proven (zero false splits on `pwg.txt`); land csl-corrections#366 in the next consolidated batch |
| I5. Extend tests: `test_pwbib_pipeline.py` over `crefmatch`/`pwbib1` (PWG `test_abbrv_pipeline.py` analogue) + enable the org `data-validate` gate | S6 | Copy PWG `.github/workflows/data-validate.yml`; frozen-split fixtures like PWG #260 |
| I6. Adopt P5 session discipline | S6 | `RUNBOOK.md` + `SESSION_NEXT.md`; refresh `.ai_state.md` (stale 05-09-2026) |

Reverse flow, honestly: PWK is ahead on prefaces — vol. 1 front-matter
OCR + EN/RU translations and the operator
[`PIPELINE_MANUAL.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PIPELINE_MANUAL.md)
landed June–July 2026 while PWG #210 (OCR English prefaces) is still open.
The crop-at-divider / romanization-key-first / machine count-verify method
documented in the PWK readme is the export candidate there, not an import.

## Premortem (this import touches `main` via PR)

- **Alias collisions.** PWG's census shows bare surnames (MANU, BHARATA)
  are homograph-prone; a PWK alias table built without volume qualification
  would merge distinct works silently. Early signal: crosswalk rows where
  one alias maps to two registry IDs.
- **Registry drift.** If `csl-pywork` registry and PWK's local `pwbib*.txt`
  diverge, verified-only mode must fail closed (PWG W3 behaviour), never
  fall back to fuzzy matches.
- **Point of no return:** merging a regenerated `pwbib1.txt`; everything
  before that is reviewable text. Keep the generated-file rule: titles
  recorded at source (`pwbib_new.txt`), never hand-edited into generated
  `mergebibnew.txt` (the #128 constraint).

## Next

1. I1 authority crosswalk for `pw_ls/pwbib` (agent lane; unblocks #15/#65/#128 decisions as checkboxes).
2. I4+I3: ride the next consolidated csl-corrections batch (#145 change file + built indexes).
3. I2 census doc for #58/#80; I5/I6 hygiene in the same pass as any pwbib change.

_Dr. Mārcis Gasūns_
