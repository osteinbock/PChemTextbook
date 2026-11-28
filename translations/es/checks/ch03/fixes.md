# Chapter 3 fixes (Spanish)

- **Fixer:** Spanish fix applier, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch03/check_flags.md` (51 flags: 19 should-fix, 32 suggestions, no errors), with the
  orchestrator's decisions: (1) E51, term base row "balanced (chemical equation)" = *balanceada*; every
  *ajustada* meaning "balanced" in Chapter 3 becomes *balanceada*; (2) flags for OS or the native reviewer stay.
- **Method:** one Python script (exact string replacement, each Now string found exactly once); every replaced
  sentence reread in the diff afterwards. CRLF line endings of `strings/ch03_02.py` and `ch03_03.py` kept.

## Applied (all 51 flags)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `src/ch03_02.tex` key idea | *más aproximadas* → *menos precisas* (the chapter summary takes the key idea) |
| E2 | `src/ch03_02.tex` | *más aproximada* → *menos precisa* |
| E3 | `src/ch03_02.tex` table note | *medidas con la ecuación* → *medidas, mediante la ecuación* |
| E4 | `src/ch03_03.tex` caption fig. 3.4 | *que la rodea* → *que rodea la bomba* |
| E5 | `src/ch03_02.tex` | *, que tienen en cuenta* → *; esos factores tienen en cuenta* |
| E6 | `src/ch03_02.tex` | *que es de nuevo* → *lo que muestra de nuevo* |
| E7, E8 | `src/ch03_01.tex` | *se evapora al vapor / al gas* → *se convierte en el vapor / Cuando, a la misma temperatura, se convierte en el gas* |
| E9 | `src/ch03_03.tex` | *evaporación al vapor* → *conversión en el vapor* |
| E10 | `src/ch03_03_practice.tex` | as proposed; plus a closing comma after *(vapor saturado)*, needed once the opening comma is there |
| E11 | `src/ch03_01.tex` caption fig. 3.1 | *es igual a la suma de las entalpías …, puestas* |
| E12 | `src/ch03_01.tex` | *aquí hasta* → *en este caso para dar* |
| E13 | `src/ch03_01_practice.tex` | *el agua que se forma en la combustión* |
| E14 | `src/ch03_03.tex` | *conocida de los cursos de química general* |
| E15 | `src/ch03_03.tex` | first *explica* → *muestra* |
| E16 | `src/ch03_02.tex` | *habría introducido un error mucho mayor que el de promediar los enlaces* |
| E17 | `src/ch03_02.tex` | *es decir, del* → *es decir, en un* |
| E18–E21 | `strings/ch03_02.py` long descriptions | comma before *de #0*; *rotulada con el valor más*; *baja directamente … a los productos*; *por debajo de él* |
| E22, E23 | `strings/ch03_03.py` | *siguiendo la fracción de proteína desplegada*; CSV head *Fracción de proteína desplegada* |
| E24–E26 | `src/ch03_01.tex`, `_practice`, `_solutions` | *empujar hacia atrás* → *desplazar* (*sirve para desplazar*, *se emplea en desplazar*, *que desplazan*) |
| E27 | `src/ch03_01_practice.tex` | *escapa venciendo la presión atmosférica* |
| E28 | `src/ch03_01.tex` | *Este libro usa siempre $^\circ$.* |
| E29 | `src/ch03_01.tex` | *sustancias mismas* |
| E30, E31 | `src/ch03_opener.tex`, `src/ch03_02.tex` | *salen de* → *se obtienen de* |
| E32 | `src/ch03_opener.tex` | *y lleva esos valores a otras temperaturas* |
| E33 | `src/ch03_02.tex` | *ambos lados de toda ecuación balanceada contienen los mismos elementos en las mismas cantidades* (*balanceada* per decision 1). Also, in the next sentence, *que les asignemos* → *que asignemos a los elementos*: after the reorder *les* could point to *las mismas cantidades* or *ambos lados* (pronoun rule) |
| E34 | `src/ch03_02.tex` | *tiene la mitad de su masa en oxígeno* |
| E35 | `src/ch03_02.tex` | *da la propia $\Delta_\mathrm{f}H^\circ$* |
| E36 | `src/ch03_02.tex` | *romper* → *descomponer* |
| E37 | `src/ch03_02.tex` | *fallan gravemente* |
| E38 | `src/ch03_02_practice.tex` | *…predeciría la estimación? Compare la diferencia con …* |
| E39 | `src/ch03_02_solutions.tex` | *forma, como la del metano, un solo $\mathrm{CO_2}$* |
| E40 | `src/ch03_02_solutions.tex` | *es decir,* → *un valor* |
| E41 | `src/ch03_03.tex` | *Elevar en … K la temperatura de la síntesis del amoníaco cambia* |
| E42 | `src/ch03_03.tex`; `src/ch03_03_solutions.tex` (2 places, as the flag notes) | *a lo largo de* → *en un intervalo de*; in the solution *a lo largo de los últimos* → *en los últimos* |
| E43–E45 | `src/ch03_03.tex`, `src/ch03_01.tex`, `src/ch03_03_solutions.tex` | *solo* moved before the phrase it restricts |
| E46 | `src/ch03_03.tex` | *un valor pequeño frente a* |
| E47, E48 | `src/ch03_03_practice.tex`, `_solutions` | *durante todo el camino hasta* → *directamente hasta* |
| E49 | `src/ch03_03_solutions.tex` | *a menos de* → *a solo* |
| E50 | `src/ch03_03.tex` long description | *la tapa roscada y de la tapa de la camisa* |
| E51 | `src/ch03_01.tex:181`, `ch03_02.tex:45` (with E33), `ch03_02.tex:157`, `ch03_02_practice.tex:14` | *ajustada* → *balanceada* (decision 1); no *ajustada* left in Chapter 3, and no *ajustado* for a fitted curve or parameter was touched (there is none in the chapter) |

No `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder `#n` changed; no number typed.

## Not applied

None.

## Left for OS or the native reviewer (decision 2, unchanged)

- Unit names *volt*, *ampere* (`ch03_03_solutions.tex`, electrical calibration): Spain says *voltio*, *amperio*.
- Δ_unf as *despliegue* (term base §6a row open): sources write *desplegamiento*, *desnaturalización*.
- "Excess heat capacity" = *capacidad calorífica de exceso*: perhaps *capacidad calorífica en exceso*.
- Source wording (English 2.2 candidates): `book/src/ch03_02.tex:418` "would have cost far more"; `book/src/ch03_03.tex:344`
  "the two routes cost the same".

## Build and gate (job `es_fix03`)

- `build_es.ps1 -Chapters 03 -Job es_fix03`: exit 0; LuaLaTeX log 0 overfull boxes; LaTeXML "No obvious problems";
  Spanish pass 0 problems; English fallbacks 0.
- `gate_es.ps1 -Chapters 03 -Job es_fix03`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, `/Lang es`; axe 44 runs,
  0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 0, OK-SCROLL 4; numbers_es 10 files, 0 problems;
  labels 57 compared, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix03.pdf`: 3 candidates, all the false hits the checker already named (two stacked
  fractions in Example 3.3, "24.0 h = 8.64 × 10⁴ s" in a solution); the fourth earlier candidate no longer appears.
