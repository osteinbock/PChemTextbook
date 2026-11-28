# Fixes applied: German Chapter 13

Fixer (`agents/fixer_de.md`, version 2), Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Input: `checks/ch13/lang_flags.md` (27 flags: 2 errors, 18 should-fix, 7 suggestions). Applied by script
(exact string replacement, each Now text found exactly once; guard that no `\val`, `\label`, `\ref`, `\eqref` key or
number changes). Each replacement was read in context before writing.

## Applied (27 of 27, 47 replacements)

- Errors: L1, L2.
- Should-fix: L3 (a–c), L4, L5 (a, b), L6, L7, L8 (a, b), L9 (a, b), L10 (a–c), L11 (a, b), L12, L13, L14,
  L15 (a, b), L16, L17, L18, L19 (a–d), L20 (a–f, `strings/ch13_04.py`; `compute/run_de.py ch13_04` rerun).
- Suggestions: L21 (a–c), L22 (a, b), L23, L24, L25, L26, L27.

## For OS items (provisional choices from the orchestrator's brief)

1. V_s: the one-time explanation of the subscript s stays (L8 only moves it next to its term).
2. Fraunhofer plate: ch13_03.tex, long description of Figure 13.3: „quer in deutscher Schreibschrift geschrieben" →
   „quer in Kurrentschrift geschrieben" (stil_de.md §3b). „Schreibschrift-Großbuchstaben" for the English "script
   capitals" B, C, D, E is left as is.
3. „Portion" for a packet of light: kept, no change.

## Not applied / skipped

None.

## Build (`build_de.ps1 -Chapters 13 -Job de_ch13_fix`)

- Print: `de_ch13_fix.pdf`, veraPDF `PASS ... de_ch13_fix.pdf ua2`; 0 overfull boxes in the log.
- `collisions_de.py de_ch13_fix.pdf`: 0 candidates.
- `numbers_de.py ch13`: 13 files, 0 with problems.
- HTML: `build\html_de_ch13_fix`, LaTeXML "No obvious problems"; German pass: 12 pages, 0 problems, decimals still
  split 0.
- English fallbacks: 0. No LaTeX errors; build time 19.5 min. The gate (`gate_de.ps1`) was not run.
