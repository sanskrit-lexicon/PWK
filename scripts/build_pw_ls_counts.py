#!/usr/bin/env python3
"""PWK `<ls>` literary-source counts registry (H9048, epic E038, import map I3).

Port of the PWG / csl-observatory `pwg-ls-counts` practice (P3 in
docs/PWG_PRACTICES_IMPORT_MAP_2026-12-13.md): a dated counts table derived from
canonical inputs, every row carrying the input path and sha256 so staleness is
detectable, reproducible by one command, deterministic (no timestamps -- the
date lives in the filename and in the methodology doc).

THE DEFINITION, STATED ONCE.

pw.txt side (canonical input: ~/Documents/GitHub/csl-orig/v02/pw/pw.txt):

* an `<ls>` instance is an opening tag `<ls ...>`; the count is the number of
  opening tags. Two of them sit inside a CORRECTIONS annotation of the shape
  `<ls>BHĀG. P. {{<ls>BHĀG. P. 4,26,27</ls>->...}}`, so tag count and
  non-greedy `<ls ...>...</ls>` pair count differ by exactly those 2;
* the composed text of an element is its `n="..."` attribute value plus one
  space plus its body, outer whitespace stripped -- the same composition PWG's
  lsextract_all.py (ported as csl-observatory scripts/pwg_ls_counts.py) uses,
  so `<ls n="MBH.">2,744</ls>` counts as the string `MBH. 2,744`;
* `lines` counts newlines (wc -l semantics); `lnum_records` counts `<L>N`
  record markers.

sortedcrefs.txt side (canonical input, the 2016 gospel list):
`ls@key1@key2@Lnumber@occurrence` records produced by
pw_ls/pw_dhaval/abbrvwork/abbrv.py from the 2016 pw.xml -- field 1 is the
cleaned `<ls>` source abbreviation (clean_proper.py rules), field 4 the
`<L>` record number, field 5 the 2016 occurrence count (NOT recomputed here).

Overlap (both inputs): a gospel source is PRESENT in today's pw.txt when the
comparison key of its source string is a prefix of (or equal to) the
comparison key of some distinct composed `<ls>` text; otherwise ABSENT. The
comparison key folds both encodings to a casefolded ASCII skeleton:

1. AS digraphs in the gospel strings decode to their base letters per the
   PW-specialized transcoder table
   pw_ls/pw_dhaval/abbrvwork/transcoder/as_roman.xml (A7=a^, C2=c/cedilla,
   K4=k-acute, N2=n-dot-below, ...; only the 14 digraph families attested in
   sortedcrefs.txt are mapped, and as_roman.xml's "believed NOT to be AS
   codes" exceptions -- S2, A2, ... -- stay literal);
2. ONE cross-family normalization: Böhtlingk-era c/cedilla (AS C2) is the
   phoneme today's pw.txt writes S/acute (evidence in the 2016 sibling list
   itself: C2A7N5KH = "Ca~nkh" vs today's `ŚĀṄKH.`), so c/cedilla folds to
   s. The other 2016 quirks (K4 k-acute, G4 g-acute mapping to today's plain
   J/C/N in PREMAC./JAIM./VIṄÑĀNEŚVARA.) are left un-mapped ON PURPOSE: they
   are per-string 2016 data quirks, and the overlap row is supposed to flag
   them as stale;
3. both sides then NFC->NFD, drop combining marks, map superscript two/one
   to 2/1, casefold, drop ALL intra-string whitespace (the two eras space
   differently after periods and commas: 2016 `BHA7G.ed.Bomb` vs today
   `BHĀG. ed. BOMB.`), and (AS side) the clean_proper.py `^2` spelling of
   superscript two to `2`.

The sortedcrefsiast.txt sibling (2016 IAST of field 1) is read only as a
cross-check: fold(source) must equal fold(iast) for every entry, which
validates the AS digraph table against the pipeline's own transcoding.

Run:
    python3 scripts/build_pw_ls_counts.py            # rebuild docs/pw_ls_counts_2026-12-15.tsv
    python3 scripts/build_pw_ls_counts.py --check    # recompute, compare, exit 1 on drift

Stdlib only. Reads the three inputs named above; writes the table atomically
(temp file + os.replace). All rows sorted lexicographically by metric.
"""

