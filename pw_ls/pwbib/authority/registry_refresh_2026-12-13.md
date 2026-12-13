# PW authority registry refresh — tier‑1 proposal and census (GTD ZGH)

_Created: 13-12-2026 · Last updated: 13-12-2026_

_Dr. Mārcis Gasūns_

Companion to the I1 census
([`pwbib_authority_census_2026-12-13.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/pwbib_authority_census_2026-12-13.md)):
the PW authority registry in csl-pywork has been dormant since 2025‑10‑24,
with 289 of 835 rows carrying only `[unknown literary source]`. This note
classifies every such row by the evidence PWK already holds and records
which fills were applied. Reproduce with
[`registry_refresh_proposal.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/registry_refresh_proposal.py):

```
python3 pw_ls/pwbib/authority/registry_refresh_proposal.py
```

Output: [`registry_refresh_proposal.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/registry_refresh_proposal.tsv) (289 rows).

## Evidence tiers

| Tier | Rows | Meaning |
|---|---|---|
| `print-exact` | 4 | registry code occurs in `pwbib1.txt`; expansion copyable verbatim |
| `print-folded` | 5 | folded code (diacritic/dot/space-free) occurs in `pwbib1.txt` |
| `jachertz` | 21 | folded code matches a Jachertz backfill-candidate stub; edition evidence shown, no registry text fabricated |
| `stub-link` | 105 | folded code matches an unresolved `mergebibnew` stub; code known, title unknown |
| `none` | 154 | no PWK evidence |

## Verbatim-ready fills (5) — applied in csl-pywork#120

Each copied character-for-character from the PWK print transcription,
`pwbib1.txt`:

| ID | Code | Expansion | pwbib1 num |
|---|---|---|---|
| 3015 | `HILLEBR. N.` | HILLEBRANDT'S altindisches Neu- und Vollmondsopfer. | 389 |
| X160 | `KAP. (BALL.)` | The Aphorisms of the Sankhya Philosophy, of KAPILA, Allahabad 1852. | 344 |
| X235 | `MĀHABH.` | MAHĀBHĀṢYA, lith. in Benares. | 174 |
| X194 | `VĀSIṢṬHA` | VASIṢṬHA nach der Ausgabe von FüHRER, Bombay 1883. | 483 |
| Y011 | `ŚĀŚVATA` | ŚĀŚVATA'S ANEKĀRTHASAMUCCAYA, herausgegeben von THEODOR ZACHARIAE. | 445 |

## Flagged print rows (4) — deliberately not filled

| ID | Code | Flag | Reason |
|---|---|---|---|
| 1009 | `ĀCĀRĀDARŚA` | defective-leading-comma | print expansion begins ", Benares 1921 (STENZLER)." — title head missing in the transcription |
| 1194 | `M. K. S.` | weak-xref-only | print expansion is itself an abbreviation ("MĀN. K. S.") |
| X207 | `BHAR. NĀṬYAŚ.` | defective-garble | print expansion contains "Bi??" garble |
| X109 | `BHĀG.` | homograph-risk | folded match is `BHAG.` = Bhagavadgītā; the registry code may denote the Bhāgavatapurāṇa |

## What remains, and why it waits

- **21 Jachertz rows** need the editorial step #128 already identified:
  the AS-scheme normalizer decision (Jachertz `Pa1n2ini` → a registry
  title is not a verbatim copy). The folded tier in
  [`stub_coverage.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/stub_coverage.tsv)
  is the working prototype.
- **105 stub-link rows** have a registry code but no title anywhere in
  PWK data; filling them is new research, not a refresh.
- **154 rows** have no PWK evidence at all.

After csl-pywork#120 merges, re-run both builders: `[unknown]` rows drop
289 → 284 and the verbatim-ready set empties — the check that the refresh
actually landed.

## Post-merge rerun (13-12-2026, GTD ZGJ)

csl-pywork#120 merged as `5bf6b8d`. Both builders were rerun against the
refreshed registry (snapshot extracted from csl-pywork `origin/main`):

- `[unknown]` rows **289 → 284**; verbatim-ready **0** (the only print-tier
  rows left are the 4 flagged ones above).
- Crosswalk joined-with-real-expansion **383 → 386**; stubs with a real
  authority expansion **38 → 39** (`KAP.(BALL.)` now resolves).
- Sidecars regenerated; the diff is limited to the five filled rows.

_Dr. Mārcis Gasūns_
