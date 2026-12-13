#!/usr/bin/env python3
# coding=utf-8
"""Enumerate refresh evidence for the dormant PW authority registry (GTD ZGH).

The `pw` registry in csl-pywork (pwbib_input.txt, 835 codes) has been
untouched since 2025-10-24 and 289 of its rows carry only
`[unknown literary source]`. This script classifies every such row by the
best evidence PWK already holds, so a registry refresh can copy verbatim
print text where that is safe and stop editorialising where it is not:

  print-exact    registry code occurs in pwbib1.txt -> copy its expansion
  print-folded   folded code (diacritic/dot/space-free) occurs in pwbib1
  jachertz       folded code matches a Jachertz backfill candidate stub;
                 evidence is shown, no registry text is fabricated (the
                 AS-scheme head still needs the #128 normalizer decision)
  stub-link      folded code matches an unresolved mergebibnew stub
  none           no PWK evidence

Print rows whose expansion is defective (leading comma, `??` garble),
is itself only an abbreviation, or whose code is a known homograph risk
(BHĀG.: Bhagavadgītā vs Bhāgavatapurāṇa) are flagged in `note` and are
NOT verbatim-ready, even when the tier is a print tier.

Writes registry_refresh_proposal.tsv next to this script (one row per
[unknown] registry row). Reads only; fails closed (exit 1, no writes)
when the registry file is missing. Companion to
pwbib6_authority_crosswalk.py (I1 census, 13-12-2026).
"""
import argparse
import codecs
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_AUTHORITY = (
    '/Users/mac/Documents/GitHub/csl-pywork/v02/distinctfiles/pw/'
    'pywork/pwauth/pwbib_input.txt'
)
HOMOGRAPH_GUARD = {'BHĀG.'}
OUT = os.path.join(HERE, 'registry_refresh_proposal.tsv')


def fold_abbrv(s):
    """Diacritic-, dot- and space-free fold (same as pwbib6)."""
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[.\s]+', '', s.upper())


def read_unknown_rows(path):
    rows = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) >= 4 and fields[3].strip().lower().startswith(
                    '[unknown'):
                rows.append((fields[0].strip(), fields[1].strip()))
    return rows


def read_pwbib1(path):
    """Map display abbreviation -> (num, expansion); first row wins."""
    out = {}
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) >= 7:
                out.setdefault(fields[5].strip(),
                               (fields[1].strip(), fields[6].strip()))
    return out


def read_mergebibnew_stubs(path):
    """Unresolved stubs (volume 0 and title '?') as (ascii_code, num)."""
    stubs = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split(':', 4)
            if len(fields) >= 5 and fields[3].strip() == '0' \
                    and fields[4].strip() == '?':
                stubs.append((fields[0].strip(), fields[2].strip()))
    return stubs


def read_jachertz_candidates(path):
    """Map stub code -> (match_how, jachertz_head, editions)."""
    out = {}
    with codecs.open(path, 'r', 'utf-8') as f:
        header = f.readline().rstrip('\r\n').split('\t')
        try:
            idx = {name: header.index(name) for name in
                   ('pwbib_abbrv', 'match_how', 'jachertz_head', 'editions')}
        except ValueError:
            return out
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) > max(idx.values()):
                out[fields[idx['pwbib_abbrv']].strip()] = tuple(
                    fields[idx[k]].strip()
                    for k in ('match_how', 'jachertz_head', 'editions'))
    return out


def folded_index(mapping):
    """fold(code) -> code, dropping ambiguous folds; returns (idx, dropped)."""
    idx = {}
    collisions = set()
    for code in mapping:
        key = fold_abbrv(code)
        if key in idx and idx[key] != code:
            collisions.add(key)
        idx.setdefault(key, code)
    for key in collisions:
        del idx[key]
    return idx, collisions


_ABBR_TOKEN = re.compile(r'^[A-ZĀĪŪṚṜḶḸṄÑṬḌṆŚṢṀḤ.()]+$')


def print_flags(code, expansion):
    flags = []
    if expansion.startswith(','):
        flags.append('defective-leading-comma')
    if '??' in expansion:
        flags.append('defective-garble')
    toks = expansion.split()
    if toks and len(toks) <= 3 and all(_ABBR_TOKEN.match(t) for t in toks):
        flags.append('weak-xref-only')
    if code in HOMOGRAPH_GUARD:
        flags.append('homograph-risk')
    return ';'.join(flags)


def build_proposal(unknown_rows, bib, stubs, candidates):
    bib_fold, _ = folded_index(bib)
    stub_fold = {}
    for code, num in stubs:
        stub_fold.setdefault(fold_abbrv(code), (code, num))
    cand_fold = {}
    for code, vals in candidates.items():
        cand_fold.setdefault(fold_abbrv(code), (code,) + vals)

    rows = []
    for aid, code in unknown_rows:
        if code in bib:
            num, exp = bib[code]
            rows.append((aid, code, 'print-exact', exp,
                         'pwbib1 num %s' % num, print_flags(code, exp)))
        elif fold_abbrv(code) in bib_fold:
            src = bib_fold[fold_abbrv(code)]
            num, exp = bib[src]
            rows.append((aid, code, 'print-folded', exp,
                         'pwbib1 num %s (code %s)' % (num, src),
                         print_flags(code, exp)))
        elif fold_abbrv(code) in cand_fold:
            scode, how, head, editions = cand_fold[fold_abbrv(code)]
            rows.append((aid, code, 'jachertz', '',
                         'jachertz %s stub %s head %s: %s'
                         % (how, scode, head, editions), ''))
        elif fold_abbrv(code) in stub_fold:
            scode, num = stub_fold[fold_abbrv(code)]
            rows.append((aid, code, 'stub-link', '',
                         'mergebibnew stub %s num %s' % (scode, num), ''))
        else:
            rows.append((aid, code, 'none', '', '', ''))
    return rows


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--authority', default=DEFAULT_AUTHORITY)
    ap.add_argument('--pwbib1', default=os.path.join(HERE, '..', 'pwbib1.txt'))
    ap.add_argument('--mergebibnew', default=os.path.join(
        HERE, '..', 'pwbib_new_work', 'mergebibnew.txt'))
    ap.add_argument('--jachertz', default=os.path.join(
        HERE, '..', 'jachertz', 'jachertz_backfill_candidates.tsv'))
    ap.add_argument('--out', default=OUT)
    args = ap.parse_args(argv)
    if not os.path.exists(args.authority):
        print('authority file not found:', args.authority, file=sys.stderr)
        return 1

    rows = build_proposal(
        read_unknown_rows(args.authority),
        read_pwbib1(args.pwbib1),
        read_mergebibnew_stubs(args.mergebibnew),
        read_jachertz_candidates(args.jachertz))

    with codecs.open(args.out, 'w', 'utf-8') as f:
        f.write('# authority_id\tcode\ttier\tproposed_expansion'
                '\tevidence_source\tnote\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')

    ready = [r for r in rows if r[2].startswith('print-') and not r[5]]
    print('[unknown] registry rows:', len(rows))
    for tier in ('print-exact', 'print-folded', 'jachertz', 'stub-link',
                 'none'):
        print('  %-14s %d' % (tier, sum(1 for r in rows if r[2] == tier)))
    print('verbatim-ready (print tier, unflagged):', len(ready))
    for r in ready:
        print('  READY %s %s -> %s' % (r[0], r[1], r[3][:70]))
    print('proposal ->', args.out)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
