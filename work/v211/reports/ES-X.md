# ES-X report: Spanish and German back matter and gates, version 2.1.1 (2026-11-25)

Agent ES-X (Claude Opus 5.5, `claude-opus-5-5`), brief `work/v211/translation_passes.md`. Every change is in
`work/v211/changelog/ES-X.md`. Nothing committed, nothing in `book/`.

## Items done

- **E01**: regional-variants rows deduplicated after rendering (`make_back_es.py`); the doubled "matraz | balón"
  row came from the term-base rows "flask" and "flask (round-bottom, evacuated)". 244 → 243 rows.
- **English data-reference prose (es pp. 599–602)**: all 70 `\datasource` entries now have Spanish connecting
  prose (new `backmatter/strings_sources.py`, keyed by the English text, like the image credits). Titles,
  quotations, English names of institutions and databases, and journal abbreviations stay as published, each in
  its own `\en{…}`; authors, identifiers, URLs and every digit are unchanged (checked by script and by the build).
  The sentence above the list now says titles, quotations and names stay in the original language.
- **Gate hole closed**: no more whole-entry `\en{…}`; `check_left` now reads the `\datasource` lines (it found
  "CC BY" on its first run, so it does see them); a source missing from the table stops the build, and
  `--extract` writes it out. Two checkers needed a follow-up: the HTML Spanish pass (French title "Table de
  Radionucleides", now named in `SOURCES_NOT_ENGLISH`) and the digit-group allowlist (the BioNumbers quotation).
- **German**: the same hole existed (`\datasource` lines left out of `check_left`), plus the entries carried no
  language tag. The book's sentence ("ihre Titel und die Anmerkungen zu den Fundstellen bleiben deshalb englisch")
  covers 69 of the 70 entries, so they stay English, now in `\engl{…}` (lang en in PDF and HTML). It does not cover
  the "convention" entry, which cites no document and states the H+(aq) convention in the book's own words. That
  entry is now German (`strings_back.SOURCES`). `check_left` now checks every line with `\engl` spans removed.
- **L17**: "tique de permiso VRT" → "autorización registrada en el sistema VRT de Wikimedia, número …".
- **R38** (`estilo_es.md`): asumir, aplicar a, rango, tasa and en base a moved from class (b) to house preference
  (c), with the accepted senses stated. There is a dated change line at the top of the file.
- **Term base**: ES-A's row added (unfolding → *desplegamiento*, *entalpía de desplegamiento*; avoid *despliegue*)
  through `termwork/tools/overrides.py` and regenerated (1025 → 1026 rows; regeneration checked identical before
  the edit). The estilo §6a Δ_unf row now names the word. **ES-B had not reported after more than an hour** (no
  term-base row in its changelog either). Its rows still need adding: an `ADD_CORE` entry in `overrides.py`, then
  `python -I translations/es/termwork/tools/make_tb.py .`.

## Gates

| Build | Result |
| --- | --- |
| Spanish book test `build_es.ps1 -Book -Sections 14.1,25.1 -Draft -Job es_x_book` + `gate_es.ps1` | **GATE PASSED**: veraPDF UA-2 PASS, /Lang es, axe 0 in 148 runs, reflow FAIL 0, numbers 0, digit groups 0 (1 allowed quotation), labels 0 differ, fallbacks 0, English left 0. The first gate failed on the digit-group allowlist (fixed). The first HTML pass flagged the French title (fixed). |
| German back-matter test `build_de.ps1 -Book -Job de_x_bm -Reuse` (body trimmed to front and back matter) + `gate_de.ps1 -Book -Job de_x_bm` | **GATE PASSED**: veraPDF UA-2 PASS, /Lang de-DE, axe 0 in 88 runs, reflow FAIL 0, numbers 0 (331 files), fallbacks 0; 76 lang=en spans. The first attempt stopped on a transient "can't write de_x_bm.pdf" lock; the retry passed. Undefined references are expected, because the chapters were left out. |

Pages: the sources section is 4 pages before and after in both editions (es 2.1 pp. 599–602, test pp. 58–61;
de 2.1 pp. 623–626, test pp. 42–45). The variants table is still 5 pages. The two sub-point overfull boxes in
data.tex (lines 664 and 800, data cards) were already in the 2.1 builds of both editions.

## Files changed

translations/es/backmatter/make_back_es.py, strings_data.py, strings_prose.py, strings_sources.py (new);
translations/es/postprocess_es.py; translations/es/tools/digit_groups_es.py; translations/es/spec/estilo_es.md,
termbase_es_book.md (regenerated); translations/es/termwork/tools/overrides.py;
translations/de/backmatter/make_back_de.py, strings_back.py; work/v211/changelog/ES-X.md; this report.
Scratch only (not in the repo): the one-off generator of strings_sources.py and the German body trim.

## For OS / the orchestrator

- The run plan asks for R38 to be recorded in `translations/process_diary_translations.md`. I did not write the
  diaries, to avoid clashing with other agents' entries; the orchestrator should add that entry.
- The cards print the registry key "convention" as a source short name in both editions (an identifier, as in
  English). I left it unchanged.
- The German edition prints the 69 cited sources in English, by the book's stated decision. Translating their
  connecting prose as in Spanish would be a German-only decision for OS.
