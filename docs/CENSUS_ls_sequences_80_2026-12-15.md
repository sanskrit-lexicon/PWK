# Census of `<ls>` literary-source reference sequences in canonical `pw.txt` (PWK #80)

_Created: 15-12-2026 · Last updated: 15-12-2026_

_Dr. Mārcis Gasūns_

Census-only pass (H9047, PWK parity wave 3, epic E038): every `<ls>` element
in the canonical PW source is counted and bucketed by reference-sequence
shape, and the anomaly candidates issue #80 asks for are enumerated in full.
**No data was changed** — every row below is a candidate for a human
decision, not a decision.

## What issue #80 asks

[Issue #80](https://github.com/sanskrit-lexicon/PWK/issues/80) (OPEN, labels
`Documentation` / `markup` / `minor`, milestone Structured Data) documents
Böhtlingk's convention for **sequences of literary-source references** in
compressed form: the first reference is complete (source + all parameters);
each later reference may drop leading parameters, inheriting them from the
predecessor (`R. 3,25,18. 6,53,7. 55,1. 68.` decompresses to
`3,25,18 · 6,53,7 · 6,55,1 · 6,55,68`), and the decompressed tuples stand in
increasing order. The comments state the actual ask:

> Maybe someone should go through listls1 detail file again and collect the
> remaining anomalies for further correction.

with three deviation classes named: wrong parameter count for the source
(e.g. the old `R. 1,34,32,33.`), missing space after the period
(`MBH. 1,152,26.3,62,15.`), and ordering exceptions
(`S. S. S. 272. 238`). This census collects that state directly from the
canonical `pw.txt` (the issue's
[listls1_pw_detail.txt](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_ls_AB/listls1_pw_detail.txt)
is a stale snapshot: it still contains the `1,34,32,33` example, which
canonical no longer does — see "Related findings").

## Canonical input

| fact | value |
|---|---|
| path | `~/Documents/GitHub/csl-orig/v02/pw/pw.txt` (Cologne layout, local) |
| sha256 | `f46715853cd3f841ec9c6f841acb852039304964e407a1efe8ec17b7af7bcc8c` |
| byte size | 31,498,918 (643,112 lines) |
| census date | 15-12-2026 |
| universe | **98,666 `<ls>` elements** (opening tags = closing tags; every element is line-contained; 0 self-closing) |

## Method

Each `<ls>` element is parsed with a per-line stack (depth tracking), and
classified into exactly one bucket:

