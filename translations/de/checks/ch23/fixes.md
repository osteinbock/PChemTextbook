# Fixes applied: German Chapter 23

Fixer: `translations/de/agents/fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch23/lang_flags.md` (L1–L10, L6 in five places). No earlier fixer run on this chapter.

## Applied exactly as proposed (14)

L1 (ch23_02), L2, L3, L4 (ch23_03), L5 (opener), L6a (ch23_02), L6c (ch23_03_practice), L6d, L6e (ch23_03_solutions),
L7 (ch23_01_practice), L8 (ch23_01), L9 (ch23_03), L10 (ch23_02). Each Now text found once; each result read in context.

## Applied with a change (1)

- **L6b** (ch23_02_solutions.tex:77): `$1/2$` made `numbers_de.py` fail (digits 1 and 2 typed in German, not in this
  English file). Written as "Effizienz liegt unter der Hälfte;", the alternative the flag's reason names („die Hälfte").

## "For OS" items, provisional choices from the brief

1. **radiativ / strahlend:** kept "radiativ". The chapter uses it consistently ("radiative Geschwindigkeitskonstante",
   "radiativer Anteil", 23.2) beside "strahlungslos"; no "strahlend" anywhere. No edit.
2. **Ratengleichungen:** the English names the rate equations in 23.3 ("rate equations show why it fails"), so
   ch23_03.tex:54–55 now reads "Geschwindigkeitsgleichungen (in der Laserphysik Ratengleichungen genannt) zeigen, …".
   Named once; all other places keep "Geschwindigkeitsgleichung".

## Not applied

None. No `\val`, `\label`, `\ref` or number touched. No figure strings edited.

## Build (`build_de.ps1 -Chapters 23 -Job de_ch23_fix`, print and HTML, 10.0 min)

- veraPDF: `PASS ...\de_ch23_fix.pdf ua2`.
- English fallbacks: 0. Overfull boxes: 0. HTML German pass: 0 problems.
- LaTeXML: 7 MathParser warnings in ch23_03_solutions (lines 32, 101, 144), not in lines these fixes touched.
- `numbers_de.py ch23`: 10 files, 0 with problems (after L6b as above).
- `collisions_de.py de_ch23_fix.pdf`: 2 candidates, the same two false hits the checker reported (figure label pair in
  Abbildung 23.1; "Lösung In 10,0 s").
