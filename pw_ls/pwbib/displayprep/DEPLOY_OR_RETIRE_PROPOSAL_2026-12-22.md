_Created: 22-12-2026 · Last updated: 22-12-2026_

_Dr. Mārcis Gasūns_

# displayprep deploy-or-retire — dated proposal (GTD `ZGQ`, #128 D3 prep)

Decision prep, not the decision: the deploy-or-retire call stays with MG
(#128 D3, [decision record](https://github.com/sanskrit-lexicon/PWK/issues/128#issuecomment-7679459940);
[ZH0](https://github.com/gasyoun/Uprava/blob/main/GTD_NEXT_ACTIONS.md) notes the
interactive 13-12-2026 lean was «option 1 (deploy) recommended», pending a
Cologne sqlite wiring statement). This note brings the measured inventory, the
cost of both options, and a recommendation with its gate.

## 1. Inventory (all probes 22-12-2026)

### PWK side — what 2016 left behind

| Artifact | State |
|---|---|
| [`pw_ls/pwbib/displayprep/sortbib.py`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/displayprep/sortbib.py) | Python 2 only — `python3 -c compile(...)` fails with `SyntaxError: Missing parentheses in call to 'print'` (measured 22-12-2026) |
| [`pw_ls/pwbib/displayprep/sortbib.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/displayprep/sortbib.txt) | 790 rows, tab-delimited 3 fields (abbrv · vol:seq · titleunicode); last commit `c8a15be` 2016-08-05 — **stale**: it predates the 29 titles recorded 13-12-2026 in [`mergebibnew.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_new_work/mergebibnew.txt) (`d6585a5`; title-`?` rows now 258) |
| [`sortbib_log.txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/displayprep/sortbib_log.txt) | 16 duplicate-abbreviation keys (BAUDH, BHAVISHJOTT.P, C2A7K, …) — the named disambiguation blocker |
| sqlite link file (readme deliverable 1) | **never built** — no `.sqlite` anywhere under `pw_ls/pwbib/` |
| static bib display (readme deliverable 2) | **never built**; [`pwbib_new_work/bibnew_disp1/2.py|txt`](https://github.com/sanskrit-lexicon/PWK/blob/main/pw_ls/pwbib/pwbib_new_work/bibnew_disp1.py) are py2 *review working docs* for completing mergebibnew (1651/2300 lines of rendered text), not deployable display artifacts |

The readme's own framing confirms the intent: sortbib.txt is «suitable for a
sqlite input file», and «the third step (done elsewhere) is to modify
webtc/disp.php to interface with that sqlite link file».

### Cologne side — the deployed seam already exists

Live probe: `https://www.sanskrit-lexicon.uni-koeln.de/scans/PWScan/2014/web/webtc/indexcaller.php`
→ 301 → the [2020 display](https://www.sanskrit-lexicon.uni-koeln.de/scans/PWScan/2020/web/)
(200, four displays incl. the [basic display](https://www.sanskrit-lexicon.uni-koeln.de/scans/PWScan/2020/web/webtc/indexcaller.php)).
PHP source is not servable; the deployment-vintage source backup in
csl-websanlexicon ([`webbackup/pw/00/webtc/disp.php`](https://github.com/sanskrit-lexicon/csl-websanlexicon/blob/main/webbackup/pw/00/webtc/disp.php),
«Oct 6, 2017 pw specific») shows:

- `dal_sqlite.php` **already carries `dal_pwab($key)`** reading
  `sqlite/pwab.sqlite` — the `<ab>` tooltip chain (csl-orig → csl-pywork
  `pwab_input.txt` → Cologne sqlite) is LIVE in production; 12 new tooltip rows
  shipped via [csl-pywork #123](https://github.com/sanskrit-lexicon/csl-pywork/pull/123)
  on 17-12-2026 (284 → 296 / 296 plain `<ab>` labels).
- `dal_sqlite.php` **also carries `dal_linkpwauthorities($ls)`** reading
  `sqlite/linkauth.sqlite` — an **orphaned accessor**: no caller anywhere in the
  `<ls>` handling path (`disp.php`, `disp_format_ls.php` — grep, 22-12-2026).
  The wiring seam is half-built on the Cologne side: one missing call in the
  `<ls>` callback plus a missing `linkauth.sqlite`.

This materially changes the 2016-era picture: deploy is not «write a new
integration», it is «finish an existing one, following the pwab precedent».

### The named blocker has an adopted policy

The 16 duplicate keys are no longer unaddressed: MG adopted the #15 qualified
key `(authority_id, pwbib1_num)` and the `xx` policy on 13-12-2026 (D4,
[#128](https://github.com/sanskrit-lexicon/PWK/issues/128#issuecomment-7679851718);
[ZH0](https://github.com/gasyoun/Uprava/blob/main/GTD_NEXT_ACTIONS.md)). A
sortbib→authority mapping table disambiguates all 16 by construction.

## 2. Cost of both options

### Option A — DEPLOY (finish the 2016 wiring)

PWK-side, agent-executable (~2–3 h):

1. Port `sortbib.py` to py3 (`mergebibnew_py3.py` pattern, ~30 m);
   regenerate `sortbib.txt` — expected diff exactly the 29 recorded title
   lines, locked by a byte-drift test (`test_mergebibnew_py3.py` pattern).
2. Build the 16-key disambiguation table under the adopted qualified key
   (~45 m), reviewed against the authority registry sidecars
   (`stub_coverage.tsv` / `authority_crosswalk.tsv`).
3. New `build_linkauth.py` → `linkauth.sqlite` (key = AS abbreviation, data =
   vol:seq + title; ~45 m) + tests; a ~790-row DB, precedent = `pwab.sqlite`.

Cologne-side, external gate (~1–2 h + deploy):

4. csl-websanlexicon PR: call `dal_linkpwauthorities()` from the `<ls>`
   callback in `disp_format_ls.php` (the AS-conversion it needs is already
   there — the Oct-2017 note documents the `<ls>`→AS pipeline), install
   `linkauth.sqlite`; @funderburkjim deploys.

Verify: live `<ls>`-link probe on a known entry (e.g. BAUDH in v2) + `<ab>`
tooltip regression check on the same page.

**Gate:** the Cologne sqlite wiring statement (who builds/installs
`linkauth.sqlite` on the Cologne box, and who owns the csl-websanlexicon PHP
change) — this is exactly the statement ZH0 records as pending. Without it,
step 4 cannot be scheduled; the PWK-side steps 1–3 can be pre-built and wait.

Risk: `<ls>` text noise (non-key tokens inside `<ls>`) means the DB lookup
matches only the leading abbreviation token — same approach `dal_linkpwauthorities`
was written for (`where key='$ls'`); mismatches degrade to today's plain text,
never to a wrong link (fail-plain, fail-safe).

### Option B — RETIRE (declare the 2016 artifacts dead)

~40 m docs pass: FROZEN declarations on `displayprep/` and the
`bibnew_disp*` copies (the ZV1/ZV2 transcoder pattern), `PIPELINE_MANUAL`
appendix §5 + [meta.md](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PIPELINE_MANUAL.meta.md)
row 3 → resolved-retired, `.ai_state.md` row. `sortbib.txt` stays as a
historical input.

Cost beyond docs: the 790-row sorted bib index and the adopted-key path to
`<ls>`→bib links are discarded; #96/#97 display revisions then start the bib
work from scratch, and the «prepared but never wired» line documented since
2016 becomes permanently dead.

## 3. Recommendation

**Option A (deploy), gated on the Cologne sqlite wiring statement.** It matches
the MG 13-12 lean (ZH0: option 1 recommended); the D4 qualified-key ruling
removed the only named technical blocker; and the deployed
`dal_linkpwauthorities` seam means the Cologne change is small and
precedent-backed (`pwab.sqlite` proves the build-install-consume pattern on
that box). PWK-side steps 1–3 carry no external dependency and can land first;
the decision MG makes is whether to schedule step 4 now, after the Cologne
statement, or to park A and retire later if the statement never comes.

_Dr. Mārcis Gasūns_