import argparse
import hashlib
import os
import re
import sys
import unicodedata
from bisect import bisect_left
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parents[1]

DEFAULT_PW_TXT = Path.home() / "Documents/GitHub/csl-orig/v02/pw/pw.txt"
DEFAULT_SORTEDCREFS = ROOT / "pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefs.txt"
DEFAULT_SORTEDCREFSIAST = ROOT / "pw_ls/pw_dhaval/abbrvwork/abbrvoutput/sortedcrefsiast.txt"
DEFAULT_OUT = ROOT / "docs/pw_ls_counts_2026-12-15.tsv"

LS_OPEN_RE = re.compile(r"<ls\b[^>]*>")
LS_BODY_RE = re.compile(r"<ls\b([^>]*)>(.*?)</ls>", re.S)
LS_NESTED_RE = re.compile(r"<ls\b[^>]*>[^<]*<ls\b")  # <ls> opened inside another <ls> body
N_ATTR_RE = re.compile(r' +n="(.*?)"')
LNUM_RE = re.compile(r"<L>(\d+)<")

# AS digraph -> folded ASCII base, for the 14 digraph families attested in
# sortedcrefs.txt field 1. The middle column (2016 European target, from
# transcoder/as_roman.xml) is provenance, kept here so the fold is auditable.
AS_DIGRAPHS = [
    # (AS, 2016-European per as_roman.xml, folded base)
    ("A7", "Â", "A"), ("a7", "â", "a"),
    ("I7", "Î", "I"), ("i7", "î", "i"),
    ("U7", "Û", "U"), ("u7", "û", "u"),
    ("C2", "Ç", "S"), ("c2", "ç", "s"),  # ç = today's Ś (see docstring step 2)
    ("K4", "Ḱ", "K"), ("k4", "ḱ", "k"),
    ("G4", "Ǵ", "G"), ("g4", "ǵ", "g"),
    ("N2", "Ṇ", "N"), ("n2", "ṇ", "n"),
    ("N4", "Ń", "N"), ("n4", "ń", "n"),
    ("N5", "Ñ", "N"), ("n5", "ñ", "n"),
    ("T2", "Ṭ", "T"), ("t2", "ṭ", "t"),
    ("D2", "Ḍ", "D"), ("d2", "ḍ", "d"),
    ("R2", "Ṛ", "R"), ("r2", "ṛ", "r"),
    ("M5", "M\u0304", "M"), ("m5", "m\u0304", "m"),
]


WS_RE = re.compile(r"\s+")


def fold_key(s):
    """European/UTF-8 string -> casefolded ASCII skeleton (docstring step 3)."""
    s = s.strip()
    s = s.replace("ç", "ś").replace("Ç", "Ś")  # Böhtlingk ç = today's Ś
    s = unicodedata.normalize("NFD", s)
    s = "".join(c for c in s if not unicodedata.combining(c))
    s = s.replace("²", "2").replace("¹", "1")
    s = WS_RE.sub("", s)  # 2016 and 2026 space differently; spacing is not signal
    return s.casefold()


def fold_as(s):
    """AS-ASCII gospel string -> the same skeleton (docstring steps 1-3)."""
    s = s.strip()
    for digraph, _euro, base in AS_DIGRAPHS:
        s = s.replace(digraph, base)
    s = s.replace("^2", "2")  # clean_proper.py spelled ² as ^2
    return fold_key(s)


def sha256_of(path):
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def display_path(path):
    """Repo-relative for in-repo files, ~-form under home, else absolute."""
    path = Path(path)
    try:
        rel = path.resolve().relative_to(ROOT)
        return str(rel)
    except ValueError:
        pass
    home = Path.home()
    try:
        return "~/" + str(path.resolve().relative_to(home))
    except ValueError:
        return str(path)


def has_prefix(sorted_keys, key):
    """True iff some string in sorted_keys starts with `key` (bisect probe)."""
    i = bisect_left(sorted_keys, key)
    return i < len(sorted_keys) and sorted_keys[i].startswith(key)


