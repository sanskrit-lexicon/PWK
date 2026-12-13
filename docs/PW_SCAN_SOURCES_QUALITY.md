_Created: 13-12-2026 · Last updated: 13-12-2026_

# PW front-matter scan sources — quality comparison

**Purpose.** PWK front matter is digitized for volume 1 only (`prefaces/`, 5 pages). For volumes 2–7 there is no Cologne scan, so the enrichment programme (R4 in [`PWG_PWK_PREFACE_COMPARISON.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/docs/PWG_PWK_PREFACE_COMPARISON.md)) needs an external source. This note inventories the available scans and measures which one is best to OCR.

## 1. Sources found

| Source | Coverage | Native image format |
|---|---|---|
| [Cologne csldoc `pwpref`](https://sanskrit-lexicon.uni-koeln.de/scans/csldev/csldoc/build/dictionaries/prefaces/pwpref.html) | **vol. 1 front matter only** (5 pages: title, *Vorwort*, 3 abbreviation pages) | PNG, 1-bit, ~3000×4300–4600 px, **400 dpi** |
| [IA `sanskritwrterb01bhuoft`](https://archive.org/details/sanskritwrterb01bhuoft) | vols. **1–4** (1204 images) | JPEG/JP2, ~2436×3418 px, **300 ppi** metadata, 8-bit |
| [IA `sanskritwrterb05bhuoft`](https://archive.org/details/sanskritwrterb05bhuoft) | vols. **5–7** (984 images) | same scanner family, 300 ppi, 8-bit |
| [IA `bub_gb_cxEPAQAAMAAJ`](https://archive.org/details/bub_gb_cxEPAQAAMAAJ) (Google) | **vol. 1** (627 images) | JPEG/JP2, 2500×3328–3478 px, 8-bit grayscale |
| [IA `B-001-004-550-ALL`](https://archive.org/details/B-001-004-550-ALL) (patron upload, DLI) | **Theil 1** (304 pages) | image PDF, rendered 3010×4301 px, **400 dpi**, near-bitonal |
| [Michaël Meyer, `pw/scans`](https://michaelmeyer.fr/sanskrit/pw/scans/1/2) | **dictionary body only** — no front matter at `/scans/1/*` | PNG, 3304×4673 px, 400 dpi, 8-bit |
| HathiTrust | no full-view copy surfaced in search | — |

Our own Zenodo record ([10.5281/zenodo.22170448](https://doi.org/10.5281/zenodo.22170448)) packages the existing Cologne-derived data; it is not an independent scan.

## 2. Method

One page is common to every source: **`pwpref02`** (*Vorwort*, vol. 1). It was fetched from each source, OCRed with the same engine, and scored against the committed gold transcription [`prefaces/pwpref02.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md):

- engine: Tesseract 5.5.3, `-l deu --psm 3` (the same engine and options for every source);
- normalization: lowercase, every non-letter replaced by a space, then word tokens;
- WER proxy: edit operations from `difflib` opcodes (substitution + insertion + deletion) divided by the 590 gold words;
- IA pages via IIIF, e.g. `https://iiif.archive.org/iiif/sanskritwrterb01bhuoft$7/full/max/0/default.jpg` (1-based page; `$7` is the *Vorwort*).

This is an OCR-engine proxy for scan quality, not a vision-model evaluation. The image statistics (entropy of the grayscale histogram) are independent of the OCR engine.

## 3. Results

| Source | Grayscale entropy (bits) | WER / word ratio |
|---|---:|---:|
| IA uoft, grayscale + background division | 6.42 | **10.3 % / 0.919** |
| IA uoft, grayscale only | 6.42 | 11.5 % / 0.908 |
| IA Google, native | 3.14 | 13.1 % / 0.896 |
| IA DLI, 400 dpi render | 0.75 | 16.4 % / 0.880 |
| Cologne, 1-bit native | 0.33 | 17.3 % / 0.878 |
| IA uoft, **raw RGB JPEG** | 6.42 | 44.1 % / 0.707 |
| IA uoft, fixed-threshold binarized | — | 76.9 % / 0.364 |

Reading the table:

- **The IA uoft scan carries by far the most information** (6.42 bits vs 3.14 Google, 0.75 DLI, 0.33 Cologne) and wins on OCR accuracy.
- **Grayscale conversion is mandatory, not optional.** The uoft pages are stored as RGB with a dark background; OCRing the raw JPEG scores 44.1 %, converting to 8-bit grayscale scores 11.5 %, and dividing by a blurred background reaches 10.3 %. Upscaling to 400 dpi changes nothing (same 11.5 %) — the information is at 300 ppi.
- **Do not binarize the grayscale scan with a fixed threshold** (76.9 %). The Cologne-style bitonal look is a loss, not a target.
- Google's grayscale volume-1 scan is a solid second (13.1 %). The DLI PDF (400 ppi but effectively bitonal) and the Cologne bitonal PNGs are statistically close (16–17 %).
- Michaël Meyer's scans are excluded from the ranking: they start at dictionary page 1 and contain no front matter.

## 4. Recommendation

1. **For volumes 2–7 front matter (R4): use the IA uoft items** (`sanskritwrterb01bhuoft` for 1–4, `sanskritwrterb05bhuoft` for 5–7) — they are the only source that even carries all seven volumes. Fetch pages via IIIF, convert to grayscale, and background-normalize before OCR.
2. **For volume 1:** the IA uoft copy also measures best, but the Cologne-derived edition already exists, is citable and has been quality-probed; there is no reason to re-author it from another scan unless a page-boundary gap is suspected. If a re-OCR is ever done, use IA uoft with the preprocessing above.
3. Do not use the Google or DLI copies for a new pass while the uoft items are reachable; they add no coverage and measure worse.

## 5. Limits

- One page (*Vorwort*) is sampled; abbreviation pages are denser and may rank differently, though the entropy gap is large enough that the ordering is unlikely to reverse.
- Tesseract is a proxy. A vision model may extract more from the 1-bit Cologne pages than Tesseract does; the production preface-OCR path is vision-based.
- The IA items are bound multi-volume objects: locating each volume's front matter inside them is a page-range step that has not been done here.
- WER is measured against a gold file that itself had one page-boundary omission (fixed in PWK PR #140); the gold is the best available witness, not a perfect one.

_Dr. Mārcis Gasūns_
