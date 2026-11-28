# Chapter 10, Spanish fixes (fixer_es.md v1)

- Fixer: Spanish fix applier, fresh agent, Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- Date: 2026-11-24. Input: `checks/ch10/check_flags.md` (84 flags: 1 error, 58 should-fix, 25 suggestions).
- Orchestrator rulings on the checker's "for OS" items, used here: (1) cuvette or spectroscopic cell = *cubeta*,
  *celda* only for an electrochemical cell; (2) the equivalents named once at their `\term` in 10.1-10.3 stay
  (*rapidez de reacción*, *rapidez inicial*, *método de las rapideces iniciales*, *ecuación de velocidad*,
  *constante cinética*); everywhere else only the preferred form; English "rate equation" = *ecuación diferencial
  de velocidad*, "rate law" = *ley de velocidad*, decided sentence by sentence against the English; (3) N₂O₅ may stay
  a formula in the 10.5 alt text; (4) E12 may change the 10.3 subsection title.
- Method: a Python script read the flag file and replaced each Now with its Proposed text (86 Now/Proposed pairs:
  E66 and E80 have two each), keeping each file's line endings (`ch10_04*.tex` are CRLF). Every Now was found
  exactly once. Each replaced sentence was read in context and against `book/src/ch10_*` and
  `book/compute/ch10/ch10_0[1-5].py`.

## Applied (84 of 84)

E1-E84, all exactly as proposed.

- Judged against the English: E1 ("It passes" = the data pass this check), E13-E23 (each English sentence says
  "rate equation", the differential equation, not "rate law"), E37-E38 (English "bends over"), E46-E49 ("within"),
  E50 ("is itself unchanged"), E56 ("the first few percent of a run"), E58, E67 ("it" = the technetium), E77 (the
  string continues "que da la recta", so *la que* takes *k* as feminine, as the chapter does).
- E12 changes the 10.3 subsection title to "Integración paso a paso de las ecuaciones diferenciales de velocidad";
  `checks/ch10/titles.md` updated to match (ruling 4).
- E25-E26 (*cubeta*) per ruling 1; E35 keeps N2O5 as a formula per ruling 3.
- Not applied: none. No flag touched a `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder.

## Recurring patterns, swept beyond the flags

Script over all 16 `src/ch10_*` files and `strings/ch10_0[1-5].py` for *rapidez*, *ecuación de velocidad*,
*celda*, *más frío/caliente*, *se dobla*, double *cada*, *dentro de un*, *entre medias*, *pareja*, *ella misma*,
*una a una*, *veces más*, *constante cinética*, *temperatura absoluta* and value-then-condition runs ("desde X a Y bar").

- `src/ch10_01.tex:17`: "no con qué rapidez llega allí" -> "no con qué velocidad llega allí" (ruling 2; English
  "how fast it gets there").
- `src/ch10_04.tex:110`: "con el punto más caliente a la izquierda" -> "con el punto de temperatura más alta a la
  izquierda" (pilot S10-8; English "the warmest point on the left").
- `strings/ch10_04.py` (s104-fig1-long): "desde #9 en el punto más frío (a la derecha) hasta #10 en el más caliente
  (a la izquierda)" -> "desde #9 en el punto de temperatura más baja (a la derecha) hasta #10 en el de temperatura
  más alta (a la izquierda)" (pilot S10-8).
- Left as they are: the named-once equivalents at their `\term` (10.1: lines 37, 81, 113, 114, 255; ruling 2);
  *pareja* in 10.5 line 216 and solutions line 10 (two atoms that combine: a real pair); *cada ... cada* in 10.1
  line 78 and 10.2 line 380 (two clauses, or a parallel pair, not the S10-7 pattern); "el aire ... es mucho más
  frío" (10.4 line 484: air is cold); "de #0 a #1 ..." in the long descriptions and the 10.2 and 10.4 "k a T" pairs
  (true ranges or a value with its temperature, no "desde X a Y" reading); "dentro de un cuadrado" (s101-fig2-long:
  a circle inside a square). No *celda*, *se dobla*, *ecuación de velocidad* or *temperatura absoluta* is left
  outside a `\term`.

## Build and gate

Slot 2 (23:10-23:25; the first wait on slots 1-4 was restarted on slots 1-6 at the orchestrator's message).

- `.\build_es.ps1 -Chapters 10 -Job es_fix10`: 12.8 min; print `es_fix10.pdf`, HTML `build\html_es_fix10`
  (13 pages, Spanish pass 0 problems); 0 English fallbacks; 0 overfull `\hbox` in `es_fix10.log`.
- `.\gate_es.ps1 -Chapters 10 -Job es_fix10`: **GATE PASSED**. veraPDF PASS ua2, `/Lang` es; axe 52 runs,
  0 violations; reflow 13 pages, FAIL 0, OVERHANG 0 (7 focusable table scrolls); numbers_es 16 files, 0 problems;
  labels_es 103 labels, 0 differ; fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix10.pdf`: 4 candidates, all false hits, the same four the checker saw (a display
  fraction, a figure label beside a tick, two inline equations).
