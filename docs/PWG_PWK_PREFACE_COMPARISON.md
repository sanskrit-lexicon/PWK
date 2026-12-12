_Created: 12-12-2026 · Last updated: 12-12-2026_

# PWG ↔ PWK preface comparison

**Purpose.** Both Petersburg dictionaries state, in their own front matter, what
each is for and how the two relate. This document collects those statements,
with page-level sources, and turns them into constraints for the PWK
enrichment work. The question it answers is not "what can we copy from PWG?"
but "what did the authors themselves authorise us to copy, and where?"

## 1. What we have

| Work | Volumes | Front matter OCR'd | Location | Languages |
|---|---|---|---|---|
| PWG — *Sanskrit-Wörterbuch*, 1855–1875 | 7 | 27 pages | [`PWG/prefaces/`](https://github.com/sanskrit-lexicon/PWG/tree/main/prefaces) | German + EN + RU per page |
| PWK — *Sanskrit-Wörterbuch in kürzerer Fassung*, 1879–1889 | 1 of 7 | 5 pages | [`PWK/prefaces/`](https://github.com/sanskrit-lexicon/PWK/tree/main/prefaces) | German + EN + RU per page |

PWG's 27 pages cover all seven volumes: vol. 1 (title, foreword in four parts,
*Vorwort*, five abbreviation pages), vol. 2 (title, corrections to vol. 1,
corrections to vol. 2, *Vorwort*, new abbreviations), vol. 3 (title, foreword,
new abbreviations), vol. 4 (title, foreword), vol. 5 (title, *Vorwort* in two
parts), vol. 6 (title), vol. 7 (title, *Vorwort*). PWK has only vol. 1: title,
*Vorwort*, and the abbreviation list on three pages (304 keys, see
[`prefaces/README.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/README.md)).
PWK front matter for vols. 2–7 is not in our corpus (see R4, §8).

## 2. Both prefaces send the reader back to PWG

PWK's *Vorwort* (Jena, 1 May 1879) describes the shorter work as explicitly
dependent on the larger one:

> Das neue Wörterbuch sollte also nicht das ältere verdrängen, sondern in einem
> mehr oder weniger abhängigen Verhältniss von diesem auftreten. Es sollte
> verbessern, wo Etwas zu verbessern war, und hinzufügen, wo Etwas fehlte,
> dagegen aber durch Weglassung aller dort gegebenen Citate und Stellen stets
> daran mahnen, dass das grössere Wörterbuch die Hauptquelle bleiben müsse.
> — [pwpref02](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md)

*The new dictionary was not to displace the older one but to appear in a more
or less dependent relation to it. It was to improve where something needed
improving and add where something was missing, but by omitting all citations
and passages given there, always remind the user that the larger dictionary
must remain the main source.*

PWG's own *Vorwort* to vol. 5 makes the same point from the other side:

> Die genausten Belege sind bei einem ausführlichen Wörterbuch unerlässlich;
> solche Belege aber in ein Handwörterbuch überzutragen bringt keinen Nutzen.
> Wohl aber wäre eine allgemeine Angabe der Schriftgattungen, in welchen ein
> Wort in einer angegebenen Bedeutung gebraucht wird, am Platz.
> — [pwgpref23](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref23.md)

*The most exact evidence is indispensable in a full dictionary; but transferring
such evidence into a hand dictionary brings no benefit. A general indication of
the text genres in which a word is used in a given meaning would, however, be in
place.*

Two authors, writing independently (PWK's *Vorwort* is signed 1879; the PWG
vol. 5 *Vorwort* carries no printed date), assign the citation apparatus to PWG. This is the strongest available argument that PWK's 58.2%
citation-less entries are a design feature, not a digitization defect.

**Measured context** (12-12-2026, `<ls>` counts over `csl-orig/v02/pwg/pwg.txt`
and `csl-orig/v02/pw/pw.txt`): PWG has 122,731 entries, 94.8% with at least one
citation (6.53 per entry); PWK has 158,365 entries, 41.8% with a citation (0.62
per entry). PWK is the larger inventory and the thinner evidence base.

## 3. The one exception both prefaces allow

PWG does not ask for a citation-free hand dictionary in every case. It asks for
citations exactly where the hand dictionary departs from the large one:

> Im Interesse der Benutzer unseres Wörterbuches wünschten wir aber, dass der
> Verfasser eines Handwörterbuches alles Neue, was er giebt, und auch alles
> Alte, welches er anders auffasst, dadurch kennzeichnete, dass er in einem
> solchen Falle ausnahmsweise auch die Citate beifügte, geschähe dieses auch auf
> Kosten derer, für die sein Werk zunächst bestimmt ist.
> — [pwgpref24](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref24.md)

*In the interest of our dictionary's users, we would wish that the author of a
hand dictionary marked everything new that he gives, and also everything old
that he understands differently, by adding citations in that case as an
exception, even at the cost of those for whom his work is primarily intended.*

PWK's *Vorwort* describes its citation policy in the same terms: citations are
repeated only when they carry a new sense or a correction, or when a better
edition replaces the older one.

> Ein früher angeführtes Citat wird man in der Regel nur dann wiederholt finden,
> wenn es zu einer anderen Bedeutung des Wortes gestellt oder verbessert worden
> ist. Hier und da ist ein Citat nur ein scheinbar neues, insofern nur eine
> bessere Ausgabe oder ein mehr zugängliches Buch an die Stelle gesetzt wurde;
> in der Regel geschieht dieses aber nur dann, wenn Misstrauen zur abermaligen
> Prüfung einer Stelle Veranlassung gab.
> — [pwpref02](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md)

*As a rule, a previously cited passage will be repeated only when it has been
placed under another meaning of the word or corrected. Here and there a citation
is only apparently new, in that a better edition or a more accessible book has
been substituted; as a rule this happens only when distrust gave occasion to
re-examine a passage.*

**Consequence.** A repeated citation in PWK is a deliberate signal: either a
different sense or a corrected reading. It is therefore the inverse of a
backfill target: where PWK repeats a PWG citation, PWK is making a statement
about PWG that must be read, not overwritten. Conversely, an entry that is
merely shorter than its PWG counterpart is exactly what Böhtlingk intended and
should receive a pointer, not imported citations.

## 4. Abbreviations grow volume by volume

PWG's abbreviation apparatus is not one list but a series, one per volume, with
new lists printed whenever new works were taken in: vol. 1
([07](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref07.md)–[11](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref11.md)),
vol. 2 ([16](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref16.md)),
vol. 3 ([19](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref19.md)).
The vol. 3 foreword explains why: Schiefner contributed Buddhist manuscripts, and
the new sigla are listed under "Erklärung der im dritten Theile neu
hinzugekommenen Abkürzungen". PWK's list is likewise annotated: a bracketed
scholar's name after an entry marks who supplied the excerpts, and two bare
numbers refer to the second edition of Böhtlingk's *Chrestomathie*
([pwpref03](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref03.md)).

**Consequence.** Resolving a siglum is a function of (dictionary, volume), not
of the dictionary alone. A flat abbreviation table will silently map a v1 siglum
to a v5 edition. This is the same constraint the PWG
[abbreviations roadmap](https://github.com/sanskrit-lexicon/PWG/blob/main/docs/ROADMAP_abbreviations_2026-12-09.md)
records for the PWG side (W5/W7); the PWK side is the missing half.

## 5. Corrections are part of the evidence

PWG printed corrections with the following volumes, and the final volume's
*Vorwort* says the earlier ones are now superseded:

> alle früheren, den einzelnen Theilen beigefügten Verbesserungen von jetzt an
> entbehrlich sind
> — [pwgpref23](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref23.md)

*all earlier improvements appended to the individual parts are dispensable from
now on.*

The correction lists themselves are structured prose, e.g.
`S. 8, Art. अकरुणा lies: करुणा st. करुणा.` in
[pwgpref13](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref13.md)
(corrections to vol. 1) and
[pwgpref14](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref14.md)
(end of vol. 1 corrections + corrections to vol. 2).

**Consequence.** Any PWG citation imported into a PWK layer must be resolved
against PWG's *final corrected state*, not against the page where the article
was first printed. Importing a locus that PWG itself corrected is worse than
importing nothing.

PWG also warns that its corrections are not exhaustive: the vol. 5 editors say
they deliberately did not systematically rework newly available texts or
thoroughly revise long articles, in order not to delay completion
([pwgpref23](https://github.com/sanskrit-lexicon/PWG/blob/main/prefaces/pwgpref23.md)).
The corrected state is the best available state, not a complete one.

## 6. Other editorial rules worth carrying over

| Rule | PWK statement | Why it matters for enrichment |
|---|---|---|
| Accent only from accented texts | "Accentuirt sind nur diejenigen Wörter, die in accentuirten Texten vorkommen." ([pwpref02](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md)) | Never import PWG's accentuation; PWK's accents are a deliberate, text-bound subset. |
| Star = attested only by grammarians/lexicographers | "Ein Wort, eine Bedeutung, eine Construction oder ein Genus, die bis jetzt nur von Grammatikern oder Lexicographen aufgeführt werden, sind mit \* bezeichnet worden." ([pwpref02](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md)) | Do not "upgrade" a starred PWK word to unstarred because PWG cites it; check whether PWG's citation is itself a grammarian. |
| Missing evidence for new compounds | "Die mangelnden Belege für neu aufgenommene Composita findet man im grösseren Werke entweder unter dem ersten oder unter dem zweiten Worte." ([pwpref02](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/pwpref02.md)) | Böhtlingk expects the reader to consult PWG; a pointer from the compound to both possible PWG headwords is the faithful implementation. |

## 7. Consequences for the enrichment plan

Each gate is stated so it can be checked, not just believed.

| Gate | Rule | How to verify |
|---|---|---|
| **E1** | PWG evidence is a separate layer; `pw.txt` is never modified. | `sha256sum` of `csl-orig/v02/pw/pw.txt` before and after must be identical; `git diff --stat` touches no dictionary text. |
| **E2** | Pointer first: every aligned PWK entry links to its PWG counterpart. | Alignment table coverage reported; 20 random links opened by hand; entries without a counterpart render nothing. |
| **E3** | Citation supplements only for the divergence set, never for entries that are merely shorter. | The detector and its audit are committed before any row is imported; every imported row has a PWK-side reason (repeated citation, new sense, corrected reading). |
| **E4** | PWG loci are resolved through PWG's final corrections. | Every imported locus joins a corrections-register key; rows whose article was corrected after first printing carry the corrected locus. |
| **E5** | Sigla are resolved per dictionary and volume. | Crosswalk has a `volume` column; no row resolves a siglum through a flat table. |
| **E6** | No accent or star changes are imported from PWG. | Diff of the enrichment layer contains no accent edits to PWK headwords and no star removals. |

E3's threshold (how precise the "repeated citation = divergence" rule must be
before supplements are allowed) is a human decision and is not fixed here.

## 8. Follow-ups

| Unit | Deliverable | Acceptance |
|---|---|---|
| **R2** | `pwg_pw_abbrev.tsv` — PWG siglum, PWK siglum, work, edition, volume, evidence page, status (same / renamed / absent / new). | Every PWK siglum has a verdict; every PWG siglum used in `pwg.txt` is covered or queued with a reason. |
| **R3** | Corrections register parsed from `pwgpref13`/`14` (+ later volumes) into `volume, page, article, line, instruction, raw`. | Row count matches the printed items; 20 rows spot-checked against the scans; every row keys to an article. |
| **R4** | PWK front matter for vols. 2–7. | Marked "lacks data" until scans exist; no claim of a complete comparison before then. |

## 9. Limits

- Only PWK vol. 1 front matter is digitized; statements about PWK vols. 2–7 are
  outside this document's evidence.
- Prefaces state intentions. Whether PWK's practice matches its *Vorwort* is a
  separate measurement against the texts (see E3).
- The German quotes are OCR transcriptions; uncertain readings are marked `[?]`
  in the source files, and no quote here was silently normalized.
- PWG's corrections are not exhaustive (§5).

## References

- PWK front matter: [`prefaces/README.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/README.md) · [`METHODS.md`](https://github.com/sanskrit-lexicon/PWK/blob/main/prefaces/METHODS.md)
- PWG front matter: [`prefaces/`](https://github.com/sanskrit-lexicon/PWG/tree/main/prefaces)
- PWG abbreviation programme: [`docs/ROADMAP_abbreviations_2026-12-09.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/docs/ROADMAP_abbreviations_2026-12-09.md)
- PWG preface-enrichment plan: [`docs/PLAN_PWG_preface_enrichment_support_2026-07.md`](https://github.com/sanskrit-lexicon/PWG/blob/main/docs/PLAN_PWG_preface_enrichment_support_2026-07.md)

_Dr. Mārcis Gasūns_
