# Fixes, Chapter 24 (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, a
  fresh agent. Input: `checks/ch24/check_flags.md` (27 flags, 2026-11-24T23:09 ET) and the orchestrator's rulings on
  its four "for OS" items.
- **Date:** 2026-11-24. Applied with a Python script (exact string replacement, each Now string checked unique in its
  file); every replaced sentence read once afterward.

## Applied (26 flags, 40 replacements)

- **Error:** E13 (*Con el … medido*, Δ masculine).
- **Should-fix:** E4, E5, E6, E7, E8, E9, E12, E14, E15, E16, E17, E19 (all ten occurrences), E20, E21, E24 (both
  strings), E25 (both strings, placeholders moved as R61 allows), E26 (alt and long description).
- **Suggestions:** E2, E3, E10, E11, E18, E22 (both), E23 (both). Each makes the Spanish clearer without changing the
  English meaning.
- **E1, applied with a change:** the proposed *invierten su orientación* leaves *su* able to point to the subject
  *las ondas de radio*, the same pronoun problem the flag removes. Applied as *invierten la orientación del núcleo*
  (English: "radio waves at the Larmor frequency flip it", *it* = the nucleus).
- **E11 (title):** the box title in `src/ch24_02.tex` is now *La rotación en torno al enlace amida de un repelente de
  insectos*; `checks/ch24/titles.md` (not a fixer file) still lists the old title for OS's list.

## Orchestrator rulings on the "for OS" items

1. *Factor g*: the translator's choice stands; nothing changed.
2. *El agente*: replaced by the term base's preferred form *medio de contraste* as E19 proposes (once *este*, where
   the full noun stands in the same sentence). No *agente* is left in the chapter except the named-once equivalent at
   the `\term` in 24.3.
3. Subscript w in *T*<sub>1,w</sub>: the English uses w for white matter (*T*<sub>1,g</sub> for gray), not for water.
   The Spanish already keeps w and explains it once, "(w, del inglés *white*)", in `src/ch24_03_practice.tex`; kept
   unchanged.
4. E27 (*Solución de* in the HTML tooltips, `strings_es.py`): not applied; fixed in the build by the orchestrator.

## Not applied

- E27 only (see ruling 4).

## Build and gate

- Slot 2 (taken after about 4 minutes of waiting, removed after the gate).
- `.\build_es.ps1 -Chapters 24 -Job es_fix24`: PDF and HTML built (7.3 min); Spanish pass 0 problems; 0 English
  fallbacks; 0 overfull hboxes in `es_fix24.log`.
- `.\gate_es.ps1 -Chapters 24 -Job es_fix24`: **GATE PASSED**. veraPDF PASS (ua2), /Lang es; axe 44 runs, 0
  violations, 0 pages wider than 320 px (3 tables scroll in their focusable container, as allowed); numbers_es 10
  files, 0 problems; labels_es 58 labels, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix24.pdf`: 1 candidate, the same false one as in the check ("1.3 ppm, 166 Hz 1": the fat
  label of Figure 24.5 followed by an axis tick).
