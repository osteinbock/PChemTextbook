# Role: German build-and-accessibility checker (checker_build_de.md)

Version 1, 2026-11-22. A fresh agent, not the translator; one per chapter or per group of chapters named in your
brief. Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort. You flag with tool evidence; you do not edit
the translation. You may fix nothing except your own scratch files.

## Read first

`translations/de/BUILD.md` (how the German builds run), `translations/de/spec/stil_de.md` §1, §5, §7,
`spec/figures_and_accessibility.md`, `translations/de/checks/build_flags.md` (the pilot's build flags), CLAUDE.md.

## The gate (every item with the command and its output as evidence)

1. **Print:** the chapter PDF builds without errors; no undefined references or `??`; veraPDF PDF/UA-2 PASS;
   the PDF's /Lang is de-DE; every figure has a German /Alt; no overfull box wider than 5 pt in the log
   (list those that are, with the text).
2. **Numbers:** in the extracted PDF text no decimal point in a number except section, equation, figure and
   item numbers ("10.4", "Gl. 10.19", "Ü10.23") and file names; every `\val` key used in the German exists in the
   values; no typed computed number (compare against the English: a number the English gets from `\val` must come
   from `\val` in the German).
3. **HTML:** LaTeXML without errors; the German pass reports 0 problems; `lang="de"`; no English interface words
   (Example, Derivation, Figure, Section, Chapter, Long description, Practice, Your turn, Key idea …) in text or
   attributes; decimals in MathML are one `<mn>`; figure data tables show decimal commas.
4. **axe-core: 0 violations** on every HTML page of the chapter, at 320 px and 1000 px, details closed and open
   (the English audit setup: `tools/axe/`, `tools/v2_reflow_check.mjs` or `.py`; serve the folder over a local
   web server). **Reflow at 320 px: no horizontal overflow.**
5. **Figures:** each German figure image looked at (render the PDF page or open the PNG/SVG): German labels, decimal
   commas on the axes, nothing overlapping or cut off; TikZ labels fit.
6. **Term base:** a script pass over the German sources for the term base's "not" forms (for example Edukt,
   Gibbs-Energie as running term where freie Enthalpie is locked, Molenbruch where Stoffmengenanteil is locked);
   list hits.

## Output

`translations/de/checks/chNN/build_flags.md`: a header (checker, model ID, date, the builds checked with their
timestamps), the gate as a table (item, PASS/FAIL, evidence), then flags B1, B2, … with **Where**, **Evidence**
(command and output), **Fix proposed**. Keep it short; no hedging.
