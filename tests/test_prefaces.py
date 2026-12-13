"""Smoke tests - prefaces/ front-matter export.

Port of the `prefaces/build_combined.py` tests from PWG's smoke suite (H5799,
`tests/test_prefaces.py`). PWG's version locks a 27-page PAGES table across
7 volumes; PWK has 5 pages, all from volume 1, and its builder is data-driven
(it globs `pwprefNN.*` and reads each page's YAML), so this port locks the data
contract instead of a table:

- every page ships in DE / EN / RU and carries the YAML keys the builder reads;
- the committed combined editions carry every page, the TOC and scan sources;
- the committed combined editions are exactly what the builder produces.

The last check is a deliberate deviation from PWG, which refuses byte-identity
because its per-page sources evolve between builds. Here the combined files are
generated artifacts; a stale one is silent drift, and that is exactly the
defect this port found (a header pass prepended `_Created…_` before the YAML,
so the builder stopped seeing it). If a per-page file is edited, regenerate the
combined editions in the same commit.

Read-only with respect to the tree: the build runs in `tmp_path`.
"""
import re
import shutil
import subprocess
import sys

from conftest import REPO

PREFACES = REPO / "prefaces"
NN_RE = re.compile(r"^pwpref(\d\d)\.md$")
SUFFIXES = {"de": ".md", "en": ".en.md", "ru": ".ru.md"}
COMBINED = {lang: f"pwpref_all{suffix}" for lang, suffix in
            {"de": ".de.md", "en": ".en.md", "ru": ".ru.md"}.items()}
PAGE_WORD = {"de": "Page", "en": "Page", "ru": "Страница"}
SOURCE_NOTE = {"de": "Source:", "en": "Source (scan):", "ru": "Источник (скан):"}
YAML_KEYS = ("source_scan", "source_page", "volume", "source_url")


def _page_numbers():
    pages = {}
    for path in sorted(PREFACES.glob("pwpref??.md")):
        match = NN_RE.match(path.name)
        assert match, f"unexpected file {path.name}"
        pages[match.group(1)] = path
    return pages


def _yaml_meta(path):
    """Read the page's YAML block (it may follow a dated header line)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next((i for i, line in enumerate(lines[:10]) if line.strip() == "---"), None)
    assert start is not None, f"{path.name}: no YAML header in the first 10 lines"
    meta = {}
    for line in lines[start + 1:]:
        if line.strip() == "---":
            return meta
        match = re.match(r"([A-Za-z_]+):\s*(.*)$", line)
        if match:
            meta[match.group(1)] = match.group(2).strip()
    raise AssertionError(f"{path.name}: unterminated YAML header")


def test_per_page_files_complete_and_self_describing():
    pages = _page_numbers()
    assert len(pages) == 5, f"expected 5 vol.-1 pages, found {len(pages)}"
    for nn, de_path in pages.items():
        base = _yaml_meta(de_path)
        for key in YAML_KEYS:
            assert base.get(key), f"pwpref{nn}.md: missing YAML key {key}"
        assert base["volume"] == "1", f"pwpref{nn}.md: volume {base['volume']!r}"
        assert (PREFACES / "scans" / base["source_scan"]).is_file(), \
            f"pwpref{nn}.md: scan {base['source_scan']} not mirrored"
        for lang, suffix in SUFFIXES.items():
            path = PREFACES / f"pwpref{nn}{suffix}"
            assert path.stat().st_size > 0, f"{path.name} missing or empty"
            meta = _yaml_meta(path)
            assert meta.get("source_page") == base["source_page"], \
                f"{path.name}: source_page differs from the DE page"
            if lang != "de":
                assert meta.get("language") == lang, f"{path.name}: bad language"
                assert meta.get("translation_of") == f"pwpref{nn}.md", \
                    f"{path.name}: bad translation_of"


def test_combined_outputs_cover_all_pages():
    pages = _page_numbers()
    for lang, suffix in SUFFIXES.items():
        text = (PREFACES / COMBINED[lang]).read_text(encoding="utf-8")
        assert re.search(r"(?m)^# ", text), f"{lang}: missing H1 title"
        for nn, de_path in pages.items():
            meta = _yaml_meta(de_path)
            heading = (f"## {PAGE_WORD[lang]} {nn} — {meta['source_page']} "
                       f"(vol. {meta['volume']})")
            assert heading in text, f"{lang}: missing section {heading!r}"


def test_combined_outputs_have_toc_and_sources():
    for lang, suffix in SUFFIXES.items():
        text = (PREFACES / COMBINED[lang]).read_text(encoding="utf-8")
        assert "## Contents" in text, f"{lang}: no TOC"
        assert SOURCE_NOTE[lang] in text, f"{lang}: no scan-source notes"
        toc = text.split("## Contents", 1)[1].split("\n---", 1)[0]
        assert toc.count("- [") == 5, f"{lang}: TOC does not list all 5 pages"


def test_build_reproduces_committed_editions(tmp_path):
    for path in sorted(PREFACES.glob("*.md")):
        shutil.copy2(path, tmp_path / path.name)
    shutil.copy2(PREFACES / "build_combined.py", tmp_path / "build_combined.py")
    proc = subprocess.run(
        [sys.executable, "build_combined.py"],
        cwd=tmp_path, capture_output=True, text=True,
    )
    assert proc.returncode == 0, proc.stderr
    for name in COMBINED.values():
        assert (tmp_path / name).read_text(encoding="utf-8") == \
            (PREFACES / name).read_text(encoding="utf-8"), \
            f"{name} is stale - run `python build_combined.py` in prefaces/"
