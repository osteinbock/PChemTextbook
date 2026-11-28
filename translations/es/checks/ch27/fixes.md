# Fixes, Chapter 27 (Spanish)

- Fixer: Spanish fix applier (role `translations/es/agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high
  effort. Job es_fix27, 2026-11-24.
- Input: `checks/ch27/check_flags.md` (21 flags: 1 error, 8 should-fix, 12 suggestions) and the orchestrator's rulings on
  the "for OS" items. Applied with a Python string-replacement script; every replaced sentence read once afterward.

## Flags applied (21 of 21)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `ch27_01.tex` (alt text, fig. 27.1) | *la barrera va de un nivel más bajo a otro* → *la barrera está entre los niveles más bajos* |
| E2 (error) | `ch27_01.tex` (example 27.1) | *atacado con el hidrógeno del OH en* → *atacado por el OH, con el hidrógeno de este en* |
| E3 | `ch27_01_solutions.tex` (R27.1 c) | *cualquier ν‡ dentro del límite da* → *en ese límite, cualquier ν‡ da* |
| E4 | `ch27_01.tex` | *Realizados con todas las suposiciones explícitas en* → *Con todas las suposiciones enunciadas en* |
| E5 | `ch27_01.tex` | *cuentan lo mismo* → *llevan a la misma conclusión* |
| E6 | `ch27_01.tex` | *Sin embargo, solo explica* → *Sin embargo, el recuento solo explica* |
| E7 | `ch27_02_solutions.tex` (R27.4 c) | *y lo elevaría* → *y elevaría el cociente* |
| E8 | `ch27_02_solutions.tex` (R27.4 c) | *pueden moverlo* → *pueden mover el cociente* |
| E9 | `ch27_02.tex` | *resulta quedar cerca* → *queda, por casualidad, cerca* |
| E10 | `ch27_02_solutions.tex` (R27.4 c) | *Los dos coinciden de cerca a ambas temperaturas* → *Ambos concuerdan bien a las dos temperaturas* |
| E11 | `ch27_02.tex` | *apoya que el* → *apoya la idea de que el* |
| E12 | `ch27_02_solutions.tex` | *Sí apoyan que el* → *Sí apoyan la idea de que el* |
| E13 | `ch27_01.tex` | serial comma before *y después deducimos* removed |
| E14 | `ch27_01.tex` | *se deduce de la mecánica estadística sin nada más* → *se deduce solo de la mecánica estadística* |
| E15 | `ch27_02.tex` | *traslaciones y rotaciones por separado* → *traslaciones y rotaciones independientes* |
| E16 | `ch27_02.tex` | *Las fundamentales medidas* → *Las frecuencias fundamentales medidas* |
| E17 | `ch27_02.tex` | *pasa de X, a T₁, a Y, a T₂* → *a T₁ vale X, y a T₂ vale Y* (same `\val`/`\SI` keys, reordered) |
| E18 | `ch27_02.tex` | *la incumplen* → *no la cumplen* |
| E19 | `ch27_01_practice.tex` (R27.3) | *cuatro veces degenerado* → *cuádruplemente degenerado* |
| E20 | `ch27_02_solutions.tex` (P27.11) | *está más alto que* → *está a un número de onda más alto que* |
| E21 | `ch27_01.tex` (derivation 27.1) | *dividida entre una energía por un tiempo* → *dividida entre el producto de una energía por un tiempo* |

Not applied: none. Skipped: none.

## Orchestrator rulings on the "for OS" items

1. *Ritmo* (rate at which complexes cross, s⁻¹) → term-base *velocidad*; the English says "rate" at every place, not
   "frequency", so no *frecuencia*. Eight places: `ch27_01.tex` 55, 123, 137, 151, 171, 180, 228 and
   `ch27_01_solutions.tex` 121. Gender changed with it: *el ritmo al que* → *la velocidad a la que* (55, 123), *al ritmo*
   → *a la velocidad* (137, 228), *su ritmo de salida/cruce* → *su velocidad de salida/cruce*. No *ritmo* left in the
   chapter; *rapidez* 0.
2. Box names in running text in quotation marks (as `ch21_02.tex`): `ch27_02.tex:127` *de la nota de matemáticas* → *de
   la “Nota de matemáticas”*; `ch27_02_practice.tex` 30 and 64 (P27.10, P27.14) *del ejemplo breve* → *del “Ejemplo
   breve”*.
3. Eq. 27.5 line break: left as it is.
4. Items 2–4 of the checker's "for OS" list (*región de transición*, *varias veces*, new terms): no ruling, not changed.

## Source wording

The checker's three "Source wording?" items are added to `checks/ch27/english_issues.md` as items 3–5.

## Build and gate

- Build `.\build_es.ps1 -Chapters 27 -Job es_fix27` (slot 1): exit 0, 5.6 min; Spanish HTML pass 0 problems; English
  fallbacks 0; overfull boxes in `es_fix27.log`: 0.
- Gate `.\gate_es.ps1 -Chapters 27 -Job es_fix27`: **GATE PASSED**. veraPDF PASS (PDF/UA-2), /Lang es; axe 40 runs,
  0 violations, 0 pages wider than 320 px (reflow: 0 FAIL, 2 OK-SCROLL tables); numbers_es 7 files, 0 problems;
  labels_es 37 labels, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix27.pdf`: 0 candidates.