1. **Correction transactions are not live references.** Cologne
   correction records `{{OLD->NEW||date|who|issue|note}}`
   (from [CORRECTIONS](https://github.com/sanskrit-lexicon/CORRECTIONS) and
   PWK issues
   [#84](https://github.com/sanskrit-lexicon/PWK/issues/84),
   [#109](https://github.com/sanskrit-lexicon/PWK/issues/109),
   [#111](https://github.com/sanskrit-lexicon/PWK/issues/111)) are frozen
   history. An `<ls>` whose transaction-stripped body carries no Arabic
   numerals is **TX**; a depth-1 `<ls>` lying wholly inside a `{{…}}` span
   of the line is **TXQ** (quoted old/new side of a prose-level
   transaction); a depth≥2 `<ls>` is **NESTED**. TXQ forms are
   post-correction (already human-reviewed when frozen) and are not
   re-audited here.
2. **The `n="…"` attribute can carry split reference numbers.** 1,750
   elements have Arabic numerals in the attribute, almost always a trailing
   comma-terminated group that holds the leading numbers of the first
   reference (e.g. `<ls n="ŚAT. BR. 6,6,4,">14</ls>` = `ŚAT. BR. 6,6,4,14`).
   Such a tail is prepended to the body before numeric analysis (merging
   moves exactly 4 elements: 3 parameter-overflow candidates dissolve —
   L237542, L606129, L637347 — and 1 single reference becomes mixed text —
   L589028 `<ls n="PRATĀPAR. 61,">b,4</ls>`).
3. **Numeric analysis** uses the first maximal run of `[0-9,\. ]` starting
   at the first Arabic digit: no run → **N**; digits after the run →
   **MIX**; otherwise the run is parsed with `lsnumstr_to_intseq` and
   (multi-tuple) decompressed with `decompress`, both mirrored exactly from
   [make_numberchange2b.py](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_ls_AB/make_numberchange2b.py)
   — the machinery behind the issue's own
   [test_decompress.py](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pw_ls_AB/test_decompress.py).
   Parse failure with a digit-period-digit signature → **A1**; other parse
   failure → **NS**; single tuple → **S1**; decompression failure because a
   later reference has more numbers than the first → **A2**; decompressed
   tuples not in non-decreasing lexicographic order → **A3**; otherwise →
   **WF**.

Mirror validation (repo `test_decompress.py`, run 15-12-2026, agrees):

| sequence | parse | decompress |
|---|---|---|
| `3,25,18. 6,53,7. 55,1. 68.` | True | True |
| `272. 238.` | True | False (order) |
| `1,2,36. 33,22.` | True | True |

## Results

| bucket | count | shape |
|---|---|---|
| TX | 126 | body is a frozen correction transaction |
| TXQ | 100 | depth-1 tag inside a `{{…}}` span (old/new side) |
| NESTED | 2 | `<ls>` nested inside another `<ls>` (transaction old side) |
| N | 10,674 | no Arabic numerals (source-only / title) |
| S1 | 80,336 | single numeric reference |
| WF | 4,003 | multi-reference sequence, well-formed compressed form |
| MIX | 2,732 | numerals outside the first numeric run |
| NS | 604 | numeric, nonstandard shape (parse failure) |
| A1 | 0 | missing space after period (live) |
| A2 | 27 | parameter overflow (later ref longer than first) |
| A3 | 62 | non-increasing order after decompression |
| **total** | **98,666** | = `rg -o '<ls( [^>]*)?>' pw.txt \| wc -l` |

Derived totals: **98,438 live reference instances** (total minus 228
transaction-related tags) and **4,092 live multi-reference sequences**
(WF 4,003 + A2 27 + A3 62), of which **89 are structural anomaly
candidates**.

Examples (two per bucket):

- **TX** — L2839 `<ls>{{MBH. 5,40,35->MBH. 5,135,35||20250606|Andhrabharati|https://github.com/sanskrit-lexicon/PWK/issues/84#issuecomment-2948415067|}}</ls>`; L3165 `<ls>{{ŚĀÑKH.4,15,11.->ŚĀṄKH. ŚR. 4,15,11.||20160103|Dhaval Patel, Jim Funderburk.|https://github.com/sanskrit-lexicon/CORRECTIONS/issues/216|Refer PWK/issues/43}}</ls>`
- **TXQ** — L25209 `<ls>NYĀYAS. 2,1,53. 5,1,5. 8</ls>` (new side of a prose-level transaction); L90310 `<ls>AV. PAIPP.</ls>` (new side of `{{PAIPP.HAT-><ls>AV. PAIPP.</ls> hat||…}}`)
- **NESTED** — L84709 `<ls>BHĀG. P. 4,26,27</ls>` (inside `<ls>BHĀG. P. {{…->4,20,27||…}}</ls>`); L202889 `<ls>BHĀG. P. 5,15,30</ls>`
- **N** — L5 `<ls>BHĀG. P.</ls>`; L28 `<ls>GAL.</ls>`
- **S1** — L5 `<ls>ŚIŚ. 15,33</ls>`; L23 `<ls n="Chr.">139,1</ls>`
- **WF** — L139 `<ls>ŚULBAS. 1,34. 40</ls>`; L333 `<ls>GAUT. 12,27. 18,32</ls>`
- **MIX** — L393 `<ls>Verz. d. Oxf. H. 60,a,7. 8</ls>`; L1330 `<ls>Verz. d. Oxf. H. 259,b,8</ls>`
- **NS** — L344 `<ls>P. 6,2,160, <ab>Sch.</ab></ls>`; L372 `<ls>P. 6,2,156, <ab>Sch.</ab></ls>`

Composition notes:

- **MIX** (2,732): 1,665 contain a parenthesized alternate (e.g.
  `<ls>MĀLATĪM. 51,7 (49,5)</ls>`), 1,039 mix numerals with prose or
  letter-marked subsections (`60,a,7`), 15 contain Roman numerals, 13
  hyphen ranges.
- **NS** (604): 603 end in a dangling comma where the reference runs into
  following text — either a letter-marked subsection (`Einl. 17,a.`) or an
  annotation (216 have an `<ab>` element such as `<ab>Sch.</ab>` after the
  comma); 1 lacks the period between two space-separated references.
  These are shape outliers of the corpus, not necessarily errors.

## Anomaly candidates (the issue's actual ask)

### A1 — missing space after period: 0 live instances

The issue's cited shapes (`MBH. 1,152,26.3,62,15.`,
`M. 2,18.3,256,7,200`) no longer occur in canonical `pw.txt` — none of the
issue's three example strings matches verbatim today (all corrected since
the listls1 snapshot). The only digit-period-digit sequences inside `<ls>`
elements live inside frozen correction transactions, e.g.
`{{4,4,1,17.5,9,1.fgg.->ŚAT.BR.4,4,1,17.5,9,1.fgg.||20160118|…}}` — history,
not live text.

### A2 — a later reference carries more numbers than the first: 27

In a well-formed compressed sequence every reference after the first has at
most the first one's parameter count. These 27 violate that (at
attribute-merged level; 30 at body-only level — the 3 extra are the
`n="…"` splits dissolved by the merge):

| L | element |
|---|---|
| 6860 | `<ls>NYĀYAM. S. 7. 7,1,1. fgg.</ls>` |
| 149499 | `<ls>KĀD. 194,21. 2,146,16</ls>` |
| 168504 | `<ls>KĀD. 198,11. 2,42,7</ls>` |
| 200638 | `<ls>KĀD. 5,22. 15,40. 30,15. 61,7. 63,20. 142,22. 2,49,10. 135,12</ls>` |
| 203120 | `<ls>KĀD. 187,12. 194,5. 2,22,19. 92,11</ls>` |
| 211727 | `<ls>KĀD. 255,6. 2,7,3</ls>` |
| 225587 | `<ls>KĀD. 81,10. 143,19. 144,13. 201,21. 2,34,10</ls>` |
| 244448 | `<ls>KĀD. 135,17. 2,51,24</ls>` |
| 261596 | `<ls>KĀD. 37,5. 199,23. 215,2. 2,26,21</ls>` |
| 264744 | `<ls>KĀD. 17,17. 2,75,23</ls>` |
| 277467 | `<ls>KĀD. 125,24. 2,12,22. 121,18</ls>` |
| 309674 | `<ls>KĀD. 47,8. 2,74,21</ls>` |
| 322147 | `<ls n="HEMĀDRI">20. 181,14. 19</ls>` |
| 367134 | `<ls>KĀD. 129,19. 2,71,20</ls>` |
| 371234 | `<ls>KĀD. 256,2. 2,22,8</ls>` |
| 374886 | `<ls>KĀD. 78,3. 2,129,14</ls>` |
| 381997 | `<ls>KĀD. 256,23. 2,40,5. 83,9</ls>` |
| 412938 | `<ls>HARIV. 10886. 2,127,37</ls>` |
| 419144 | `<ls>HEMĀDRI 1. 459,20</ls>` |
| 480674 | `<ls>HARIV. 8383. 3,54,16</ls>` |
| 491606 | `<ls>CARAKA. 6,10. 1,4,25</ls>` |
| 530672 | `<ls>JĀTAKAM. 9. 10. 12,1. 22. 23</ls>` |
| 562191 | `<ls>JĀTAKAM. 14. 17,2. 27,15</ls>` |
| 635926 | `<ls n="JĀTAKAM.">22. 22,73</ls>` |
| 637438 | `<ls n="JĀTAKAM.">15. 22. 23. 25. 25,22. 31</ls>` |
| 638403 | `<ls><ab>ebend.</ab> 8. 9,9. 31,12. 17</ls>` |
| 639870 | `<ls><ab>ebend.</ab> 10. 19,3. 22</ls>` |

Concentration: KĀD. 15, JĀTAKAM. 4 (2 plain + 2 via `n=`), HARIV. 2,
HEMĀDRI 2, `ebend.` 2, NYĀYAM. S. 1, CARAKA. 1. The dominant KĀD.
(Kādambarī) cluster pairs 2-parameter references with a 3-parameter one —
whether Kādambarī citations are page,line or part,page,line is exactly the
pwbib question a human must settle before changing anything.

### A3 — decompressed sequence not non-decreasing: 62

The ordering rule ("sections appear in increasing order") fails here after
decompression. The issue itself documents that a *few* genuine exceptions
exist (`S. S. S. 272. 238` — found alive at L287492) and "attaches no
significance" to them, so these are candidates for verification, not
automated fixes:

| L | element |
|---|---|
| 4383 | `<ls>JAIM. 4,2,23. 1,2,27. 3,6,27. 5,3,16</ls>` |
| 25502 | `<ls>LALIT. 171,4. 2</ls>` |
| 42020 | `<ls>SARVAD. 30,11. 7</ls>` |
| 48356 | `<ls>VEṆĪS. 106,10. 105,2</ls>` |
| 49629 | `<ls>BĀLAR. 261,12. 124,23</ls>` |
| 49781 | `<ls>LĀṬY. 2,10,23. 1,12,8</ls>` |
| 79253 | `<ls>SUŚR. 1,135,20. 152,7. 145,3</ls>` |
| 85152 | `<ls>Comm. zu JAIM. S. 132,1. 131,18</ls>` |
| 112333 | `<ls>S. S. S. 110. 82</ls>` |
| 123601 | `<ls>S. S. S. 96. 93</ls>` |
| 127159 | `<ls>RĀJAN. 10,14. 9,155</ls>` |
| 129740 | `<ls>NĀR. 12,16. 13</ls>` |
| 134890 | `<ls>MADANAV. 11,118. 22</ls>` |
| 146668 | `<ls>SARVAD. 60,20. 47,5</ls>` |
| 186999 | `<ls>KĀD. 211,12. 110,15</ls>` |
| 193694 | `<ls>DEŚĪN. 6,89. 5,23</ls>` |
| 195833 | `<ls>S. S. S. 110. 37</ls>` |
| 219982 | `<ls>AK. 2,6,2,26. 3,2,9</ls>` |
| 233964 | `<ls>LALIT. 115,13. 13,10. fgg.</ls>` |
| 249989 | `<ls>BĀLAR. 298,14. 99,7. 307,9</ls>` |
| 262673 | `<ls>CARAKA. 8,6. 5,10. 6,3. 26</ls>` |
| 264247 | `<ls>KĀD. 2,56,16. 100,10. 111,17. 44,6</ls>` |
| 287492 | `<ls>S. S. S. 272. 238</ls>` |
| 291648 | `<ls>VIKRAMĀṄKAC. 12,40. 37</ls>` |
| 293911 | `<ls>HEMĀDRI 1,225,6. 187,13</ls>` |
| 297700 | `<ls>ĀPAST. ŚR. 9,3,22. 13,24,16. 16,19</ls>` |
| 308596 | `<ls>KĀRAṆḌ. 66,16. 17. 18,13</ls>` |
| 309963 | `<ls>HEMĀDRI 1,752,2. 654,16</ls>` |
| 324916 | `<ls>KĀD. 2,142,7. 136,16</ls>` |
| 326810 | `<ls>BĀLAR. 189,21. 183,16</ls>` |
| 331006 | `<ls>HARṢAC. 401,3. 203,20</ls>` |
| 341768 | `<ls>S. S. S. 81. 101. 65</ls>` |
| 357007 | `<ls>S. S. S. 63. 110. 55</ls>` |
| 365217 | `<ls>Ind. Antiq. 9,236. 7,35</ls>` |
| 368497 | `<ls>RĀJAN. 14,106. 18</ls>` |
| 375846 | `<ls>ṚV. 10,110,2. 73,7</ls>` |
| 377381 | `<ls>MĀN. ŚR. 1,1,2. 2,1. 7,3. 4,1</ls>` |
| 391660 | `<ls>HEMĀDRI 1,198,15. 196,16. 746,15. 16</ls>` |
| 394635 | `<ls>RĀJAN. 9,109. 7,69</ls>` |
| 418790 | `<ls>CARAKA. 1,12. 26. 15</ls>` |
| 424863 | `<ls>HARṢAC. 18,1. 10,23</ls>` |
| 446851 | `<ls>Ind. Antiq. 11,159. 5,176. 7,16. 6,67</ls>` |
| 448271 | `<ls>LALIT. 449,11. 59,3</ls>` |
| 448272 | `<ls>LALIT. 449,12. 59,3</ls>` |
| 448757 | `<ls>P. 4,4,132. 131</ls>` |
| 460406 | `<ls>NĀRADA 5,102. 108. 19</ls>` |
| 467380 | `<ls n="ĀPAST. ŚR.">10,21,5. 11,9. 10</ls>` |
| 478200 | `<ls>RĀJAN. 4,83. 3,110</ls>` |
| 481156 | `<ls>VIKRAMĀṄKAC. 7,10. 8</ls>` |
| 489291 | `<ls>BHĀVAPR. 1,292. 280</ls>` |
| 513843 | `<ls>RĀJAN. 8,112. 4,122</ls>` |
| 521932 | `<ls>HEM. PAR. 2,39. 40. 46. 59. 56</ls>` |
| 525303 | `<ls>Comm. zu BHĀG. P. 10,45. 36</ls>` |
| 529308 | `<ls>PAÑCAR. 1,4,8. 2,26</ls>` |
| 533943 | `<ls>KĀRAṆḌ. 3,17. 9</ls>` |
| 535595 | `<ls>AV. 6,121,4. 117,3</ls>` |
| 540170 | `<ls>ĀPAST. ŚR. 14,30,7. 19,2</ls>` |
| 542204 | `<ls>JĀTAKAM. 22,87. 23. 26,1. 28. 31,37</ls>` |
| 558018 | `<ls>JĀTAKAM. 6,27. 8. 29</ls>` |
| 566490 | `<ls>ĀPAST. ŚR. 12,5,2. 6,1. 2. 7,2. 9,1,8. 12,3. 13,1,2. 21,14. 25,4. 9. 13,1,3</ls>` |
| 639812 | `<ls n="MAHĀVY.">19,85. 81</ls>` |
| 642043 | `<ls><ab>ebend.</ab> 3,57. 1,35</ls>` |

Concentration: S. S. S. 6 · RĀJAN. 5 · LALIT. 4 · ĀPAST. ŚR. 4 ·
BĀLAR. / KĀD. / HEMĀDRI 3 each · 8 sources × 2 · 18 sources × 1. One
former A3 candidate (L269464 `MĀN. ŚR. 1,2,5. 8,3. 3,5`) turned out to sit
inside a 2016 correction transaction and moved to TXQ.

### Targeted per-source probe: five four-number R. references

Single references cannot be checked by the first-reference-arity rule, but
the issue's own example class (Rāmāyaṇa should carry kāṇḍa, chapter, verse —
three numbers) is directly greppable. Five live instances carry four
numbers (all kāṇḍa 7):

| L | headword | element |
|---|---|---|
| 229833 | DyAnadfzwi | `<ls>R. 7,37,2,12</ls>` |
| 430676 | vinASaka | `<ls>R. 7,23,4,6</ls>` (Böhtlingk himself adds "vielleicht fehlerhaft für *vinAyaka*") |
| 580845 | avanatI | `<ls>R. 7,23,1,60</ls>` |
| 639031 | vIRApaRavatURavant | `<ls>R. 7,23,4,39</ls>` |
| 640620 | sarpavfScikaromavant | `<ls>R. 7,23,1,74</ls>` |

### Related markup findings (out of #80's scope, recorded for the record)

- **One unclosed transaction in the whole file**: L391605
  `{{MĀN.ŚR.11,2,1.GṚHY.-><ls>MĀN. ŚR. 11,2,1</ls>. …` never closes
  (`{{` count 13,517 vs `}}` count 13,516); the following
  `<ls>VASIṢṬHA 22,9</ls>` on that line is conservatively treated as live.
- **2 nested `<ls>` tags** (L84709, L202889) — quoted old sides inside
  `<ls>`-wrapped transactions (the #109 removal pattern).
- **1,750 attribute-split references** (`<ls n="ŚAT. BR. 6,6,4,">14</ls>`)
  — a systematic digitization convention, not an error, but any future
  sequence validator must merge it (as this census does).
- **listls1_pw_detail.txt is stale**: it still contains the issue's
  `1,34,32,33` example (corrected out of canonical) while also containing
  current anomalies such as `KĀD. 194,21. 2,146,16`; 72,668 instance lines
  across 1,688 source blocks. Any anomaly sweep should regenerate it (or,
  as here, read `pw.txt` directly).
- For context, the issue's "820 instances of `; R.`" came from that old
  detail file; canonical `pw.txt` today has 986 `<ls>R. …</ls>` elements
  (different counting basis).

## Reproduction

```bash
cd ~/Documents/GitHub/csl-orig/v02/pw
shasum -a 256 pw.txt    # f46715853cd3f841ec9c6f841acb852039304964e407a1efe8ec17b7af7bcc8c
rg -o '<ls( [^>]*)?>' pw.txt | wc -l   # 98,666 opening tags  (= bucket sum)
rg -o '</ls>' pw.txt | wc -l           # 98,666 closing tags
rg -o '<ls n="[^"]*[0-9][^"]*">' pw.txt | wc -l   # 1,750 attribute-split refs
rg -o '<ls( [^>]*)?>\{\{' pw.txt | wc -l          # 164 transaction-only bodies
rg -o '\{\{' pw.txt | wc -l                       # 13,517
rg -o '\}\}' pw.txt | wc -l                       # 13,516 (one unclosed, L391605)
rg -n '<ls>R\. [0-9]+,[0-9]+,[0-9]+,[0-9]+[^<]*</ls>' pw.txt   # 5 four-number R. refs
```

Bucket counts and the full A1/A2/A3 lists come from this script (run as-is;
Python 3, stdlib only):

```python
#!/usr/bin/env python3
"""Census of <ls> literary-source reference shapes in canonical pw.txt (PWK #80).

Mirrors lsnumstr_to_intseq / decompress from
pw_ls/pw_ls_AB/make_numberchange2b.py (the functions behind test_decompress.py).

Cologne correction transactions {{OLD->NEW||date|who|issue|note}} are not live
references: an <ls> whose body is a transaction (after stripping every
{{...}} span no Arabic numerals remain) is bucketed TX; a depth-1 <ls> lying
wholly inside a {{...}} span of the line is bucketed TXQ (quoted old/new side
of a prose-level transaction); a depth>=2 <ls> (inside another <ls>) is NESTED.

A trailing comma-terminated numeral group in the n="..." attribute (e.g.
<ls n="ŚAT. BR. 6,6,4,">14</ls>) is prepended to the body before numeric
analysis: the attribute carries the leading numbers of a split reference.

Buckets (mutually exclusive; sum = total <ls> tag count):
  TX      <ls> body is a correction transaction (incl. short live prefix)
  TXQ     depth-1 <ls> inside a {{...}} span (transaction old/new side)
  NESTED  <ls> nested inside another <ls> (transaction old side)
  N       no Arabic numerals in the effective reference text
  S1      single numeric reference
  WF      multi-reference sequence in Böhtlingk's compressed form, well-formed
  MIX     Arabic numerals outside the first numeric run (prose/paren/range mixed)
  NS      numeric but nonstandard shape (parse failure, no missing-space signature)
  A1      anomaly: missing space after period (digit.period.digit)
  A2      anomaly: a later reference carries more numbers than the first
  A3      anomaly: decompressed sequence not in non-decreasing lexicographic order
"""
import re
from collections import defaultdict

PW = '/Users/mac/Documents/GitHub/csl-orig/v02/pw/pw.txt'
TAG = re.compile(r'<ls(?:\s[^>]*)?>|</ls>')
NTAIL = re.compile(r'(?:[0-9]+,)+$')  # trailing comma-terminated numeral group in n="..."
TXSPAN = re.compile(r'\{\{.*?\}\}')


def lsnumstr_to_intseq(s):
    if not re.fullmatch(r'[0-9,. ]+', s):
        return [], False
    parts = s.split(' ')
    out = []
    for i, part in enumerate(parts):
        sub = part.split(',')
        if sub[-1].endswith('.'):
            sub[-1] = sub[-1][:-1]
        elif i != len(parts) - 1:
            return [], False
        try:
            out.append([int(x) for x in sub])
        except ValueError:
            return [], False
    return out, True


def decompress(ints):
    d = [list(ints[0])]
    n0 = len(ints[0])
    for x in ints[1:]:
        if len(x) == n0:
            d.append(list(x))
        elif len(x) > n0:
            return 'A2', d
        else:
            d.append(d[-1][:n0 - len(x)] + list(x))
    return ('WF' if d == sorted(d) else 'A3'), d


counts = defaultdict(int)
examples = defaultdict(list)
anoms = defaultdict(list)
total = 0
with open(PW, encoding='utf-8') as f:
    for lnum, line in enumerate(f, 1):
        stack = []
        regions = [(m.start(), m.end()) for m in TXSPAN.finditer(line)]
        for m in TAG.finditer(line):
            if m.group(0) == '</ls>':
                start, tagend, nattr = stack.pop()
                total += 1
                body = line[tagend:m.start()]
                end = m.end()
                tagfull = line[start:end]
                if len(stack) >= 1:
                    b = 'NESTED'
                elif any(rs <= start and end <= re_ for rs, re_ in regions):
                    b = 'TXQ'
                else:
                    live = TXSPAN.sub('', body)
                    if ('{{' in body or '}}' in body) and not re.search(r'[0-9]', live):
                        b = 'TX'
                    else:
                        tail = NTAIL.search(nattr)
                        merged = (tail.group(0) + live) if tail else live
                        fm = re.search(r'[0-9][0-9,\. ]*', merged)
                        if fm is None:
                            b = 'N'
                        elif re.search(r'[0-9]', merged[fm.end():]):
                            b = 'MIX'
                        else:
                            s = fm.group(0).rstrip()
                            ints, ok = lsnumstr_to_intseq(s)
                            if not ok:
                                b = 'A1' if re.search(r'[0-9]\.[0-9]', s) else 'NS'
                            elif len(ints) == 1:
                                b = 'S1'
                            else:
                                b, _ = decompress(ints)
                counts[b] += 1
                if len(examples[b]) < 2:
                    examples[b].append((lnum, tagfull))
                if b in ('A1', 'A2', 'A3'):
                    anoms[b].append((lnum, tagfull))
            else:
                nm = re.search(r'\sn="([^"]*)"', m.group(0))
                stack.append((m.start(), m.end(), nm.group(1) if nm else ''))
        assert not stack, 'unclosed <ls> at line %d' % lnum

print('TOTAL <ls> tags:', total, '| sum of buckets:', sum(counts.values()))
for b in ('TX', 'TXQ', 'NESTED', 'N', 'S1', 'WF', 'MIX', 'NS', 'A1', 'A2', 'A3'):
    print('%-7s %6d' % (b, counts[b]))
    for lnum, t in examples[b]:
        print('   L%-6d %s' % (lnum, t[:100]))
for b in ('A1', 'A2', 'A3'):
    print('=== %s full list (%d) ===' % (b, counts[b]))
    for lnum, t in anoms[b]:
        print('L%d\t%s' % (lnum, t[:160]))
```

## Scope and limitations

- **Single references cannot be arity-checked generically** — the
  first-reference rule needs at least two references. Per-source arity
  tables (pwbib `lslow`) would catch the `R. 1,34,32,33.` class; the
  five-number R. probe above is the illustrative substitute. A full sweep
  is a separate, human-owned work item.
- **Classification uses the first maximal numeric run**; numerals after
  intervening prose land in MIX and are not sequence-checked.
- **TXQ shapes are post-correction** (frozen 2015–2025 records) and were
  not re-audited.
- **A2/A3 are candidates, not errors**: the convention is "almost always
  followed" (issue body), documented exceptions exist, and every candidate
  needs print/pwbib verification before any data change. No data was
  changed by this census.
- Roman-numeral references (e.g. `M. I,7`) land in N; the compression
  machinery is Arabic-numeral-only, matching the repo's own tooling.

## Cross-reference

Companion census for [#58](https://github.com/sanskrit-lexicon/PWK/issues/58)
(`<sic/>` markers):
[docs/CENSUS_sic_58_2026-12-15.md](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/CENSUS_sic_58_2026-12-15.md).
