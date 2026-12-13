# Decision memo for PWK #128 — wiring Jachertz 1983 into pw_ls

_Created: 13-12-2026 · Last updated: 13-12-2026_

_Dr. Mārcis Gasūns_

For @funderburkjim, following up
[issue #128](https://github.com/sanskrit-lexicon/PWK/issues/128). Since the
proposal in #127, the merged authority census (PWK#161, 13‑12‑2026;
[`pwbib_authority_census_2026-12-13.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/pwbib_authority_census_2026-12-13.md))
has quantified every open question below. Nothing canonical changes
without your sign-off.

## Numbers at a glance

- Jachertz candidates ready: **37 of 287** stubs (12 `exact`, 17 `xref`,
  8 `prefix`) — [`jachertz_backfill_candidates.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/jachertz/jachertz_backfill_candidates.tsv)
- Authority registry now gives a *real* expansion for **38** stubs
  independently; union with Jachertz evidence: **68 of 287**
- Registry tier‑1 refresh (5 verbatim fills from print): csl-pywork#120

## Decisions needed

**D1. Approve/correct the 37 Jachertz resolutions.** The 12 `exact` and
17 `xref` rows are solid. Please eyeball the 8 `prefix` rows:
`ANUPADA`, `ANUPADAS` (both → Anupadasūtra), `BRAHMAN` (→ Brāhmaṇḍa
Purāṇa), `BURNELL`, `VARAH` (→ Varāha Purāṇa), `VIRAMITROD`
(→ Vīramitrodaya), `VIVEK` (→ Vivekavilāsa), `WILSON`.

**D2. Recording mechanism.** `mergebibnew.txt` is generated from
`pwbib_new.txt`, so titles must be recorded at the source, never
hand-edited into the generated file (the #128 constraint). Recommendation:
record approved titles in `pwbib_new.txt`; treat the csl-pywork authority
registry the same way — fills only where a verbatim source exists
(threshold set by csl-pywork#120: 5 print-verbatim rows; defective,
xref-only and homograph-risk print rows explicitly excluded).

**D3. Schedule the two resumable follow-ups.**
(a) The full AS-scheme normalizer (Jachertz `a1`/`s4`/`n2` ↔ pwbib
`A7`/`C2`/`S2`) — a working prototype already exists as the folded tier in
[`stub_coverage.tsv`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/authority/stub_coverage.tsv)
(113 folded stub↔registry hits).
(b) `pw_ls/pwbib/displayprep/` (built 2016, never deployed): deploy it or
retire it explicitly.

**D4. Two census-quantified policies (new, from PWK#161).**
(a) #15: adopt `(authority_id, pwbib1_num)` as the qualified key for the
13 duplicate-abbreviation groups (both print rows → one authority ID in
all 11 joined groups)?
(b) #65: confirm the `xx`-flag policy for the enumerated 82 rows
(19 already join to an authority code)?

Please reply on issue #128 with D1–D4; the agent lane will then apply the
decisions in one reviewed pass (source-file edits + regenerated sidecars +
tests), with counts before/after.

_Dr. Mārcis Gasūns_
