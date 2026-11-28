# Spanish Chapter 8 fixes (fixes.md)

- **Fixer:** Spanish fix applier (role `translations/es/agents/fixer_es.md` v1), a fresh agent. Model: Claude Opus 5.5
  (`claude-opus-5-5`), high effort. Date: 2026-11-24, about 22:45 ET.
- **Input:** `checks/ch08/check_flags.md` (67 flags: 1 error, 57 should-fix, 9 suggestions), and the orchestrator's
  rulings in the fixer brief: (1) *rendimiento* is fine for a yield (the once-only rule covers its efficiency sense);
  (2) *émbolo* is fine for a syringe plunger, and *disolución* is fine for the process of dissolving (never for a
  solution); (3) gas names in words apply to alt texts and long descriptions alike, within the length limits; Δ and
  K symbols are masculine.
- **Method:** one Python script (exact string replacement, each Now unique in its file; 0 not found), then every
  changed sentence read once in a word diff against a backup of the 17 files.

## Applied (64 flags)

- **Error:** E35 (*de la propia agua*).
- **Should-fix:** E1, E3, E4 (3 pairs), E5, E6 (2), E7, E8, E9, E10, E11, E12, E16–E34 (19 Δ agreements), E36, E37,
  E38, E39, E40 (2), E41 (2), E42 (2), E43 (2), E44 (2), E45, E46 (2), E47, E48 (2), E49, E51, E52 (2), E53, E54 (3),
  E55, E56, E57 (2), E58, E59, E60, E61, exactly as proposed.
- **Suggestions applied:** E2 (2 pairs; fidelity: the English leaves open whether Q is multiplied or divided), E50 (5
  typed feature names to the `strings_es.py` macros; E54 applied first, so E50's *En la práctica* edit landed in the
  moved phrase), E62 (2), E63, E64, E65, E66, E67.
- E8 applied by ruling (3): gas names in words also in long descriptions.
- Alt-text lengths after the edits (before placeholder expansion): s81-fig-alt 154, s83-f1-alt 147, s83-f2-alt 155.

## Not applied (3 flags)

- **E13** (*en la disolución de la sal* → *al disolverse la sal*): ruling (2); *disolución* here is the process of
  dissolving.
- **E14** (*empujar el émbolo* → *comprimirlo*): ruling (2); *émbolo* is fine for the syringe plunger.
- **E15** (*rendimiento* for chemical yield): the flag proposes no text change; ruling (1) settles it.

## Added by the K ruling (not in the flag file; 15 edits)

The checker flagged Δ agreements only. With K masculine (orchestrator ruling), the feminine agreements with $K$ in the
chapter were changed the same way:

| id | File | Now | New |
| --- | --- | --- | --- |
| K1 | `src/ch08_01.tex` | igual a la misma $K$. | igual al mismo $K$. |
| K2 | `src/ch08_01.tex` | $K$ es positiva sea cual | $K$ es positivo sea cual |
| K3 | `src/ch08_01.tex` | Una $K$ grande dice | Un $K$ grande dice |
| K4 | `src/ch08_01.tex` | da una $K$ un …; cambia con ella, y ambas concuerdan | da un $K$ un …; cambia con él, y ambos concuerdan |
| K5 | `src/ch08_01.tex` | son esta $K$ con | son este $K$ con |
| K6 | `src/ch08_01_practice.tex` | la nueva $K$ y | el nuevo $K$ y |
| K7 | `src/ch08_02.tex` | para la $K$ termodinámica. | para el $K$ termodinámico. |
| K8 | `src/ch08_02.tex` | Con esta $K$, la | Con este $K$, la |
| K9 | `src/ch08_03_practice.tex` | y la $K_\mathrm{b}$ del amoníaco | y el $K_\mathrm{b}$ del amoníaco |
| K10 | `src/ch08_04.tex` | con la misma $K$. | con el mismo $K$. |
| K11 | `src/ch08_04.tex` (caption) | con $K$ obtenida de | con $K$ obtenido de |
| K12 | `src/ch08_04.tex` | tiene una $K$ menor | tiene un $K$ menor |
| K13 | `src/ch08_04_solutions.tex` | eleva la $K$ …, con ella, la disociación | eleva el $K$ …, con él, la disociación |

"La constante $K$ es la misma" (8.4) agrees with *constante* and stays. A grep after the edits finds no feminine
article or adjective left on a Δ or K symbol in the chapter.

## Repair after the first build

`collisions_es.py` on the first `es_fix08` build found one real hit caused by E54: "de la sección 8.3 5.0 mmol L−1
de iones hidrógeno" (section number next to the value). Reworded `src/ch08_03_practice.tex` (challenge item
acidload), same meaning, object next to its verb: "Suponga que un ácido fuerte aporta [value] de iones hidrógeno al
plasma del recuadro “\opchemesInPractice” de la sección~\ref{sec-ch08-solution}; esos iones reaccionan con el
bicarbonato y forman dióxido de carbono disuelto."

## Build and gate (`es_fix08`, slot 4, 2026-11-24 23:10–23:22 ET)

- Build: Spanish pass 0 problems; 0 English fallbacks; 0 overfull boxes in `es_fix08.log`.
- Gate: **GATE PASSED**. veraPDF PDF/UA-2 PASS (`/Lang es`); axe 48 runs, 0 violations, 0 pages wider than 320 px;
  reflow FAIL 0, OVERHANG 0, OK-SCROLL 3 (tables in focusable scroll containers, as before); numbers_es 13 files, 0
  problems; labels_es 71 compared, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix08.pdf`: 0 candidates (the 3 tick-label false hits of the translator's build are gone too).
