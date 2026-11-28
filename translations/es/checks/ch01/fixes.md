# Chapter 1 fixes (Spanish fixer, fixer_es.md version 1)

- **Fixer:** fresh agent; Claude Opus 5.5 (`claude-opus-5-5`), high effort; job es_fix01.
- **Date:** 2026-11-24.
- **Input:** `checks/ch01/check_flags.md` (E1–E51: 1 error, 32 should-fix, 18 suggestions) and the
  orchestrator's brief (decisions 1–3 below).
- **Method:** a Python script read the flag file and replaced each Now text with its Proposed text (exact match,
  each Now found once); a second script made the term replacement across line breaks. Every replaced sentence
  was read once afterward.

## Flags

**Applied as proposed (50):** E1–E27, E29–E51, every Now/Proposed pair (88 of the 91 pairs; E28's three in 1 below; 13 files), all found exactly
once. No flag touched a `\val`, `\SI` value, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder `#n`.

**Applied with a change (1):**

- E28 (`src/ch01_03_practice.tex`, P1.17 b): the proposed second sentence ended "…que se obtiene de ella",
  where *ella* can point to *la ecuación de estado de referencia* or to *una densidad* (pronoun rule, checker_es C).
  Written "…que se obtiene de esa densidad". The term replacement then turned "densidad de cantidad de sustancia de"
  in the first sentence into "densidad molar de".

**Not applied:** none. **Skipped:** none.

## Orchestrator decisions

1. **Amount density = densidad molar** (term base row added 2026-11-24). "densidad de cantidad de sustancia"
   replaced by "densidad molar" 17 times: `ch01_03.tex` 3, `ch01_03_practice.tex` 4, `ch01_03_solutions.tex` 5,
   `ch01_04.tex` 2, `ch01_04_practice.tex` 2, `ch01_04_solutions.tex` 1 (no plural, no occurrence in
   `strings/ch01_*.py`). Not in my scope and left unchanged: `backmatter/strings_data.py` line 274 (data
   collection figure label "Isoterma a {0}: presión, densidad de cantidad de sustancia y fase") and its notes
   (lines 8, 28); `termwork/tools/overrides.py`. These need the same replacement by whoever owns them.
2. **Balanced equation = ecuación balanceada**: no target in Chapter 1. The English Chapter 1 has no "balanced"
   chemical equation (the only "balance(s)" are the mercury column balancing the air pressure, 1.1, and the two
   effects balancing at the Boyle temperature, 1.4), and the Spanish has no *ajustada* for an equation.
   `ch01_01.tex` line 239 is "las líneas son rectas ajustadas a los puntos" (fitted lines), which stays, as do the
   other *ajustadas/ajuste* (fitted reference equations of state and fits: `ch01_03.tex` 52, 184, 298;
   `ch01_03_solutions.tex` 57; `ch01_04.tex` 419, 451; `strings/ch01_04.py` 105). So "balanceada (también
   ajustada)" is not named in Chapter 1; its first use, and the named-once equivalent, fall to the first chapter
   that has a balanced equation.
3. **Other "for OS" items, left as they are:**
   - Kinetic model = *teoría cinética de los gases* (term base row 1.02, approved); checker agrees it reads well.
   - "dentro de un x %" (checker's item 3): the flagged instances were applied as suggestion E37
     (`ch01_03.tex` 256, 307–308; `ch01_04.tex` 456); the remaining question (whether Spanish texts accept the
     form) is open for the native reviewer.
   - Source wording? (for the English 2.2 candidate list, not acted on here): `book/src/ch01_04.tex:218-219`
     "the powers subtract" (exponents); `book/src/ch01_03.tex:134-135` "shrinks the error by another factor
     of x"; `book/src/ch01_01.tex:159-160` "a line across a country road".

## Build and gate

- Slot: slot4 (slots 1–3 were held; the orchestrator opened slot4), removed afterward.
- `.\build_es.ps1 -Chapters 01 -Job es_fix01`: done in 9.4 min, `es_fix01.pdf` 23 pages, HTML
  `build/html_es_fix01` (12 pages, Spanish pass 0 problems); English fallbacks 0; overfull boxes 0
  (`es_fix01.log`); no LaTeX errors. Log: `build/fix01_build.txt`.
- `.\gate_es.ps1 -Chapters 01 -Job es_fix01`: **GATE PASSED**. veraPDF PASS (PDF/UA-2), /Lang es; axe 48 runs,
  0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 0, OK-SCROLL 5; numbers_es 13 files, 0 with
  problems; labels_es 88 compared, 0 differ; English fallbacks 0; English left 0 hits. Log: `build/fix01_gate.txt`.
- `collisions_es.py es_fix01.pdf`: 7 candidates on 4 lines (PDF lines 102, 116, 862, 1477), the same four
  displayed fractions (numerator next to denominator) the checker found; false hits.
