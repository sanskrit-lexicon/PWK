# PWK ls-counts registry: pw.txt vs the 2016 gospel sortedcrefs (2026-12-15)

_Created: 15-12-2026 · Last updated: 15-12-2026_

_Dr. Mārcis Gasūns_

Question answered: what does the canonical PW dictionary file contain in
`<ls>` literary-source citations today, what does the 2016 gospel
`sortedcrefs.txt` list claim, and how much of that gospel still matches —
with every number stamped by the sha256 of the input it came from so
staleness is detectable? This is the PWK port of the PWG/csl-observatory
`pwg-ls-counts` practice (P3, import map
[I3](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PWG_PRACTICES_IMPORT_MAP_2026-12-13.md)):
consuming existing gospel files, never re-deriving counts from temp copies.

## Inputs (canonical, hashed)

| Role | Path | Bytes | sha256 |
|---|---|---|---|
| Dictionary text | `~/Documents/GitHub/csl-orig/v02/pw/pw.txt` | 31,498,918 | `f46715853cd3f841ec9c6f841acb852039304964e407a1efe8ec17b7af7bcc8c` |
| Gospel source list (2016) | [pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefs.txt](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefs.txt) | 26,775 | `b4ae7f376692d52bde5580098849369ae5c6c8dbeff057e83f71609e8cc06132` |
| Cross-check sibling (2016 IAST) | [pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefsiast.txt](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefsiast.txt) | 34,228 | `4794f026055c81a4bcd98598c8215d65bfb7ec008284964ab7b76011e785efac` |

`pw.txt` is probed outside the repo (canonical Cologne checkout); the two
`sortedcrefs*` files are committed here. Full table:
[docs/pw_ls_counts_2026-12-15.tsv](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/pw_ls_counts_2026-12-15.tsv)
(25 rows, one metric per row, each row carrying its input path(s) and sha256(s)).

## Method (the definition, stated once)

* **`<ls>` instance** = an opening tag `<ls ...>` in `pw.txt` (98,666). Two
  of them sit inside a migrated CORRECTIONS annotation of the shape
  `<ls>BHĀG. P. {{<ls>BHĀG. P. 4,26,27</ls>->4,20,27||…}}`, which is why
  tag count (98,666) and non-greedy `<ls …>…</ls>` pair count (98,664)
  differ by exactly 2. 10,854 elements carry an `n="…"` attribute; 1,065
  bodies contain nested markup such as `<ab>Sch.</ab>`.
* **Composed text** of an element = its `n` attribute value + one space +
  its body, outer whitespace stripped — the composition PWG's
  `lsextract_all.py` uses (ported as csl-observatory
  `scripts/pwg_ls_counts.py`), so `<ls n="MBH.">2,744</ls>` is the string
  `MBH. 2,744`. Distinct composed texts: 64,177.
* **Gospel entries** = the 737 records of `sortedcrefs.txt`
  (`ls@key1@key2@Lnumber@occurrence`, built by
  [abbrv.py](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_dhaval/abbrvwork/abbrv.py)
  from the 2016 pw.xml; field 1 is the cleaned source abbreviation per
  `clean_proper.py`; field 4 the `<L>` record number; field 5 the **2016**
  occurrence count — not recomputed here).
* **Overlap, "present"**: the comparison key of a gospel source is a prefix
  of (or equal to) the comparison key of some distinct composed `<ls>` text.
  The key folds both encodings to a casefolded, whitespace-free ASCII
  skeleton:
  1. AS digraphs decode to base letters per the PW-specialized
     [transcoder/as_roman.xml](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_dhaval/abbrvwork/transcoder/as_roman.xml)
     (`A7`=â, `N2`=ṇ, `R2`=ṛ, `T2`=ṭ, `D2`=ḍ, `K4`=ḱ, `G4`=ǵ, `M5`=m̄,
     `N4`=ń, `N5`=ñ, `I7`=î, `U7`=û — the 14 digraph families attested in
     the gospel; as_roman.xml's "believed NOT to be AS codes" exceptions
     such as `S2`, `A2` stay literal);
  2. **one** cross-family normalization: Böhtlingk-era cedilla (AS `C2`) is
     the phoneme today's pw.txt writes `Ś` (the gospel's own sibling shows
     `C2A7N5KH` = "Ca~nkh" against today's `ŚĀṄKH.`), so it folds to `s`;
  3. both sides: NFD, drop combining marks, `²`/`¹`→`2`/`1`, drop all
     intra-string whitespace (the eras space differently: 2016
     `BHA7G.ed.Bomb` vs today `BHĀG. ed. BOMB.`), casefold.
* **Not done here** (deliberately): today's per-source occurrence counts
  (that is the PWG-style longest-prefix denominator rollup, a later wave),
  and any identity/alias reconciliation of respelled sources (the I1
  authority-registry lane).

