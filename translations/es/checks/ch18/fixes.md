# Chapter 18 fixes (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort; a
  fresh agent.
- **Date:** 2026-11-24.
- **Input:** `checks/ch18/check_flags.md` (33 flags: 1 error, 20 should-fix, 12 suggestions; four "for OS" items; two
  "source wording?" items). Replacements by a Python script (exact Now -> Proposed, each Now found once), plus three
  hand edits (E20, E26, the E33 extension). Every replaced sentence read once afterwards; English checked in
  `book/src/ch18_0*.tex` for E1, E6, E7, E9, E16, E18, E26, E33.

## Applied as proposed (29)

E1 (error), E2, E3, E4, E5, E6, E7, E8, E9, E10, E11, E12, E13, E14, E15, E16, E17, E18, E19, E21 (should-fix),
E23, E24, E25, E27, E28, E29, E30, E31, E32 (suggestions).

- E9 keeps the English meaning: the equality the sentence describes is the repulsion energy of Eq. 18.8; the English
  wording itself went to `english_issues.md`.
- E13: the key idea is the only copy of the sentence in the sources (the chapter summary is generated from it).

## Applied with a change (4)

- **E22** (`src/ch18_03.tex:358`, table 18.2 header): the proposed "Mitad de la longitud/pm" made the table 17.5 pt
  too wide (overfull hbox, first build). Shortened to "Mitad/pm", beside "Longitud de enlace/pm"; the caption and
  table note both say *la mitad de la longitud de enlace*. The coinage *semilongitud* is gone, as the flag asks.
- **E20** (`src/ch18_04.tex:396-397`): the Now spans a line break, so it was replaced by hand: "cambia en un factor /
  de varias unidades cuando" -> "se hace varias veces mayor o menor / cuando", the proposal exactly.
- **E26** (`src/ch18_01.tex:277`): the proposed "una condición que solo contiene $E$" is not true as written (the
  condition also contains H₁₁, H₂₂, H₁₂); the English "a condition on E alone" means E is the only unknown. Applied
  as "queda una condición cuya única incógnita es $E$".
- **E33** (`src/ch18_02.tex:379`): applied as proposed ("con una energía de enlace de", the form Ch. 17 uses for an
  atom's binding energy), and, as the flag suggests, the same pattern at 18.2:415 and 18.2:418: "un electrón 3d tiene
  una energía de enlace de" and "Un nivel hidrogenoide … tiene una energía de enlace de" (English "is bound by").

## Not applied

None.

## For OS: kept, for the native reviewer

1. **"core" as *capa interna* / *capas internas del argón*** (18.2, 18.3, figure 18.3 label, CSV): the checker gives
   no replacement, only a term-base row to decide (*núcleo de gas noble*, *electrones internos*). Text kept. Note the
   checker's point that *las capas internas del argón* (18.3:231, 18.3:249) can read as argon's own shells.
2. **Interval rule** (18.4:268, *regla del intervalo de Landé (también regla de intervalos)*): the name Landé is not in
   the English; the term-base row is "open (no source)". No proposal; kept.
3. **"magnitude" as *magnitud*** (18.1:218, 18.2:104, two 18.2 practice and challenge items): book-wide choice
   (*valor absoluto* for a real number); not flagged; kept.
4. **"guess" as *conjetura*** (six times in 18.1-18.3; also Ch. 0, 4, 10, 14, 19): alternatives named (*propuesta*,
   *aproximación inicial*) but no single proposal, and a change here alone would break consistency with other
   chapters; kept.

## Source wording

`book/src/ch18_02.tex:155-156` ("repel each other on average as strongly as") added to `checks/ch18/english_issues.md`;
`book/src/ch18_03.tex:178-179` was already there (translator).

## Build and gate

Job `es_fix18`, built twice (slot4, then slot2, both removed). First build: gate passed but one overfull hbox
(17.5 pt, table 18.2, caused by E22); fixed as above. Second build (`.\build_es.ps1 -Chapters 18 -Job es_fix18`,
7.2 min) and gate (`.\gate_es.ps1 -Chapters 18 -Job es_fix18`): **GATE PASSED**, all 7 checks.

- veraPDF: PASS `es_fix18.pdf` ua2; PDF /Lang es.
- axe: 48 runs, 0 violations, 0 pages wider than 320 px; reflow FAIL 0, OVERHANG 1, OK-SCROLL 4 (as before).
- numbers_es: 13 files, 0 with problems; labels_es: 76 labels, 0 differ.
- English fallbacks: 0; english_left: 0 hits, 0 allowed.
- Overfull hboxes in `es_fix18.log`: 0.
- `collisions_es.py es_fix18.pdf`: 2 candidates, both "1s 2s" (figure 18.5 level labels), false, as in the check.
