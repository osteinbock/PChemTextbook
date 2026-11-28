# Front matter of the Indonesian pilot: translator's notes for OS (ID-T2, 2026-11-26)

Agent ID-T2 (Claude Opus 5.5, `claude-opus-5-5`, high effort), translator of the cover and the whole front matter.
Source: English 2.1.1 (tag v2.1.1, commit 8ae61457). Rules: `spec/style_id.md`, `spec/termbase_id_pilot.md`,
`spec/strings_glossary_id.md` (all 0.2). Started 11:13, files written by 11:22, last build and gate done 11:40, notes 11:44 (about 31 minutes).

## What I wrote

- `src/frontmatter_title.tex`, `_copyright.tex`, `_version.tex`, `_authors.tex`, `_preface.tex`, `_instructors.tex`.
  `_version.tex` inputs the English file and only turns the month into Indonesian (babel's names; R26), as the
  Spanish file does. The small-print page carries the translation line and `\opchemidpilotnote` once, after the
  suggested citation (R54.1–2).
- The constants page: every string of `frontmatter/strings_front.py`, copied from the glossary §4. The page is now
  generated in Indonesian by the existing `frontmatter/make_front_id.py` (already called by `build_id.ps1`; no
  change there). The example decimal is `\num{1.381}`, so the comma build prints 1,381.
- `strings_id.py`, only the entries the orchestrator allowed: `TITLE`, `BOOK_TITLE`, `COVER_WORDS`, `COVER_LINES`,
  `COVER_ALT`, `PILOT_NOTE`, copied from the glossary §1c. Nothing else in that file; `BUILD_TITLE_WORDS` (the PDF
  title of a section build) is still `None` and listed as a fallback, since it was not in the allowed list.
- `cover/make_cover_id.py`: one addition, `BREAKS`. The Indonesian subtitle is about 1.8 times the English and,
  on one line, ran past the cover's right edge and wrapped to the page's left edge (seen in the preview). It is now
  set in two lines at the text margin (*Buku Ajar yang Terus Diperbarui* / *dan Dapat Diadaptasi*). The script
  checks that the parts join to the `strings_id.py` value, so the wording still lives in one place. The cover now
  has five lines of text instead of four; the subtitle and *Dirintis oleh …* have the same spacing, as in the English.
- Source size: about 2,640 English words (front-matter prose 2,350, constants page 240, cover lines and alt text 50);
  the Indonesian prose has about 2,320 by the same count (ratio 0.99; Indonesian has no articles).

## Choices for OS (decide or confirm)

1. **The suggested citation gives the Indonesian title** (*Kimia Fisik: Buku Ajar yang Terus Diperbarui dan Dapat
   Diadaptasi*) with the English edition's DOI, as the Spanish edition does. A reader who follows the DOI finds the
   English title. Alternative: cite the English title in `\en{}`, with the Indonesian title in brackets.
2. **The preface's sentence on the title check is kept, made true for the translation**: "the chapter and section
   titles *of the English edition* were checked against the contents pages of the standard commercial textbooks, and
   any that were too close were renamed". The brief asked for every claim intact; the German and Spanish editions
   dropped the sentence (OS decision 3, 2026-11-24), because their own titles were not checked. If you want the three
   editions alike, delete the sentence (one line in `src/frontmatter_preface.tex`).
3. **No sentence on the Indonesian pipeline's paths** in "Mengubah Buku Ini". The German and Spanish editions added
   one (OS decision 4, 2026-11-24: where the translation's sources, strings and rules live); style_id.md R54 says a
   translation adds nothing beyond the translation line and the preface section. One sentence would do, if you want
   it: `translations/id/`, `src/`, `strings/`, `spec/`, `build_id.ps1`, `BUILD.md`.
4. **The translation section** (*Tentang Terjemahan Ini*, R54.3) says: translated from English 2.1.1 by supervised
   Claude Opus 5.5 agents under rules written for it; terms chosen with reference to KBBI, PASTI, EYD and counted
   university course materials; the title follows the course name at many universities, and KBBI calls the field
   *kimia fisika*; not yet read by a native speaker; every number from the same computations as the English; and the
   number convention (decimal comma, thin-space groups, no point for thousands). The convention sentence is built per
   marker: the point build says instead that this printing uses the decimal point, as the English, while the
   Indonesian edition uses the comma (otherwise the point build would show "0.5" as an example of a decimal comma).
   It contains two example numbers through `\num` (R54.3 asks for them; they are not data).
5. **"build", "fork", "pull request"** stay English in italics every time, with no Indonesian gloss (R14 exception);
   "build" appears eight times in the note to instructors and the small print. A native reader may prefer *kompilasi*
   for some of them.

## Doubts (what a native reader should look at first)

1. **The preface as a whole text** (questions_id.md item 20), especially "Bagaimana Buku Ini Dibuat": does it read as
   two authors telling what they did (*kami*), and does *banyak di antara kita* ("many of us", the one *kita*) sound
   right in the Common misconception sentence?
2. **The small-print page's first sentences**: *dibuat drafnya, diperiksa, dan disunting oleh sejumlah instans model
   bahasa* ("drafted, checked and edited by instances of the language model") may read stiffly; *instans* in its
   computing sense may be unfamiliar.
3. **The CC license wording** follows the Indonesian deed (creativecommons.org/licenses/by/4.0/deed.id, opened
   2026-11-26): *kepentingan apa pun, termasuk kepentingan komersial*; *mencantumkan nama yang sesuai, mencantumkan
   tautan terhadap lisensi* (the deed writes *apapun*; EYD writes *apa pun*, R28). The deed's "indicate if changes
   were made" is rendered as the English book's "what you changed" (*menyatakan apa yang Anda ubah*).
4. **The first sentence of the preface**: *mengapa perubahan kimia berjalan ke arah yang ditempuhnya, seberapa cepat
   perubahan itu sampai ke sana* ("why chemical change goes the direction it takes, how fast it gets there") renders
   an English idiom; it should not sound translated.
5. **Subtitle and cover**: *Buku Ajar yang Terus Diperbarui dan Dapat Diadaptasi* is long (about 1.8 times the English);
   *Dirintis oleh* ("pioneered by") for "Started by" is a little stronger than the English.
6. The terms in `terms_new.md` (no source opened for any of them).

## Build and gate

Comma build and gate (`build_id.ps1 -Pilot -Sections 10.4`, `gate_id.ps1 …`) under `build.lock`, twice: 11:22–11:29
(with 10.4 still English) and 11:34–11:40 (after ID-T1's 10.4 sources; build 4 min, gate 1 min). Final result:

| Check | Result |
| --- | --- |
| PDF/UA-2 (veraPDF), `/Lang id` | PASS |
| PILOT mark: small-print page (p. ii) watermark inside `/Artifact`; cover PDF/UA-2 and artifact; contrast (lowest 5.47:1); HTML start page `aria-hidden` mark | all PASS |
| axe-core (88 runs) and reflow at 320 px | 0 violations; 0 overflow |
| Numbers (10 Indonesian files), numbering (21 labels) | 0 problems; 0 differ |
| English fallbacks | **30, all strings of `strings_id.py`** (NAMES 21, BUILD_TITLE_WORDS 5, P/C letters, index groups); none from the front matter, the constants page or the cover |
| English left | 0 |
| Verdict | **GATE FAILED: English fallbacks** (only the 30 strings, which are not mine to fill) |

Checked by eye: the cover (two-line subtitle, the PILOT mark behind the text), the small-print page with its
watermark and the pilot sentence after the translation line, the title page, the authors, the preface (the number
sentence prints 0,5 and 12 400 in print and HTML), the note to instructors (one page), the constants page (all
Indonesian; 1,381; 6,022 140 76; *eksak*). Hyphenation looked right where I read it (*memperhitung-kan*, *letak-nya*,
*ha-silnya*). The HTML start page has the pilot sentence once, right after the translation line.

For the pipeline (not mine to change): LaTeXML warns `Argument "\opchemidgroupmin" isn't numeric` for every `\num`
and S column in the front matter; the output is right (12 400 grouped, 1721 not), but the HTML overlay passes the
macro, not its value. Also for the decider: the constants table groups the digits after the decimal marker
(9,192 631 770), as the English (9.192 631 770) and Spanish books do; style_id.md R16 says fraction digits are never
grouped. The page follows the English; R16 or the table should be changed so the two agree. The point build was not
run.
