# Fixes, Chapter 15 (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, a
  fresh agent. Date: 2026-11-24, from 22:45 ET.
- **Input:** `checks/ch15/check_flags.md` (37 flags: 27 should-fix, 10 suggestions) and the orchestrator's rulings on
  its four "for OS" items (brief of 2026-11-24).
- **Method:** a Python script (Write tool) read every flag and replaced Now by Proposed exactly; each Now occurred
  once. Every replaced sentence was then read in context and checked against `book/src/ch15_*` (English 2.1).

## Applied (37 of 37)

E1-E37, all as proposed: should-fix E1-E5, E8-E18, E22-E32; suggestions E6, E7, E19-E21, E33-E37. None touches a
`\val`, `\SI`, `\label`, `\ref`, `\eqref`, `\term`, `\en` or placeholder; no number typed. Checks made while applying:

- E14, E15, E16, E17, E31, E32 (R43d, ruling 4): the forms say what is multiplied or divided (*n veces el del
  electrón*, *más delgada en un factor de n*, *mayor en un factor de n*, *a una distancia de n veces la amplitud*,
  *multiplica el punto de retorno por*), the R43d table's forms. E2 (*la separación entre los niveles se
  cuadruplica*) is the same rule. No *n veces mayor / más / menos* is left in Ch. 15 (searched).
- E3 (ruling 2): *valor medio del cuadrado* for ⟨p²⟩, term-base row "mean square". `ch15_01.tex:117` keeps *momento
  cuadrático medio* for the English "root-mean-square momentum", parallel to the approved row "root-mean-square
  speed: *velocidad cuadrática media*" (used at 15.1, line 260); no *valor cuadrático medio* is left in Ch. 15.
- E37 adds $\mathrm{H^{35}Cl}$, a formula already in the same item (no number).
- E20 (active voice) moved *un electrón* out of subject position, so the next sentence's *Responde* lost its subject;
  repaired: *El electrón responde a las fuerzas como si …* (`ch15_02.tex:244`).

## Orchestrator rulings applied beyond the flags

- **Ruling 1, the face of a barrier, not *cara*** (`ch15_02.tex`, 7 uses; `ch15_02_solutions.tex`, 1): "At the face of
  the wall" → *Donde empieza la pared*; "does not fall to zero at the face … with the value and slope it has there" →
  *no cae a cero allí: … que tiene en ese punto*; "both faces" → *los dos lados* (text, caption of the barrier
  figure, solution of chl-ch15-tun-kappa); "the far face" → *el lado opuesto* (twice); "falls to zero at the face
  itself" → *cae a cero justo donde empieza la pared*. No *cara(s)* left in Ch. 15 sources or strings.
- **Ruling 3, the symbol *a*:** listed in `checks/ch15/english_issues.md` as item 2 (no symbol changed); the
  checker's other two source-wording items (E11 "falls by the factor e^{−κd}", E4 "quantum share") added as items 3-4.

## Not applied

None. No flag was "for OS" without a ruling.

## Build and gate

Slot `build/locks/slot2` (taken 22:59 ET after about 10 minutes of waiting; released after the gate).
`.\build_es.ps1 -Chapters 15 -Job es_fix15`: PDF and HTML built (8.8 min), Spanish HTML pass 0 problems, 0 English
fallbacks, 0 overfull boxes in `es_fix15.log`. `.\gate_es.ps1 -Chapters 15 -Job es_fix15`: **GATE PASSED**: veraPDF
PDF/UA-2 PASS, /Lang es; axe 44 runs, 0 violations, 0 pages wider than 320 px (OK-SCROLL 4, table 15.3 scrolls in
its focusable figure as before); numbers_es 10 files, 0 problems; labels_es 60 compared, 0 differ; English fallbacks
0; English left 0 hits. `collisions_es.py es_fix15.pdf`: 1 candidate, false (the displayed fraction 1 eV / 0.0381 eV
nm², as in the checker's run).
