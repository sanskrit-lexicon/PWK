# PW abbreviation improvement plan — cross-repo (tooltip gap, `ebend.`, fences, moves M1–M5)

_Created: 16-12-2026 · Last updated: 17-12-2026_

_Dr. Mārcis Gasūns_

Handoff: [H9090](https://github.com/gasyoun/Uprava/blob/main/handoffs/H9090-OxAlpha_PWK_abbrev-uplift-plan_16.12.26.md) (OxAlpha, docs-only). Executor of the moves: [H9092](https://github.com/gasyoun/Uprava/blob/main/handoffs/H9092-OxAlpha_PWK_abbrev-tooltip-closure-sweep_16.12.26.md) (M2 + M3).

**What this document is.** One plan, written before any edit: a map of every
abbreviation asset the PW (`pw.txt`) chain touches across repos, the live
denominators a fresh session can re-derive, the fences already on record
(quoted, not paraphrased), and five ranked moves with a pass gate each.

**What it is not.** No source text, tooltip file or script is changed here.
`csl-orig/v02/pw/pw.txt` and `csl-pywork …/pwab/pwab_input.txt` are read only.

**Headline.** The tooltip gap is smaller and better sourced than the issue
trail suggests: of the 12 attested `<ab>` labels without a tooltip row, 11
already have a row in the sister dictionary's tooltip file (PWG), so M2 is a
port, not an authoring job. The `ebend.` residual of ~466 is **not** an
unmarked population: 464 of the 466 are tagged `<ls>`, which turns M3 from a
marking batch into a tag-type policy question for a human.

## 1. Cross-repo abbreviation asset map

Every row was opened through the GitHub contents API on 17-12-2026 at the
pinned commit (16 file rows: HTTP 200 + blob sha recorded; one directory row:
exists). PWK's own files are linked at `main`.

| # | Repo · asset (verified URL) | Role in the PW abbreviation chain | Live fact (17-12-2026) |
|---|---|---|---|
| A1 | csl-orig [`v02/pw/pw.txt`](https://github.com/sanskrit-lexicon/csl-orig/blob/6fc1ae9665faeac7297a693c717f944a2e98217d/v02/pw/pw.txt) | Canonical source text: `<ab>` (abbreviation) and `<ls>` (literary source) markup | blob `4bd5ec4`, sha256 `f4671585…bcc8c`, 31,498,918 bytes, 643,112 lines |
| A2 | csl-pywork [`…/pw/pywork/pwab/pwab_input.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/distinctfiles/pw/pywork/pwab/pwab_input.txt) | **PW production tooltip input** → `pwab.sqlite` | 306 keys; last change 15-02-2024 (`ea445a99`); blob `affc899` |
| A3 | csl-pywork [`…/pwab/readme.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/distinctfiles/pw/pywork/pwab/readme.txt) | Build recipe note (`pwab.sqlite`; “to update, work with pwab_input.txt / sh redo.sh”) | names `make_pwab.py` and `redo.sh`, neither present in this directory |
| A4 | csl-pywork [`…/pwg/pywork/pwgab/pwgab_input.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/distinctfiles/pwg/pywork/pwgab/pwgab_input.txt) + [`check.py`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/distinctfiles/pwg/pywork/pwgab/check.py) | **Sibling dictionary's tooltip input** — carries `<N>` counts and CHECKED / UNCHECKED / `<INFER/>` marks; the working authority for 11 of the 12 gap labels | 836 lines; blob `3718d2a` |
| A5 | csl-pywork [`…/mw/pywork/mwab/mwab_input.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/distinctfiles/mw/pywork/mwab/mwab_input.txt) | Canonical MW tooltip format (`<disp>` + `<count>lex,N ab,M</count>`) | 24,360 bytes |
| A6 | csl-pywork [`v02/makotemplates/pywork/sqlite/sqlite_txt.py`](https://github.com/sanskrit-lexicon/csl-pywork/blob/c7b95469d17e167e83099a193c4c83ac303922a4/v02/makotemplates/pywork/sqlite/sqlite_txt.py) | Text → sqlite builder shared by the tooltip databases | — |
| B1 | csl-websanlexicon [`webtc/basicdisplay.php`](https://github.com/sanskrit-lexicon/csl-websanlexicon/blob/f16fb17a1cab5bd7289a9d66c44cbaca2fbd3950/v02/makotemplates/web/webtc/basicdisplay.php) | Display side of the two tooltip channels: `<ab n="…">` = local tooltip from the attribute; plain `<ab>` = “tooltip from dictionary abbreviations database” | lines 626–633 |
| B2 | csl-websanlexicon [`webtc/basicadjust.php`](https://github.com/sanskrit-lexicon/csl-websanlexicon/blob/f16fb17a1cab5bd7289a9d66c44cbaca2fbd3950/v02/makotemplates/web/webtc/basicadjust.php) · [`webtc/dal.php`](https://github.com/sanskrit-lexicon/csl-websanlexicon/blob/f16fb17a1cab5bd7289a9d66c44cbaca2fbd3950/v02/makotemplates/web/webtc/dal.php) | “abbreviation tool tips from Xab.sqlite” (adjust, line 3246); data access `Dal('pw','pwab')` pattern (dal, line 25) | — |
| C1 | PWK [`pwkissues/issue88/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pwkissues/issue88) · [`readme.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkissues/issue88/readme.txt) · [`ablists/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pwkissues/issue88/ablists) | **The home** of PW abbreviation-markup work: change files `change_pw_ab_*.txt`, snapshots `pwab_input_0…3.txt`, global/local abbreviation censuses | ref: [issue #88](https://github.com/sanskrit-lexicon/PWK/issues/88) (closed) |
| C2 | PWK [`abbrev/`](https://github.com/sanskrit-lexicon/PWK/tree/main/abbrev) · [`readme.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev/readme.txt) | 2022 predecessor: `freq_ab.py`, `unmarked_ab.py`, change files; source of the optimised `updateByLine.py` | first pass read 64 tooltip abbreviations, found 1 without a tooltip |
| C3 | PWK [`abbrev1/`](https://github.com/sanskrit-lexicon/PWK/tree/main/abbrev1) · [`readme.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/abbrev1/readme.txt) | **Orphaned** since 15-08-2023 — see fence F5 | do not extend |
| C4 | PWK [`prefaces/pwpref03.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref03.md) · [`pwpref04.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref04.md) · [`pwpref05.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref05.md) · [`README.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/README.md) | Printed vol. 1 list of cited **works** (304 entries) | a bibliography key list, not a general-abbreviation list (§2.5) |
| C5 | PWK [`docs/PWG_PWK_PREFACE_COMPARISON.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PWG_PWK_PREFACE_COMPARISON.md) | Gates E1–E6 and follow-ups R2/R4 for anything borrowed from PWG | fences F3, F4 |
| C6 | PWK [`.ai_state.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/.ai_state.md) | Issue-triage verdicts that constrain the next markup batch | fences F1, F2 |
| C7 | PWK [`docs/pw_ls_counts_2026-12-15.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/pw_ls_counts_2026-12-15.tsv) · [`scripts/build_pw_ls_counts.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/scripts/build_pw_ls_counts.py) · [`pw_ls/`](https://github.com/sanskrit-lexicon/PWK/tree/main/pw_ls) | PW `<ls>` counts per bibliography abbreviation (the `<ls>` half of the abbreviation world) | — |
| D1 | PWG [`docs/ROADMAP_abbreviations_2026-12-09.md`](https://github.com/sanskrit-lexicon/PWG/blob/29e281275edcc9a698a76b2510fd1b5a1a9e42ae/docs/ROADMAP_abbreviations_2026-12-09.md) | The sister programme this plan mirrors (W1–W3 census → alias → authority crosswalk) | — |
| D2 | csl-observatory [`…/pwg_scan_index_tracker/ls_counts/`](https://github.com/sanskrit-lexicon/csl-observatory/tree/bd011d1ac75f85e20ca6ed60069b083566a4a624/data/pwg_scan_index_tracker/ls_counts) · [`pwg_scan_index.tsv`](https://github.com/sanskrit-lexicon/csl-observatory/blob/bd011d1ac75f85e20ca6ed60069b083566a4a624/data/pwg_scan_index_tracker/pwg_scan_index.tsv) | PWG-side `<ls>` count tables and the scan-index registry (PWG/PWK sources) | PWG only — no PW table registered here |
| D3 | kosha [`data/manifest/datasets.json`](https://github.com/gasyoun/kosha/blob/59944d8263b38c61ad4a27130facb4ef70859fc8/data/manifest/datasets.json) | Estate dataset registry: ids `pwg-scan-index-campaign`, `pwg-ls-counts` | **no abbreviation-tooltip dataset registered** |
| D4 | SanskritLexicography [`FEATURES_INDEX.md`](https://github.com/gasyoun/SanskritLexicography/blob/c3785d110ebdcb8bccdfe0f479f11c9678a51660/FEATURES_INDEX.md) (E39 markup-tag census, L16) · [`RussianTranslation/src/pwg_ab_ru.py`](https://github.com/gasyoun/SanskritLexicography/blob/c3785d110ebdcb8bccdfe0f479f11c9678a51660/RussianTranslation/src/pwg_ab_ru.py) | Capability inventory; the PWG `<ab>` bucketer (RU-column policy, 272 distinct tokens) | PWG only |
| D5 | csl-guides [`scripts/out/pw_legend.json`](https://github.com/sanskrit-lexicon/csl-guides/blob/4c1f123f5eff75283686f4a5d29c3e429d9ed69c/scripts/out/pw_legend.json) | Guides-site legend for PW, built from `pwpref03–05` (302 rows: 301 `work`, 1 `grammar`) | works sigla |

Prior-art registries checked (Uprava `main` `e0252e06`): `REUSE_INDEX.md`
has no row for a tooltip input (`pwab` / `pwgab` / `mwab`) — its nearest
entries are the PWG `<ls>` count tables; `interlinks_edges.tsv` carries
`PWK → csl-orig` and `csl-pywork → csl-orig`, but **no** `PWK → csl-pywork
(pwab)` and **no** `csl-pywork → csl-websanlexicon (tooltip sqlite)` edge.
The chain A2 → B1 is therefore findable only by reading code. That absence
is move M1.

## 2. Live denominators (16-12-2026 state; re-derived 17-12-2026)

**Inputs.** `pw.txt` = A1 (blob `4bd5ec4139625b120f806316061833b1cde9be31`,
csl-orig `main` `6fc1ae9`, sha256
`f46715853cd3f841ec9c6f841acb852039304964e407a1efe8ec17b7af7bcc8c`, UTF-8,
no BOM). `pwab_input.txt` = A2 (blob `affc8999fa1afd3c5e3d9d57d164a25d9fc2f6e3`,
csl-pywork `main` `c7b9546`, 306 lines, 18,093 bytes). Neither file has
changed since before the plan was minted (`pw.txt` last changed 13-12-2026,
`05025df`; `pwab_input.txt` 15-02-2024), and every figure below reproduces
the mint-time figures (296 · 12 / 15 · ~466).

**Method** (whole file read as one UTF-8 string; Python `re`, no flags):

1. `<ab>` count — `r'<ab>([^<]*)</ab>'`: 106,665 instances. Guard: the open-tag
   census `r'<ab\b[^>]*>'` gives 107,807, all of them either `<ab>` or
   `<ab n="…">`; `</ab>` also 107,807 (balanced).
2. Distinct labels — exact, case-sensitive text between plain tags: 296.
3. Tooltip keys — first TAB-separated field of every non-empty, non-`#` line
   of `pwab_input.txt`: 306 rows, 306 distinct keys.
4. Overlap — set(labels) vs set(keys), both directions.
5. `ebend.` — raw substring count of `ebend\.` minus tagged
   `<ab>ebend\.</ab>` count.

### 2.1 `<ab>` census and tooltip overlap

| Denominator | Value |
|---|---|
| plain `<ab>X</ab>` instances | 106,665 |
| `<ab n="READING">X</ab>` instances (second tooltip channel, B1) | 1,142 |
| open `<ab` tags / `</ab>` | 107,807 / 107,807 |
| distinct plain labels | **296** |
| tooltip keys (`pwab_input.txt`) | 306 |
| labels with a tooltip key | 284 |
| **labels without a tooltip key** | **12** (15 instances) — §3 |
| tooltip keys never seen as a plain label | 22 (`ebd.`, `Das.`, `Adj.`, `Ved.`, `f.`, `m.`, `n.`, `gen.`, …) |
| `n=` readings / distinct `n` values | 1,142 / 618 |
| label strings that occur **only** under `n=` | 249 (`k. A.`, `musik. Instr.`, `n. b.`, `i. H.`, …) |

Two consequences for any reconciler. (a) The 249 `n=`-only strings are
invisible to the key-overlap probe by design — their tooltip is the attribute,
so a drift gate must read the attribute channel before it calls a key unused:
`N. N.` is in the 22 “never plain” list and is attested 4× as
`<ab n="Nomen Nescio">N. N.</ab>`. (b) 22 keys have no plain attestation;
they are `<UNUSED/>` candidates for M2's reconciler to **flag**, not delete.

### 2.2 Tooltip gloss quality (found while reading A2)

| Denominator | Value |
|---|---|
| rows whose whole gloss is `? - ?` | 17 — all 17 attested in `pw.txt`, 1,310 instances |
| rows whose gloss contains `?` | 28 — 5,420 instances |

Examples: `überh.` and `Ueberh.` both read `? - ?` (rows 282–283) while PWG
has `überhaupt - in general` CHECKED (`<N>602</N>`). This is a reader-facing
gap larger than the 12-label one and is ranked separately (M5).

### 2.3 `ebend.` — raw vs tagged

`ebend\.` raw = **848**; `<ab>ebend\.</ab>` = **382**; delta = **466**.
The delta decomposes exactly:

| Class | Count | Note |
|---|---|---|
| tagged `<ab>ebend.</ab>` (tooltip fires) | 382 | key `ebend.` → “ebenda - ibid. (ibidem) - in the same source” |
| `<ls>ebend.</ls>` | 387 | tagged, but as a literary source — no tooltip |
| `<ls>ebend. …</ls>` with a locus (`ebend. 23`, `ebend. No. 12`) | 77 | same tag type, carries a page reference |
| untagged outside any `<ls>` | **1** | line 557960, headword `udDarita`: `fehlerhaft ebend. <ls n="PAÑCAT. ed. Bomb.">2,12,7</ls>` |
| substring of a German word form | 1 | line 556062, `hervorhebend.` — not an abbreviation; a probe artefact |
| **sum** | **848** | 382 + 387 + 77 + 1 + 1 |

So the “~466 unmarked-`<ab>` population” is 464 tagged `<ls>` + 1 untagged +
1 false positive. There is nothing to mark in bulk. The real question is a
policy one: in 464 places the reader sees `ebend.` inside a citation with no
tooltip, because the citation tag swallows the abbreviation. Re-typing
`<ls>ebend.</ls>` to `<ab>ebend.</ab>` is a source edit in `pw.txt`; for the
77 locus-bearing cases it also changes what the `<ls>` element contains
(`<ls>ebend. 23</ls>` → `<ab>ebend.</ab> <ls>23</ls>`), which moves the
citation into the page-only bucket of the `<ls>` counters (C7, D2). That
trade is for a maintainer (fence F2) → M3, `@DECIDE`.

### 2.4 Cross-check against the sister dictionary (`pwg.txt`, csl-orig `main`)

Occurrences of the 12 gap labels in `pwg.txt` (csl-orig `main` `6fc1ae9`,
blob `361ec52a`, last changed 13-12-2026): `<ab>`-tagged / all occurrences.

| Label | tagged | all | | Label | tagged | all |
|---|---|---|---|---|---|---|
| `Bedd.` | 189 | 189 | | `uberh.` | 1 | 1 |
| `Unterschrr.` | 145 | 145 | | `folg.` | 250 | 292 |
| `Corrigg.` | 77 | 77 | | `u. d.` | 9 | 10 |
| `a. a. O.` | 12 | **1,119** | | `log.` | 2 | 2 |
| `Aufl.` | 3 | 85 | | `vergl.` | 4 | 5 |
| `rel.` | 44 | 50 | | `demonstrat.` | 0 | 0 |

Two readings. (a) `a. a. O.`: of its 1,107 untagged occurrences, **all
1,107 sit inside `<ls>` elements** (e.g. `<ls>AIT. BR. a. a. O.</ls>`) and
none outside — the same tag-type class as PW `ebend.` (§2.3), not an
unmarked class. It is a PWG-side candidate for M4, not adjudicated here.
(b) The `<N>` counts in the PWG tooltip (A4) are historical, not current
attestation: `a. a. O.` carries `<N>390</N>` against 12 tagged today,
`Unterschrr.` 144 against 145. They must not be read as denominators.

### 2.5 What the printed vol. 1 list is — and is not

Over `pwpref03–05`, the line pattern `**KEY** =` yields 303 keys (the
`prefaces/README.md` count is 304 entries). Tooltip keys found in that list:
**3**. Printed keys without a tooltip row: **300**. The printed vol. 1 list
is the *Verzeichniss der citirten Werke* — bibliography sigla resolved by
`pw_ls/pwbib`, not general abbreviations. The general abbreviations the
tooltip serves (`Abl.`, `Acc.`, `Adj.`…) have **no printed definition in the
digitised PWK front matter**, and vols. 2–7 are not digitised at all (C5, R4:
“lacks data”). Therefore “verify the 12 rows against `pwpref03–05`” can only
ever return *not in the list*; the working authority is the PWG tooltip (A4),
used as a sibling-dictionary reading under fence F4.

## 3. The tooltip gap — 12 labels, 15 instances

Line numbers are 1-based lines of `pw.txt` (A1). “PWG row” is the verbatim
row of `pwgab_input.txt` (A4) at the given line; `⟨none⟩` = no PWG row.

| # | Label | Inst. | Lines | Context in `pw.txt` | PWG row (gloss · marks) | M2 action |
|---|---|---|---|---|---|---|
| 1 | `a. a. O.` | 3 | 596368, 596550, 638646 | “`<ab>a. a. O.</ab>` fehlerhaft für …” | L1 “am angeführten Ort - in the place cited (op. cit.)” · `<N>390</N>` CHECKED | port |
| 2 | `folg.` | 2 | 590181, 640447 | “das `<ab>folg.</ab>` Wort”; “dem `<ab>folg.</ab>` `<ls>HARAVIJAYA 12,45</ls>`” | L310 “folgend - following” · `<N>264</N>` CHECKED | port |
| 3 | `Aufl.` | 1 | 583296 | “in der 2ten `<ab>Aufl.</ab>` Druckfehler für …” | L75 “Auflage - edition / printing” · `<N>59</N>` CHECKED | port |
| 4 | `Bedd.` | 1 | 593833 | “in verschiedenen `<ab>Bedd.</ab>` `<ls>VĀSAV. 230,3</ls>`” | L94 “Bedeutungen - meanings” · `<N>189</N>` CHECKED | port |
| 5 | `Corrigg.` | 1 | 638808 | “(`<ab>vgl.</ab>` `<ab>Corrigg.</ab>` und Wortindex)” | L182 “Corrigenda - corrections (Latin pl.)” · `<N>77</N>` CHECKED | port |
| 6 | `Unterschrr.` | 1 | 575881 | “`<ls>MĀN. ŚR. 8</ls>` in den `<ab>Unterschrr.</ab>`” | L705 “Unterschriften - captions, signatures” · `<N>144</N>` CHECKED | port; eyeball the PWK locus — the gloss is a sibling reading |
| 7 | `vergl.` | 1 | 583063 | “lies Bogen `<ab>st.</ab>` Bogensehne und `<ab>vergl.</ab>` …” | L730 “vergleiche - compare” · `<N>5</N>` CHECKED | port (PW already has `Vergl.`, `vgl.`) |
| 8 | `rel.` | 1 | 636990 | “{%wem gehörig, cujus%} (`<ab>rel.</ab>`)” | L623 “relativ - relative” · `<N>44</N>` CHECKED | port (PW already has `Rel.`; `pw.txt` has `<ab n="relativum">rel.</ab>` ×5) |
| 9 | `uberh.` | 1 | 642614 | “III. das Klingen `<ab>uberh.</ab>` `<ls>ŚRĪKAṆṬHAC. 1,46</ls>`” | L685 “überhaupt (older sp.) - in general (older spelling)” · `<N>1</N>` CHECKED | port. **The umlaut lives in the gloss, not in the source**: `pw.txt` prints `uberh.` and stays as printed |
| 10 | `log.` | 1 | 635424 | “(`<ab>log.</ab>` `<ab>Subj.</ab>` {#dfSA#})” | L436 “logisch - logical” · `<N>2</N>` **UNCHECKED** | port with the flag kept |
| 11 | `u. d.` | 1 | 595555 | “`<ab>vgl.</ab>` `<ab>u. d.</ab>` folgenden Worte” | L683 “und der/die/das - and the (ambiguous — see local list)” · **`<INFER/>`** `<N>162</N>` **UNCHECKED** | port with both flags kept |
| 12 | `demonstrat.` | 1 | 64271 | “pleonastischen `<ab>demonstrat.</ab>` Pronomen” | ⟨none⟩ — 0 occurrences in `pwg.txt` | **author**, `<INFER/>`: sibling of the PW rows `Demonstr.` / `demonstr.` = “Demonstrativ - demonstrative” (A2 rows 75–76) |

Count: 11 ported (9 CHECKED, 1 UNCHECKED, 1 `<INFER/>` + UNCHECKED) + 1
authored = 12. After M2 the coverage denominator is 296 / 296.

## 4. Locked fences (quoted)

These bind every move below. Quoted verbatim from the named file at `main`
(C6, C5, C1, C3); nothing is paraphrased.

- **F1 — PWK #67 asked for a new gap, and this is it**
  ([`.ai_state.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/.ai_state.md), Next Steps):
  > If revisiting PWK #67, use issue88 abbreviation-markup outputs as the baseline; current `pw.txt` already marks `Simpl.` as `<ab>Simpl.</ab>`, so look for a different active abbreviation gap before proposing source edits.

  §3 is that different active gap (12 labels); it sits in the tooltip file,
  so it needs no source edit at all.

- **F2 — what a markup batch must look like** (`.ai_state.md`, Next Steps):
  > For a future markup batch, prefer a candidate with an exact active bad pattern in `csl-orig/v02/pw/pw.txt` and a documented `updateByLine.py` change file.

  M3's single untagged instance (line 557960) is an exact active bad pattern;
  it is too small for its own batch and should ride the next consolidated
  csl-corrections batch.

- **F3 — sigla are volume-aware** (C5 §7, gate E5; §4):
  > **E5** | Sigla are resolved per dictionary and volume. | Crosswalk has a `volume` column; no row resolves a siglum through a flat table.

  > Resolving a siglum is a function of (dictionary, volume), not of the dictionary alone. A flat abbreviation table will silently map a v1 siglum to a v5 edition.

- **F4 — the front-matter limit** (C5 §8, R4; §9):
  > **R4** | PWK front matter for vols. 2–7. | Marked "lacks data" until scans exist; no claim of a complete comparison before then.

  > Only PWK vol. 1 front matter is digitized; statements about PWK vols. 2–7 are outside this document's evidence.

  A PWG gloss ported into the PW tooltip is a sibling-dictionary reading.
  It is reported as such (M2's census doc carries the source line of each
  ported row), never as a PWK print definition.

- **F5 — `abbrev1/` is orphaned; issue88 is the home** (C3 `readme.txt`, first lines):
  > NOTE:  08-15-2023  THIS DIRECTORY ORPHANED.
  >   Work moved to pwkissues/issue88

- **F6 — the installed route for source edits** (C1 `readme.txt`; same text in C3):
  > cp /c/xampp/htdocs/cologne/csl-orig/v02/pw/pw.txt temp_pw_0.txt

  > python updateByLine.py temp_pw_ab_0.txt change_ab_1.txt temp_pw_ab_1.txt

  Source edits, when a move needs them, go through a committed change file
  and `updateByLine.py`, then the build and XML gates — never as a direct
  edit of `pw.txt`.

- **Standing boundary of this handoff:** no `csl-orig` commit, no scripts, no
  `temp_pw` files (H9090 edit scope).

## 5. Ranked moves M1–M5

Ranked by (reader value) × (1 / risk). Each gate is a check, not a belief.

| Move | What | Why now | Gate (pass looks like) | Lane |
|---|---|---|---|---|
| **M1 — Register the chain** | Add the two missing edges (`PWK → csl-pywork` tooltip input; `csl-pywork → csl-websanlexicon` tooltip sqlite) to `interlinks_edges.tsv`, a tooltip-input row to `REUSE_INDEX.md`, and a tooltip note on the kosha PWG/PWK source dataset. | Every later move depends on assets nobody can find (§1, prior-art paragraph). Docs only. | Each edge row carries a consumer-verified link; `interlinks` checker green; zero code change. | agent; GTD `@DO` (this pass) |
| **M2 — Close the tooltip gap: 12 rows** | Port rows 1–11 of §3 verbatim from A4 (gloss and marks unchanged), author row 12 with `<INFER/>`; ship the reconciler (atomic write, sha256 rows, `--check` drift gate, byte-identical double run) and a dated census doc. The `uberh.` umlaut is resolved in the gloss only. | 15 reader-visible labels with no tooltip; 11 / 12 rows already exist next door. | Committed script reports 296 / 296 plain labels keyed; `--check` refuses on a simulated gap; `pwab.sqlite` rebuilt, display smoke on one `a. a. O.` and one `uberh.` locus; `pw.txt` sha256 unchanged before/after. | **H9092** (csl-pywork PR + PWK census) |
| **M3 — `ebend.`: denominator first, policy second** | Commit the §2.3 classifier as the denominator script (refutation of the “unmarked ~466” premise: 464 `<ls>`-typed, 1 untagged, 1 artefact). Park the tag-type question as `@DECIDE`. The one untagged instance rides the next consolidated batch as a change file. | Marking 466 instances would be wrong on 465 of them. | Script output equals §2.3 to the unit; **no re-typing before a human ruling**; if ruled “re-type”: change file through `updateByLine.py` → `generate_dict.sh` → `xmlchk`, denominators stated pre/post, and the `<ls>` counters (C7, D2) re-run. | **H9092** (memo + script); source edit only after `@DECIDE` |
| **M4 — Sister-dictionary reciprocity** | Hand PWG the PW probe and PW the PWG one: the `n=`-only channel (249 strings) documented for the PWG bucketer (D4, L16); `a. a. O.` in `pwg.txt` (12 tagged, 1,107 inside `<ls>`) queued on the PWG abbreviation roadmap (D1) as the PWG sibling of M3. | The same classes exist on both sides; neither census sees the other. | PWG-side dated census before any PWG edit; PWK-side note landed on D1 or its successor. | agent, PWG lane |
| **M5 — Gloss quality: 17 `? - ?` rows** | Replace placeholder glosses by porting CHECKED PWG glosses where they exist (A4), flag the rest `<INFER/>`; never invent a gloss. | 1,310 attested instances show “? - ?” today — a larger reader-facing gap than §3. | Every replaced row cites its A4 line; the count of `? - ?` rows in A2 goes 17 → 0 or each survivor is named in the census; display smoke on `überh.`. | agent, csl-pywork PR |

Deliberately **not** ranked (out of scope or fenced): re-typing the 464
`<ls>ebend.</ls>` before a ruling (M3); touching `abbrev1/` (F5); the 300
printed work sigla (a bibliography concern, `pw_ls/pwbib`); PWK #12 / #15 /
#65 / #66 / #58 verdicts recorded in `.ai_state.md`.

## 6. Residuals filed with this plan

| Tag | Residual | Owner | Uprava GTD row (17-12-2026) |
|---|---|---|---|
| `@DO` | M1 chain registration sweep (edges + REUSE_INDEX + kosha note); and the H9092 executor must read §2.3 before running M3 | agent | `ZSI` |
| `@DECIDE` | `ebend.` tag-type policy: keep the 464 `<ls>ebend.…</ls>` as printed citations, or re-type to `<ab>` so the tooltip fires | MG | `ZSJ` |
| `@DO` | Merge PR #177 (this document) — the repository is PR-only for agents under the Uprava H4086 allowlist — then close H9090 | agent, after a human merge | `ZSK` |

## 7. Limits

- The 12 / 15 / 296 / 848-382-466 figures are exact for blob `4bd5ec4` and
  blob `affc899`; any change to either file moves them. The classifier and
  the overlap probe are re-runnable from the method in §2.
- The §2.4 counts are exact-string occurrences over `pwg.txt` (a letter
  directly before the label excludes the hit). The container of the untagged
  remainder was measured for three labels only: `a. a. O.` — 1,107, all
  inside `<ls>`; `folg.` — 1 inside `<ls>`, 41 inside longer `<ab>` labels;
  `Aufl.` — 35 inside `<ls>`, 47 outside both tag types. Only the first is
  adjudicated in this plan.
- The 303 / 304 difference in §2.5 is one printed entry the line pattern does
  not capture; it was not chased.
- PWK vols. 2–7 front matter is not digitised (F4), so no ported gloss is a
  PWK print definition.
- Line numbers in `pw.txt` are those of the 643,112-line blob.
- `make_pwab.py` and `redo.sh` named in A3 were not located (a GitHub code
  search for `pwab` in csl-pywork returns only the readme and the sqlite
  scripts); the M2 executor must establish the real rebuild route before
  shipping rows.

_Dr. Mārcis Gasūns_
