# Infrastructure of the full Spanish run: report

2026-11-24, 20:06 ET to 2026-11-25, 00:05 ET, Claude Opus 5.5 (`claude-opus-5-5`), high effort; one Opus helper for the data
strings (below). Brief: `agents/full_run_brief.md` §2, items 1–5. Source: English 2.1, `book/src` at
`0130b9a0` (read only; nothing in `book/`, `spec/` or `src/` was written). No chapter file was written.
Commands for everyone: `BUILD.md`, new section "The book build". Nothing committed.

## 1. What exists

| Item | Files | What it does |
| --- | --- | --- |
| 1. Book build and gate | `build_es.ps1 -Book`, `gate_es.ps1 -Book`, `tools/make_wrappers.py --book` | Whole book: `es_book_print.pdf`, `build\html\` (`-Comma`: `build_comma\`). Body from `book/src/book_body.tex`: Spanish front matter (`src/frontmatter_*.tex`, English fallback), contents, constants and subscripts pages, Spanish semester and part pages ("Semestre", `strings_es.BOOK_PARTS`, R50a), all chapters, data, solutions, image credits, regional variants, "véase" entries, index; cover `cover/cover_es.pdf`. `-Book -Sections 14.1,25.1` (or `-Chapters`) builds the book frame around those only, with only their semester and part pages and the English part numbers (a test). The gate runs checks 1–7 over every PDF page and every HTML page; numbers over all `ch*` and `frontmatter*` files; labels through `labels_es.py <job> --aux <printjob>`. In the full book a label referenced but not defined is listed as a fallback (it would print the English number), and so are a missing `frontmatter_version.tex` and a missing cover. HTML timeout 7200 s for the book; the registry files are copied into the HTML. |
| 2. Back matter | `backmatter/make_back_es.py`, `strings_back.py`, `strings_prose.py`, `strings_data.py` | On the German model: the English generators run unchanged with writes redirected into `build/gen/`. Constants page (34 names, CODATA heads; joule is not named in words there, so R18 does not apply); "Subíndices del inglés" (9 rows: mix, rms, IC, ISC, JT, b, m, unf, mp; checked both ways against the list in R45; English words tagged `\en`); "Variantes regionales" (243 pairs from the term base's "[once: yes]" equivalents, English terms and acronyms excluded; "Dónde se usa" from the term base note through a table of every note, `VARIANT_WHERE`; section = where the Spanish text writes "(también X)", else the term base's §; four rows split by hand, `VARIANT_ROWS`); data collections (155 card names, 245 labels, 17 prose strings; the 70 source citations stay English and are tagged `\en{...}`); image credits (15, titles and quotations in `\en{...}`); registry CSV/JSON (English keys, a data file). Every English string must have Spanish, and every Spanish string must keep the English digits, or the build stops. Tables are set in `\opchemconstantstable` (header row tagged in the PDF; scroll region in the HTML). |
| 3. Index | `tools/index_forms.py`, `tools/termbase_es.py`; `tools/index_es.py` (sorting, existed) | Base forms (R62): a `\term` with an article, a sentence-initial capital or another plural is indexed under its term-base form (pairing with the English `\term` list, or inflection alone); `\term[key]` untouched; `build/gen/indexforms.tex`. "Véase" entries per job (`index_see_<job>.tex`): from approved equivalents named once, acronyms of preferred forms (CLOA, RMN, EEH), English terms and acronyms named once (LCAO, SCF, SALC, stopped-flow, falloff), and every English term written as `\en{...}` right after a `\term`; only to headwords the build's own index has, never from a headword. On the sources of 20:35: 6 `\term` not in term-base form, 1 mapped; 60 "véase" entries for the whole book so far. Sorting: accents fold, ñ after n, numbers by value, letter groups (print `index_es.ist`; HTML `postprocess_es.py`). |
| 4. Collision scanner | `tools/collisions_es.py [--words]` | Spanish reference words checked on the pilot PDFs (`es_fix10_04`, `es_fix14_01`, `es_fix25_01`): the translators write sección(es), ecuación, ec., figura, tabla, ejemplo, deducción before a number (`--words` lists them: 0 unknown reference words). Added: capítulo N, item labels P/R, "Ejemplo breve". The German "symbol then number" pattern counted the Spanish preposition *a* ("a 298 K") as a symbol: 50 false candidates on the pilot; one-letter Spanish words (a, e, o, u, y, also capitalized) are now excluded. Pilot now: 2 candidates (one formula after "ecuación 10.18", one table cell). |
| English-left check | `tools/english_left.py` | Now also removes the `\en{...}` text of the generated pages (`build*/gen/*.tex`), matched word by word across line and page breaks (and in five-word pieces for citations, which pdftotext's column order can interleave), and ignores URLs. Pilot results unchanged (es_fix10_04: 0 hits). |
| Cover | `cover/make_cover_es.py` → `cover_es.tex`, `cover_es.pdf` | From `book/cover/cover_inter.tex`: "FISICOQUÍMICA" (one line; the second title line stays empty so the subtitle keeps its place), "Un libro de texto vivo y adaptable", "Iniciado por Oliver Steinbock", Spanish alt text and PDF title. Built by `-Book` when missing. **The cover text is for OS** (brief §4). |

Other changes: `strings_es.py` (NAMES "Semester", BOOK_PARTS, CHAPTER0_TITLE "Fundamentos", BOOK_TITLE "Fisicoquímica: Un libro de texto vivo y adaptable", COVER_WORDS "Cubierta" / "Reverso de la cubierta" for the page labels, provisional); `opchem-es.sty` and `opchem-html-es.tex` (`\semester` with the Spanish word); `labels_es.py --aux`.

## 2. Test: two-chapter `-Book` draft with the pilot files

`.\build_es.ps1 -Book -Sections 14.1,25.1 -Draft -Job es_infra_book`, then `.\gate_es.ps1 -Book -Sections 14.1,25.1 -Job es_infra_book` (build slot taken by mkdir, released after the gate).

| Run (ET) | Print | Gate |
| --- | --- | --- |
| 1, 20:44–21:08 | 71 pp., 4 passes 13.6 min, HTML 7.6 min | veraPDF PASS, /Lang es, axe 0 violations (144 runs), reflow FAIL (variant tables 343–385 px), numbers 0, labels 46/0 differ, fallbacks 8 (6 front matter, openers 14 and 25), English left: all hits from those fallbacks plus the data sources and one credit URL (span matching fixed afterward) |
| 2, 22:39–22:55 | 3 passes 9.6 min, HTML 6.6 min | the same; fallbacks 6 (front matter); variants still too wide (class landed on the table inside `center`; fixed afterward) |
| 3, 23:45–23:58 | 72 pp., 3 passes 6.6 min, HTML 4.5 min | **veraPDF PASS, /Lang es, reflow FAIL 0 (OVERHANG 1 in Ch14, OK-SCROLL 13), numbers 0 (14 files), labels 46/0 differ, English fallbacks 0, English left 0; axe 4 violations, all `landmark-unique` on the variants page (Chx9: five scroll regions with one name) → GATE FAILED: axe** |

Fixed after run 3, **not yet built**: each variants table now has its own heading
(`\subsection*{acoplamiento de Russell-Saunders – complejo conjugado}`, ...), so each HTML scroll region
gets its own name; the first table has 38 rows, the others up to 52. The full book build tonight is the first
test of this.

Also seen: the pilot strings of 25.1 fail the figure runner (alt text `s251-fig3-alt` 172 characters,
limit about 150); build/ kept the earlier Spanish figures, so this is not a fallback. It is for the
Chapter 25 translator.

## 3. What is left

1. The variants headings fix (above): untested until the full `-Book` build; if axe still reports
   `landmark-unique` on that page, the HTML post-processor needs a region name that differs per table.
2. The full `-Book` build itself has not run (orchestrator, after the last chapters); expect about 2 h 40 min of
   print and 1 h of HTML, as in the German run. `make_back_es.py` runs inside it. A term-base note added during
   the run gets its region names automatically, with a warning (two so far: "Spain; named once at the first
   use, 1.1" was added to `VARIANT_WHERE`; "also used for rms in Spanish; ..." prints "–").
3. For OS: the cover text (FISICOQUÍMICA on one line with the second title line empty; "Iniciado por Oliver
   Steinbock"); the page labels "Cubierta" / "Reverso de la cubierta"; "Apéndices" for Back matter; the
   "Dónde se usa" column (171 of 244 pairs have no region in the term base and print "–"); the data
   strings the helper marked uncertain (docstring of `strings_data.py`: densidad de cantidad de sustancia,
   desplegamiento, kriptón, hidrogenofosfato, ensamblaje membrana-electrodo, licuefactor de helio and
   others); and one NASA credit that keeps "1.4 millones de galones, 83 pies" with no metric value (no
   computed value exists, and no number may be typed).
4. Term-base forms are used as index headwords as they stand: plural preferred forms ("coeficientes del
   virial", "isotermas") are not made singular (R62 asks for singular; doing that automatically is unsafe).
5. The section in "Variantes regionales" comes from "(también X)" in the Spanish text; where translators
   write the equivalent another way, the term base's § is used, and where that is empty the cell is "–"
   (32 of 244 on the sources of 00:00).
6. The ledger line for this agent is left to the orchestrator (its tool reads the transcripts); one Opus helper
   (strings_data.py, about 0.27 M tokens, 11 min) belongs on the same line.
7. Build slots: my waits for slot1/slot2 lasted 2 min to over 45 min while slots 3–6 were in use. Of my four
   runs, one was stopped while waiting and left slot1 held (23:44:23). The next run used that slot and released
   it (23:58:44).
