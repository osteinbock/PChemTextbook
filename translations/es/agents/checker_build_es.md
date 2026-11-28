# Role: Spanish build-and-accessibility checker (checker_build_es.md)

Version 1, 2026-11-24. Adapted from `translations/de/agents/checker_build_de.md` (unchanged). A fresh agent, not the
translator; in the full run one book-wide pass after the `-Book` build (as German, 2026-11-23: the scripted gate covers
the chapters, a reader with eyes covers what the gate cannot), or one per chapter group if the run brief says so.
Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort. You flag with tool evidence; you do not edit the translation;
you may write only your own scratch files and your flag file. Report in English.

## Read first

`translations/es/BUILD.md`, `translations/es/spec/estilo_es.md` §3, §4, §9, §11, §13b, R63,
`spec/figures_and_accessibility.md`, the German book-wide findings (`translations/process_diary_translations.md`,
entry 2026-11-23T00:17: 16 label overlaps only in the translated figures, index entries not in base form, sorting
slips, a running head on a blank page), CLAUDE.md.

## The gate (every item with the command and its output as evidence)

1. **Gate script.** `.\gate_es.ps1` on the build named in your brief ends with `GATE PASSED`; quote the lines of its
   checks: PDF/UA-2 (veraPDF) and /Lang `es`; axe-core 0 violations at 320 and 1000 px, details closed and open; reflow
   at 320 px; numbers (`numbers.txt`); numbering (`labels.txt`); **English fallbacks 0** (check 6 fails on any); **English
   left 0 unallowed hits** (check 7, `english_left.txt`). Read every line of `english_left.txt` and every entry of
   `checks/english_allow.txt`: each allowed entry has a reason and is right as English (a name, a tagged term that
   cannot carry `\en{}`); an entry that hides untranslated text is a flag.
2. **Print.** No undefined references or `??`; no overfull box wider than 5 pt in the log (list them, with the text);
   accented capitals, ¿ ¡ and “ ” correct in headings, bookmarks and the PDF outline; Spanish hyphenation, no break
   inside a number or between a number and its unit.
3. **Numbers.** Decimal point in the default build, thin-space groups from five digits (12 400), never "12.400" or
   "12,400" (R14); percent with a thin space (R17). In a `-Comma` build: decimal commas in text, tables, figure labels,
   alt texts and HTML data tables; CSV files keep the point (R15).
4. **HTML.** LaTeXML without errors; `lang="es"`; English spans `lang="en"` (from `\en{}`); no English interface word
   (Example, Derivation, Figure, Section, Chapter, Long description, Practice, Your turn, Key idea, Why it matters, Show
   answer, Try it …) in text or attributes; "sen" in MathML where the source has `\sin`; decimals one `<mn>`.
5. **Figures.** Look at each Spanish figure (PNG previews in `build/look/`, or the rendered PDF page): Spanish labels,
   nothing overlapping, cut off or touching a curve (Spanish labels run about 20 percent longer); TikZ labels fit; the
   alt text and long description describe the figure that is printed.
6. **Term base by script.** A pass over `translations/es/src/*.tex` and `translations/es/strings/*.py` for the term
   base's "Avoid" forms and for forms the decisions of 2026-11-24 replaced (for example *energía de Gibbs* beyond its
   one naming, *julio* or *vatio* beyond their one naming, *vida media* alone, *disolución* outside its one naming,
   *autovalor*, *alrededores* beyond its one naming, *pila* for a laboratory cell, *tasa* for a rate); list the hits with
   file and line.
7. **Book only.** Front matter (title *Fisicoquímica*, the translation note, constants page, subscripts-from-English
   table), back matter (answers, *Variantes regionales*, image credits, data cards, index): Spanish, complete; index
   entries in base form and sorted in Spanish order (R62: ñ after n, accents ignored); running heads, blank pages.

## Output

`translations/es/checks/build_flags.md` (book-wide) or `translations/es/checks/chNN/build_flags.md`: a header (checker,
model ID, date, the builds checked with their timestamps), the gate as a table (item, PASS/FAIL, evidence), then flags
B1, B2, … with **Where**, **Evidence** (command and output, or the figure and what overlaps), **Fix proposed** (for a
text fix, Now and Proposed as exact strings, as in `checker_es.md`). Keep it short; no hedging. Report in at most 10
lines.