def load_sortedcrefs(path):
    """-> [(source, lnum)] for every non-empty record line."""
    out = []
    for line in path.read_text(encoding="utf-8").splitlines():
        line = line.strip()
        if not line:
            continue
        parts = line.split("@")
        if len(parts) < 5:
            raise ValueError(f"{path}: record with <5 fields: {line[:60]!r}")
        out.append((parts[0], parts[3]))
    return out


def compute(pw_txt, sortedcrefs, sortedcrefsiast):
    """-> (rows, stdout summary lines). rows: (metric, value, inputs, sha256s)."""
    pw_bytes = pw_txt.stat().st_size
    pw_sha = sha256_of(pw_txt)
    sc_sha = sha256_of(sortedcrefs)
    si_sha = sha256_of(sortedcrefsiast)

    l_pw = display_path(pw_txt)
    l_sc = display_path(sortedcrefs)
    l_si = display_path(sortedcrefsiast)
    both_pw_sc = f"{l_pw}; {l_sc}"

    text = pw_txt.read_text(encoding="utf-8")

    bodies = LS_BODY_RE.findall(text)  # (attrs, body), non-greedy
    composed = []
    for attrs, body in bodies:
        m = N_ATTR_RE.search(attrs)
        composed.append(((m.group(1) + " " + body) if m else body).strip())
    body_keys = sorted({fold_key(t) for t in composed})
    lnums = set(LNUM_RE.findall(text))

    sc = load_sortedcrefs(sortedcrefs)
    sources = [src for src, _ in sc]
    src_keys = [fold_as(src) for src in sources]
    distinct_src_keys = sorted(set(src_keys))

    si_pairs = []
    for line in sortedcrefsiast.read_text(encoding="utf-8").splitlines():
        parts = line.split("@")
        if len(parts) >= 6:
            si_pairs.append((parts[0], parts[1]))
    xok = sum(1 for iast, as_ in si_pairs if fold_as(as_) == fold_key(iast))

    present_keys = [k for k in distinct_src_keys if has_prefix(body_keys, k)]
    exact_keys = [k for k in distinct_src_keys if k in set(body_keys)]
    entries_present = sum(1 for k in src_keys if has_prefix(body_keys, k))
    missing_lnums = [n for _, n in sc if n not in lnums]

    rows = [
        # (metric, value, inputs label, sha256 label) -- sorted at write time
        ("lnum.entries_total", len(sc), l_sc, sc_sha),
        ("lnum.missing_in_pw_txt", len(missing_lnums), both_pw_sc, f"{pw_sha}; {sc_sha}"),
        ("overlap.entries_total", len(sc), l_sc, sc_sha),
        ("overlap.entries_whose_key_present", entries_present, both_pw_sc, f"{pw_sha}; {sc_sha}"),
        ("overlap.source_keys", len(distinct_src_keys), l_sc, sc_sha),
        ("overlap.present_exact", len(exact_keys), both_pw_sc, f"{pw_sha}; {sc_sha}"),
        ("overlap.present_prefix", len(present_keys), both_pw_sc, f"{pw_sha}; {sc_sha}"),
        ("overlap.absent_prefix", len(distinct_src_keys) - len(present_keys), both_pw_sc, f"{pw_sha}; {sc_sha}"),
        ("pw_txt.bytes", pw_bytes, l_pw, pw_sha),
        ("pw_txt.lines", text.count("\n"), l_pw, pw_sha),
        ("pw_txt.lnum_records", len(lnums), l_pw, pw_sha),
        ("pw_txt.ls_distinct_keys", len(body_keys), l_pw, pw_sha),
        ("pw_txt.ls_distinct_texts", len(set(composed)), l_pw, pw_sha),
        ("pw_txt.ls_open_tags", len(LS_OPEN_RE.findall(text)), l_pw, pw_sha),
        ("pw_txt.ls_pairs", len(bodies), l_pw, pw_sha),
        ("pw_txt.ls_bodies_with_markup", sum(1 for _, b in bodies if "<" in b), l_pw, pw_sha),
        ("pw_txt.ls_nested_open_tags", len(LS_NESTED_RE.findall(text)), l_pw, pw_sha),
        ("pw_txt.ls_with_n_attr", sum(1 for a, _ in bodies if N_ATTR_RE.search(a)), l_pw, pw_sha),
        ("sortedcrefs.entries", len(sc), l_sc, sc_sha),
        ("sortedcrefs.distinct_sources", len(set(sources)), l_sc, sc_sha),
        ("sortedcrefs.distinct_keys", len(distinct_src_keys), l_sc, sc_sha),
        ("sortedcrefsiast.entries", len(si_pairs), l_si, si_sha),
        ("sortedcrefsiast.distinct_iast_sources", len({i for i, _ in si_pairs}), l_si, si_sha),
        ("sortedcrefsiast.fold_crosscheck_ok", xok, f"{l_si}; {l_sc}", f"{si_sha}; {sc_sha}"),
        ("sortedcrefsiast.fold_crosscheck_bad", len(si_pairs) - xok, f"{l_si}; {l_sc}", f"{si_sha}; {sc_sha}"),
    ]

    summary = [
        f"pw.txt: {pw_bytes} bytes, {text.count(chr(10))} lines, "
        f"{len(LS_OPEN_RE.findall(text))} ls opening tags, {len(set(composed))} distinct ls texts",
        f"sortedcrefs.txt: {len(sc)} entries, {len(set(sources))} distinct sources",
        f"overlap: {len(present_keys)}/{len(distinct_src_keys)} source keys present "
        f"({len(exact_keys)} exact), {len(distinct_src_keys) - len(present_keys)} absent; "
        f"entries whose key present: {entries_present}/{len(sc)}",
        f"L-number check: {len(missing_lnums)} of {len(sc)} gospel records missing from pw.txt",
        f"iast cross-check: {xok}/{len(si_pairs)} fold(source)==fold(iast)",
    ]
    bad = [(as_, iast) for iast, as_ in si_pairs if fold_as(as_) != fold_key(iast)]
    for as_, iast in bad[:5]:
        summary.append(f"  crosscheck miss: {as_!r} vs {iast!r}")
    return rows, summary


