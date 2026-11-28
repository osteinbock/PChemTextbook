# Chapter 2 fixes (fixes.md)

- **Fixer:** Spanish fixer (role `translations/es/agents/fixer_es.md` v1), a fresh agent. Model Claude Opus 5.5
  (`claude-opus-5-5`), high effort. Date 2026-11-24.
- **Input:** `checks/ch02/check_flags.md` (45 flags: 1 error, 25 should-fix, 19 suggestions), applied with a Python
  script (exact string replacement, each Now text found exactly once); every replaced sentence read once afterward.
- **Orchestrator decisions:** (1) Chapter 0 already names "julio" and "vatio", so the second naming here is removed
  (E8). (2) "ecuación balanceada": no *ajustada/ajustado* meaning "balanced" occurs in Chapter 2; the two
  *polinomios ajustados* in `src/ch02_03.tex:227, 234` are fitted polynomials and stay. (3) "densidad molar": the
  English chapter has no "amount density"; nothing to change. (4) "For OS" items stay (below).

## Applied

| Flag | File(s) | Change |
| --- | --- | --- |
| E1 (error) | `ch02_05.tex`, `ch02_05_practice.tex`, `ch02_04_practice.tex` | determiner added: *El nitrógeno*, *El dióxido de carbono*, *Una muestra de nitrógeno* |
| E2 | `ch02_01.tex` | *no el estado en que acaba el sistema* |
| E3 | `ch02_02.tex` | *crece de forma monótona* |
| E4 | `ch02_04.tex`, `ch02_04_solutions.tex` | *más pronunciada* for "steeper" |
| E5 | `ch02_01.tex` | commas removed around *en reposo en su conjunto* |
| E6 | `ch02_03_practice.tex` | *Explique la diferencia mediante la primera ley* |
| E7 | `ch02_05.tex` | *los datos en que se basa la tabla* |
| E8 | `ch02_01.tex` | *(también vatio)* and *(también julio)* removed (orchestrator decision 1) |
| E9 | `ch02_02.tex` | *presión externa* three times before the `\term` |
| E10 | `ch02_02.tex` | *La regla del logaritmo de un cociente, con …, da* |
| E11 | `ch02_02.tex` | *explicar de dónde procede la energía* |
| E12 | `ch02_02.tex` (text, caption), `strings/ch02_02.py` (w22-fig-long) | *área sin rayar* |
| E13 | `ch02_02_practice.tex` | *sistema idealizado de almacenamiento de energía por aire comprimido* |
| E14 | `ch02_05.tex` | *balance entre las atracciones* |
| E16 | `ch02_02.tex` | *alcance el equilibrio*, *vuelve al equilibrio* |
| E17 | `ch02_02.tex` | *vimos que el trabajo … es el área* |
| E18 | `ch02_02.tex` | *invierte el sentido del proceso* |
| E19 | `ch02_02.tex` | *recorriendo el mismo camino en sentido inverso* |
| E20 | `ch02_02.tex` | *desplazar la atmósfera un volumen* |
| E21 | `ch02_01.tex` | *la hace girar en remolinos* |
| E22 | `ch02_04.tex` | applied in a changed form: *, que se obtiene de la ley de los gases ideales*. The proposed *que da la ley* leaves *que* readable as subject or object ("which gives the law" / "which the law gives"), pronoun rule |
| E23 | `ch02_05.tex` | *cambia la altitud en una cantidad igual a la pendiente* |
| E24 | `ch02_05.tex` | *el aislamiento garantiza que $q=0$* |
| E25 | `ch02_05.tex` | *Al agrupar en cada miembro los términos de un mismo estado* |
| E26 | `ch02_04.tex` | *para que el calor tenga tiempo de fluir* |
| E27 (sugg.) | `ch02_01_solutions.tex` (7), `ch02_05.tex` (8) | the two proposed examples plus 13 more consequence *de modo que* (all with indicative) varied to *así que* / *por lo que*, in the runs the flag names; the other files are unchanged |
| E28 (sugg.) | `ch02_02.tex`, `ch02_04.tex` | the two proposed rephrasings; the other four *Conviene notar que* stay |
| E29 (sugg.) | `ch02_01.tex`, `ch02_04.tex` | *No pasa calor a través de* |
| E30 (sugg.) | `ch02_01.tex` | *desplaza algo una cierta distancia* |
| E31 (sugg.) | `ch02_01.tex` | *los estados inicial y final* |
| E32 (sugg.) | `ch02_01.tex` | *funcione indefinidamente sin consumir nada* |
| E33 (sugg.) | `ch02_01.tex` | *vuelve a la caldera* |
| E34 (sugg.) | `ch02_03.tex:295` | *se evalúa en $b$ y se le resta su valor en $a$*; the same pattern in `ch02_03_solutions.tex:23` is left (no proposed text, and a rewrite there would restructure a sentence around three `\val` terms) |
| E35 (sugg.) | `ch02_03.tex` | *en intervalos de cientos de kelvins* |
| E36 (sugg.) | `ch02_03.tex` | *la tensión del enlace rígido del nitrógeno* |
| E37 (sugg.) | `ch02_05.tex` | *que se dilata con la temperatura se calienta* |
| E39 (sugg.) | `ch02_02.tex` | *que se deja en una habitación* |
| E40 (sugg.) | `ch02_04.tex` | *aplicar la exponencial a cada miembro* |
| E41 (sugg.) | `ch02_01_solutions.tex` | *paredes herméticas y aisladas* |
| E42 (sugg.) | `ch02_03_practice.tex`, `ch02_05_solutions.tex` | *se acerca tanto al valor de (a)*; *se acerca al valor exacto* |
| E43 (sugg.) | `ch02_04.tex` | *lo característico de un proceso isotérmico* |
| E44 (sugg.) | `strings/ch02_02.py` | *baja primero a #14 bar hasta que* |

## Not applied (for OS; they stay)

- **E15** (*estufa* against *al fuego*, `ch02_01_practice.tex:32`, `ch02_03_practice.tex:13`,
  `ch02_01_solutions.tex:54`): listed in the checker's For OS item 3 as a question for the native reviewer.
- **E38** (*velocidad* for the rate ∂p/∂T, `ch02_05.tex:119, 163, 174`): for OS; questions the term-base row "rate".
- **E45** (2.5 title *Energía interna y entalpía de las sustancias reales*): for OS and the native reader (R50).
- Checker's For OS item 4 (*gasóleo* against *diésel*): native reviewer's list, no flag.

## Build and gate

- **Build** `.\build_es.ps1 -Chapters 02 -Job es_fix02` (slot3, 10.7 min): no LaTeX error, 0 overfull boxes in
  `es_fix02.log`, 0 English fallbacks; HTML Spanish pass 0 problems.
- **Gate** `.\gate_es.ps1 -Chapters 02 -Job es_fix02`: **GATE PASSED**. veraPDF PASS (ua2), PDF `/Lang` es; axe 52 runs,
  0 violations; reflow at 320 px FAIL 0, OVERHANG 0 (OK-SCROLL 5); numbers_es 16 files, 0 problems; labels_es 94
  labels, 0 differ; English fallbacks 0; english_left 0 hits, 0 allowed.
- **Collisions** (`collisions_es.py es_fix02.pdf`): 1 candidate, the same false one the checker found ("(ec. 2.12 y"
  broken across a line).
