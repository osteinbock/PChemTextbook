# Chapter 21 fixes (Spanish full run)

- **Fixer:** Spanish fixer (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort; a fresh
  agent. 2026-11-24, from about 23:25 ET.
- **Input:** `checks/ch21/check_flags.md` (26 flags E1-E26: 1 error, 14 should-fix, 11 suggestions), with the
  orchestrator's rulings on the "for OS" items: (1) SALC = *combinación lineal adaptada a la simetría* throughout the
  chapter (as the subsection title *Orbitales adaptados a la simetría* and the course pages write it); (2) box names in
  running text take quotation marks in Chapter 21 (“Ahora usted”, “Ejemplo breve”); the orchestrator normalizes other
  chapters book-wide. Source-wording items go to `english_issues.md`.
- **Method:** one Python script (exact string replacement, unique match required); every replaced sentence read once
  afterwards; E1, E2, E4, E7, E10, E11, E19, E21, E24 checked against `book/src/ch21_*`. The script wrote LF line
  endings; the five CRLF files (`ch21_01.tex`, `ch21_01_solutions.tex`, `ch21_02.tex`, `ch21_03.tex`,
  `ch21_03_solutions.tex`) were restored to CRLF and diffed against a copy taken before the run: only the flagged
  lines differ.

## Applied (all 26 flags; 25 exactly as proposed, E7 with one word kept)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `ch21_01.tex` | *perpendicular a este* → *perpendicular a ese eje* |
| E2 | `ch21_01.tex` (Table 21.1 header) | *antes $E$ / $C_2$ / σv(xz) / σv'(yz)* → *tras …* (four cells) |
| E3 | `ch21_02.tex` | *Sumando las columnas de la figura* → *Sumando los elementos de cada columna de la figura* |
| E4 | `ch21_02.tex` | *perpendicular al eje principal o único elemento de simetría* → *sea porque es perpendicular al eje principal, sea porque es el único elemento de simetría* |
| E5 | `ch21_02.tex` | *conserva* → *conserve*, *invierte* → *invierta* (subjunctive after *cualquier cosa que*) |
| E6 | `ch21_02.tex` | *las bases cuyas funciones llevan las operaciones unas sobre otras* → *las bases en las que las operaciones llevan unas funciones sobre otras* |
| E7 | `ch21_02.tex` | *…, que el plano de simetría que pasa por su propio átomo deja sin cambios.* → *…, siempre que cada función quede sin cambios bajo la reflexión en el plano de simetría que pasa por su propio átomo.* (proposal applied, keeping *de simetría* after *plano*, as the original and the English "mirror plane") |
| E8 | `ch21_03.tex` (Math note) | *la reduce* → *reduce esa representación* |
| E9 | `ch21_03.tex` | *es nulo, y permanece* → *es nulo, y el orbital permanece* |
| E10 | `ch21_03_practice.tex` | *es la más alta, y la de la flexión, la más baja* → *tiene el mayor número de onda, y la de la flexión, el menor* |
| E11 | `ch21_03_solutions.tex` | *la banda más alta* → *la banda de mayor número de onda*; *la más baja* → *la de menor número de onda* |
| E12 | `ch21_03.tex` | *apartado Ahora usted del ejemplo* → *apartado “Ahora usted” del ejemplo* (ruling 2) |
| E13 | `ch21_02.tex` (2), `ch21_02_practice.tex` (1) | *el/del ejemplo breve* → *el/del “Ejemplo breve”* (ruling 2) |
| E14 | `ch21_03.tex` (Example 21.3) | *Después la reducimos* → *Después reducimos esta representación* |
| E15 | `ch21_01.tex` (alt text, Fig. 21.2) | relative clause moved: *Diagrama de flujo que asigna los grupos puntuales de este libro mediante preguntas de sí o no sobre …* |
| E16 | `ch21_01.tex` | *invierte la componente de un vector perpendicular al plano* → *invierte, en todo vector, la componente perpendicular al plano* |
| E17 | `ch21_01.tex` | *se vuelve una conjetura* → *se reduce a conjeturas* |
| E18 | `ch21_01_solutions.tex` | *distinta que* → *distinta de* |
| E19 | `ch21_01_solutions.tex` | *y lo refleja en* → *y la reflexión lo lleva a* |
| E20 | `ch21_03.tex` | *se combina* → *se mezcla* (two places) |
| E21 | `ch21_03.tex` (“En la práctica”) | *que la simetría obliga a ser nulas* → *que la simetría anula* |
| E22 | `ch21_03.tex` (“Ahora usted”) | *y pasando por* → *y que pasa por* |
| E23 | `ch21_02.tex` | *se separan en tres piezas …, una por orbital, y cada pieza es por sí misma* → *se descomponen en tres bloques …, uno por orbital, y cada bloque es por sí mismo* (gender agreement checked) |
| E24 | `ch21_03_solutions.tex` | *se llevan* → *corresponden a* |
| E25 | `ch21_02.tex` | *comprueba la fórmula* → *permite comprobar la fórmula* |
| E26 | `ch21_03.tex` | *se traslada a* → *se extiende a* |

## Orchestrator rulings applied beyond the flags

| Item | File | Change |
| --- | --- | --- |
| SALC (ruling 1) | `ch21_03.tex` | `\term{combinación lineal adaptada por simetría}` → `\term{combinación lineal adaptada a la simetría}`, and the same in `\index{CLAS|see{…}}`. These were the only two occurrences in the chapter's `src/` and `strings/` files (grep of *adaptad*). The acronym CLAS (también SALC) is unchanged: the CLAS-vs-SALC choice was not ruled. `notes.md` item 1 and the term-base row still show *adaptada por simetría*; not edited (outside the fixer's files). |
| Box names (ruling 2) | — | Every box name in running text in Chapter 21 is now quoted: the one “Ahora usted” (E12) and the three “Ejemplo breve” (E13); the `\step{Ahora usted}` labels are box headings, not running text, and stay. |

## Not applied

None.

## Source wording

Checker's "source wording?" 1 and 3 added to `checks/ch21/english_issues.md` as items 3 and 4; item 2 is the
translator's item 1 already there (noted as item 5).

## Build and gate

- Slot 4 (taken 23:32 ET after all six were busy for about 2 minutes, released after the gate).
- `.\build_es.ps1 -Chapters 21 -Job es_fix21`: PDF and HTML built (6.4 min), 0 English fallbacks, Spanish HTML pass 0
  problems, 0 overfull boxes in `es_fix21.log`.
- `.\gate_es.ps1 -Chapters 21 -Job es_fix21`: **GATE PASSED**, all 7 checks. veraPDF PASS (PDF/UA-2), /Lang es; axe
  44 runs, 0 violations, 0 pages wider than 320 px (reflow: FAIL 0, OVERHANG 1, OK-SCROLL 2); numbers_es 0 problems;
  labels_es 46 labels, 0 differ; English fallbacks 0; English left 0 hits.
- `python -I tools/collisions_es.py es_fix21.pdf`: 0 candidates.
