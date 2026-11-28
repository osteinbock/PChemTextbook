# Chapter 9 fixes (Spanish fixer, fixer_es.md v1)

- **Fixer:** fresh agent, Spanish fixer for Chapter 9; model Claude Opus 5.5 (`claude-opus-5-5`), high effort.
- **Date:** 2026-11-24.
- **Input:** `checks/ch09/check_flags.md` (36 flags: 2 errors, 21 should-fix, 13 suggestions) and the orchestrator's
  decisions on its "for OS" items: (1) equivalents are named only at a `\term`; where the English has none (Daniell,
  lead–acid, lithium-ion), drop "(también X)" and use only the preferred form; never use an equivalent as a plain
  word; (2) fuel cell = *celda de combustible*, *pila de combustible* named once at the 9.3 `\term`; (3) the ch02
  *batería recargable* is left for the book-wide pass; (4) the nerve-figure wording follows the English meaning, and
  the English wording item goes to `english_issues.md`.
- **Method:** a Python script read the flag file and replaced each **Now** with its **Proposed** text (line breaks of
  CRLF files kept); a second run reported every flag as already applied. Every replaced sentence was read once in
  context afterward. No earlier fixer run existed (no `fixes.md`, chapter files untracked).

## Applied (35)

| Flag | File | Change |
| --- | --- | --- |
| E1 | ch09_01.tex | *en equilibrio entre los dos sentidos* → *en el límite entre los dos sentidos* (error) |
| E2 | ch09_01_solutions.tex | *en equilibrio entre funcionar* → *en el límite entre funcionar* (error) |
| E3 | ch09_opener.tex | *hace funcionar la misma química* → *lleva a cabo esa misma química* |
| E4 | ch09_01.tex | *hace funcionar su reacción* → *lleva a cabo su reacción* |
| E5 | ch09_01.tex | *hace funcionar la reacción de la celda* → *obliga a la reacción de la celda a transcurrir* |
| E6 | ch09_03.tex | *Un electrolizador hace funcionar* → *Un electrolizador lleva a cabo* |
| E7 | ch09_01.tex | "(también celda de Daniell)" dropped (decision 1) |
| E8 | ch09_03.tex | "(también acumulador de plomo)" dropped (decision 1) |
| E9 | ch09_03.tex | "(también batería de iones de litio)" dropped (decision 1) |
| E10 | ch09_01.tex | *cambio reversible* → *proceso reversible* (decision 1) |
| E12 | ch09_02.tex | 25 °C moved from the sentence front to the probe's change of potential |
| E13 | ch09_02.tex | *Su suma* → *La suma de los dos potenciales* |
| E14 | ch09_03.tex | *Los electrones toman el cable exterior, y la carga hace volver a ambos.* → *Los electrones recorren el cable exterior, y al recargar la celda ambos vuelven a su posición inicial.* |
| E15 | ch09_03_solutions.tex | *Tanto la carga de la membrana como un impulso* → *Tanto cargar la membrana como producir un impulso* |
| E16 | ch09_03.tex | *Esa oscilación viaja ... como la señal* → *Ese cambio del potencial se propaga ... y constituye la señal* (decision 4) |
| E17 | ch09_03_solutions.tex | *la hace oscilar* → *la hace variar en* |
| E18 | ch09_03_solutions.tex | *esa oscilación* → *esa variación* |
| E19 | ch09_03_solutions.tex | *solo para arrastrar la aritmética* → *solo para no perder precisión en los cálculos intermedios* |
| E20 | ch09_03.tex | *cuyos ánodo y cátodo* → *cuyo ánodo y cuyo cátodo* |
| E21 | ch09_03.tex | *hasta que el voltaje conviene al motor o a la red* → *hasta alcanzar el voltaje adecuado para el motor o la red* |
| E22 | ch09_03.tex | the three-*y* chain split by a period before *La pérdida* |
| E23 | strings/ch09_03.py (s93-fig-alt) | *nivel del ion potasio / sodio* → *barra del potasio / la del sodio* (decision 4; the equilibrium potentials are the solid bars of the figure) |
| E24 | strings/ch09_03.py (s93-fig-long) | *nivel del ion potasio* → *potencial de equilibrio del ion potasio* (decision 4) |
| E25 | strings/ch09_03.py (s93-fig-long) | *nivel del ion sodio* → *potencial de equilibrio del ion sodio* (decision 4) |
| E26 | ch09_01.tex | *Dejemos que la reacción avance* → *Supongamos que la reacción avanza* (suggestion) |
| E27 | ch09_01.tex | *un fundido* → *una sustancia fundida* (suggestion) |
| E28 | ch09_01.tex | *sobre un platino sumergido* → *sobre platino sumergido* (suggestion) |
| E29 | ch09_03.tex | *ningún margen así ampara a una pila de ion litio* → *una pila de ion litio no cuenta con ese margen* (suggestion; the following *Su electrolito* still points to the lithium-ion cell) |
| E30 | ch09_03.tex | *los metales desnudos* → *los metales por sí solos* (suggestion) |
| E31 | ch09_03.tex | *Una celda en funcionamiento* → *Una celda real* (suggestion; English "A working cell", the practical cell against the bare-metal estimate) |
| E32 | ch09_02.tex | *sustituye al coeficiente del ion cloruro por sí solo* → *sustituye al coeficiente de actividad individual del ion cloruro* (suggestion, **modified**: the proposed *del ion cloruro aislado* can read as an isolated, gas-phase ion; *coeficiente de actividad individual* is the standard Spanish for the single-ion coefficient, English "the coefficient of the chloride ion alone") |
| E33 | ch09_01.tex | *Esta es la ley de Faraday de la electrólisis de la química general* → *Es la ley de Faraday de la electrólisis que se estudia en química general* (suggestion) |
| E34 | ch09_02_solutions.tex | second *con una precisión de* → *quede determinado hasta* (suggestion) |
| E35 | ch09_02.tex | Nernst-slope sentence reordered: verb and amount together, the value in its own clause (suggestion) |
| E36 | ch09_03.tex | *se las arregla a unos* → *funciona a unos* (suggestion) |

## Not applied (1)

| Flag | Reason |
| --- | --- |
| E11 | `ch02_01_practice.tex`, outside this chapter; orchestrator decision 3 leaves *batería recargable* in 2.1 to the book-wide pass. |

## Other edits

- `checks/ch09/english_issues.md`: item 2 added, the nerve-figure "potassium ion level" / "sodium ion level" wording
  (checker's "Source wording?" 1; orchestrator decision 4). The checker's "Source wording?" 2 was already item 1.

## Build and gate

- `.\build_es.ps1 -Chapters 09 -Job es_fix09` (slot 4): print and HTML done in 8.0 min; Spanish HTML pass 0 problems;
  0 English fallbacks; 0 overfull `\hbox` in `es_fix09.log`.
- `.\gate_es.ps1 -Chapters 09 -Job es_fix09`: **GATE PASSED**, all 7 checks. veraPDF `PASS ... es_fix09.pdf ua2`, PDF
  /Lang es; axe 44 runs, 0 violations, 0 pages wider than 320 px (reflow FAIL 0, OVERHANG 0, OK-SCROLL 1: the Ch9.S2
  table in its focusable scroll container, as designed); numbers_es 10 files, 0 problems; labels_es 57 labels, 0 differ;
  English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix09.pdf`: 1 candidate, the same false hit the checker recorded ("(ejemplo 9.3). Es 15 mV":
  parenthesis, then a new sentence).
