#!/usr/bin/env python3
# coding=utf-8 -*-
"""ebend_classify.py — the denominator of ``ebend.`` in PW (``pw.txt``).

Uprava handoff H9092, move M3 of
``docs/ABBREV_IMPROVEMENT_PLAN_2026-12-16.md`` (17-12-2026).

It refutes the premise of an "unmarked ~466" population: raw ``ebend\\.`` minus
``<ab>ebend.</ab>`` is not a set of unmarked abbreviations. Every occurrence of
the regular expression ``ebend\\.`` is put into exactly one class:

  ab        ``<ab>ebend.</ab>``                          tagged, tooltip fires
  ls_bare   ``<ls>ebend.</ls>``                          tagged, as a literary source
  ls_locus  ``<ls>ebend. 23</ls>`` (also with ``n="..."``)  same tag type, with a locus
  untagged  outside every ``<ab>`` / ``<ls>`` element     the exact active bad pattern
  word      substring of a German word form              probe artefact, not an abbreviation
  other     inside another element                       must stay 0

usage: python ebend_classify.py [PW_TXT] [--json OUT.json] [--list]
PW_TXT defaults to the environment variable PW_SOURCE.
exit 0 when the classes sum to the raw count (and ``other`` is empty), else 1.

Python >= 3.9, standard library only. Read only: the source text is never written.
"""
import argparse
import bisect
import hashlib
import json
import os
import re
import sys

RAW_RE = re.compile(r'ebend\.')
LS_RE = re.compile(r'<ls\b[^>]*>([^<]*)</ls>')
AB_RE = re.compile(r'<ab\b[^>]*>([^<]*)</ab>')
CLASSES = ('ab', 'ls_bare', 'ls_locus', 'untagged', 'word', 'other')
LABELS = {
    'ab': 'tagged <ab>ebend.</ab> (tooltip fires)',
    'ls_bare': '<ls>ebend.</ls>',
    'ls_locus': '<ls>ebend. ...</ls> with a locus',
    'untagged': 'untagged outside any <ls>/<ab>',
    'word': 'substring of a German word form (artefact)',
    'other': 'inside another element',
}


def classify(text):
    """-> ({class: [1-based line numbers]}, problems)."""
    starts = [0] + [m.end() for m in re.finditer('\n', text)]
    covered = {}     # match start -> class, for occurrences inside <ab>/<ls>
    problems = []
    for rx, is_ls in ((LS_RE, True), (AB_RE, False)):
        for m in rx.finditer(text):
            inner = m.group(1)
            if not RAW_RE.search(inner):
                continue
            stripped = inner.strip()
            if is_ls:
                if re.fullmatch(r'ebend\.', stripped):
                    cls = 'ls_bare'
                elif re.match(r'^ebend\.\s+\S', stripped):
                    cls = 'ls_locus'
                else:
                    cls = 'other'
            else:
                cls = 'ab' if re.fullmatch(r'ebend\.', stripped) else 'other'
            for r in RAW_RE.finditer(inner):
                pos = m.start(1) + r.start()
                covered[pos] = cls
                if cls == 'other':
                    problems.append('line %d: ebend. inside a longer element: %r'
                                    % (bisect.bisect_right(starts, m.start()), m.group(0)[:80]))
    out = dict((c, []) for c in CLASSES)
    for m in RAW_RE.finditer(text):
        pos = m.start()
        if pos in covered:
            cls = covered[pos]
        else:
            before = text[pos - 1] if pos else ' '
            cls = 'word' if (before.isalpha() and before.isascii()) else 'untagged'
        out[cls].append(bisect.bisect_right(starts, pos))
    return out, problems


def main(argv=None):
    ap = argparse.ArgumentParser(prog='ebend_classify.py',
                                 description=__doc__.split('\n\n')[0])
    ap.add_argument('source', nargs='?', default=os.environ.get('PW_SOURCE'))
    ap.add_argument('--json', default=None)
    ap.add_argument('--list', action='store_true',
                    help='print every line number of the untagged / word classes')
    args = ap.parse_args(argv)
    if not args.source:
        ap.error('source text not given (positional argument or PW_SOURCE)')
    with open(args.source, 'rb') as f:
        raw = f.read()
    text = raw.decode('utf-8')
    lines = text.count('\n') + (0 if text.endswith('\n') else 1)
    sha = hashlib.sha256(raw).hexdigest()
    res, problems = classify(text)
    raw_n = len(RAW_RE.findall(text))
    total = sum(len(v) for v in res.values())
    print('source %s' % os.path.abspath(args.source))
    print('  sha256 %s  lines %d  bytes %d' % (sha, lines, len(raw)))
    print('raw ebend\\. = %d ; classified = %d ; delta raw - <ab> = %d'
          % (raw_n, total, raw_n - len(res['ab'])))
    for c in CLASSES:
        print('  %-9s %4d   %s' % (c, len(res[c]), LABELS[c]))
    for p in problems:
        print('  PROBLEM %s' % p)
    if args.list:
        for c in ('untagged', 'word'):
            for n in res[c]:
                line = text.split('\n')[n - 1]
                i = line.find('ebend.')
                print('  %s line %d: ...%s...' % (c, n, line[max(0, i - 40):i + 30]))
    ok = (total == raw_n) and not problems and len(res['other']) == 0
    print('DENOMINATOR %s' % ('PASS — classes sum to the raw count' if ok else 'FAIL'))
    if args.json:
        data = {
            'tool': 'ebend_classify.py', 'source': os.path.abspath(args.source),
            'sha256': sha, 'lines': lines, 'bytes': len(raw),
            'raw': raw_n, 'delta_raw_minus_ab': raw_n - len(res['ab']),
            'counts': dict((c, len(res[c])) for c in CLASSES),
            'untagged_lines': res['untagged'], 'word_lines': res['word'],
            'problems': problems,
        }
        with open(args.json, 'w', encoding='utf-8', newline='\n') as f:
            f.write(json.dumps(data, ensure_ascii=False, indent=1, sort_keys=True) + '\n')
        print('json written: %s' % args.json)
    return 0 if ok else 1


if __name__ == '__main__':
    try:
        sys.stdout.reconfigure(encoding='utf-8')
    except (AttributeError, ValueError):
        pass
    sys.exit(main())
