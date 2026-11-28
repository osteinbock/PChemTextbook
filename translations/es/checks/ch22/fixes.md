# Chapter 22 fixes (Spanish full run)

- **Fixer:** Spanish fixer (`agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, job es_fix22.
- **Date:** 2026-11-24.
- **Input:** `checks/ch22/check_flags.md` (54 flags: 2 errors, 27 should-fix, 25 suggestions) and the orchestrator's
  rulings on the four "for OS" items (brief, 2026-11-24).
- **Method:** one Python script (exact Now → Proposed replacement, count check, CRLF kept in `strings/`), then every
  replaced sentence read once; the script's second run reports all 59 replacements as already applied.

## Applied as proposed

E1, E2, E3, E4, E5, E6, E7, E9, E10, E12, E13, E15, E17, E18, E19, E20, E21, E22, E23, E24, E25, E26, E27, E29, E30,
E31, E32, E33, E34, E35 (both lines 125 and 126: "escala" → "lleva"), E36, E37, E38, E39, E40, E41, E42, E43, E44,
E45, E46, E48, E49, E50, E51, E52, E53 (with the checker's second change, "según el número de onda" → "por número de
onda", alt text now 154 characters), E54.

## Applied with a change

- **E16** (src/ch22_02.tex:18–19): applied, and "fija su momento de inercia … la longitud de su enlace" became "fija el
  momento de inercia de la molécula … la longitud del enlace", because after "esa constante" the possessive *su* could
  point to the constant (pronoun rule).
- **E28** (src/ch22_03.tex:402): "se curve" → "se doble" instead of "cambie de forma"; English "bends", and E32 uses
  "se dobla" for the same verb.

## Orchestrator rulings applied

- **E6, E7 (ruling 1):** "regla de selección general" in full; no bare "regla general" left in the chapter (grep).
- **E8 (ruling 2):** not applied; N_u, N_l, ν_in, ν̃_in stay as in English. Explained once at first use (R45):
  - src/ch22_01.tex:345: "$N_\mathrm{u}$ y $N_\mathrm{l}$ (u, del inglés \en{upper}: superior; l, del inglés
    \en{lower}: inferior)".
  - src/ch22_04.tex:261: "$\nu_\mathrm{in}$ de la luz incidente (in, del inglés \en{incident})".
  - For the "Subíndices del inglés" table: **u** (upper, superior; $N_\mathrm{u}$, 22.1), **l** (lower, inferior;
    $N_\mathrm{l}$, 22.1), **in** (incident, incidente; $\nu_\mathrm{in}$, $\tilde{\nu}_\mathrm{in}$, 22.4). None occurs in
    an earlier Spanish chapter (grep of `src/`, `strings/`).
- **E12, E14 (ruling 3):** box names quoted, in the form the earlier chapters use for "En la práctica" ("el recuadro
  “…”"): 22.1 practice "el recuadro “Ejemplo breve”"; "el recuadro “Nota de matemáticas”" in 22.1 solutions:66,
  22.3:126 and 22.3:463 ("del recuadro “Nota de matemáticas”").
- **E47 (ruling 4):** the second name is dropped: "El óxido nitroso (monóxido de dinitrógeno)," → "El óxido nitroso,".
- **Positions and "picture":** E22, E48, E49 applied; a grep finds no other "líneas/bandas más altas/bajas". "Imagen"
  for "picture": E5, E13, E45, E54 applied, and one more the checker did not flag, src/ch22_04.tex:297 (misconception,
  English "A common picture of a Raman line"): "Una imagen frecuente" → "Una descripción frecuente". "Imágenes
  especulares" (22.4:74, mirror images) stays.

## Not applied

- **E11** (title of 22.1's first subsection): titles go to OS through `checks/ch22/titles.md`, which this run may not
  edit; the proposal is also longer than the book's short titles. For OS: "Tres procesos entre la luz y una molécula"
  against the checker's "Tres formas de interacción entre la luz y una molécula".

## Source wording

Added to `checks/ch22/english_issues.md`: E9 ("at u = 0, 1,") and the typed "Forty points" in the s223-fig2-long
template. The two translator items (22.1:100–102, 22.4:104–105) were already there; E37 now states the magnitude
reading in Spanish.

## Build and gate

- `.\build_es.ps1 -Chapters 22 -Job es_fix22` (slot 3, 8.3 min): print and HTML built; 0 English fallbacks; Spanish
  HTML pass 0 problems; `es_fix22.log` has 0 overfull boxes.
- `.\gate_es.ps1 -Chapters 22 -Job es_fix22`: **GATE PASSED**, all 7 checks. veraPDF PASS (ua2), /Lang es; axe 52 runs,
  0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 0, OK-SCROLL 6; numbers_es 16 files, 0 problems;
  labels_es 93 labels, 0 differ; English fallbacks 0; English left 0 hits.
- `collisions_es.py es_fix22.pdf`: 3 candidates, the same three false ones the checker found (two figure labels
  beside a text column, one math fragment of 22.5).
- Figure 22.1 (TikZ, E15): "primer nivel / excitado" sits on two lines left of the levels and does not touch the
  arrows (page 2 rendered and looked at).
