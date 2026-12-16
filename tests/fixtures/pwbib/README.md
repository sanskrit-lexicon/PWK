_Created: 15-12-2026 · Last updated: 16-12-2026_

# tests/fixtures/pwbib/ — H9046 crefmatch smoke fixtures

Synthetic minimal records for
[`tests/test_pwbib_pipeline.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_pwbib_pipeline.py),
modeled on the real `pw_ls/pwbib/` formats (H9046, epic E038 wave 2).
Nothing here is real PW data except where noted.

## Files

| File | Format | Provenance |
| --- | --- | --- |
| `pwbib1_fixture.txt` | 7 tab-separated fields (abbrv, seqnum, checked, type, volume, abbrvunicode, titleunicode) — the [`pw_ls/pwbib/pwbib1.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib1.txt) format | Synthetic. 28 records carry the exact unused keys (one per record, so `abbrvadj` equals the key); 3 records exercise the abbrvadj adjustments: `KAP.(BALL.)` → `KAP` (changes list), `MBH` + type `xx` → `MBH.ed.Vardh` (special case), `RV.` → `RV` (trailing-period strip). |
| `crefs_fixture.txt` | 5 `@`-separated fields (abbrv, key1, key2, L, count) — the sortedcrefs format | Synthetic. `KAP`/`RV` match adjusted bib keys; `MBH` and `GHOST` match no bib key; `NEW1` is removed by the pwbib_new adjustment. |
| `pwbib_new_fixture.txt` | `;` comments + `ABBRV …` lines — the [`pw_ls/pwbib/pwbib_new.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_new.txt) format | Synthetic. |
| `pwbib_unused_fixture.txt` | `;` comments + bare keys | **Verbatim copy** of [`pw_ls/pwbib/pwbib_unused.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_unused.txt): `init_pwbib_unused` hard-compares the key set against the in-script `prev_pwbib_unusedkeys` list, so any synthetic variant would abort the run. |
| `pwbib0_fixture.txt` | `+.ABBRV. == Title (vol. N)` / `.ABBRV. Raw title (vol. N)` — the [`pw_ls/pwbib/pwbib0.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib0.txt) parseable format | Synthetic, for the `test_pwbib1_fixture_smoke` execution test: `pwbib1.py` runs end-to-end under py3 on this fixture since its dependencies were ported (H9051; the H9046 blocker test it replaced asserted the old py2-import failure). |

## Notes

- `crefmatch.py` writes its side outputs (`pwbib_abbrv_all.txt`,
  `bibminuscref.txt`, `crefminusbib.txt`, `crefbibintersect.txt`) to the
  current working directory, so the test runs it with `cwd=tmp_path`.
- Expected stdout and gap-file contents for these fixtures are locked in
  [`tests/test_pwbib_pipeline.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/tests/test_pwbib_pipeline.py).

_Dr. Mārcis Gasūns_
