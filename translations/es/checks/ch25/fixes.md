# Fixes, Chapter 25 (Spanish full run)

- **Fixer:** Spanish fix applier (role `agents/fixer_es.md` v1), Claude Opus 5.5 (`claude-opus-5-5`), high effort, a
  fresh agent. Input `checks/ch25/check_flags.md` (29 flags: 19 should-fix, 10 suggestions), with the orchestrator's
  rulings on the checker's "For OS" items.
- **Date:** 2026-11-24 (ET).
- **Method:** a Python script read every flag, confirmed each Now string once in its file and replaced it with the
  Proposed string; every replaced sentence was then read once in context. No earlier fixer run existed.

## Applied (29 of 29)

- **As proposed (28):** E1-E20, E22-E29. Checked against the English 2.1 source where meaning was at stake: E5/E6
  "the value deduced for it alone"; E10 "adiabatic flame temperature"; E12 and E28 inanimate subject with "found";
  E13, E24, E25 "only when"; E15/E16 the English cell is "none" (*ninguna*, feminine for Θ_R, renders it exactly;
  *no aplica* said "not applicable"); E18 "rather than by boiling stored liquid"; E19 "even though it turns"; E23
  "Hund's early calculation ... only by giving"; E29 "a heat capacity that a calorimeter measures". E7/E8 restore the
  approved term *temperatura característica vibracional* (term base 25.02; *temperatura vibracional* is [once: yes]).
- **Adapted (1):** E21 (`strings/ch25_03.py`, s253-f2-alt). Applied with *por ciento* spelled out instead of the
  proposed `#n %`: no Spanish alt text in `strings/` uses the percent sign, the long description of the same figure
  says *por ciento*, and `estilo_es.md` (percent row) lets alt texts spell it out for speech. Now: "Porcentaje de
  parahidrógeno en el equilibrio frente a T: más del #0 por ciento por debajo de #1 K y a #2 punto del límite del #3
  por ciento por encima de #4 K." Same placeholders, same order.

## Not applied

None.

## Orchestrator rulings on "For OS"

1. Equipartition (theorem / equipartition of energy): two concepts; no change.
2. *solo* + verb: only the four flagged cases changed (E13, E23-E25); idiomatic *solo depende de* etc. left.
3. **S25-4, number words typed that the English computes (kept, for the orchestrator's book-wide fix):**
   `strings/ch25_01.py`, Figure 25.2 alt text and long description: *cinco*, *siete*, *cuatro* (English
   `WORDS[...]` in `book/compute/ch25/ch25_01.py`). The strings tool has no word placeholder yet; left typed.
   Also typed in running text from the English wording, not computed: *siete moléculas*, *cinco en total*
   (`src/ch25_01.tex`, Example 25.1, as in the English source).
4. HTML tooltip "Solución de P25.n": already fixed in the build ("Resolución de").
5. *No aplica*: replaced by *ninguna* (E15, E16), the literal rendering of the English "none".

## Source wording

The checker's two candidates (`book/src/ch25_04.tex:398-399` Schottky apposition; `book/src/ch25_03.tex:115`
"in proportion to") were added to `checks/ch25/english_issues.md`.

## Build and gate

- Slot 3 (taken 23:35 ET after a wait, released after the gate). `.\build_es.ps1 -Chapters 25 -Job es_fix25`: done
  in 8.3 min, 0 English fallbacks, Spanish HTML pass 0 problems, no Overfull line in the build log.
- `.\gate_es.ps1 -Chapters 25 -Job es_fix25`: **GATE PASSED**. veraPDF PASS (UA-2, /Lang es); axe 48 runs, 0
  violations, 0 pages wider than 320 px (4 tables scroll in focusable containers); numbers_es 13 files, 0 problems;
  labels_es 77 labels, 0 differ; English fallbacks 0; English left 0 hits, 0 allowed.
- `collisions_es.py es_fix25.pdf`: 1 candidate, false ("ecuación 22.11 y, como": a word follows the number), as in
  the checker's run; the other earlier candidate (Figure 25.3 label and ticks) no longer appears.
- Nothing committed.
