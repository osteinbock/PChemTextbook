# Fixes applied: German Chapter 16

Fixer: `translations/de/agents/fixer_de.md` v2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch16/lang_flags.md` (15 flags, 24 Now/Proposed segments). Applied with a Python string-replacement
script (whitespace-tolerant match, one unique hit per segment required). No earlier fixer run on this chapter.

## Applied

All 15 flags, every segment found exactly once and replaced exactly:

| Flag | File | Segments |
| --- | --- | --- |
| L1 | ch16_03.tex | 1 |
| L2 | ch16_03.tex | 2 |
| L3 | ch16_02.tex | 1 |
| L4 | ch16_01.tex | 1 |
| L5 | ch16_02.tex | 1 |
| L6 | ch16_02.tex | 1 |
| L7 | ch16_01.tex | 4 |
| L8 | ch16_03.tex | 2 |
| L9 | ch16_03.tex | 1 |
| L10 | ch16_01.tex | 1 |
| L11 | ch16_03.tex | 1 |
| L12 | ch16_02.tex (1), ch16_03.tex (2) | 3 |
| L13 | ch16_02.tex | 2 |
| L14 | ch16_01_solutions.tex | 1 |
| L15 | ch16_03.tex | 2 |

Each replacement was read in its sentence; none is wrong. No `\val`, `\label`, `\ref` or `\eqref` changed; no
number typed. No leftover „Kräusel…“, „symmetrisch um“, „Druck“ or „gekreuzt“ in the chapter's sources or strings.

## "For OS" items, provisional choices from the orchestrator's brief

1. 16.2 subsection titles: „Das Kreuzprodukt“, „Vertauschungsrelationen des Drehimpulses“, „Gleichzeitig scharfe
   Komponenten“ (ch16_02.tex). `checks/ch16/titles.md` still lists the old titles (outside the fixer's files).
2. In-practice title: „Kohlenstoffmonoxid in der Milchstraße“ (ch16_03.tex).
3. "Cancel": „heben sich auf“ allowed for terms of opposite sign in a sum. ch16_02.tex „heben sich die Terme mit
   $xy$ weg“ changed to „… auf“; the V16.6 solution („heben sich auf“) already conforms.

## Not applied / skipped

None.

## Build

`.\build_de.ps1 -Chapters 16 -Job de_ch16_fix` (16.8 min, exit 0): print `de_ch16_fix.pdf`, veraPDF
`PASS … de_ch16_fix.pdf ua2`; 0 overfull boxes in the log; HTML `build\html_de_ch16_fix`, German pass 0 problems;
0 English fallbacks. No LaTeX errors. Figure strings unchanged, so no `run_de.py` run.

## Checks

- `numbers_de.py ch16`: 10 files, 0 with problems.
- `collisions_de.py de_ch16_fix.pdf`: 0 candidates (the checker's one false hit, the stacked arrow labels in the
  16.1 levels figure, no longer appears).
