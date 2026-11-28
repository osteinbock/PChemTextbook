# Chapter 5 fixes (Spanish)

- **Fixer:** Spanish fix applier for Chapter 5, Claude Opus 5.5 (`claude-opus-5-5`), high effort; role
  `translations/es/agents/fixer_es.md` version 1. Date 2026-11-24.
- **Input:** `checks/ch05/check_flags.md` (60 flags: 1 error, 46 should-fix, 13 suggestions) and the orchestrator's
  decisions on the checker's four "for OS" items and on two term-base points (below).
- **Method:** one Python script (exact string replacement, CRLF/LF kept, each Now string found exactly once), then
  every replaced line read again in context.

## Orchestrator decisions applied

1. *Molar Gibbs energy* = *energía libre de Gibbs molar* (follows OS 7). The running text already used it; the 5.3
   axis label (`strings/ch05_03.py`) "Aumento de energía libre molar" → "Aumento de energía libre de Gibbs molar".
   The `\term` *energía libre molar estándar* (approved row "standard molar Gibbs energy") is unchanged.
2. *Δ symbols are masculine* ("el ΔH", read "el delta …"). This reverses flag E14, which proposed the feminine;
   E14 (a)–(f) were already masculine and stay. The feminine forms were changed instead (G1–G11):
   - G1 `ch05_01.tex:513` *ΔrG° es negativa* → *negativo*
   - G2 `ch05_01.tex:545` *ΔfG° = … calculada* → *calculado*
   - G3 `ch05_01.tex:476` *obtenga ΔrH° … y combínela* → *combínelo*
   - G4 `ch05_01_practice.tex:26` *es negativa ΔrG°* → *es negativo*
   - G5 `ch05_01_solutions.tex:46` *ΔrG° es negativa* → *negativo*
   - G6 `ch05_01_solutions.tex:60` *Ambas son positivas* (ΔvapH°, ΔvapS°) → *Ambos son positivos*
   - G7, G8 `ch05_01_solutions.tex:127–128` *ΔrH° positiva*, *ΔrS° positiva* → *positivo*
   - G9 `ch05_02_practice.tex:25` *calcule ΔS y compárela* → *compárelo*
   - G10 `ch05_03.tex:373` *cuya ΔrH°* → *cuyo*
   - G11 `ch05_03_practice.tex:58` *Use una ΔrH° constante* → *Use un*
   Clitics that point to a feminine noun, not to a Δ, were left (*compárela* = la temperatura in
   `ch05_01_practice.tex:37`, = la contribución in `ch05_04_practice.tex:17`; *la desplaza* = la presión in
   `ch05_03_solutions.tex:84`).
3. *Fuel cell*: only *celda de combustible* in Chapter 5; no *pila de combustible* occurs (checked). No change.
4. *Temperatura de cruce*: kept; listed for the native reviewer.
5. *Escaping tendency*: `ch05_04.tex:73` “tendencia de escape” → “tendencia a escapar” (new term-base row).
6. Equivalents only at a `\term`: the chapter's two "(también …)" (energía de Helmholtz, energía de Gibbs) are at
   their `\term`; no plain-word equivalents found. No change.

## Flags

**Applied as proposed (59):** E1–E13 and E15–E60 (all errors, should-fix and suggestions except E14). Notes:

- E35: the comma after *de modo que* (line 169, before the moved *al calentarlo*) added with the flag.
- E59: the second half of the table note made parallel as well (*y cal a calcita es* → *y la de cal a calcita es*).
- E60: *términos del virial superiores* → *términos del virial de orden superior* in all four places
  (`ch05_04.tex:269–270`; `ch05_04_solutions.tex:66–67, 97, 121–122`).
- E57: six CSV cells, *phi* → *φ*.
- E15: `\opchemesCommonMisconception` typed in the text (the macro the box title uses); the build checks it.
- E48: the two `\val` keys swap order; keys unchanged.

**Not applied (1):** E14 (feminine Δ agreement), overruled by orchestrator decision 2; see G1–G11 above.

## Build and gate

- `.\build_es.ps1 -Chapters 05 -Job es_fix05` (slot 2, 11.6 min): veraPDF `PASS … es_fix05.pdf ua2`; 0 English
  fallbacks; Spanish HTML pass 0 problems; 0 overfull boxes in `es_fix05.log`.
- `.\gate_es.ps1 -Chapters 05 -Job es_fix05`: **GATE PASSED** (all 7 checks): veraPDF UA-2 pass, /Lang es; axe 48
  runs, 0 violations, 0 pages wider than 320 px (reflow FAIL 0; one OVERHANG and two OK-SCROLL tables in 5.4, wide
  data tables in focusable scroll containers); numbers_es 13 files, 0 problems; labels_es 94 labels, 0 differ;
  English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix05.pdf`: 0 candidates.
- The longer 5.3 axis label (decision 1) rendered and viewed in `build/figures/ch05_03_pressure.pdf`: it fits the
  figure height, no clipping.

## For the native reviewer

- *temperatura de cruce* (5.1, crossover temperature): kept per orchestrator decision 4; no Spanish source found for
  the name (checker's "for OS" 4).
