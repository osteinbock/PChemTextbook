# Fixes, Chapter 0 (Spanish, from English 2.1)

- **Fixer:** role `agents/fixer_es.md` v1; model Claude Opus 5.5 (`claude-opus-5-5`), high effort. Fresh agent.
- **Date:** 2026-11-24.
- **Input:** `checks/ch00/check_flags.md` (41 flags: 24 should-fix, 17 suggestions, 3 of them "for OS").
- **Orchestrator decisions on the "for OS" items:** (1) volt and ampere stay as SI names, as joule and watt (OS's
  item 9); "electronvoltio" stays, open for the native reviewer. (2) Reciprocal time units: the checker's proposal
  where it has one, otherwise "por día", "por hora" in words, with the unit symbols unchanged. (3) OS's German rule P2
  applies: no semester count.
- **Method:** one Python script (exact string replacement; CRLF-aware); every replacement found exactly once; every
  replaced sentence read again afterward and checked against `book/src/ch00_*`.

## Applied (40 flags, 51 replacements)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `ch00_opener.tex` | "dan una película de unos … de espesor, una estimación" → "dan para la película un espesor de unos …, que es una estimación" |
| E2 | `ch00_opener.tex` | for OS, decision (3): "en dos semestres de cálculo" → "en el cálculo diferencial e integral" |
| E3 | `ch00_01.tex` | "(que a menudo se llama …)" → "(magnitud que a menudo se llama …)" |
| E4 | `ch00_01.tex` | "la fuerza que acelera un kilogramo en un metro por segundo al cuadrado" → "la fuerza que comunica a un kilogramo una aceleración de un metro por segundo al cuadrado" |
| E5 | `ch00_01.tex` | "que resulta de dividir … por ella" → "que se obtiene al dividir … por esa entrada" |
| E7 | `ch00_01.tex` | "conocida de la química" → "que ya se conoce de la química" |
| E8 | `ch00_01.tex` | "resulta en" → "queda expresado en" |
| E9 | `ch00_01.tex` | "en un solo evento" → "de una sola vez" |
| E10 | `ch00_01.tex` | "temperatura indicada" → "temperatura dada" |
| E11 | `ch00_01.tex` | caption table 0.1: "que este libro usa más" → "que más usa este libro" |
| E12 | `strings/ch00_01.py` | figure 0.1 label "(media)" → "(valor medio)" |
| E13 | `ch00_02.tex` | "que solo depende del" → "que depende solo del" |
| E14 | `ch00_02.tex` | "un fragmento de matemáticas con" → "un enunciado matemático con" |
| E15 | `ch00_02.tex` | "crece de forma continua con $x$" → "crece siempre al aumentar $x$" |
| E16 | `ch00_02.tex` | "solo difieren en" → "difieren solo en" |
| E17 | `ch00_02.tex` | "da como su logaritmo natural $n\ln10$" → "da $n\ln10$ como su logaritmo natural" |
| E18 | `ch00_02.tex` | "Ella misma es una curva" → "Esta pendiente es también una curva" |
| E19 | `ch00_02.tex` | v_rms sentence split in two as proposed |
| E20 | `ch00_02.tex` | "Antes de evaluarla" → "Antes de que la evaluemos" |
| E21 | `ch00_02.tex` | "Solo está determinada salvo una constante sumada" → "Queda determinada salvo una constante aditiva" |
| E22 | `ch00_02.tex` | "se lee en presiones medidas con una cuerda corta" → "se obtiene trazando una cuerda corta entre presiones medidas" |
| E23 | `ch00_02.tex` | for OS, decision (2), checker's proposal: l. 46 "unidades de tiempo recíproco" → "unidades de inverso de un tiempo"; l. 49 "en días recíprocos" → "en `\si{\per\day}`" (prints d⁻¹ as the checker proposed, no typed digit); l. 151 "dividido por un tiempo recíproco" → "dividido por el inverso de un tiempo"; l. 254 "en horas recíprocas" → "en `\si{\per\hour}`" (the checker's pattern for the hour) |
| E24 | `ch00_02_practice.tex` | "corresponde a tiempos posteriores en más de … al máximo?" → "queda a más de … después del máximo?" |
| E25 | `ch00_02_practice.tex` | "y evalúela." → "y calcule el valor de esa segunda derivada." |
| E26 | `ch00_02_solutions.tex` | "la mitad de deprisa que" → "la mitad que" |
| E27 | `ch00_03.tex` | "se consume con mucha más facilidad de la que se forma" → "se consume mucho más fácilmente de lo que se forma" |
| E28 | `ch00_03.tex` | "Una lectura frecuente de una aproximación es que se trata de un error" → "Es frecuente entender una aproximación como un error" |
| E29 | `ch00_03.tex` | "espera ser corregido" → "haya que corregir" |
| E30 | `ch00_03.tex` | "la calma de las olas" → "cómo calmar las olas" |
| E31 | `ch00_03.tex` | "La película que justo detenía su movimiento" → "La película que apenas bastaba para detener su movimiento" |
| E32 | `ch00_03.tex` | "y la publicó en" → "y publicarla en" |
| E33 | `ch00_03.tex` | "acotamos el trabajo de un gas que se expande entre dos rectángulos antes de" → "acotamos entre dos rectángulos el trabajo de un gas que se expande, antes de" |
| E34 | `ch00_03.tex` | Fermi sentence split after "de la explosión." |
| E35 | `ch00_03.tex` | "la pulverización fina se seca" → "las gotitas se secan" |
| E36 | `ch00_03.tex` | "una fuerza que la hace volver, proporcional a" → "una fuerza recuperadora proporcional a" |
| E37 | `ch00_03.tex` | "La exponencial es ella misma una aproximación" → "La propia exponencial es una aproximación" |
| E38 | `ch00_03.tex` | "indulgente" → "tolerante" |
| E39 | `ch00_03.tex` | "es correcta dentro de un 1 %" → "tiene un error menor que el 1 %" |
| E40 | `ch00_03_practice.tex` | "comprobar su aritmética" → "comprobar la aritmética de Rayleigh"; "su resultado es fiable hasta unas dos" → "ese resultado solo tiene unas dos cifras fiables" |
| E41 | `strings/ch00_03.py` | alt text "según la altitud" → "en función de la altitud" |

## Not applied

- **E6** (`ch00_01.tex:230`, "un volt" → "un voltio"): for OS; decision (1) keeps volt and ampere as SI names, like
  joule and watt. "electronvoltio" left as it is, open for the native reviewer.

## Build and gate

- Slot: `build/locks/slot4` (slots 1–3 taken; slot 4 opened by the orchestrator), removed after the gate.
- `.\build_es.ps1 -Chapters 00 -Job es_fix00`: done in 8.7 min, 0 English fallbacks, Spanish HTML pass 0 problems;
  0 overfull boxes in `es_fix00.log`. The new units print as d⁻¹ and h⁻¹.
- `.\gate_es.ps1 -Chapters 00 -Job es_fix00`: **GATE PASSED.** veraPDF PASS (ua2), `/Lang` es; axe 44 runs,
  0 violations; reflow 11 pages, FAIL 0, OVERHANG 0 (one OK-SCROLL table in 0.3); numbers_es 10 files, 0 problems;
  labels_es 48 labels, 0 differ; English fallbacks 0; English left 0 hits, 0 allowed.
- `collisions_es.py es_fix00.pdf`: 5 candidates, the same false hits the checker listed (table 0.2 columns, the
  stacked fractions (4.184 kJ)/(1 kcal) twice and (51 J)/(2.6 × 10³ J mol⁻¹)).
