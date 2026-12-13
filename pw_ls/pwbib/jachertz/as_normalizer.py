#!/usr/bin/env python3
# coding=utf-8
"""Jachertz AS-scheme normalizer + stub match report (GTD ZGL / D3).

Jachertz's 1983 thesis writes Sanskrit in an ASCII digit scheme
(a1=ā, s4=ś, n2=ṇ, ...). This script productionizes the folded-tier
prototype from the I1 census:

1. `transliterate_as` converts AS heads to IAST using only empirically
   attested (letter, digit) pairs (gold pairs in tests: Pa1n2ini →
   Pāṇini, As2t2a1vakra → Aṣṭāvakra, Ra1jataran3gin2i1 → Rājataraṅgiṇī…).
   Unattested pairs (c1, k4, g4, e4, o1, …) are flagged `unmapped:*`
   and passed through unchanged — never guessed.
2. `build_matches` re-matches the still-unresolved mergebibnew stubs
   (volume 0, title '?') against the IAST-folded Jachertz work heads
   (exact fold, or unique-prefix fold either way). Stubs already in
   jachertz_backfill_candidates.tsv (the approved 29 + held 8 prefix
   rows) are excluded: this report is new-match proposals only, and
   nothing here records titles — recording stays the reviewed
   recorded_titles step.

Output: as_normalizer_matches.tsv next to this script.
"""
import argparse
import codecs
import csv
import os
import re
import sys
import unicodedata

HERE = os.path.dirname(os.path.abspath(__file__))

# Empirically attested pairs in jachertz_bib.tsv heads+editions and the
# thesis text (13-12-2026 inventory). n3/n4/n9 all occur before velars
# (ṅg/ṅkh contexts) and map to ṅ; m2 is the anusvara (Alaṁkāra, vaṁśa).
AS_MAP = {
    'a1': 'ā', 'A1': 'Ā', 'i1': 'ī', 'I1': 'Ī', 'u1': 'ū', 'U1': 'Ū',
    'r2': 'ṛ', 'R2': 'Ṛ',
    'n2': 'ṇ', 'N2': 'Ṇ', 't2': 'ṭ', 'd2': 'ḍ',
    's2': 'ṣ', 'S2': 'Ṣ', 's4': 'ś', 'S4': 'Ś',
    'n5': 'ñ', 'm2': 'ṃ',
    'n3': 'ṅ', 'n4': 'ṅ', 'n9': 'ṅ',
}


def transliterate_as(s):
    """AS -> IAST. Returns (text, sorted list of flag strings)."""
    out = []
    flags = set()
    i = 0
    while i < len(s):
        ch = s[i]
        if ch.isalpha() and i + 1 < len(s) and s[i + 1].isdigit():
            pair = ch + s[i + 1]
            if pair in AS_MAP:
                out.append(AS_MAP[pair])
            else:
                out.append(pair)
                flags.add('unmapped:' + pair)
            i += 2
        elif ch.isdigit():
            out.append(ch)
            flags.add('stray-digit:' + ch)
            i += 1
        else:
            out.append(ch)
            i += 1
    return ''.join(out), sorted(flags)


def fold_key(s):
    """Diacritic/punctuation-free uppercase key for matching."""
    s = unicodedata.normalize('NFKD', s)
    s = ''.join(c for c in s if unicodedata.category(c) != 'Mn')
    return re.sub(r'[^A-Z0-9]', '', s.upper())


def read_unresolved_stubs(path):
    """(ascii_code, token, seqnum) for volume-0, title-'?' rows."""
    stubs = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for line in f:
            fields = line.rstrip('\r\n').split(':', 4)
            if len(fields) >= 5 and fields[3].strip() == '0' \
                    and fields[4].strip() == '?':
                stubs.append((fields[0].strip(), fields[1].strip(),
                              fields[2].strip()))
    return stubs


def read_candidate_abbrvs(path):
    abbrvs = set()
    if os.path.exists(path):
        with codecs.open(path, 'r', 'utf-8') as f:
            header = f.readline().rstrip('\r\n').split('\t')
            if 'pwbib_abbrv' in header:
                i = header.index('pwbib_abbrv')
                for line in f:
                    fields = line.rstrip('\r\n').split('\t')
                    if len(fields) > i:
                        abbrvs.add(fields[i].strip())
    return abbrvs


def read_work_heads(path):
    """(head_as, head_iast, flags) for type='work' rows of jachertz_bib."""
    heads = []
    with codecs.open(path, 'r', 'utf-8') as f:
        for row in csv.DictReader(f, delimiter='\t'):
            if row.get('type') != 'work':
                continue
            iast, flags = transliterate_as(row['head_as'])
            heads.append((row['head_as'], iast, ';'.join(flags)))
    return heads


def build_matches(stubs, heads, exclude_abbrvs):
    """Rows: (stub_ascii, seq, tier, head_as, head_iast, flags)."""
    folded = [(fold_key(iast), head_as, iast, flags)
              for head_as, iast, flags in heads]
    rows = []
    ambiguous = 0
    for ascii_code, _token, seq in stubs:
        if ascii_code in exclude_abbrvs:
            continue
        key = fold_key(ascii_code)
        exact = [h for h in folded if h[0] == key]
        if len(exact) == 1:
            _k, head_as, iast, flags = exact[0]
            rows.append((ascii_code, seq, 'exact', head_as, iast, flags))
        elif len(exact) > 1:
            ambiguous += 1
        else:
            pref = [h for h in folded
                    if h[0] and (h[0].startswith(key)
                                 or key.startswith(h[0]))]
            if len(pref) == 1:
                _k, head_as, iast, flags = pref[0]
                tier = 'head-prefix' if pref[0][0].startswith(key) \
                    else 'stub-prefix'
                rows.append((ascii_code, seq, tier, head_as, iast, flags))
            elif len(pref) > 1:
                ambiguous += 1
    return rows, ambiguous


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument('--bib', default=os.path.join(HERE, 'jachertz_bib.tsv'))
    ap.add_argument('--mergebibnew', default=os.path.join(
        HERE, '..', 'pwbib_new_work', 'mergebibnew.txt'))
    ap.add_argument('--candidates', default=os.path.join(
        HERE, 'jachertz_backfill_candidates.tsv'))
    ap.add_argument('--out', default=os.path.join(
        HERE, 'as_normalizer_matches.tsv'))
    args = ap.parse_args(argv)
    for path in (args.bib, args.mergebibnew):
        if not os.path.exists(path):
            print('input not found:', path, file=sys.stderr)
            return 1

    stubs = read_unresolved_stubs(args.mergebibnew)
    heads = read_work_heads(args.bib)
    exclude = read_candidate_abbrvs(args.candidates)
    rows, ambiguous = build_matches(stubs, heads, exclude)

    with codecs.open(args.out, 'w', 'utf-8') as f:
        f.write('# stub_abbrv\tseqnum\ttier\thead_as\thead_iast\tflags\n')
        for r in rows:
            f.write('\t'.join(r) + '\n')

    print('unresolved stubs:', len(stubs))
    print('jachertz work heads:', len(heads))
    for tier in ('exact', 'head-prefix', 'stub-prefix'):
        print('  %-12s %d' % (tier, sum(1 for r in rows if r[2] == tier)))
    print('  ambiguous (skipped):', ambiguous)
    print('  matches with unmapped flags:',
          sum(1 for r in rows if r[5]))
    print('matches ->', args.out)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
