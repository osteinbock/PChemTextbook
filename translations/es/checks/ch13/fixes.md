# Fixes, Chapter 13 (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, a
  fresh agent. Date: 2026-11-24 (ET, night).
- **Input:** `checks/ch13/check_flags.md` (41 flags: 1 error, 29 should-fix, 11 suggestions), the orchestrator's brief
  of tonight (Δ symbols masculine; equivalents named only at a `\term`; source-wording items to `english_issues.md`;
  the Spanish follows the physics the English means and types no number).
- **Method:** one Python script (Write tool) that reads the flag file, turns "\n" into the source line break (not in
  E13, E31, E40, where it is a TeX macro or absent), keeps the file's line endings (CRLF in
  `src/ch13_01_solutions.tex` and the four strings modules) and replaces the Now text, found exactly once, by the
  Proposed text. A second run reports all 41 as already applied. Every replaced sentence read once afterwards.
- No earlier fixer run on Ch. 13 (the chapter files are untracked and carried no fixer edits).

## Applied (40 of 41; E31 applied and reverted)

| Flag | File | Severity | Change |
| --- | --- | --- | --- |
| E1 | `src/ch13_02.tex` | error | *el segunda ley* → *la segunda ley* |
| E2 | `src/ch13_02.tex` | should-fix | *en el infrarrojo lejano* → *muy dentro del infrarrojo* (English "far in the infrared" means long infrared wavelengths, not the named far-IR region; see `english_issues.md`) |
| E3 | `src/ch13_02_solutions.tex` | should-fix | as E2, in the challenge solution |
| E4 | `src/ch13_01.tex` | should-fix | *difiere en una longitud de onda unas …* → *difiere en su longitud de onda, unas …* |
| E5 | `src/ch13_03.tex` | should-fix | *queda del lado de las longitudes de onda más cortas* → *tiene una longitud de onda menor que la del límite* |
| E6 | `src/ch13_03.tex` | should-fix | *se desplaza hasta unas pocas decenas* → *se desplaza hasta en unas pocas decenas* |
| E7 | `src/ch13_03.tex` | should-fix | *lo divide entre e* → *divide el factor entre e* (clitic pointed to *el escalón*) |
| E8 | `src/ch13_04.tex` | should-fix | *cuadruplicar … la reduce a la mitad* → *al cuadruplicar …, la longitud de onda se reduce a la mitad* |
| E9 | `src/ch13_02.tex` | should-fix | *…del sodio, que depende* → *…del sodio, pues la función de trabajo depende* |
| E10 | `src/ch13_02.tex` | should-fix | garden path *una sola frecuencia fija* → *En una luz de una sola frecuencia, la intensidad fija* |
| E11 | `src/ch13_02.tex` | should-fix | *La frecuencia fija* → *La frecuencia determina* |
| E12 | `src/ch13_02.tex` | should-fix | *% demasiado baja* → *% más baja de lo debido* |
| E13 | `src/ch13_01.tex` | should-fix | *son exactas* → *son exactos* (Δ symbols masculine) |
| E14 | `src/ch13_04.tex` | should-fix | *estimación de orden de magnitud* → *estimación del orden de magnitud* (term base, Ch. 0) |
| E15 | `src/ch13_04.tex` | should-fix | *red mucho más gruesa que* → *red de espaciado mucho mayor que* |
| E16 | `src/ch13_04.tex` | should-fix | *una más fina que* → *una de espaciado menor que* |
| E17 | `src/ch13_03.tex` | should-fix | *dan escalones* → *tienen escalones* (twice) |
| E18 | `src/ch13_03.tex` | should-fix | as E17 |
| E19 | `src/ch13_03.tex` | should-fix | long description: *gruesas reglas negras* → *gruesas líneas negras* |
| E20 | `src/ch13_03.tex` | should-fix | *que representa Θ_E* → *a la que corresponde Θ_E* |
| E21 | `src/ch13_03_practice.tex` | should-fix | *Compárela con la distancia* → *Compare esa distancia con la* |
| E22 | `src/ch13_02_practice.tex` | should-fix | *Despeje x … por bisección* → *Halle x … por bisección* |
| E23 | `src/ch13_02.tex` | should-fix | *El factor que precede* → *El primer factor* |
| E24 | `src/ch13_01.tex` | should-fix | *el registro de su altura … es la historia de la onda* → *la curva de su altura … es el registro de la onda* (section term *registro*) |
| E25 | `src/ch13_04.tex` | should-fix | *una distancia mayor, en lo que mide el cateto corto* → *una distancia mayor en la longitud del cateto corto* |
| E26 | `src/ch13_04_solutions.tex` | should-fix | *nunca podría verse moverse* → *ninguna pelota podría verse en movimiento* |
| E27 | `src/ch13_04.tex` | should-fix | *una sola joroba ancha* → *un solo máximo ancho* |
| E28 | `strings/ch13_04.py` (`s134-f2-alt`) | should-fix | as E27, alt text |
| E29 | `strings/ch13_04.py` (`s134-f2-long`) | should-fix | *una sola joroba suave* → *una sola campana suave* |
| E30 | `strings/ch13_03.py` (`s133-fig-sol-alt`) | should-fix | *Capacidad calorífica entre 3R* → *… dividida entre 3R* |
| E31 | `strings/ch13_03.py` (axis label) | suggestion | applied, then **reverted**: see "Not applied" |
| E32 | `src/ch13_01.tex` | suggestion | *a través de cos ωt* → *, según cos ωt* |
| E33 | `src/ch13_02.tex` | suggestion | *su pendiente* → *la pendiente de esa recta* |
| E34 | `src/ch13_02.tex` | suggestion | *Su mayor energía cinética* → *Su energía cinética máxima* |
| E35 | `src/ch13_02.tex` | suggestion | *que sube una diferencia de potencial* → *que remonta …* |
| E36 | `src/ch13_01.tex` | suggestion | *con ninguna intermedia* → *con ninguna otra intermedia* |
| E37 | `src/ch13_01_solutions.tex` | suggestion | *el factor en el que* → *el factor por el que* |
| E38 | `src/ch13_01.tex` (caption) | suggestion | *sin pérdidas* → *despreciando las pérdidas* (English "with losses neglected") |
| E39 | `strings/ch13_01.py` (CSV heading) | suggestion | *Dirección lejos de las fuentes* → *Dirección a gran distancia de las fuentes* |
| E40 | `src/ch13_01_practice.tex` | suggestion | *de A--B nm* → *de A a B nm* (R20) |
| E41 | `src/ch13_03.tex` | suggestion | *ajustamos su única constante ajustable* → *… constante libre* |

