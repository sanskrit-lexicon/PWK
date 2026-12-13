#!/usr/bin/env python3
# coding=utf-8
"""mergebibnew_py3.py — Python 3 port of mergebibnew.py (Feb 2016).

Merges pwbib1.txt (print list) and pwbib_new.txt (post-list stubs), sorted
by abbreviation, writing the colon-delimited mergebibnew.txt format:
  abbrvsort:abbrv:seqnum:volume:title

Behavioral contract with the Python 2 original (verified byte-identical
on the committed inputs, 13-12-2026):
  - pwbib1 rows keep seqnum/volume/title from the file; the abbreviation
    key is adjusted exactly as crefmatch.Pwbib1 does (space removal,
    trailing [.,] trim, the 2015-16 changes list, MBH/xx special case).
  - pwbib_new rows get sequential seqnums after the pwbib1 block and
    volume 0 (not in any printed PW volume list — that semantics is kept).
  - Title: the Python 2 original hardcoded "?" for new rows. This port
    reads a recorded title from a ` — TITLE` suffix on the pwbib_new line
    (application format introduced 13-12-2026, GTD ZGL); lines without
    the suffix still emit "?", so the pre-application output is unchanged.
  - Stable sort by digit-stripped uppercase abbreviation; ":" in titles
    becomes "-" so the colon field separator stays unambiguous.

Usage: mergebibnew_py3.py <pwbib1.txt> <pwbib_new.txt> <output>
"""
import codecs
import re
import sys

# crefmatch.Pwbib1 adjustments (Dec 2015 – Jan 2016), replicated verbatim.
CHANGES = [
    ('OPP.Cat', 'OPP.CAT'),
    ('PRATIG4N4A7S(U7TRA)', 'PRATIG4N4A7S'),
    ("KUHN'SZ", "KUHN'S.Z"),
    ('C2A7KTA7N(ANDATARAM5GIN2I)', 'C2A7KTA7N'),
    ('KAT2HOP(ANISHAD)', 'KAT2HOP'),
    ('K4AURAP.(A.)', 'K4AURAP'),
    ('KAP.(BALL.)', 'KAP'),
    ('SUPARN2.undSUPARN2A7DHJ', 'SUPARN2'),
    ('PRAKRIJA7K(AUMUDI),Hdschr.(AUFRECHT).RA7JENDR.Not', 'PRAKRIJA7K'),
    ("KA7TJ(A7JANA'S)KARM", "KA7TJ.KARM"),
    ("KA7TJ (A7JANA'S) PARIBH (A7SHA7S)", "KA7TJ.PARIBH"),
    ("OLD", "OLD.Buddha"),
]

TITLE_SEP = ' \u2014 '


def adjust_abbrv(abbrv, type_code=''):
    key = re.sub(r' ', '', abbrv)
    key = re.sub(r'[.,]*$', '', key)
    for old, new in CHANGES:
        if key == old:
            key = new
            break
    if key == 'MBH' and type_code == 'xx':
        key = 'MBH.ed.Vardh'
    return key


def parse_pwbib1(lines):
    """Yield (abbrvadj, seqnum, volume, title) per pwbib1 row."""
    for line in lines:
        fields = line.rstrip('\r\n').split('\t')
        if len(fields) != 7:
            continue
        abbrv, seqnum, _checked, type_code, volume, _uni, title = fields
        yield (adjust_abbrv(abbrv, type_code), seqnum.strip(),
               volume.strip(), title)


def parse_pwbib_new(lines):
    """Yield (token, title-or-None) per data line of pwbib_new.txt."""
    for line in lines:
        line = line.rstrip('\r\n')
        if line.startswith(';') or not line.strip():
            continue
        token = line.split(None, 1)[0]
        title = None
        idx = line.find(TITLE_SEP)
        if idx >= 0:
            title = line[idx + len(TITLE_SEP):].strip() or None
        yield token, title


def format_record(abbrv, seqnum, volume, title):
    abbrvsort = re.sub(r'[0-9]+', '', abbrv).upper()
    title = re.sub(r':', '-', title)
    return ':'.join([abbrvsort, abbrv, str(seqnum), str(volume), title])


def merge(bib_lines, new_lines):
    records = []  # (abbrvsortless abbrv, seqnum, volume, title)
    bibrecs = list(parse_pwbib1(bib_lines))
    n = len(bibrecs)
    for abbrvadj, seqnum, volume, title in bibrecs:
        records.append((abbrvadj, seqnum, volume, title))
        if not (1 <= int(seqnum) <= n):
            print('seq anomaly:', abbrvadj, file=sys.stderr)
    i = n
    for token, title in parse_pwbib_new(new_lines):
        i += 1
        records.append((token, '%d' % i, '0', title if title else '?'))
    records.sort(key=lambda r: re.sub(r'[0-9]+', '', r[0]).upper())
    return [format_record(*r) for r in records]


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    if len(argv) != 3:
        print('usage: mergebibnew_py3.py <pwbib1.txt> <pwbib_new.txt> '
              '<output>', file=sys.stderr)
        return 2
    with codecs.open(argv[0], 'r', 'utf-8') as f:
        bib_lines = f.readlines()
    with codecs.open(argv[1], 'r', 'utf-8') as f:
        new_lines = f.readlines()
    out = merge(bib_lines, new_lines)
    with codecs.open(argv[2], 'w', 'utf-8') as f:
        for rec in out:
            f.write('%s\n' % rec)
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
