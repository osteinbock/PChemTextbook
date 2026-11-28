# Fixes, Chapter 14 (Spanish full run)

- **Fixer:** role `agents/fixer_es.md` v1, Claude Opus 5.5 (`claude-opus-5-5`), high effort, a fresh agent.
- **Date:** 2026-11-24 (ET).
- **Input:** `checks/ch14/check_flags.md` (E1-E21: 11 should-fix, 10 suggestions), with the orchestrator's rulings on
  its "For OS" items: (1) the modulus of a complex number is *módulo*; *valor absoluto* stays the normal term for a
  real number (the once-only rule applies only to the complex sense); (2) *rapidez* as an everyday adverb is fine; it
  never names a rate; (3) *acento circunflejo* against *sombrero*: keep the current form, list it for the native
  reviewer; (4) Δ symbols masculine.
- **Method:** a Python script read the flag file and replaced each Now string (each found exactly once) with its
  Proposed string; every replaced sentence was read afterward, and each flag was checked against the English 2.1 in
  `book/src/`. No earlier fixer run existed for this chapter.

## Applied (18)

| Flag | File | Change |
| --- | --- | --- |
| E1 | `src/ch14_02.tex` | *el área bajo ella* → *el área bajo esta campana* (referent is the square of ψ) |
| E2 | `src/ch14_02.tex` | *sale de la integral elevada al cuadrado* → *sale de la integral como $N^2$* |
| E3 | `src/ch14_02_solutions.tex` | *una constante sale de la integral elevada al cuadrado* → *una constante, elevada al cuadrado, sale de la integral* |
| E4 | `src/ch14_03_solutions.tex` | *Las dos coincidirían* → *⟨E⟩ y ⟨p⟩²/(2mₑ) coincidirían* (symbols, no numbers) |
| E5 | `src/ch14_04.tex` | *el valor absoluto de este número complejo* → *el módulo de este número complejo* (ruling 1) |
| E6 | `src/ch14_04.tex` | *Su valor absoluto es* → *Su módulo es* (ruling 1) |
| E7 | `src/ch14_04.tex` | *$\Delta x$ es infinita* → *es infinito* (ruling 4) |
| E8 | `src/ch14_04_solutions.tex` | *una $\Delta x$ infinita* → *un $\Delta x$ infinito* (ruling 4) |
| E9 | `src/ch14_02.tex` | garden path *así que no la tenga* → *y si un resultado para una ψ así no tiene esa unidad, contiene un error* |
| E10 | `src/ch14_02.tex` | *Para la interpretación de Copenhague, por eso* → *Según la interpretación de Copenhague, esta es la razón por la que* |
| E11 | `src/ch14_01_practice.tex` | *Una cuerda pulsada vibra como* → *La vibración de una cuerda pulsada se describe con* |
| E12 | `src/ch14_01_practice.tex` | second *calcule* in part (b) → *halle* (suggestion) |
| E14 | `src/ch14_04.tex` | table note *momento de una medición* → *instante de una medición* (suggestion) |
| E17 | `src/ch14_04_practice.tex` | *a la vez* moved into the clause: *el hecho de que la energía y el momento estén bien definidos a la vez no contradice* (suggestion) |
| E18 | `src/ch14_01.tex` | *en que avanzan en un sentido determinado* → *en que tienen un sentido determinado* (English "in having a direction"; suggestion) |
| E19 | `src/ch14_02.tex` | *sin llegar nunca a alcanzarlo* → *sin alcanzarlo nunca* (suggestion) |
| E20 | `src/ch14_04.tex` | *se cierra en un \term{bracket}* → *forma un \term{bracket}* (`\term` unchanged; suggestion) |
| E21 | `src/ch14_04_solutions.tex` | *se cierran en cuatro brackets* → *forman cuatro brackets* (suggestion) |

## Not applied (3)

- **E13** (*decae con suficiente rapidez* → *decae lo bastante deprisa*): ruling 2, *rapidez* as an everyday adverb is
  fine and does not name a rate here.
- **E15, E16** (*acento circunflejo* → *sombrero*): ruling 3, current form kept. **For the native reviewer:** the
  operator hat is called *acento circunflejo* in `src/ch14_01.tex:101` (*El acento circunflejo señala un operador*)
  and `src/ch14_03.tex:37` (*y su acento circunflejo*); the checker found Spanish sources that say *sombrero* or
  *gorro* (weak evidence). Whichever word is chosen should be used in both places.

## Other "For OS" items (not for the fixer)

- Term base row "modulus" (*valor absoluto* "[once: yes]") and *rapidez* scope note: settled by rulings 1 and 2; the
  term base itself is not edited here.
- *operador de momentum* named once in 14.3: native reviewer (check_flags For OS 3).
- Source wording (English 2.2 candidates) left to the lead: Eq. 14.1 and the hydrogen atom (14.1), *mixture* for a
  superposition (14.4), the apposition after *returns* (14.3), "comes out of the integral squared" (14.2 and its
  solution).

## Line endings

The script wrote LF; `src/ch14_01.tex` and `src/ch14_02.tex` had CRLF before and were set back to CRLF. The other six
edited files (`ch14_01_practice`, `ch14_02_solutions`, `ch14_03_solutions`, `ch14_04`, `ch14_04_practice`,
`ch14_04_solutions`) are LF now; their earlier endings were not recorded (the chapter's untouched files are mixed).
Line endings do not affect the build.

## Build and gate

- `.\build_es.ps1 -Chapters 14 -Job es_fix14` (slot 3): done in 9.8 min, exit 0; HTML Spanish pass 0 problems;
  0 English fallbacks; 0 overfull boxes in `es_fix14.log`.
- `.\gate_es.ps1 -Chapters 14 -Job es_fix14`: **GATE PASSED**. veraPDF PDF/UA-2 PASS, /Lang es; axe 48 runs,
  0 violations, 0 pages wider than 320 px; reflow 12 pages, FAIL 0, OVERHANG 1, OK-SCROLL 3 (Table 14.1 scrolls in
  its focusable figure); numbers_es 13 files, 0 problems; labels_es 80/80; English fallbacks 0; English left 0 hits,
  0 allowed.
- `python -I tools/collisions_es.py es_fix14.pdf`: 1 candidate, false (the displayed fraction 1.00 eV / 0.0381 eV nm²
  of Example 14.1, as in the checker's run).
