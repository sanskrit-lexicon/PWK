#!/usr/bin/env python3
# coding=utf-8
"""Reconcile PWK's print bibliography with the living authority registry.

Adaptation for PWK of PWG's `abbrv6_authority_crosswalk.py` (W3, 09-12-2026;
see PWG `abbrv_w3_authority_2026-12-09.md`). The method is imported, the
joins are PWK's own outstanding questions (#15 duplicates, #65 `xx` rows,
#128 unresolved stubs):

Inventories:
  pwbib1.txt          (this repo)  print transcription of PW's abbreviation
                                   lists; 503 rows, duplicates preserved.
  pwbib_input.txt     (csl-pywork) living authority / tooltip registry for
                                   `pw` (v02/distinctfiles/pw/pywork/pwauth/).
  mergebibnew.txt     (this repo)  generated merge; rows with volume 0 are
                                   the 287 unresolved stubs of #128.
  jachertz_backfill_candidates.tsv (this repo) Jachertz 1983 candidates.

Writes, next to this script:
  authority_crosswalk.tsv  one row per joined pwbib1 row (duplicates stay
                           separate rows, flagged by dup_group_size) plus
                           authority-only codes.
  stub_coverage.tsv        one row per mergebibnew stub: how far the
                           authority registry (exact / normalized / folded
                           tier) and the Jachertz candidates cover it.
                           The two provenances are recorded in separate
                           columns and never merged into one another.

PWK adaptations vs the PWG original:
  - pwbib1 rows are a list, not a dict keyed by abbreviation: keying would
    silently drop the #15 duplicate rows this census exists to expose.
  - `fold_abbrv` (diacritic-stripped, dot/space-free) is a third, explicitly
    labelled tier used only for the ASCII stub codes of mergebibnew, whose
    codes cannot join the Unicode registry codes any other way.
  - `authority_class` treats PW's `[unknown literary source]` rows (289 of
    835) as `none`, where PWG's classifier only knew `= ?` placeholders.
  - Ambiguous normalized/folded keys are dropped and counted, never picked.

Nothing is merged automatically and no input file is written: the authority
is a display registry, pwbib1 is print evidence, and the provenances stay
distinct (the PWG W3 provenance rule). Titles belong at their source
(`pwbib_new.txt`), never hand-edited into the generated mergebibnew.txt.
"""
import argparse
import codecs
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_PWBIB1 = os.path.join(HERE, '..', 'pwbib1.txt')
DEFAULT_AUTHORITY = (
    '/Users/mac/Documents/GitHub/csl-pywork/v02/distinctfiles/pw/'
    'pywork/pwauth/pwbib_input.txt'
)
DEFAULT_MERGEBIBNEW = os.path.join(
    HERE, '..', 'pwbib_new_work', 'mergebibnew.txt')
DEFAULT_JACHERTZ = os.path.join(
    HERE, '..', 'jachertz', 'jachertz_backfill_candidates.tsv')
OUT_CROSSWALK = os.path.join(HERE, 'authority_crosswalk.tsv')
OUT_STUBS = os.path.join(HERE, 'stub_coverage.tsv')


def normalize_abbrv(s):
    """Case- and spacing-insensitive form (PWG abbrv4 semantics)."""
    s = s.strip()
    s = re.sub(r'\s+', ' ', s)
    s = re.sub(r'\.\s+', '.', s)
    return s.lower()


def fold_abbrv(s):
    """Diacritic-, dot- and space-free fold for the ASCII stub codes."""
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    s = s.upper()
    return re.sub(r'[.\s]+', '', s)


def authority_body(text):
    """The expansion part of an authority line, without code and marker."""
    body = text.split('=', 1)[1].strip() if '=' in text else text.strip()
    body = re.sub(r'\[(Cologne Addition|Cologne)\]\s*$', '', body,
                  flags=re.I).strip()
    return body


