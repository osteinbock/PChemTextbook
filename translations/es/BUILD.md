# Building the Spanish edition (BUILD.md)

All commands run in PowerShell from `translations\es`:

```powershell
cd translations\es
```

The build reads `book\` and never writes it. It is the German pipeline (`translations\de\BUILD.md`)
adapted to Spanish and to single sections. Everything it makes goes to `build\` (decimal point) or
`build_comma\` (decimal comma) and to `es_*.pdf` here (not tracked).

## Translators: build your sections

```powershell
.\build_es.ps1 -Sections 10.4,14.1,25.1          # the pilot: es_10_04_14_01_25_01.pdf, build\html_es_10_04_14_01_25_01\
.\build_es.ps1 -Sections 14.1 -NoHtml            # print only: es_14_01.pdf
.\build_es.ps1 -Sections 14.1 -Comma             # the comma build: es_14_01_comma.pdf, build_comma\html_es_14_01_comma\
.\build_es.ps1 -Chapters 10                      # a whole chapter: es_ch10.pdf
```

- **Time** (2026-11-23, CPU shared with German builds): the pilot's three sections about 8 min
  (print 3.4, HTML 4.3), the gate 2 min; one section with `-Comma` about 6 min.
- **Where your files go.** `src\chNN_SS.tex`, `src\chNN_SS_practice.tex`, `src\chNN_SS_solutions.tex` and
  `src\chNN_opener.tex`, each a translation of the file of the same name in `book\src\`. A file you have
  not written yet is taken from the English book; the build ends with the list of these **English
  fallbacks** (`build\gen\fallbacks_<job>.txt`): sources, figures without Spanish strings, sections whose
  figure texts are still English. Figure strings: `strings\README.md`.
- **What a section build holds:** the chapter opener (it sets the chapter number), the section, the
  chapter summary of its key ideas, its practice items and challenges, its solutions ("Soluciones") and
  the index. Every equation, figure, example and item keeps the English book's number (the build sets
  the counters from the English aux; the gate checks it). References to the rest of the book print the
  English numbers as plain text, from a snapshot of the last complete English aux
  (`build\english_aux\`, `tools\aux_snapshot.py`; `-Draft` prints `??` for a label missing there).
- **Numbers.** Keep every `\val{...}` and every typed number exactly as in the English, with its decimal
  point; never type a decimal comma. Where the English has a bare decimal in text or math (`0.5`), write
  `\num{0.5}` so that the comma build prints `0,5`. The point build prints the English values (digit
  groups of five or more digits get a thin space: 12 400); the comma build swaps the marker. A figure
  still taken from the English book (strings not finished) keeps its decimal points in the comma build.
- **Words that are not yours.** Box and feature names (Deducción, Ejemplo, Idea errónea frecuente, Idea clave,
  Práctica y retos, P/R labels, Figura, Tabla, ...) come from one table, `strings_es.py` (`NAMES`,
  from `spec\estilo_es.md` §9). Do not type them into the boxes' titles; write only the box's own title
  (`\begin{example}{Energía de activación a partir de dos puntos}`). The steps of a worked example are
  yours: `\step{Método}`, `\step{Resolución}`, `\step{Ahora usted}` (exactly these words).
- **Language.** Spanish quotation marks as Unicode characters, “…” with ‘…’ inside (never babel
  shorthands; none are active). Opening ¿ and ¡ as characters. English words in the text (the English
  term named once, *stopped-flow*) go in `\en{...}`: they get English hyphenation and a language tag
  for screen readers (PDF and HTML). `\sin` prints "sen" (R46): keep `\sin` in the source.
- **Macros.** Shared ones in `macros\common.tex`: `\kcm` (cm³ molécula⁻¹ s⁻¹), `\kcmseis`, `\Eadir`,
  `\Eainv`, `\kdir`, `\kinv` (§6a). Your own in `macros\chNN.tex` (plain `\newcommand`).
- **One build per job name at a time.** A checker building the same sections uses its own job name:
  `.\build_es.ps1 -Sections 10.4 -Job es_10_04_check`, then `.\gate_es.ps1 -Sections 10.4 -Job es_10_04_check`.
- Options: `-NoPrint`, `-NoHtml`, `-NoFigures` (figures already built), `-Reuse` (skip figures, values
  and wrappers; for `-NoPrint -Reuse` beside a running print build), `-Draft`, `-Aux file[,file]`.
- An error stops the build and prints the LaTeX error with six lines of context; the full log is
  `<job>.log` (print) or `build\gen\latexml_<job>.txt` (HTML).

## Checkers: the gate

```powershell
.\build_es.ps1 -Sections 10.4,14.1,25.1
.\gate_es.ps1  -Sections 10.4,14.1,25.1          # add -Comma after a comma build
```

`gate_es.ps1` writes its evidence to `build\gate\<job>\` and ends with `GATE PASSED` or
`GATE FAILED: <checks>`:

1. **PDF/UA-2** with veraPDF (`verapdf.txt`) and the PDF's `/Lang` (`es`).
2. **axe-core**, 0 violations: every HTML page at 320 and 1000 px, details closed and open (`axe.json`;
   needs the project's static server on port 8770, started by the gate if it is not running).
3. **Reflow at 320 px**: no page wider than the screen (`reflow.txt`; `..\..\tools\v2_reflow_check.py`).
4. **Numbers** (`numbers.txt`; `tools\numbers_es.py`): the same `\val` keys as the English, each as
   often; no typed number the English does not type; no typed decimal comma; with `-Comma`, no bare
   decimal point outside `\num`/`\SI`.
5. **Numbering** (`labels.txt`; `tools\labels_es.py`): every label prints the English book's number.
6. **English fallbacks** (`fallbacks.txt`): any fallback fails the gate, in every build, sections and
   chapters included (OS, 2026-11-24; in the pilot two English openers passed the gate).
7. **English left** (`english_left.txt`; `tools\english_left.py <pdf> <html_dir>`): PDF text per page,
   HTML text, long descriptions and alt texts; a sentence with three or more English function words, or
   a verbatim title of the English book, fails the gate unless it is on the reviewed allowlist
   `checks\english_allow.txt` (one line per entry, regex and reason). Text in `\en{...}` is skipped.

Also read the Spanish pass at the end of the build output: with no English source left, "Spanish pass:
0 problems" (no English interface word on any page).

## The book build

```powershell
tasklist | findstr /i lualatex          # no German book build and no build in book\ (it rewrites book_print.aux)
.\build_es.ps1 -Book                    # es_book_print.pdf and build\html\ (add -Comma for build_comma\)
.\gate_es.ps1 -Book                     # checks 1-7 over every page of the PDF and every HTML page
.\build_es.ps1 -Book -Sections 14.1,25.1 -Draft   # a test of the book frame: es_book_14_01_25_01.pdf
.\gate_es.ps1  -Book -Sections 14.1,25.1
```

- The book build makes, before the wrappers, the Spanish front and back matter
  (`backmatter\make_back_es.py`, into `build\gen\`): the constants page, the page "Subíndices del
  inglés" (estilo_es R45, `strings_back.SUBSCRIPTS`, checked against the list in R45), the data
  collections, the image credits, the table "Variantes regionales" (R12: every "[once: yes]" pair of
  the term base that is not an English term or acronym; the section is where the Spanish text writes
  "(también X)", else the term base's section; the "Dónde se usa" cell comes from
  `strings_back.VARIANT_WHERE`, and a note added to the term base during the run gets its region names
  with a warning, so add a line there) and the registry download of the HTML edition
  (`registry.csv`, `registry.json`: a data file, English keys). The English generators in
  `book\compute\` run unchanged with their writes redirected. A string without Spanish stops the build
  and is listed (`strings_back.py`, `strings_prose.py`, `strings_data.py`; `--extract` writes the
  missing data strings to `strings_data_missing.py`); a translated string whose digits differ from the
  English stops it too. English citations and titles are tagged `\en{...}`.
- The cover: `cover\make_cover_es.py` writes `cover\cover_es.tex` from `book\cover\cover_inter.tex`; the
  book build typesets it when `cover_es.pdf` is missing or older than the script. Its text is OS's
  to approve.
- Order of the book: as `book\src\book_body.tex`, with the Spanish semester and part pages
  (`strings_es.BOOK_PARTS`, "Semestre"), the subscripts page after the constants page, and the
  regional variants after the image credits, before the index.
- Index (R62): `tools\index_forms.py` (run by every build) maps each `\term` written in an inflected
  form (article, capital at a sentence start, plural) to its term-base form
  (`build\gen\indexforms.tex`) and writes the "véase" entries (`build\gen\index_see.tex`): from every
  approved equivalent named once, from acronyms, and from each English term in `\en{...}` right after a
  `\term`, to the Spanish headword, only when the build's index has that headword. `--report` lists
  every `\term` not in term-base form. Sorting: `tools\index_es.py` (print), `postprocess_es.py` (HTML).
- **The final book build must list no English fallback**: sources, figures, figure texts, front
  matter (`src\frontmatter_*.tex`, including `frontmatter_version.tex`), generated pages, the cover,
  and any label the book references but does not define.
- `tools\collisions_es.py [--words] <pdf>`: numbers side by side without a word between them, for the
  language checkers; `--words` counts the reference words before N.N numbers.

## Settings in one place

`strings_es.py`: decimal marker switch, PDF and HTML language, babel options (spanish.ldf with
`es-noshorthands,es-nolayout,es-tabla`; `es-noshorthands` includes `es-nodecimaldot`), "sen", the
feature names and the HTML interface words, the part titles, the book title and the cover page labels.
A name changed in `estilo_es.md` §9 is changed there only.
