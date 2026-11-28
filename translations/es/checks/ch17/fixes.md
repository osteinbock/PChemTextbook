# Chapter 17 fixes (Spanish full run)

- **Fixer:** Spanish fixer (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort; a fresh
  agent. 2026-11-24, from about 23:00 ET.
- **Input:** `checks/ch17/check_flags.md` (34 flags E1-E34: 23 should-fix, 11 suggestions), with the orchestrator's
  brief: E13 box names in running text take quotation marks; E1 *muy dentro del ultravioleta* (no band named, as
  Chapter 13 did for the infrared); E6 per R43d, source-wording item to `english_issues.md`; vary *así que*.
- **Method:** one Python script (exact string replacement, unique match required, CRLF-aware); every replaced
  sentence read once afterwards, and E3, E5, E10, E1, E24 checked against `book/src/ch17_*`.

## Applied (all 34 flags, exactly as proposed)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `ch17_01_solutions.tex` | *en el ultravioleta lejano* → *muy dentro del ultravioleta* (orchestrator wording) |
| E2 | `ch17_02.tex` | *veces ese valor* → *veces la energía de enlace* |
| E3 | `ch17_02_solutions.tex` | *veces esa frecuencia* → *veces la frecuencia de la línea con Δn = 1* |
| E4 | `ch17_02_solutions.tex` | *veces ese valor* → *veces la energía de enlace* |
| E5 | `ch17_03.tex` | *veces este valor* → *veces la del 4p* |
| E6 | `ch17_03.tex` | *menor que la energía de enlace en un factor del orden de* → *, respecto de la energía de enlace, una fracción del orden de* (R43d: *menor en un factor de n* only for n > 1; R43c meaning stated); source wording recorded as item 2 in `english_issues.md` |
| E7 | `ch17_03.tex` | *lo felicitaba* → *felicitaba a Bohr* |
| E8 | `ch17_03.tex` | *Para la prueba decisiva, Stern se había trasladado* → *Cuando se hizo la prueba decisiva, Stern ya se había trasladado* |
| E9 | `ch17_03.tex` | *como una órbita, que es la mitad* → *como una órbita, es decir, la mitad* |
| E10 | `ch17_03_practice.tex` | *que gira alrededor de un eje* moved to the sphere (two replacements) |
| E11 | `ch17_03.tex` | *con el momento angular del fotón añadido en lugar de llevado* → *pero el fotón aporta su momento angular en lugar de llevárselo* |
| E12 | `ch17_03.tex` (long description, fig. 17.7) | *rotulado como esperado/observado* → *con el rótulo “esperado”/“observado”* |
| E13 | `ch17_02_practice.tex` | *recuadro En la práctica* → *recuadro “En la práctica”* (two places; orchestrator ruling; no other box name in running text in Chapter 17) |
| E14 | `ch17_02.tex` | *En una esfera sola* → *Para la partícula en una esfera* |
| E15 | `ch17_02.tex` | opening sentence reordered (*En un átomo de hidrógeno en su estado fundamental, la densidad …*) |
| E16 | `ch17_02.tex` (Math note) | *aumenta en el cuadrado* → *queda multiplicada por el cuadrado* |
| E17 | `ch17_02_solutions.tex` | *en su estado alto* → *en un estado de n tan alto* |
| E18 | `strings/ch17_02.py` s172-f1-long | commas between values and positions |
| E19 | `strings/ch17_02.py` s172-f1-long | *uno dividido entre el producto de pi por el cubo del radio de Bohr* |
| E20 | `strings/ch17_02.py` s172-f3-long, s172-f4-long | *la coordenada x tiene el mismo signo que la coordenada y* (two places) |
| E21 | `strings/ch17_02.py` s172-f3-long | *cortados de* → *que son el corte de* |
| E22 | `strings/ch17_02.py` s172-f4-long | *superficies en las que el valor absoluto de psi es constante y que encierran* |
| E23 | `strings/ch17_01.py` s171-f1-long | *hacia #5* → *a unos #5* |
| E24 | `strings/ch17_01.py` s171-f1-long | *para valores pequeños de r. La suma de las dos,* |
| E25 | `ch17_01.tex` | *, y por eso* → *; por eso* |
| E26 | `ch17_01.tex` | center-of-mass sentence: *y su distancia al protón es solo la fracción … de la separación entre ellas, de nuevo el …* |
| E27 | `ch17_01_practice.tex` | *ha sido excitado* → *se ha excitado* |
| E28 | `ch17_03.tex`, `ch17_03_solutions.tex` | *el espín es … el doble de magnético* → *el espín produce … el doble de momento magnético* (two places) |
| E29 | `ch17_01_solutions.tex` | *aunque su masa es varias veces la del protón* |
| E30 | `ch17_03.tex:182` | *así que un nivel* → *por lo que un nivel* |
| E31 | `ch17_02.tex` | *se observan solo porque* |
| E32 | `ch17_01.tex` | *del movimiento de acercamiento y alejamiento respecto del núcleo* |
| E33 | `ch17_03.tex` | *Contando los estados se comprueba* |
| E34 | `ch17_01.tex` | *en una cantidad de entre … y … partes en 10⁵* (R20) |

## *Así que* varied (E30 extension, brief)

Sixteen of about 90 instances changed, spread so that no paragraph keeps a run of them; the rest stay (*así que* is
correct, only the repetition was flagged). Meaning unchanged; *por lo que* / *de modo que* with the indicative.

| Id | File | Now → new |
| --- | --- | --- |
| V1 | `ch17_01.tex` (~115) | *como 1/r, así que atrae* → *por lo que atrae* |
| V2 | `ch17_01.tex` (~203) | *, así que la longitud debe ser* → *de modo que* |
| V3 | `ch17_01.tex` (~257) | *así que la energía potencial media* → *por lo que* |
| V4 | `ch17_01.tex` (~477) | *carga nuclear Ze, así que estos iones* → *de modo que* |
| V5 | `ch17_02.tex` (~47) | *cuadrado del radio, así que una capa* → *por lo que* |
| V6 | `ch17_02.tex` (~186) | *así que las capas superiores* → *de modo que* |
| V7 | `ch17_02.tex` (~362) | *de largo, así que un átomo de Rydberg* → *por lo que* |
| V8 | `ch17_02.tex` (~400) | *de masa infinita, así que las energías* → *de modo que* |
| V9 | `ch17_03.tex` (~51) | *en todas partes, así que el imán* → *de modo que* |
| V10 | `ch17_03.tex` (~158) | *a través del espacio, así que no está sometido* → *por lo que* |
| V11 | `ch17_03.tex` (~274) | *movimientos distintos, así que el orden* → *de modo que* |
| V12 | `ch17_03.tex` (~452) | *una unidad de momento angular, así que el momento angular orbital* → *por lo que* |
| V13 | `ch17_02_solutions.tex` (~65) | *igualmente espaciados, así que la frecuencia* → *por lo que* |
| V14 | `ch17_02_solutions.tex` (~103) | *la energía térmica, así que una colisión* → *de modo que* |
| V15 | `ch17_03_solutions.tex` (~92) | *, así que el desplazamiento medio ponderado* → *por lo que* |
| V16 | `ch17_01_solutions.tex` (~161) | *first3 nm, así que estas* → *de modo que* (the line before keeps *así que estas*) |

## Not applied

None. "For OS" items 2-3 of the check (atomic core, *huella*) carry no flag and were left. "Source wording?" item 3
(s172-f1-long unit read aloud) is handled in Spanish by E19; not added to `english_issues.md` (brief named only E6's).

## Noted, not changed

`strings/ch17_02.py` still has *los ejes x e y* and *x = #5 e y = #6* (plane names, s172-f3/f4-long); the checker
counted only the two *x e y tienen* hits as read-aloud problems, so left.

## Build and gate

- Slot: all six taken from 23:04; slot1 taken 23:15, released after the gate.
- `.\build_es.ps1 -Chapters 17 -Job es_fix17`: done in 9.4 min, exit 0; veraPDF `PASS … es_fix17.pdf ua2`; 0 English
  fallbacks; Spanish HTML pass 0 problems (322 data cells, 0 still split, 0 English spans); 0 overfull boxes in
  `es_fix17.log`; no LaTeX errors.
- `.\gate_es.ps1 -Chapters 17 -Job es_fix17`: **GATE PASSED** (all 7 checks): veraPDF PDF/UA-2 pass, /Lang es; axe 44
  runs, 0 violations, 0 pages wider than 320 px (reflow: FAIL 0, OVERHANG 0, OK-SCROLL 6); numbers_es 10 files, 0
  problems; labels 70, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix17.pdf`: 6 candidates, all false hits: term symbols such as 2s ²S₁/₂ in 17.3 and its
  solutions, whose superscript 2 the text layer puts after the orbital (PDF lines 2334, 2351, 2824, 2884, 3331, 3465);
  none in a sentence this run changed.