def authority_class(text):
    """Bucket an authority expansion: `real`, `tentative` or `none`.

    PWK addition to the PWG classifier: `[unknown literary source]` rows
    carry no work identity and are `none`, however real they look.
    """
    body = authority_body(text)
    if body.lower().startswith('[unknown'):
        return 'none'
    core = body.rstrip('?').strip()
    if core in ('', '?'):
        return 'none'
    if re.match(r'^\(.*\)$', core):
        return 'none'
    if body.endswith('?'):
        return 'tentative'
    return 'real'


def read_pwbib1(path):
    """Rows as (num, display_abbr, expansion); duplicates preserved."""
    rows = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) >= 7:
                rows.append((fields[1].strip(), fields[5].strip(),
                             fields[6].strip()))
    return rows


def read_authority(path):
    """Map code -> (lineid, expansion); first row wins on duplicate codes."""
    rows = {}
    dups = 0
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) >= 4:
                code = fields[1].strip()
                if code in rows:
                    dups += 1
                    continue
                rows[code] = (fields[0].strip(), fields[3].strip())
    return rows, dups


def read_mergebibnew_stubs(path):
    """Unresolved stubs (volume 0 and title '?') as (code, num, title).

    Since 13-12-2026 (GTD ZGL) recorded titles keep volume 0 (not in any
    printed PW volume) but carry a real title, so unresolved means both.
    """
    stubs = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split(':', 4)
            if len(fields) >= 5 and fields[3].strip() == '0' \
                    and fields[4].strip() == '?':
                stubs.append((fields[0].strip(), fields[2].strip(),
                              fields[4].strip()))
    return stubs


def read_jachertz_candidates(path):
    """Map stub code -> (match_how, jachertz_head)."""
    out = {}
    with codecs.open(path, 'r', 'utf-8') as f:
        header = f.readline().rstrip('\r\n').split('\t')
        try:
            i_code = header.index('pwbib_abbrv')
            i_how = header.index('match_how')
            i_head = header.index('jachertz_head')
        except ValueError:
            return out
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) > max(i_code, i_how, i_head):
                out[fields[i_code].strip()] = (fields[i_how].strip(),
                                                fields[i_head].strip())
    return out


def ambiguous_index(auth, keyfunc):
    """Index authority codes by keyfunc; ambiguous keys dropped, counted."""
    idx = {}
    collisions = set()
    for code in auth:
        key = keyfunc(code)
        if key in idx and idx[key] != code:
            collisions.add(key)
        idx.setdefault(key, code)
    for key in collisions:
        del idx[key]
    return idx, collisions


def dup_group_sizes(bib_rows):
    sizes = {}
    for _num, display, _exp in bib_rows:
        sizes[display] = sizes.get(display, 0) + 1
    return sizes


def build_crosswalk(bib_rows, auth, norm_idx):
    """Rows: (abbr, num, authority_id, expansion, kind, dup_group_size)."""
    sizes = dup_group_sizes(bib_rows)
    rows = []
    joined_codes = set()
    for num, display, _exp in bib_rows:
        dup = sizes[display]
        if display in auth:
            aid, exp = auth[display]
            rows.append((display, num, aid, exp, 'exact', dup))
            joined_codes.add(display)
        else:
            other = norm_idx.get(normalize_abbrv(display))
            if other is not None:
                aid, exp = auth[other]
                rows.append((display, num, aid, exp, 'normalized', dup))
                joined_codes.add(other)
    for code in sorted(set(auth) - joined_codes):
        aid, exp = auth[code]
        rows.append((code, '', aid, exp, 'authority-only', 1))
    return rows


