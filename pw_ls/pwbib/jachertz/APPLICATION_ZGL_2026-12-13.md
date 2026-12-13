# #128 application pass (GTD ZGL) — 29 titles recorded, generator ported

_Created: 13-12-2026 · Last updated: 13-12-2026_

_Dr. Mārcis Gasūns_

Application of the interactive MG decisions of 13‑12‑2026
([decision record on #128](https://github.com/sanskrit-lexicon/PWK/issues/128#issuecomment-7679459940)):
D1 approve 29 exact/xref Jachertz resolutions (8 prefix held), D2 record
at source, D3 AS normalizer next, D4 adopt both census policies.

## Recorded titles (D1+D2)

[`recorded_titles_2026-12-13.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/jachertz/recorded_titles_2026-12-13.tsv)
is the reviewable editorial table (29 rows: 12 exact + 17 xref).
[`apply_recorded_titles.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/jachertz/apply_recorded_titles.py)
appends ` — TITLE` to the matching `pwbib_new.txt` data line
(idempotent; second run applies 0). The generated `mergebibnew.txt` is
never hand-edited.

## Generator (prerequisite, byte-identical baseline)

The legacy generator is Python 2 and hardcoded title `?` for new rows.
[`mergebibnew_py3.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_new_work/mergebibnew_py3.py) ports it
(crefmatch abbreviation adjustments replicated), reading recorded titles
from the ` — TITLE` suffix. **Baseline proof:** before any title was
recorded, the port regenerated the committed `mergebibnew.txt`
byte-identically (790 lines, empty diff). After recording, the diff is
exactly the 29 title lines. A drift test
([`tests/test_mergebibnew_py3.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_mergebibnew_py3.py))
locks regenerated == committed.

## Counts after application

| Measure | Before | After |
|---|---|---|
| `mergebibnew` rows with title `?` | 287 | **258** |
| rows with volume 0 | 287 | 287 (semantics kept: not in any printed PW volume) |
| unresolved stubs in sidecars (volume 0 **and** title `?`) | 287 | **258** |
| stubs with real authority expansion | 39 (of 287) | 33 (of 258) |
| stubs with Jachertz candidate | 37 | 8 (exactly the held prefix rows) |

Stub definition in both authority builders updated to
`volume=0 AND title='?'`. `authority_crosswalk.tsv` regenerated
byte-identical (print joins unchanged); `stub_coverage.tsv` and the
proposal tiers reflect the 258-stub set. Held prefix rows
(`ANUPADA`, `ANUPADAS`, `BRAHMAN`, `BURNELL`, `VARAH`, `VIRAMITROD`,
`VIVEK`, `WILSON`) were **not** recorded.

## AS normalizer (D3)

[`as_normalizer.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/jachertz/as_normalizer.py)
productionizes the folded tier: AS→IAST transliteration over empirically
attested digit pairs only (a1=ā, i1=ī, u1=ū, r2=ṛ, n2=ṇ, t2=ṭ, d2=ḍ,
s2=ṣ, s4=ś, n5=ñ, m2=ṃ, n3/n4/n9=ṅ pre-velar), everything else flagged
`unmapped:*` and passed through. Gold pairs and the match report are in
[`tests/test_as_normalizer.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_as_normalizer.py)
and [`as_normalizer_matches.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/jachertz/as_normalizer_matches.tsv).

Honest result: over the remaining 258 stubs the normalizer finds
**1 new proposal** (`DURGADASA.ZU.VOP` → *Durgadāsa*, stub-prefix),
0 exact, 7 ambiguous — transliteration alone does not lift beyond the
37 candidates, because stub codes are abbreviations, not titles.
Further lift needs abbreviation-pattern matching (code segments vs
head initials); that is recorded here as the next proposal, not applied.

## Pending

- 8 prefix rows held for the maintainer's eyeball (D1).
- displayprep deploy-or-retire: explicit dated decision still pending (D3).
- `redo.sh` still calls the Python 2 chain for the display steps; the
  mergebibnew step is now `python3 mergebibnew_py3.py ../pwbib1.txt ../pwbib_new.txt mergebibnew.txt`.

_Dr. Mārcis Gasūns_
