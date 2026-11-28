# Chapter 6 fixes (Spanish)

- **Fixer:** Spanish fixer for Chapter 6, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Input: `checks/ch06/check_flags.md` (39 flags) and the
  orchestrator's four decisions. Date: 2026-11-24.
- **Method:** one Python script (exact string replacement, each Now text found exactly once); every replaced
  sentence reread afterward. No earlier fixer run (the chapter's files were untouched since the translation).

## Applied (36)

Errors: E1 (both lines of `s61-fk-alt`; filled in 157 characters), E2.
Should-fix: E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E20, E21, E22, E23, E24.
Suggestions: E27, E28, E29, E31, E32, E33, E34 (filled in 153 characters), E35, E36, E37, E39.

Applied with a different wording:

- **E38** (`src/ch06_03.tex:103-104`): the proposed "se anulan las dos magnitudes" after the two symbols as
  subject repeats the subject. Applied as "Allí se anulan tanto $\Delta_\mathrm{vap}S$ como $\Delta_\mathrm{vap}V$",
  which keeps the English "both" and avoids the mixed-gender *ambas*.

## Not applied (3)

- **E25** (Figure 6.4, "líquido" on the liquid line): not fixable in the strings file. `FIG` has one entry per
  English string, and "liquid" is placed four times in three figures (`ch06_02_mu_t` panels a and b,
  `ch06_02_three`, `ch06_02_lowp`); a shared `dy` or `ha` moves the correctly placed labels too (in panel a a
  `dy` of −0.6 puts the label on the ice line; `ha="right"` puts it outside the axes), and no shorter word
  exists. Needs a per-figure override in `compute/run_es.py` (tool change, not made). **For the book-wide build
  checker.**
- **E26** (`s61-fw-long`, "mil millones de pascales" and "tres puntos triples"): orchestrator decision 3. The
  English computes both inside the long description (`10⁹` from `W_YMAX`, "three" from `NUM_WORDS`), but the
  runner exposes neither as a `#n` placeholder (only numbers are; the exponent and the number word are not), so
  there is no placeholder to use. Kept typed; correct today, stale if the script changes. For OS (tool).
- **E30** (`src/ch06_03.tex:420`, suggestion): the proposed "la pendiente … se cumple con un error de …" gives
  *pendiente* the verb *cumplirse*, which does not collocate; the current "se mantiene dentro de un pequeño
  porcentaje" is clear. Left.

## Orchestrator decisions

1. "boiling point": already as decided. `src/ch06_01.tex:121-122` reads "el \term{punto de ebullición} (también
   temperatura de ebullición)"; term-base row says `[once: yes]`; no earlier chapter names it (grep of
   `src/ch0[0-5]_*.tex`; only the table header "$T$ de ebullición/K" in 3.1, not a naming). No other plain
   "temperatura de ebullición" in Chapter 6. No change.
2. Fig. 6.4 label: see E25 (not possible in the strings file; listed for the build checker).
3. Typed number words: see E26 (the English computes them, but no placeholder exists; kept).
4. "cambio de fase" in Chapters 3 and 4: not touched. In 6.1 the one later plain use is gone (E24).

## Build and gate

- **Build:** `.\build_es.ps1 -Chapters 06 -Job es_fix06` (slot 1, 8.9 min): print `es_fix06.pdf` and HTML
  `build/html_es_fix06`; 0 English fallbacks; Spanish HTML pass 0 problems.
- **Gate:** `.\gate_es.ps1 -Chapters 06 -Job es_fix06`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, /Lang es; axe 48 runs,
  0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 0, OK-SCROLL 8; numbers_es 13 files, 0
  problems; labels 71 compared, 0 differ; English fallbacks 0; English left 0 hits.
- **Overfull boxes:** 0 (`es_fix06.log`).
- **Collisions** (`tools/collisions_es.py es_fix06.pdf`): 1 candidate, the known false hit "ecuación 6.4 y, a
  partir de ella" (R6.6 of 6.2), as in the checker's run.
