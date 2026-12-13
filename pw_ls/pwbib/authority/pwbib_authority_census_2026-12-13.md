# PWK bibliography × authority registry — first census (I1)

_Created: 13-12-2026 · Last updated: 13-12-2026_

_Dr. Mārcis Gasūns_

First PWK application of the PWG W3 authority method (PWG
[`abbrv_w3_authority_2026-12-09.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/pwg_ls/pwg_dhaval/abbrvwork/abbrv_w3_authority_2026-12-09.md)):
join PWK's print bibliography to the living `csl-pywork` authority registry
without merging the provenances. Reproduce with
[`pwbib6_authority_crosswalk.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/pwbib6_authority_crosswalk.py):

```
python3 pw_ls/pwbib/authority/pwbib6_authority_crosswalk.py
```

Outputs (committed): [`authority_crosswalk.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/authority_crosswalk.tsv),
[`stub_coverage.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/stub_coverage.tsv).
Tests: [`tests/test_pwbib_authority.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_pwbib_authority.py).

## The inventories

| | [`pwbib1.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib1.txt) | [`pwbib_input.txt`](https://github.com/sanskrit-lexicon/csl-pywork/blob/main/v02/distinctfiles/pw/pywork/pwauth/pwbib_input.txt) | [`mergebibnew.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_new_work/mergebibnew.txt) |
|---|---|---|---|
| Where | this repo | csl-pywork (display/tooltip source) | this repo, generated |
| What | print transcription of PW's abbreviation lists | living authority registry for `pw` | merge of `pwbib1` + `pwbib_new`; volume `0` = unresolved stub |
| Rows | 503 (490 unique abbreviations) | 835 codes, 0 duplicate codes | 790 rows, **287 stubs** |

Registry snapshot: `csl-pywork@origin/main` file last touched 2025‑10‑24
(`1a7c2a9`) — the PW registry is dormant next to the PWG one (updated
2026‑12‑13), and 289 of its 835 rows are `[unknown literary source]`
placeholders. That shapes every number below.

## Census (13-12-2026)

**Print bibliography × authority.** Joined **388 of 503** pwbib1 rows
(**329 exact, 59 normalized**); 115 rows have no authority code. Joined rows
carry a real authority expansion in 383 cases. Authority-only codes: **458**.
Ambiguous keys dropped, never picked: 2 normalized, 6 folded.

**#15 duplicates, quantified.** 13 abbreviations occur twice in pwbib1
(26 rows); 22 of the 26 rows join, and in every joined group **both print
rows map to one authority ID** (e.g. `DHŪRTAS.` nums 082 + 323 → `1082`,
print expansions differ per volume). The authority therefore confirms the
work identity but cannot by itself retire the duplicates: the qualified key
stays `(authority_id, pwbib1_num)` unless a maintainer rules otherwise.
Unjoined groups: `KĀVYĀL`, `SARASVATĪK`.

**#65 `xx` rows, quantified.** 82 pwbib1 rows carry the `xx` flag
(column 4, adjusted by `pwbib_parse0.py`); 19 of them join to an authority
code. The population is now enumerable row by row instead of a policy
question in the abstract.

**#128 stubs × authority × Jachertz.** Of the 287 stubs: exact **50**,
normalized **2**, folded **113**, uncovered **122**. But an authority code
is not a title: only **38** stubs reach a *real* expansion
(`authority_class = real`; most matches land on `[unknown]` rows — e.g.
folded `PANINI`/`KATANTRA` hits are `[unknown literary source]`). The
Jachertz candidates cover **37** stubs as an independent provenance;
overlap with real authority expansions is 7, so the union with some title
evidence is **68 of 287**. The remaining 219 need the AS-scheme normalizer
(the folded tier, productionized) or manual work — the census now says
exactly which rows those are in `stub_coverage.tsv`.

Head examples:

| Stub | Authority | Jachertz |
|---|---|---|
| `PANINI` (694) | `X191`, folded, class `none` | exact → Pāṇini, Ed. Böhtlingk Bonn 1840 |
| `KATANTRA` (627) | `X124`, folded, class `none` | exact → Kātantra, Ed. Eggeling Calcutta 1874 |
| `ARG` (780) | uncovered | xref → Arjunasamāgama, Ed. Bopp Berlin 1829 |

## Provenance rule

As in PWG W3: `pwbib1.txt` is print evidence, `pwbib_input.txt` is a display
registry, `mergebibnew.txt` is generated. Nothing here copies registry rows
into the print files or hand-edits the generated merge — titles are recorded
at their source (`pwbib_new.txt`), per the constraint recorded in #128.
The crosswalk and coverage TSVs are reviewable sidecars, layered so a
maintainer decision can cite registry IDs without laundering registry
guesses as print evidence. The builder fails closed (exit 1, no writes)
when the registry file is missing.

## Next (maintainer decisions, now as checkboxes)

1. **#128:** approve/correct the 37 Jachertz resolutions (8 `prefix` rows to
   eyeball); confirm titles recorded at source; schedule the AS-scheme
   normalizer and the `displayprep` deploy-or-retire call.
2. **#15:** rule on the qualified key `(authority_id, pwbib1_num)` for the
   13 duplicate groups (both rows → one ID in the 11 joined groups).
3. **#65:** set the `xx`-flag policy for the enumerated 82 rows (19 joined).
4. **Registry upkeep (csl-pywork):** the PW authority file has been dormant
   since 2025‑10‑24 with 289 `[unknown]` rows; refresh it before any
   default-on use. Until then the authority stays an opt-in, labelled
   secondary source — no default flip.
5. Re-run the builder on registry changes and compare counts (the PWG
   resync habit, #287).

_Dr. Mārcis Gasūns_
