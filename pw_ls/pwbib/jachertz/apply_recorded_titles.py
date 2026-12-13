#!/usr/bin/env python3
# coding=utf-8
"""Apply recorded Jachertz titles to pwbib_new.txt (GTD ZGL, 13-12-2026).

Reads recorded_titles_2026-12-13.tsv (token, abbrv, tier, title) and
appends ` — TITLE` to the matching pwbib_new data line (first token).
Idempotent: lines already carrying a ` — ` suffix are left untouched.
Regenerate mergebibnew.txt afterwards with mergebibnew_py3.py.
"""
import codecs
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
DEFAULT_TITLES = os.path.join(HERE, 'recorded_titles_2026-12-13.tsv')
DEFAULT_TARGET = os.path.join(HERE, '..', 'pwbib_new.txt')
TITLE_SEP = ' \u2014 '


def read_titles(path):
    titles = {}
    with codecs.open(path, 'r', 'utf-8') as f:
        header = f.readline().rstrip('\r\n').split('\t')
        i_tok = header.index('token')
        i_title = header.index('title')
        for line in f:
            fields = line.rstrip('\r\n').split('\t')
            if len(fields) > max(i_tok, i_title):
                titles[fields[i_tok].strip()] = fields[i_title].strip()
    return titles


def apply_titles(lines, titles):
    """Return (new_lines, applied, already, missing)."""
    out = []
    applied = already = 0
    seen = set()
    for line in lines:
        stripped = line.rstrip('\r\n')
        if not stripped.startswith(';') and stripped.strip():
            token = stripped.split(None, 1)[0]
            if token in titles:
                seen.add(token)
                if TITLE_SEP in stripped:
                    already += 1
                else:
                    line = stripped + TITLE_SEP + titles[token] + '\n'
                    applied += 1
        out.append(line)
    missing = sorted(set(titles) - seen)
    return out, applied, already, missing


def main(argv=None):
    argv = sys.argv[1:] if argv is None else argv
    titles_path = argv[0] if len(argv) > 0 else DEFAULT_TITLES
    target = argv[1] if len(argv) > 1 else DEFAULT_TARGET
    titles = read_titles(titles_path)
    with codecs.open(target, 'r', 'utf-8') as f:
        lines = f.readlines()
    new_lines, applied, already, missing = apply_titles(lines, titles)
    if missing:
        print('tokens not found in target:', missing, file=sys.stderr)
        return 1
    with codecs.open(target, 'w', 'utf-8') as f:
        f.writelines(new_lines)
    print('applied %d titles, %d already present (target %s)'
          % (applied, already, target))
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
