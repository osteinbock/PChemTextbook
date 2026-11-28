# Fixes applied: German Chapter 25 (Zustandssummen)

Fixer: German fix applier, role file `translations/de/agents/fixer_de.md` version 2. Claude Opus 5.5, model ID
claude-opus-5-5, high effort, 2026-11-22. Flags: `translations/de/checks/ch25/lang_flags.md` (14 flags). No earlier
fixer run on this chapter (`git diff` on `src/ch25_*` and `strings/ch25_*` was empty before this run).

## Flags

Applied by script (exact string replacement, each Now text found exactly once): all 14 flags, 21 replacements.

| Flag | File | Result |
| --- | --- | --- |
| L1 (error, seven places) | ch25_01, ch25_02, ch25_03 (2), ch25_04 (2), ch25_04_practice | applied |
| L2 | ch25_01.tex | applied |
| L3 | ch25_02.tex | applied |
| L4 | ch25_01_solutions.tex | applied |
| L5 | ch25_02_solutions.tex | applied |
| L6 | ch25_03_practice.tex | applied |
| L7 | ch25_04.tex | applied |
| L8 | ch25_04.tex | applied |
| L9 | ch25_04_solutions.tex | applied |
| L10 (two places) | ch25_03_solutions.tex | applied |
| L11 | ch25_04.tex | applied |
| L12 | ch25_04.tex | applied |
| L13 | ch25_02.tex | applied |
| L14 | ch25_02.tex | applied |

Not applied: none. Skipped (would type a number or drop a `\val`): none.

L1 checked in the build at each place: the print shows „$N$ Fakultät“, „effektiv“ hat, „Quantengröße“ eines,
„… aufnehmen“, „Jetzt Sie“ unten, „Jetzt Sie“ in Beispiel (pdftotext), and the photo's alt text in the PDF
(`/Alt`) holds „Liquefied hydrogen, flammable gas“ with U+201C; the HTML has U+201C at all seven places. No ë left in
the printed text. The only ASCII `"` left in the chapter is in a comment line (ch25_01_solutions.tex:3), which does not
print.

## Items for OS (provisional choices from the orchestrator's brief)

1. **„Multiplikationsregel“:** kept, as the brief says (the English is inconsistent in the same way).
2. **Tuples "(7, 3)" → "(7; 3)": applied only where the fixer may edit, the figure strings.**
   `strings/ch25_01.py`: the five tick labels of Figure 25.2 (`ch25_01_weights`) now read „6; 0; 0; 0; 1“ … „3; 4“;
   the alt text `s251-fig2-alt` reads „Konfiguration (4; 2; 1)“; the long description `s251-fig2-long` lists the
   five configurations in parentheses with semicolons, separated by commas („(6; 0; 0; 0; 1) hat W = 7, (5; 1; 0; 1)
   hat W = 42, …“), since the earlier semicolons between configurations would now be ambiguous. `run_de.py ch25_01
   --look` passed; the preview shows no overlap of the tick labels.
   **Not applied in the running text:** the tuples there are computed values (`\val{s251-tiny-c}`,
   `s251-we-c1` … `-c5`, `s251-we-best`, `-second`, `-light`, `s251-yt-best`, `s251-p2-c1` … `-c3`, `s251-p2-best`;
   ch25_01.tex and ch25_01_solutions.tex). They are numbers-only values, which `tools/de_values.py` leaves in the
   English form and `run_de.py` refuses to override ("numbers are never overridden"); a German form needs a rule in
   `tools/de_values.py` (integers separated by ", " → "; "), outside the files this role may edit. Until then the
   text prints "(7, 3)" while Figure 25.2 prints "7; 3".
3. **numbers_de `x=2{,}9`:** left; `numbers_de.py ch25` now reports 0 problems.

## Build

`.\build_de.ps1 -Chapters 25 -Job de_ch25_fix` (print and HTML), after `run_de.py ch25_01`:

- Print: `de_ch25_fix.pdf`, three LuaLaTeX passes, veraPDF `PASS … de_ch25_fix.pdf ua2`; 0 overfull boxes in
  `de_ch25_fix.log`.
- HTML: `build\html_de_ch25_fix\`, German pass 12 pages, 0 problems, still split 0. LaTeXML: 4 MathParser warnings
  at ch25_03.tex lines 355 and 357 (not lines this run changed).
- English fallbacks: 0.
- `collisions_de.py de_ch25_fix.pdf`: 1 candidate, line 550 "298 K: 0,701 %", the two-line figure label the checker
  already judged a false hit.
- `numbers_de.py ch25`: 13 files, 0 with problems.
