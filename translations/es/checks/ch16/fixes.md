# Chapter 16 fixes (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort; a
  fresh agent.
- **Date:** 2026-11-24, from 22:50 ET.
- **Input:** `checks/ch16/check_flags.md` (26 flags: 2 errors, 13 should-fix, 11 suggestions). No earlier fixer run on
  these files.
- **Method:** one Python script (exact string replacement, line endings preserved; `strings/ch16_03.py` keeps CRLF and
  still parses). Each flag checked against the English 2.1 in `book/src/` before applying; every replaced sentence read
  once afterward.

## Applied (25 flags, 26 replacements)

| Flag | Severity | File | Change |
| --- | --- | --- | --- |
| E1 | error | src/ch16_02.tex | *función de onda real* → *función de onda verdadera* |
| E2 | error | src/ch16_02.tex | *las dos primeras derivadas* → *los dos términos con derivadas primeras* |
| E3 | should-fix | src/ch16_03.tex | *por encima de los polos* → *a pasar por los polos* |
| E4 | should-fix | src/ch16_03.tex | *su escalera de rotación sea ancha* → *los escalones de su escalera de rotación sean grandes* |
| E5 | should-fix | src/ch16_01.tex | *Un anillo un … % más ancho* → *Un anillo con un radio un … % mayor* (`\val` unchanged) |
| E6 | should-fix | src/ch16_01.tex | *el cambio de fase* → *la variación de la fase* |
| E7 | should-fix | src/ch16_02.tex (long description, fig. 16.3) | *perpendicular a a y a b* → *perpendicular tanto a la flecha a como a la flecha b* |
| E8 | should-fix | src/ch16_02.tex (same) | *x hacia la derecha, y hacia arriba y z* → *el eje x …, el eje y … y el eje z* |
| E9 | should-fix | strings/ch16_03.py (s163-fig1-long) | *x, y y z* → *el eje x, el eje y y el eje z* |
| E10 | should-fix | src/ch16_01.tex | apposition → *y forman una \term{corriente de anillo}* (`\term` unchanged) |
| E11 | should-fix | src/ch16_03.tex | *las funciones que llevan los* → *las funciones propias a las que corresponden los* |
| E12 | suggestion | src/ch16_02.tex | *llevan los tres valores* → *tienen los tres valores* |
| E13 | suggestion | src/ch16_02.tex | *que llevan estos valores* → *con estos valores* |
| E14 | should-fix | src/ch16_01_solutions.tex | *la misma forma, girada* → *la misma forma y están girados* (agrees with *patrones*) |
| E15 | should-fix | src/ch16_01.tex (Math note) | *El cuadrado del módulo,* → *… es*; dropped the typed *vale 1* (the English has no typed 1) |
| E16 | should-fix | src/ch16_03.tex | *sección~\ref{…} que depende* → *sección~\ref{…}, pero que depende* |
| E17 | suggestion | src/ch16_02.tex | *nunca atrapa el vector a lo largo de él* → *nunca consigue que el vector quede a lo largo del eje* |
| E18 | suggestion | src/ch16_02.tex | *choque* → *conflicto* |
| E19 | suggestion | src/ch16_02.tex | *da tumbos* → *da vueltas* |
| E20 | suggestion | src/ch16_03.tex | *más frío que la temperatura ambiente* → *más frío que un gas a temperatura ambiente* |
| E21 | suggestion | src/ch16_01.tex (caption, fig. 16.1) | *por claridad* → *para mayor claridad* |
| E22 | suggestion | src/ch16_01.tex | *un momento propio* → *un momento que le es propio* |
| E23 | suggestion | src/ch16_01.tex | *muy por debajo del intervalo visible* → *a longitudes de onda muy por debajo de las del visible* |
| E24 | suggestion | src/ch16_03_practice.tex (R16.9 b) | *$J$ cuyo módulo cuántico del momento angular* → *$J$ para el que el módulo del momento angular según la mecánica cuántica* |
| E25 | suggestion | strings/ch16_03.py | *con un punto relleno* → *con un círculo relleno* |

## Not applied

| Flag | Reason |
| --- | --- |
| E26 | Book-wide LaTeXML tooltip (`title="In …"`) in the HTML post-processor; for the orchestrator, per the brief. Tools not changed. |

"For OS" items 1-2 and the "Source wording?" list are left for OS and the English 2.2 list.

## Build and gate

- **Build:** `.\build_es.ps1 -Chapters 16 -Job es_fix16` (slot1, 22:55-23:05 ET): `es_fix16.pdf`, `build\html_es_fix16\`;
  veraPDF PASS ua2; 0 English fallbacks; Spanish HTML pass 0 problems; 0 overfull boxes in `es_fix16.log`.
- **Gate:** `.\gate_es.ps1 -Chapters 16 -Job es_fix16`: GATE PASSED (all 7 checks): veraPDF PASS ua2, /Lang es; axe 44
  runs, 0 violations; reflow 11 pages, FAIL 0, OVERHANG 0 (2 OK-SCROLL tables); numbers_es 10 files, 0 problems;
  labels_es 64 labels, 0 differ; English fallbacks 0; English left 0 hits.
- **Collisions** (`collisions_es.py es_fix16.pdf`): 1 candidate, "5.86 eV 212 nm" (line 340), the two-line arrow label of
  figure 16.2, the same false hit the checker saw.
