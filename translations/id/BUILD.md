# Building the Indonesian pilot (BUILD.md)

All commands run in PowerShell from `translations\id`:

```powershell
cd translations\id
```

The build reads `book\` and never writes it. It is the Spanish pipeline (`translations\es\BUILD.md`)
copied and adapted to Indonesian (ID-P, 2026-11-26). Everything it makes goes to `build_comma\`
(decimal comma, the default) or `build_point\` (decimal point), to `cover\cover_id.pdf`, and to
`id_*.pdf` here (none of it tracked).

## The pilot

```powershell
.\build_id.ps1 -Pilot -Sections 10.4           # id_pilot.pdf, build_comma\html_id_pilot\ (about 7 min)
.\gate_id.ps1  -Pilot -Sections 10.4           # the gate, evidence in build_comma\gate\id_pilot\
.\build_id.ps1 -Pilot -Sections 10.4 -Point    # the point build: id_pilot_point.pdf, build_point\
.\gate_id.ps1  -Pilot -Sections 10.4 -Point
```

The pilot holds the cover, the whole front matter (title, small print, authors, preface, note to
instructors, contents, constants page), the Chapter 10 opener, Section 10.4 with its chapter summary,
practice items and challenges, its solutions and the index. No semester or part pages, no data
collections, no image credits. Builds of more than two minutes run in the background
(`.\build_id.ps1 -Pilot -Sections 10.4 *> build_pilot_log.txt`); read the log.

Other builds work as in Spanish: `-Sections 10.4` (a section alone), `-Chapters 10`, `-Book` (not yet
tested for Indonesian). Options: `-NoPrint`, `-NoHtml`, `-NoFigures`, `-Reuse`, `-Draft`,
`-Aux file[,file]`, `-Job name` (two agents building the same thing at once use different job names).

## Translators: where your files go

- `src\chNN_SS.tex`, `src\chNN_SS_practice.tex`, `src\chNN_SS_solutions.tex`, `src\ch10_opener.tex`,
  and the front matter `src\frontmatter_title.tex`, `_copyright.tex`, `_authors.tex`, `_preface.tex`,
  `_instructors.tex`, `_version.tex`: each a translation of the file of the same name in `book\src\`.
  A file you have not written yet is taken from the English book and listed as an **English fallback**
  (`build_comma\gen\fallbacks_id_pilot.txt`); any fallback fails the gate.
- `src\frontmatter_version.tex` should input the English one (`\input{../../book/src/frontmatter_version}`)
  and only translate the date, as the Spanish file does (`translations\es\src\frontmatter_version.tex`):
  no number is typed by hand. Indonesian date order is day month year ("November 2026" stays as it
  is for month and year; month names as babel's: Januari ... Desember).
- **The small-print page** (`src\frontmatter_copyright.tex`) must contain `\opchemidpilotnote` exactly
  once, as its own line, after the line that says who translated the book from which version. It
  prints the pilot sentence (`strings_id.PILOT_NOTE`, from the decider) and puts the PILOT watermark
  behind that page. The build stops if it is missing or doubled.
- The constants page is generated: its words go into `frontmatter\strings_front.py` (every `None`);
  until all are filled the English page is used (fallback).
- Figure texts: `strings\ch10_04.py`; read `strings\README.md`.
- Chapter macros: `macros\chNN.tex` (plain `\newcommand`). Shared ones in `macros\common.tex`: `\kcm`
  (cm³ molekul⁻¹ s⁻¹, provisional).

## Translators: the markup

- **Numbers.** Keep every `\val{...}` and every typed number exactly as in the English, with its
  decimal point; never type a decimal comma. Where the English has a bare decimal in text or math
  (`0.5`), write `\num{0.5}`; where it types a grouped number (`12,400`), write `\num{12400}`: the comma
  build prints `0,5` and `12 400`. A typed `12,400` would read as 12.4 to an Indonesian reader; the gate
  fails on it in the comma build. Digit groups are a thin space from five digits, never a point.
- **Words that are not yours.** Box and feature names (Example, Derivation, Key idea, Practice and
  challenges, P/C labels, Figure, Table, ...) come from one table, `strings_id.py` (`NAMES`); the
  decider fills it. Do not type them into the boxes' titles; write only the box's own title
  (`\begin{example}{...}`). The steps of a worked example are yours: `\step{...}` with the words the
  decider gives for Method, Answer and Your turn.
- **English in the text** (an English term named once, a title): `\en{...}`. It gets English
  hyphenation and a language tag for screen readers (PDF /Lang en-US, HTML lang="en").
- **References**: Bab 10, Subbab 10.4, Gambar 10.4, Persamaan (10.4) (norms research; "Bagian" is
  babel's word for Part). Use `\ref` as the English does; the numbers are the English book's.
- **Hyphenation**: Indonesian patterns (hyph-id 1.3, 1997) with a supplement, `hyphenation_id.tex`
  (the suffix -kan, ng before a consonant, single words). A wrong break in the PDF: add the word there.
- **Quotation marks**: “…” with ‘…’ inside, as Unicode characters.

## Checkers: the gate

`gate_id.ps1` writes its evidence to `build_comma\gate\<job>\` (or `build_point\...`) and ends with
`GATE PASSED` or `GATE FAILED: <checks>`:

1. **PDF/UA-2** with veraPDF and the PDF's `/Lang` (`id`).
2. **PILOT mark** (`pilot_mark.txt`): every watermark text in the print PDF is an artifact and at least
   one page has it (the small-print page); the cover PDF passes PDF/UA-2 and its watermark is an
   artifact; every text color keeps 4.5:1 on the watermark color; the HTML start page has the
   `aria-hidden` mark.
3. **axe-core**, 0 violations: every HTML page at 320 and 1000 px, details closed and open (static
   server on port 8770, started if needed).
4. **Reflow at 320 px**: no page wider than the screen (`..\..\tools\v2_reflow_check.py`).
5. **Numbers** (`tools\numbers_id.py`): the same `\val` keys as the English, no typed number the English
   does not type, no typed decimal comma; in the comma build no bare decimal point and no typed English
   thousands group. Point build also: no `15,000` on any page (`tools\digit_groups_id.py`). Both
   builds: no grouped four-digit number (`1 721`) in the HTML, and in the point build no `15,000`
   there either (`tools\digit_groups_id.py --html`, `digit_groups_html.txt`).
6. **Numbering** (`tools\labels_id.py`): every label prints the English book's number.
7. **English fallbacks**: any fails the gate (sources, generated pages, figures, figure texts, and
   words of `strings_id.py` the decider has not chosen yet, kind `string`).
8. **English left** (`tools\english_left.py`): English sentences or English titles in PDF and HTML
   outside `\en{...}`; allowlist `checks\english_allow.txt`.

Also read the Indonesian pass at the end of the build output (`postprocess_id.py`).

## Settings in one place

`strings_id.py`: decimal marker (default comma, `-Point` switch), digit groups (thin space, from five
digits), percent (no space), PDF and HTML language (`id`), babel options (`indonesian,main=indonesian`),
the watermark word and color, the pilot sentence, the spoken subscript word, the feature names, the
HTML interface words, the cover lines, the part titles. A `None` value is a word the decider has not
chosen: the build prints the English and lists it as a fallback.

## The PILOT mark

- Print: `opchem-id-pilot.sty`. On the small-print page `\opchemidpilotnote` draws the word in the page
  background (`shipout/background`, marked-content `/Artifact`); on the cover `cover\make_cover_id.py`
  adds `\opchemidpilotmarkhere` after the art and before the title. Color: the palette's goldB
  (E7DCC4); text contrast on it: black 15.4, garnet 6.8, slate 10.5, slateB 5.5, cover brown 7.8
  (`python -I tools\watermark_contrast.py`). Artifact check: `python -I tools\check_artifact.py id_pilot.pdf all`.
- HTML: `postprocess_id.py` puts `<div class="pilot-mark" aria-hidden="true" data-word="PILOT">` on the
  start page (the word is CSS generated content, fixed behind the page and clipped to the screen) and the
  pilot sentence under the title unless the page has it already.

## Tests kept here

- `smoke\smoke_id.tex`: babel indonesian, /Lang id, `\en{}` with /Lang en-US, decimal comma and thin
  groups, the watermark as an artifact (PDF/UA-2 pass, 2026-11-26).
- `smoke\smoke_hyph.tex`, `smoke_hyph2.tex`: hyphenation of long words without and with the supplement
  (read the `\showhyphens` lines in the log).
