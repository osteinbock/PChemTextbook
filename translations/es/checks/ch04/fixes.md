# Chapter 4 fixes (Spanish)

- **Fixer:** Spanish fix applier for Chapter 4, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch04/check_flags.md` (36 flags, 53 places; 23 should-fix, 13 suggestions) and the orchestrator's
  decisions on the checker's four "for OS" items (below).
- **Method:** a Python script read the flag file and replaced each Now string with its Proposed string (each Now
  string found exactly once); line endings kept (the CRLF file `strings/ch04_01.py` stays CRLF). Every replaced
  sentence read once afterwards. No earlier fixer run (all Chapter 4 files untracked, no `fixes.md`).

## Orchestrator decisions applied

1. **Equivalents named only at a `\term`.** Chapter 4's eight "(también …)" are each at a `\term`: kept. Where an
   equivalent was used as a plain word, the preferred form replaces it (E4 *temperatura termodinámica*, E5 *transición
   de fase*, E6 *velocidad*). E34 not applied (no `\term` at the trapezoid rule, rule of thumb, dinitrogen tetroxide).
2. **"rendimiento" only for the efficiency equivalent.** Kept in 4.3 l. 60 (`\term{eficiencia}`); E3 applied
   (*desempeño* for "performance", caption l. 79 and l. 417); "(también coeficiente de rendimiento)" removed after
   `\term{coeficiente de desempeño}` (l. 410): it is "performance" again, and the back-matter table lists it.
3. **No new subscript.** *W*<sub>igual</sub> replaced by the English *W*<sub>even</sub> in the caption of figure 4.2
   (`src/ch04_01.tex` l. 187–188) and its axis label (`strings/ch04_01.py`, FIG), explained once (R45) at its first use
   in the book, the caption: "dividido entre su valor en el reparto a partes iguales, $W_\mathrm{even}$ (del inglés
   \en{even split}), …". No other subscript in Chapter 4 outside the English book and §6a.
4. **Btu as the English has it.** E35 not applied (the English computes no metric value through `\val`).
5. **Typed alt texts (E23).** One alt text in Chapter 4 is typed in a `.tex` source (`ch04_01_arrangements`); the
   other six come from `strings/`. E23's proposal measured 166 characters (limit about 150; English 154), so it was
   shortened further, keeping every element: "Esquema: \val{s41-four-total} maneras de repartir cuatro moléculas en
   las mitades de una caja, apiladas por cuántas hay a la izquierda; el reparto igual da la pila más alta." (155
   characters, values expanded). Strings alt texts after E13 and E24: 142–153 characters.

## Applied (as proposed)

E1, E2, E3 (a, b), E4, E5, E6, E7, E8 (a, b), E9 (a, b, c), E10 (a, b), E11, E12, E13, E14, E15 (a–d), E16 (a, b),
E17, E18 (a, b), E19 (a, b), E20, E21, E22, E24, E25, E26 (a–d), E27, E28, E29, E30, E31 (a, b), E32, E33.

## Applied with a change

- **E23:** shortened further (decision 5 above).
- **E36:** applied together with decision 2: `\term{coeficiente de desempeño}, COP (del inglés \en{coefficient of
  performance}), el calor …` (the equivalent dropped, the English expansion added, R59c).

## Not applied

- **E34 (a, b, c):** decision 1 (no `\term` at these places; the equivalents are not named in the text).
- **E35:** decision 4 (Btu kept as in the English; no words or value added).

## Build and gate

- **Build** `.\build_es.ps1 -Chapters 04 -Job es_fix04` (slot 2; 8.8 min): no LaTeX error, 0 overfull boxes in
  `es_fix04.log`, 0 English fallbacks. The two new `\en{}` spans print as `lang="en"` in the HTML (4.1, 4.3).
- **Gate** `.\gate_es.ps1 -Chapters 04 -Job es_fix04`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, `/Lang` es; axe 48
  runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 5; numbers 13 files, 0 problems; labels 85, 0 differ;
  English fallbacks 0; English left 0 hits, 0 allowed.
- **Collisions** (`collisions_es.py es_fix04.pdf`): 2 candidates, both the known false hit (the displayed fraction of
  Example 4.1).
- **Figures re-rendered and viewed:** `ch04_04_heptane` (E25: the axis title is two lines, "Capacidad calorífica
  dividida / entre *T*, …", no overlap) and `ch04_01_microstates` (axis label *W*/*W*<sub>even</sub>).
