_Created: 13-12-2026 · Last updated: 13-12-2026_

# tests/ — PWK smoke suite

_Run: `python3 -m pytest tests/ -v` (CI: `.github/workflows/ci.yml` → **Smoke tests (prefaces export)**)._

Port of PWG's preface tests (H5799). Scope is the front-matter export only:
[`prefaces/build_combined.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/build_combined.py)
and the committed [`prefaces/`](https://github.com/sanskrit-lexicon/PWK/tree/main/prefaces)
editions (5 pages × DE/EN/RU, volume 1).

## Entry points exercised (4 tests)

| Entry point | Tests | What is exercised |
| --- | --- | --- |
| `prefaces/` page set | 1 | 5 pages present; each ships DE + EN + RU; YAML carries `source_scan`/`source_page`/`volume`/`source_url`; the scan PNG is mirrored; translations name their source page |
| `prefaces/pwpref_all.{de,en,ru}.md` | 2 | every page's section heading is present; TOC, scan-source notes and H1 exist |
| `prefaces/build_combined.py` | 1 | a rebuild in `tmp_path` is byte-identical to the committed editions |

## Known behaviors locked on purpose

- The builder must read the YAML block even when a dated `_Created…_` header
  precedes it (the 05-09-2026 header pass broke this silently), and must not
  leak the per-file byline into the combined body.
- Editing a per-page file without regenerating the combined editions fails
  `test_build_reproduces_committed_editions`.

_Dr. Mārcis Gasūns_