def build_stub_coverage(stubs, auth, norm_idx, fold_idx, jachertz):
    """Rows: (stub, num, auth_id, expansion, kind, auth_class, how, head)."""
    rows = []
    for code, num, _title in stubs:
        aid = exp = kind = aclass = ''
        other = None
        if code in auth:
            other, kind = code, 'exact'
        elif normalize_abbrv(code) in norm_idx:
            other, kind = norm_idx[normalize_abbrv(code)], 'normalized'
        elif fold_abbrv(code) in fold_idx:
            other, kind = fold_idx[fold_abbrv(code)], 'folded'
        if other is not None:
            aid, exp = auth[other]
            aclass = authority_class(exp)
        how, head = jachertz.get(code, ('', ''))
        rows.append((code, num, aid, exp, kind or 'uncovered', aclass,
                     how, head))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--pwbib1', default=DEFAULT_PWBIB1)
    ap.add_argument('--authority', default=DEFAULT_AUTHORITY)
    ap.add_argument('--mergebibnew', default=DEFAULT_MERGEBIBNEW)
    ap.add_argument('--jachertz', default=DEFAULT_JACHERTZ)
    ap.add_argument('--out-crosswalk', default=OUT_CROSSWALK)
    ap.add_argument('--out-stubs', default=OUT_STUBS)
    args = ap.parse_args(argv)
    if not os.path.exists(args.authority):
        print('authority file not found:', args.authority, file=sys.stderr)
        print('pass --authority <csl-pywork pwbib_input.txt path>',
              file=sys.stderr)
        return 1

    bib_rows = read_pwbib1(args.pwbib1)
    auth, auth_dups = read_authority(args.authority)
    stubs = read_mergebibnew_stubs(args.mergebibnew)
    jachertz = read_jachertz_candidates(args.jachertz)
    norm_idx, norm_coll = ambiguous_index(auth, normalize_abbrv)
    fold_idx, fold_coll = ambiguous_index(auth, fold_abbrv)

    sizes = dup_group_sizes(bib_rows)
    dup_groups = {k: v for k, v in sizes.items() if v > 1}

    crosswalk = build_crosswalk(bib_rows, auth, norm_idx)
    coverage = build_stub_coverage(stubs, auth, norm_idx, fold_idx, jachertz)

    with codecs.open(args.out_crosswalk, 'w', 'utf-8') as f:
        f.write('# abbrev\tpwbib1_num\tauthority_id\tauthority_expansion'
                '\tkey_kind\tdup_group_size\n')
        for r in crosswalk:
            f.write('\t'.join(str(x) for x in r) + '\n')

    with codecs.open(args.out_stubs, 'w', 'utf-8') as f:
        f.write('# stub_abbrv\tmergebibnew_num\tauthority_id'
                '\tauthority_expansion\tmatch_kind\tauthority_class'
                '\tjachertz_how\tjachertz_head\n')
        for r in coverage:
            f.write('\t'.join(r) + '\n')

    joined = [r for r in crosswalk if r[4] != 'authority-only']
    real = [r for r in joined if authority_class(r[3]) == 'real']
    print('pwbib1 rows:', len(bib_rows),
          '(unique abbreviations:', len(sizes), ')')
    print('duplicate abbreviation groups (#15):', len(dup_groups),
          'covering', sum(dup_groups.values()), 'rows')
    print('authority codes:', len(auth),
          '(duplicate codes dropped:', auth_dups, ')')
    print('joined pwbib1 rows:', len(joined), '(exact %d, normalized %d)' % (
        sum(1 for r in joined if r[4] == 'exact'),
        sum(1 for r in joined if r[4] == 'normalized')))
    print('joined rows in duplicate groups:',
          sum(1 for r in joined if r[5] > 1))
    print('joined with a real expansion:', len(real))
    print('authority-only codes:',
          sum(1 for r in crosswalk if r[4] == 'authority-only'))
    print('normalized-key collisions dropped:', len(norm_coll),
          '| folded-key collisions dropped:', len(fold_coll))
    print('mergebibnew stubs (volume=0, title ?):', len(stubs))
    for kind in ('exact', 'normalized', 'folded', 'uncovered'):
        n = sum(1 for r in coverage if r[4] == kind)
        print('  stubs %-10s %d' % (kind, n))
    print('  stubs with a real authority expansion:',
          sum(1 for r in coverage if r[5] == 'real'))
    print('  stubs with a Jachertz candidate:',
          sum(1 for r in coverage if r[6]))
    print('crosswalk ->', args.out_crosswalk)
    print('stub coverage ->', args.out_stubs)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