def render(rows):
    lines = ["metric\tvalue\tinputs\tsha256"]
    for metric, value, inputs, shas in sorted(rows):
        lines.append(f"{metric}\t{value}\t{inputs}\t{shas}")
    return "\n".join(lines) + "\n"


def main():
    ap = argparse.ArgumentParser(description="Build the PWK pw-ls-counts registry table.")
    ap.add_argument("--pw-txt", type=Path, default=DEFAULT_PW_TXT)
    ap.add_argument("--sortedcrefs", type=Path, default=DEFAULT_SORTEDCREFS)
    ap.add_argument("--sortedcrefsiast", type=Path, default=DEFAULT_SORTEDCREFSIAST)
    ap.add_argument("--out", type=Path, default=DEFAULT_OUT)
    ap.add_argument("--check", action="store_true",
                    help="recompute and compare against the existing table; no write")
    args = ap.parse_args()

    for p in (args.pw_txt, args.sortedcrefs, args.sortedcrefsiast):
        if not p.is_file():
            print(f"ERROR: missing input {p}", file=sys.stderr)
            return 2

    rows, summary = compute(args.pw_txt, args.sortedcrefs, args.sortedcrefsiast)
    table = render(rows)
    for line in summary:
        print(line)

    if args.check:
        if not args.out.is_file():
            print(f"CHECK FAIL: no existing table at {args.out}", file=sys.stderr)
            return 1
        current = args.out.read_text(encoding="utf-8")
        if current == table:
            print(f"CHECK PASS: {display_path(args.out)} byte-identical on recompute")
            return 0
        print(f"CHECK FAIL: {display_path(args.out)} diverges from recompute", file=sys.stderr)
        old = current.splitlines()
        new = table.splitlines()
        for i, (a, b) in enumerate(zip(old, new)):
            if a != b:
                print(f"  line {i + 1}:\n    committed: {a[:160]}\n    recomputed: {b[:160]}",
                      file=sys.stderr)
        return 1

    args.out.parent.mkdir(parents=True, exist_ok=True)
    tmp = args.out.with_suffix(args.out.suffix + ".tmp")
    tmp.write_text(table, encoding="utf-8", newline="")
    os.replace(tmp, args.out)
    print(f"wrote {display_path(args.out)} ({len(rows)} rows, sorted)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
