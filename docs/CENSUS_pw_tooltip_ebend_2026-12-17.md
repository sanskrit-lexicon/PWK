# PW tooltip closure and `ebend.` denominator — census 17-12-2026

_Created: 17-12-2026 · Last updated: 17-12-2026_

_Dr. Mārcis Gasūns_

Handoff: [H9092](https://github.com/gasyoun/Uprava/blob/main/handoffs/H9092-OxAlpha_PWK_abbrev-tooltip-closure-sweep_16.12.26.md) (OxAlpha) — executes moves **M2** and **M3** of [the abbreviation improvement plan](https://github.com/sanskrit-lexicon/PWK/blob/305fa491016f3cb4557206dbd4f73c44b4c924cb/docs/ABBREV_IMPROVEMENT_PLAN_2026-12-16.md). Every figure below is the output of a committed script, re-derived on 17-12-2026 from the two inputs named in §1.

**Headline.** The PW tooltip input now keys **296 / 296** attested plain `<ab>` labels (12 rows added, [csl-pywork #123](https://github.com/sanskrit-lexicon/csl-pywork/pull/123) — open, a human merges). The “unmarked ~466 `ebend.`” premise is **refuted**: 464 are tagged `<ls>`, 1 is untagged, 1 is a word substring. Marking in bulk would have been wrong on 465 of 466.

## 1. Inputs

| Input | Blob | sha256 | Size |
|---|---|---|---|
| csl-orig `v02/pw/pw.txt` (main `6fc1ae9`) | `4bd5ec4` | `f46715853cd3f841ec9c6f841acb852039304964e407a1efe8ec17b7af7bcc8c` | 643,112 lines, 31,498,918 bytes |
| csl-pywork `…/pwab/pwab_input.txt` before M2 (main `c7b9546`) | `affc899` | `293cd74a27a8e1d876fc9fadc0aa2a2a94a2572d0c56d6195dd1b88a52560c99` | 306 rows, 18,093 bytes |
| csl-pywork `…/pwab/pwab_input.txt` after M2 (branch `h9092-pwab-tooltip-12`, commit `b6758e4`) | `ad7543f` | `b37694af12f3751b5d3ce81282631e95ed9a4f0e76f93c866e32fed12b09a18c` | 318 rows, 19,852 bytes |
| csl-pywork `…/pwgab/pwgab_input.txt` (the ported rows' source) | `3718d2a` | — | 836 lines |

`pw.txt` was read only: its sha256 is the same before and after the work.

## 2. M2 — denominators, before and after

| Denominator | Before | After |
|---|---|---|
| plain `<ab>X</ab>` instances | 106,665 | 106,665 |
| `<ab n="…">X</ab>` instances | 1,142 | 1,142 |
| open `<ab` tags / `</ab>` | 107,807 / 107,807 | 107,807 / 107,807 |
| distinct plain labels | 296 | 296 |
| tooltip rows (keys) | 306 | 318 |
| labels with a tooltip key | 284 | **296** |
| **labels without a tooltip key** | **12** (15 instances) | **0** |
| keys never seen as a plain label | 22 | 22 |
| of which attested under `n=` (not unused) | 3 | 3 |
| `<UNUSED/>` candidates | 19 | 19 |
| rows whose whole gloss is `? - ?` | 17 | 17 |

Method: plan §2, unchanged — whole file read as one UTF-8 string, `<ab…>label</ab>` pairs split into the plain and the attribute channel, exact case-sensitive labels, first TAB field of every non-blank non-`#` line as the key.

Command (exit 0 = PASS):

```
python pwab_reconcile.py check --source <csl-orig/v02/pw/pw.txt>
PASS structural: 318 rows, every row a tooltip row, no duplicate key
WARN (non-fatal): line 4: key '; Med.' != <id>Med.</id> (disabled / tombstone row)
PASS manifest: 318 row sha256 equal to pwab_rows.sha256
PASS coverage: 296 / 296 plain <ab> labels keyed
CHECK PASS
```

## 3. The 12 rows

Each row is `KEY<TAB><id>KEY</id> <disp>gloss</disp>` followed by provenance: the ported marks (CHECKED / UNCHECKED / `<INFER/>`), the PWG source line, the PWG historical `<N>` count (provenance only — never a denominator, plan §2.4). The display renders the `<disp>` content only (`basicadjust.php getABdata`). Flags follow the MWS canonical mwab convention (`MWS/DATA_DICTIONARY.md`): `<INFER/>` = not printed, expansion inferred.

| # | Key | Gloss | Marks | Source | `pw.txt` lines | Inst. | Row sha256 |
|---|---|---|---|---|---|---|---|
| 1 | `a. a. O.` | am angeführten Ort - in the place cited (op. cit.) | CHECKED | PWG L1 (`<N>390</N>`) | 596368, 596550, 638646 | 3 | `0db4e7580f951266…` |
| 2 | `Aufl.` | Auflage - edition / printing | CHECKED | PWG L75 (`<N>59</N>`) | 583296 | 1 | `551c0b537fcd2ea7…` |
| 3 | `Bedd.` | Bedeutungen - meanings | CHECKED | PWG L94 (`<N>189</N>`) | 593833 | 1 | `168442bddcb60915…` |
| 4 | `Corrigg.` | Corrigenda - corrections (Latin pl.) | CHECKED | PWG L182 (`<N>77</N>`) | 638808 | 1 | `8176429826dcc1e3…` |
| 5 | `demonstrat.` | Demonstrativ - demonstrative | <INFER/> authored | authored — no PWG row | 64271 | 1 | `24b5953b886ad789…` |
| 6 | `folg.` | folgend - following | CHECKED | PWG L310 (`<N>264</N>`) | 590181, 640447 | 2 | `1136a1e5e0fd4a77…` |
| 7 | `log.` | logisch - logical | UNCHECKED | PWG L436 (`<N>2</N>`) | 635424 | 1 | `0b145450de3f8307…` |
| 8 | `rel.` | relativ - relative | CHECKED | PWG L623 (`<N>44</N>`) | 636990 | 1 | `88d6990614ee7587…` |
| 9 | `u. d.` | und der/die/das - and the (ambiguous — see local list) | <INFER/> UNCHECKED | PWG L683 (`<N>162</N>`) | 595555 | 1 | `738cef865c90d02c…` |
| 10 | `uberh.` | überhaupt (older sp.) - in general (older spelling) | CHECKED | PWG L685 (`<N>1</N>`) | 642614 | 1 | `e484420515aae7d3…` |
| 11 | `Unterschrr.` | Unterschriften - captions, signatures | CHECKED | PWG L705 (`<N>144</N>`) | 575881 | 1 | `464cef04da0a0145…` |
| 12 | `vergl.` | vergleiche - compare | CHECKED | PWG L730 (`<N>5</N>`) | 583063 | 1 | `ef9ee447979ca113…` |

Source of the rows: [`pwab_pending_H9092_2026-12-17.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/b6758e4/v02/distinctfiles/pw/pywork/pwab/pwab_pending_H9092_2026-12-17.txt); the full 64-hex sha256 of all 318 rows: [`pwab_rows.sha256`](https://github.com/sanskrit-lexicon/csl-pywork/blob/b6758e4/v02/distinctfiles/pw/pywork/pwab/pwab_rows.sha256).

## 4. Verification against print and scans — **not available**

- Over `prefaces/pwpref03–05.md` the printed vol. 1 list has 303 keys (`**KEY** =`). **0 of the 12** keys are in it (checked also as `überh.` with the umlaut: 0). Only three printed keys have a tooltip row at all: `Med.`, `P.`, `Roxb.`.
- The printed vol. 1 list is the *Verzeichniss der citirten Werke*; vols. 2–7 are not digitised (plan §2.5, fence R4). There is **no scan** to verify a general abbreviation against.
- So the working authority is the PWG tooltip, used as a sibling-dictionary reading (fence F4): 11 rows are PWG readings, not PWK print definitions; row 12 is an authored sibling of the PW rows `Demonstr.` / `demonstr.` and carries `<INFER/>`.

This is a stated limit, not a pass.

## 5. Flagged, not changed

- **19 `<UNUSED/>` candidates** — keys with no plain attestation and none under `n=`: `; Med.`, `Adj.`, `Adv.`, `adv.`, `das.`, `Das.`, `ebd.`, `ep.`, `gen.`, `klass.`, `Masc.`, `masc.`, `n.`, `Pron.`, `Pronom.`, `Pronomm.`, `Ved.`, `ved.`, `Prākrit`. Three more never-plain keys are attested under the attribute channel and are therefore not unused: `f.`, `m.`, `N. N.`. A drift gate that reads only the plain channel would call these three unused — the reconciler reads both (plan §2.1 a).
- **`; Med.`** — a tombstone row whose key carries a `; ` prefix (disabled 26-12-2019; the active row is `Med.` → “Medium – ātmanepada”, 1,335 attestations). Reported as a non-fatal WARN.
- **17 `? - ?` placeholder rows** (1,310 attested instances) — move M5, out of scope here.

## 6. The reconciler

[`pwab_reconcile.py`](https://github.com/sanskrit-lexicon/csl-pywork/blob/b6758e4/v02/distinctfiles/pw/pywork/pwab/pwab_reconcile.py) — Python ≥ 3.9, standard library only.

| Subcommand | Contract | Evidence (17-12-2026) |
|---|---|---|
| `census` | denominators of §2 + per-row sha256; `--json`, `--md` | pre: 284 keyed / 12 unkeyed; post: 296 / 0 |
| `apply --add FILE` | validated rows appended in casefolded key order; atomic write (temp file in the same directory, fsync, `os.replace`); idempotent | blob `affc899` + pending → `b37694af12f3751b5d3ce81282631e95ed9a4f0e76f93c866e32fed12b09a18c` twice, equal to the committed file (`cmp`) |
| `manifest` | per-row sha256 → `pwab_rows.sha256`, atomic | 318 rows |
| `check --source` | fail-closed: structural · manifest · coverage; no source ⇒ exit 2 INCONCLUSIVE | PASS; on the pre-M2 file: FAIL coverage, 12 labels |
| `selftest` | positive and negative controls | PASS 9 / 9 — refuses a simulated gap, a tampered row, an invalid pending row; a double `apply` run is byte-identical |

`pwab.sqlite` was rebuilt locally with `sqlite_txt.py … pwab`: 318 rows; `a. a. O.` → “am angeführten Ort - in the place cited (op. cit.)”, `uberh.` → “überhaupt (older sp.) - in general (older spelling)”. The umlaut lives in the gloss only; `pw.txt` prints `uberh.` and is unchanged. The **live** display smoke on one `a. a. O.` and one `uberh.` locus is owed after the server-side rebuild that follows the merge.

## 7. M3 — the `ebend.` denominator (refutation memo)

Script: [`pwkissues/issue88/ebend_classify.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkissues/issue88/ebend_classify.py) — puts every `ebend\.` occurrence of `pw.txt` into exactly one class and exits 0 only when the classes sum to the raw count.

| Class | Count | Note |
|---|---|---|
| tagged `<ab>ebend.</ab>` | 382 | tooltip fires |
| `<ls>ebend.</ls>` | 387 | tagged, as a literary source — no tooltip |
| `<ls>ebend. …</ls>` with a locus | 77 | same tag type |
| untagged outside any `<ls>` / `<ab>` | **1** | line 557960, headword `udDarita` |
| substring of a German word form | 1 | line 556062, `hervorhebend.` — a probe artefact |
| inside another element | 0 | — |
| **raw `ebend\.`** | **848** | raw − `<ab>` = **466** |

The output equals plan §2.3 to the unit (382 + 387 + 77 + 1 + 1 = 848). The “~466 unmarked-`<ab>` population” is therefore 464 tagged `<ls>` + 1 untagged + 1 artefact: **nothing to mark in bulk**.

**The one real instance.** Change file [`pwkissues/issue88/change_pw_ebend_1.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pwkissues/issue88/change_pw_ebend_1.txt), in the `updateByLine.py` format of fence F6:

```
557960 old … {#udDarita#} fehlerhaft ebend. <ls n="PAÑCAT. ed. Bomb.">2,12,7</ls> …
557960 new … {#udDarita#} fehlerhaft <ab>ebend.</ab> <ls n="PAÑCAT. ed. Bomb.">2,12,7</ls> …
```

| Denominator | `pw.txt` (canonical) | after the change file |
|---|---|---|
| sha256 | `f4671585…bcc8c` | `defea7ce4850d3474aef0283c666fae1c9cdd74e66f0599822824bf968c24ed2` |
| lines | 643,112 | 643,112 |
| raw `ebend\.` | 848 | 848 |
| tagged `<ab>ebend.</ab>` | 382 | 383 |
| untagged | 1 | 0 |

`updateByLine.py temp_pw_0.txt change_pw_ebend_1.txt temp_pw_ebend_1.txt` → “1 change transactions”; `diff` = exactly line 557960.

**Not done, stated plainly.** The change file is **not installed**: it was applied to a temporary copy only. The `generate_dict.sh` → `xmlchk` gates were **not run** (no Cologne install tree on the executing box, and the plan ranks this one line as too small for its own batch — it rides the next consolidated csl-corrections batch, fence F2). A commit to `csl-orig` is not an agent step. Until that batch lands, line 557960 stays as printed.

**Parked for a ruling.** Whether the 464 `<ls>ebend.…</ls>` stay as printed citations or are re-typed to `<ab>` is the tag-type policy question of GTD row `ZSJ` (`@DECIDE`, MG). For the 77 locus-bearing cases a re-type also changes what the `<ls>` element contains and moves the citation into the page-only bucket of the `<ls>` counters. No re-typing was done.

## 8. Residuals

| Residual | Owner |
|---|---|
| Merge [csl-pywork #123](https://github.com/sanskrit-lexicon/csl-pywork/pull/123) (PR-only repo), rebuild `pwab.sqlite` server-side, display smoke on one `a. a. O.` and one `uberh.` locus | human |
| Merge the PWK PR carrying this census and the M3 script + change file (PR-only repo) | human |
| Run `change_pw_ebend_1.txt` through `generate_dict.sh` + `xmlchk` and ship it with the next consolidated csl-corrections batch | agent, `@DO` |
| `ebend.` tag-type policy (464 `<ls>`-typed instances) | MG, `@DECIDE` `ZSJ` |

_Dr. Mārcis Gasūns_
