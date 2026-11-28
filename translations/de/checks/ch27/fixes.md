# Fixes applied: German Chapter 27

Fixer: role `translations/de/agents/fixer_de.md` (version 2), Claude Opus 5.5, model ID `claude-opus-5-5`, high
effort, 2026-11-22. Flags: `checks/ch27/lang_flags.md` (L1–L8). Applied by a Python script (exact string replacement,
line endings kept); a second run reported every flag "already applied".

## Applied (8 of 8)

| Flag | File | Change |
| --- | --- | --- |
| L1 | ch27_01.tex | „den aktivierten Komplex (den Übergangszustand)" at the first mention (brief: OS item 1 provisionally decided, keep „aktivierter Komplex" with this bridge) |
| L2 | ch27_02.tex | „der derart weit über der Grenze liegt, wie schon in jenem Abschnitt" (both parts) |
| L3 | ch27_01_solutions.tex | „teilt diesen Faktor" → „enthält diesen Faktor" |
| L4 | ch27_02.tex | „fällt im Verhältnis …", „wächst im selben Verhältnis" (both parts) |
| L5 | ch27_01_practice.tex | „… \val{s271-Pc-fh2}, mit ihrem Verhältnis." |
| L6 | ch27_02.tex | „auf die Temperatur der Messungen bezogen" |
| L7 | ch27_02.tex | „machen diese Aussage genau" |
| L8 | ch27_01.tex | „bei ihrer Vereinigung aufgeben" |

## Not applied

None. No flag touched a `\val`, label, reference key or number.

## For OS items

1. Activated complex: kept „aktivierter Komplex" with the L1 bridge, as the brief says. The term base row and
   Chapter 11's „ältere Bezeichnung" are outside this role's files and were not changed.
2. Statistical mechanics: wording left as it is (book-wide choice later, per the brief).

## Build (`.\build_de.ps1 -Chapters 27 -Job de_ch27_fix`, print and HTML, 8.1 min)

- veraPDF: `PASS …\translations\de\de_ch27_fix.pdf ua2`.
- English fallbacks: 0. Overfull boxes in `de_ch27_fix.log`: 0.
- HTML: German pass 10 pages, 0 problems; LaTeXML 10 warnings (MathParser on ch27_02.tex lines 75, 225, 226, not
  in lines these fixes touched).
- `collisions_de.py de_ch27_fix.pdf`: 0 candidates.
- `numbers_de.py ch27`: 7 files, 0 with problems.