## Counts (snapshot 2026-12-15)

| Metric | Value |
|---|---|
| pw.txt lines / `<L>` records | 643,112 / 158,365 |
| pw.txt `<ls>` opening tags / pairs | 98,666 / 98,664 |
| pw.txt distinct composed `<ls>` texts / folded keys | 64,177 / 63,709 |
| sortedcrefs entries / distinct sources / folded keys | 737 / 737 / 731 |
| Gospel source keys **present** in pw.txt (prefix) | **499 / 731** |
| … of which exact full-string matches | 76 |
| Gospel source keys **absent** | 232 (235 of 737 entries) |
| Gospel `<L>` record numbers missing from pw.txt | 0 of 737 |
| Sibling fold cross-check (`fold(source) == fold(iast)`) | 736 / 737 |

## Top-20 gospel sources by 2016 occurrence

Occurrence counts are the 2016-era values recorded in the gospel file
(field 5), not recomputed. "Today" = present under the comparison key above.

| # | Gospel source (AS) | 2016 × | Today |
|---|---|---|---|
| 1 | `RA7G4AN` | 5,851 | **absent** (today `RAGH.`, 303 instances — respelling, not bridged) |
| 2 | `MBH` | 3,353 | present |
| 3 | `Spr` | 2,927 | present |
| 4 | `K4ARAKA` | 1,884 | **absent** |
| 5 | `Ind.St` | 1,847 | present |
| 6 | `OPP.CAT` | 1,780 | present |
| 7 | `GAL` | 1,720 | present |
| 8 | `BHA7VAPR` | 1,644 | present |
| 9 | `HEMA7DRI` | 1,582 | present |
| 10 | `KA7D` | 1,546 | present |
| 11 | `R2V` | 1,543 | present |
| 12 | `BA7LAR` | 1,195 | present |
| 13 | `C2IC2` | 1,153 | present |
| 14 | `GAUT` | 1,107 | present |
| 15 | `A7PAST.C2R` | 1,099 | present |
| 16 | `C2AT.BR` | 1,075 | present |
| 17 | `BURNELL,T` | 983 | present |
| 18 | `VP` | 976 | present |
| 19 | `A7PAST` | 975 | present |
| 20 | `MAITR.S` | 927 | present |

18 of the top 20 still match; the absences are concentrated in the
low-frequency tail (232 keys), which is dominated by 2016 data quirks.

## Regenerate

```bash
python3 scripts/build_pw_ls_counts.py           # rebuild docs/pw_ls_counts_2026-12-15.tsv
python3 scripts/build_pw_ls_counts.py --check   # recompute and compare; exit 1 on drift
```

Stdlib only; atomic write (temp file + `os.replace`); rows sorted
lexicographically; no timestamps in the TSV, so reruns are byte-identical
(verified: sha256 `b99187820abf12ffb713ef34a5831bee31c512d2f9f416d1dcf9459727b2b90c`
on both runs of this snapshot). Input paths are constants in
[scripts/build_pw_ls_counts.py](https://github.com/sanskrit-lexicon/PWK/blob/main/scripts/build_pw_ls_counts.py)
with `--pw-txt` / `--sortedcrefs` / `--sortedcrefsiast` / `--out` overrides.

## Caveats (what the overlap is not)

* **Prefix semantics**: a source key counts as present when *some* composed
  text starts with it, so 1–2 character keys (`R`, `VP`…) are trivially
  present; the exact-match row (76) is the conservative companion.
* **Fold collisions**: ś, ṣ and s all fold to `s` (and ṅ/ñ/ṇ to `n`), so a
  source differing from a today-string only by such a pair would count as
  present. Bounded, and flagged by the exact-match row.
* **2016 quirks deliberately not bridged**: the gospel's #1 source
  `RA7G4AN` (Râǵan, 5,851×) is today's `RAGH.`; `G4AIM` is today `JAIM.`;
  `TA7N2D2JA-BR` is today `TĀṆḌYA-BR`. Bridging these means an alias table
  with human review — exactly the I1 lane, not a count registry.
* **Sibling cross-check**: the single miss (`I7C2OP` vs `Ôçop`) is internal
  to the 2016 pipeline (the AS says î, its own IAST says Ô); today's pw.txt
  has `<ls>ĪŚOP. 1</ls>`, which the fold matches.
* **The 2 nested `<ls>`** inside migrated correction annotations make 2 of
  the 98,664 paired bodies contain the annotation text; counted, documented,
  immaterial at this scale.
* **today's counts not per-source**: this registry counts totals and
  overlap only. The 2016 per-source occurrences are quoted from the gospel
  file as-is.

## Next

Shipping the built link-target indexes (issue84, issue83fix) rides the next
consolidated csl-corrections batch (I4) — explicitly out of scope here; this
registry is the counts/hashes half of I3.

_Dr. Mārcis Gasūns_