Checked against `fixer_es.md` step 2: no flag touches a `\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or
placeholder, none types a number, none leaves an ambiguous pronoun, none changes the English meaning (checked against
`book/src/ch13_*` and `book/compute/ch13/ch13_0{1,4}.py` for E4-E9, E15-E16, E20-E21, E24-E25, E27-E29, E38-E39), and
none replaces an approved term-base form. E2-E3 name no infrared region by number (brief: never type a number).

## Not applied

- **E31** (suggestion, axis label of `build/figures/ch13_03_solids.pdf`): with *dividida entre* the vertical label is
  longer than the axis, and the first build clipped it at the top (*C_p,m/3* cut off). Reverted to *Capacidad
  calorífica entre 3R, C_p,m/3R*, as the checker allowed ("check the preview for length"). The alt text (E30) keeps
  *dividida entre*, so a screen-reader user hears the unambiguous form.

So 40 of 41 flags are in the final text.

## Source wording

The "far in the infrared" item (E2, E3 and the flag file's "Source wording?" section) is recorded in
`checks/ch13/english_issues.md` as an English 2.2 candidate.

## For OS items

The checker made no replacement proposal for any of the four items, so there is nothing to apply. Term questions for
the native reviewer:

1. Fractions written "X de 3R" (*0.97 de 3R*, *0.35 de 3R*; 13.4 solutions *0.53 del enlace C–C*), following the
   English "0.97 of 3R": keep, or *0.97 veces 3R*?
2. *período* (Ch. 10-14) or *periodo* (Ch. 0, twice): the term base should fix one form.
3. *volt*, *coulomb*, *ángstrom* as SI names (translator's note 6): worth one line in `estilo_es.md` R18.
4. *wolframio* (R49) or *tungsteno*, the common Latin American classroom word (translator's note 7).

## Build and gate

First build (all 41 flags, slot 2): `build_es.ps1 -Chapters 13 -Job es_fix13` exit 0; 0 English fallbacks; HTML
Spanish pass 0 problems. `gate_es.ps1 -Chapters 13 -Job es_fix13`: GATE PASSED (veraPDF PASS ua2, /Lang es; axe 48
runs, 0 violations, 0 pages wider than 320 px, 6 OK-SCROLL tables; numbers_es 0 problems; labels_es 92 labels, 0
differ; English fallbacks 0; English left 0 hits). 0 overfull boxes in `es_fix13.log`. `collisions_es.py
es_fix13.pdf`: 6 candidates, the same false ones the checker listed (Balmer wavelength labels, two displayed fractions,
the E_k,max chain). Figure check: the E31 axis label was clipped, so E31 was reverted and the chapter rebuilt (below).

Final build (40 flags, E31 reverted, slot 2, 22:47-23:00 ET): build exit 0, 0 English fallbacks, figure
`ch13_03_solids` checked (vertical label fits). Gate: GATE PASSED (es_fix13), all 7 checks: veraPDF PASS ua2, /Lang es;
axe 48 runs, 0 violations, 0 pages wider than 320 px (6 OK-SCROLL tables); numbers_es 0 problems; labels_es 92, 0
differ; English fallbacks 0; English left 0 hits, 0 allowed. 0 overfull boxes in `es_fix13.log`. `collisions_es.py
es_fix13.pdf`: 6 candidates, all false (as above). Slot released.
