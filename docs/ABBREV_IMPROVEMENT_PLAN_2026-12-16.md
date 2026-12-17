_Created: 16-12-2026 · Last updated: 16-12-2026_

_Dr. Mārcis Gasūns_

# Abbreviation improvement plan — cross-repo inventory and next moves

**Purpose.** Answers, from committed evidence only: *how to improve PWK's abbreviation handling, building on every abbreviation work-stream the org has already run in other repos*. Authored as the execution item of an `/acl-uplift` pass (16-12-2026): one session, one item — this plan is the item; the ranked moves in §4 are what subsequent sessions execute. Prior art was extended, not re-derived (H281 rule): every asset in §1 was found on the org's registry surfaces (REUSE_INDEX, FEATURES_INDEX, PROJECT_INTERLINKS, Uprava GTD, memory store) or measured live against the canonical text (§2); no abbreviation survey was re-mined from scratch.

**Stop condition of the authoring pass.** One committed plan doc landed via PWK PR; zero source-text edits; handoff minted-and-closed in the same session; GTD residuals filed.

## 1. What exists — the cross-repo asset map

| # | Asset | Where | State | Reusable for |
|---|---|---|---|---|
| A1 | issue88 `<ab>` markup pipeline: detector [`abbrev/unmarked_ab.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/unmarked_ab.py), applier [`abbrev/updateByLine.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/updateByLine.py) (optimized 12-2026, H8842 line-refusal + [tests](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/test_updateByLine.py)), counter [`abbrev/freq_ab.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/freq_ab.py), label lists [`pwkissues/issue88/ablists/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pwkissues/issue88/ablists) | PWK | active baseline | the source-edit route for any new marking batch (M3) |
| A2 | Production tooltip DB [`pwab_input.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/main/v02/distinctfiles/pw/pywork/pwab/pwab_input.txt) — 305 keys, canonical CDSL tooltip format | csl-pywork | in production | M2 closure target; format authority |
| A3 | Preface legend store [`scripts/out/pw_legend.json`](https://github.com/gasyoun/csl-guides/blob/main/scripts/out/pw_legend.json) (302 rows for PW, generated 24-07-2026; emitted by [`pref_legend_emit.py`](https://github.com/gasyoun/csl-guides/blob/main/scripts/pref_legend_emit.py) against [`legend.schema.json`](https://github.com/gasyoun/csl-guides/blob/main/scripts/legend.schema.json)) — the printed-page authority (PWK vol. 1 list, 304 keys per [`prefaces/README.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/README.md)) | csl-guides | committed | M2 three-set reconciliation |
| A4 | **A72 census** — computed grammatical-abbreviation polysemy across the digitized CSDL canon (H6409, [PR #545](https://github.com/sanskrit-lexicon/csl-atlas/pull/545)): 45 dictionaries, 1,506,391 entries, 1,037,648 `<ab>` labels, 34,765 distinct labels, 448/4,752 legend strings polysemous — [report](https://github.com/sanskrit-lexicon/csl-atlas/blob/main/reports/ABBREV_CENSUS_V1_2026.md) · [payload](https://github.com/sanskrit-lexicon/csl-atlas/blob/main/data/abbrev/abbrev_census.json) · [builder](https://github.com/sanskrit-lexicon/csl-atlas/blob/main/scripts/build_abbrev_census.py) | csl-atlas | census v1 landed | conventions template (numbers emitted by a committed script, corpus/legend pinned by hash); polysemy checks for M2 |
| A5 | **L16 bucketer** [`pwg_ab_ru.py`](https://github.com/gasyoun/SanskritLexicography/blob/master/RussianTranslation/src/pwg_ab_ru.py) — PWG's 12,194 `<ab>` occurrences / 272 distinct tokens partitioned into `RU_MAP` (122 → Russian) / `BUCKET_B` (138 stay Latin) / `RESIDUE` (14 declared-undecided), census gate exits 1 on any unknown token ([FEATURES_INDEX row](https://github.com/gasyoun/SanskritLexicography/blob/master/FEATURES_INDEX.md); ruling MG 02-09-2026, [CONTRADICTIONS §4](https://github.com/gasyoun/SanskritLexicography/blob/master/CONTRADICTIONS.md)) | SanskritLexicography | landed + gated | the pattern to copy for any PW-side display bucketing — **after** a PW ruling exists (M5) |
| A6 | **PWG abbreviation programme** [`docs/ROADMAP_abbreviations_2026-12-09.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/docs/ROADMAP_abbreviations_2026-12-09.md) — W1–W7 over PWG's `<ls>` chain (baseline 413,925 refs; matcher work landed 09–11-12-2026); per-volume printed abbreviation pages pwgpref07–11, 16, 19 | PWG | W2 matcher landed | M1's source data; W7 parity consumes PWK's crosswalk |
| A7 | **PWG↔PWK preface comparison** [`docs/PWG_PWK_PREFACE_COMPARISON.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PWG_PWK_PREFACE_COMPARISON.md) ([PR #157](https://github.com/sanskrit-lexicon/PWK/pull/157)) — §4 consequence + gate E5; §8 R2 defines the crosswalk deliverable | PWK | committed 12-12-2026 | M1's specification and acceptance |
| A8 | **MWS tooltip-format precedent** — canonical CDSL abbreviation-tooltip format: `key ⇥ <id>…</id> <disp>…</disp>`, `<INFER/>` flags editor-made-up labels, `<UNMARKED>`/`<UNUSED/>` flag printed-page entries with no text instances ([canonical `mwabbreviations/mwab_input.txt`](https://github.com/sanskrit-lexicon/MWS/blob/main/mwabbreviations/mwab_input.txt); worked files e.g. [`mwsissues/issue65/tooltips/`](https://github.com/sanskrit-lexicon/MWS/tree/main/mwsissues/issue65/tooltips)) | MWS | canonical | the format every pwab extension must copy |
| A9 | PWG `<ls>`-per-abbreviation count tables, frozen + current (739,056 / 799,500) — [csl-observatory](https://github.com/sanskrit-lexicon/csl-observatory/tree/main/data/pwg_scan_index_tracker/ls_counts) | csl-observatory | committed | citation-side context; work-family rollup warning (fold by abbreviation before summing) |
| A10 | Bibliography-side authority registry — csl-pywork#120 refresh (12-12-2026, `[unknown]` 289→284); PWK-side census in [`pw_ls/pwbib/authority/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pw_ls/pwbib/authority) | csl-pywork / PWK | refreshed | governs `<ls>`-abbreviation matching, **not** `<ab>` display — listed with its fences (#15/#65) |

## 2. Live denominators (measured 16-12-2026)

Corpus: canonical `csl-orig/v02/pw/pw.txt` (643,112 lines; latest correction batch `05025df`, 13-12-2026). Numbers marked *probe* are one-shot greps that size the work — every number a move ships must be re-emitted by that move's committed script (A72 convention; the H800 denominator lesson).

- `<ab>` instances **106,665**; `<lex>` instances **177,783** (*probe*).
- Distinct `<ab>` labels: **296** (*probe*: regex `<ab>([^<]+)</ab>` over lines, whitespace-stripped).
- Production tooltip DB (A2, as checked out locally): **305 keys**.
- Attested labels with a tooltip key: **284** → **106,650 of 106,665 instances (99.99 %)**.
- **Attested labels with NO tooltip key: 12 labels / 15 instances** — the M2 closure table:

| label | instances | provisional reading (verify against pwpref03–05 + scan before shipping) |
|---|---|---|
| `a. a. O.` | 3 | am angeführten Orte (= loc. cit.) |
| `folg.` | 2 | folgende(n) |
| `Bedd.` | 1 | Bedeutungen |
| `log.` | 1 | logisch (?) |
| `u. d.` | 1 | uncertain — und die / unter den (?) |
| `vergl.` | 1 | vergleiche (variant of vgl.) |
| `Corrigg.` | 1 | Corrigenda |
| `rel.` | 1 | relativ (?) |
| `demonstrat.` | 1 | demonstrativ (?) |
| `Aufl.` | 1 | Auflage |
| `uberh.` | 1 | überhaupt — **umlaut lost** (`überh.`): possible transcoding artifact, resolve against the scan first |
| `Unterschrr.` | 1 | Unterschriften |

- Four sets to reconcile in M2 (they do not coincide): 296 attested labels · 305 tooltip keys · 302 legend rows · 304 printed keys (`prefaces/README.md`). The surplus keys are candidates for `<UNUSED/>`; attested-but-unprinted labels get `<INFER/>`.
- Unmarked German-abbreviation residue (*probe*: raw string hits − exact `<ab>X</ab>` tag hits; combined-tag forms are NOT counted — M3's script re-measures properly): **`ebend.` ≈466** (848 raw / 382 exact-tag), `best.` ≈5, `s. u.` ≈4, `gedr.` ≈2, `Hdschr.` ≈2, `vgl.` ≈1, `d. h.` ≈1; `v. a.`, `u. s. w.`, `z. B.`, `Vgl.`, `Schol.` fully covered or absent. `ebend.` (= *ebendaselbst*, "ibid.") is the one material residual.

## 3. Locked and refuted — fences any improvement must quote

- **PWK #12** (bracketed `<ls>`): stale/no-op — "canonical `csl-orig/v02/pw/pw.txt` has no active `rg '<ls>\([^)]*</ls>\)'` hits … Decision: stale/no-op until an active source file reproduces the exact bad pattern" (.ai_state 27-06-2026).
- **PWK #15** (duplicate pwbib abbreviations): needs-human-review — "do not patch `pwbib1.txt` mechanically".
- **PWK #65** (pwbib `xx` titles): needs-human-review — "no patch without explicit abbreviation policy".
- **PWK #66** (`s. u.`): answer-only — sub-voce cross-reference convention; "next work, if any, belongs to display/link verification" (→ routing as DTB/linking, not source correction).
- **PWK #67** (missing markup): already-covered for the cited example — "future work should find a new active unmarked abbreviation" → M3 is exactly that find (`ebend.`).
- **[`abbrev1/`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev1/readme.txt) is ORPHANED** (readme 15-08-2023: "Work moved to pwkissues/issue88") — do not revive it; issue88 is the pipeline home.
- **E5** (A7 §7): "Sigla are resolved per dictionary and volume" — a flat PWG↔PW siglum table is forbidden by the org's own comparison doc; the crosswalk carries a `volume` column.
- **L16 gate + CONTRADICTIONS §4**: never infer a token's bucket from absence in a map; the census gate exits 1 on unknown tokens. The 02-09-2026 ruling is PWG-scoped — PW needs its own ruling before any translated display (M5).
- **Route discipline** (CLAUDE.md issue pattern): source-text changes only as `updateByLine.py` change files against a local `temp_pw_N.txt`, then `generate_dict.sh` + `xmlchk_xampp.sh` validation, then csl-orig install/commit; temp files stay untracked.

## 4. Ranked moves

| # | Move | Owner / effort | Reuses | Net-new | Gate / acceptance |
|---|---|---|---|---|---|
| **M1** | **ZE2 crosswalk** — `pwg_pw_abbrev.tsv` (PWG siglum → PWK's 304 vol.-1 keys; columns: work, edition, volume, evidence page, status same/renamed/absent/new) | agent @DO **ZE2** (minted 12-12-2026, queued, S ~2 ч) | A6 per-volume pages, A7 §8 R2, A3 | the TSV + builder | R2 acceptance: every PWK siglum has a verdict; every PWG siglum used in `pwg.txt` covered or queued with a reason; E5 `volume` column mandatory |
| **M2** | **Tooltip three-set reconciliation + 12-label closure** — committed reconciler script over {attested `<ab>` labels} × {A2 keys} × {A3 legend rows} × {304 printed keys}; emits the 12 missing `<disp>` rows in the A8 format (each reading verified against pwpref03–05 + scan; `<INFER/>` where not printed; resolve `uberh.` umlaut first) and flags `<UNUSED/>` surplus keys | agent, S | A2, A3, A4 conventions, A8 format, PWK's own [`scripts/build_pw_ls_counts.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/scripts/build_pw_ls_counts.py) pattern (atomic write, sha256 rows, `--check` drift gate) | script + dated census doc + 12 tooltip rows | byte-identical double run; `--check` green; denominators stated; csl-pywork display parity after install |
| **M3** | **`ebend.` (+ small German residue) unmarked-`<ab>` batch** — enlarge the M3 input list with `ebend.`/`s. u.` **after** M2's tooltip rows exist (a newly marked token with no tooltip renders empty), rerun the issue88 detector, ship as an issue-style change file | agent, M | A1 route end-to-end (detector → change file → `updateByLine.py` → XML gates → csl-orig install) | change file + issue folder + pre/post denominators | FP review per pattern (combined-tag forms eyeballed), XML validity green, citation text unchanged, denominators stated pre/post (probe says ≈466 `ebend.` — the script re-measures) |
| **M4** | **`<lex>`-side parity check** — same reconciler over the 177,783 `<lex>` instances vs the `<lex>` tooltip surface | agent, S | M2's script (tag as parameter) | sidecar | same census/`--check` gates |
| **M5** | **PW display-bucket ruling** — does PW get an EN/RU display policy for its German grammatical abbreviations (L16-style buckets), and do any PW labels need A72's polysemy treatment? | **MG only** (@DECIDE) | A5 pattern, A4 polysemy table | none — decision only | decision recorded on the GTD @DECIDE row; unblocks no mechanical work before M2 |

Order: M1 (already queued as ZE2) → M2 → M3 (consumes M2's tooltip rows) → M4 (rides M2's script) → M5 (decision any time; nothing mechanical waits on it).

## 5. Two-gates principle (H825)

Research metrics and shipping gates are different roles, not a conflict: the census/coverage numbers (M2–M4 outputs) are reporting artifacts — recomputable from committed scripts, denominators stated, model tier + exact version stamped per generated batch. The repo's hard gates stay exactly as they are: XML validity (`generate_dict.sh` / `xmlchk_xampp.sh`), the `updateByLine.py` change-file route, the H8842 line-number refusal, the py-compile/no-BOM repo gates. No gate is relaxed to make a coverage number look conventional.

## 6. Execution provenance and residuals

- This pass: handoff minted-and-closed in the same session (executor GLM-5.3-Flash `zai-coding-plan/glm-5.3-flash`); plan doc landed via PWK PR (docs-only — no `csl-orig` text touched, no `temp_pw_*.txt` created).
- GTD residuals filed the same pass: an agent `@DO` row for the M2+M3 sweep (queued handoff), and an `@DECIDE` row for M5 (MG).
- A72 row unaffected: no paper-status change — the plan defers all paper work; A72's next items remain the related-work sweep + venue/format cut, tracked in [Veche/ARTICLES.md](https://github.com/gasyoun/Veche/blob/main/ARTICLES.md).

## References

- PWK pipeline: [`abbrev/`](https://github.com/sanskrit-lexicon/PWK/tree/main/abbrev) · [`pwkissues/issue88/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pwkissues/issue88) · [`prefaces/`](https://github.com/sanskrit-lexicon/PWK/tree/main/prefaces)
- Tooltip + legend authorities: [pwab_input.txt](https://github.com/sanskrit-lexicon/csl-pywork/blob/main/v02/distinctfiles/pw/pywork/pwab/pwab_input.txt) · [pw_legend.json](https://github.com/gasyoun/csl-guides/blob/main/scripts/out/pw_legend.json) · [legend.schema.json](https://github.com/gasyoun/csl-guides/blob/main/scripts/legend.schema.json)
- Census + policy: [A72 report](https://github.com/sanskrit-lexicon/csl-atlas/blob/main/reports/ABBREV_CENSUS_V1_2026.md) · [pwg_ab_ru.py](https://github.com/gasyoun/SanskritLexicography/blob/master/RussianTranslation/src/pwg_ab_ru.py) · [CONTRADICTIONS §4](https://github.com/gasyoun/SanskritLexicography/blob/master/CONTRADICTIONS.md)
- Crosswalk spec: [PWG_PWK_PREFACE_COMPARISON.md](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PWG_PWK_PREFACE_COMPARISON.md) · [PWG ROADMAP_abbreviations_2026-12-09.md](https://github.com/sanskrit-lexicon/PWG/blob/main/docs/ROADMAP_abbreviations_2026-12-09.md)
- Format precedent: [MWS tooltip workfiles](https://github.com/sanskrit-lexicon/MWS/tree/main/mwsissues/issue65/tooltips)
- Queue: [Uprava GTD_NEXT_ACTIONS.md](https://github.com/gasyoun/Uprava/blob/main/GTD_NEXT_ACTIONS.md) (row `ZE2`)
