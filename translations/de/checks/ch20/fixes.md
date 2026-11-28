# Fixes applied: German Chapter 20

Fixer: `translations/de/agents/fixer_de.md` (version 2), Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch20/lang_flags.md` (17 flags, 20 Now/Proposed pairs). Applied by script (exact string replacement,
each Now text found exactly once, line endings kept); a second run reports every pair as already applied. No earlier
fixer run on this chapter.

## Applied (17 of 17)

| Flag | File | Severity |
| --- | --- | --- |
| L1 | ch20_01_solutions.tex | should-fix |
| L2 | ch20_02.tex | should-fix |
| L3 | ch20_02.tex | suggestion |
| L4 | ch20_02.tex | suggestion |
| L5 | ch20_03.tex | suggestion |
| L6 | ch20_03.tex | should-fix |
| L7 (1), (2) | ch20_03.tex | should-fix |
| L8 | ch20_03_solutions.tex | error |
| L9 (1), (2) | ch20_03_solutions.tex | should-fix |
| L10 | ch20_04.tex | suggestion |
| L11 | ch20_04.tex | should-fix |
| L12 | ch20_04.tex | should-fix |
| L13 (1), (2) | ch20_04.tex | suggestion |
| L14 | ch20_04.tex | should-fix |
| L15 | ch20_04.tex | should-fix |
| L16 | ch20_04.tex | suggestion |
| L17 | ch20_04_practice.tex | suggestion |

Each was read in context and judged correct; none touches a `\val`, `\label`, `\ref` or `\eqref` key or types a number.

## Not applied / skipped

None. For-OS items, per the orchestrator's brief: „freies Paar“ in the Figure 20.1 labels stays (column width);
xc stays explained once, as the chapter has it. No change needed for either.

## Build (`.\build_de.ps1 -Chapters 20 -Job de_ch20_fix`)

- Print: `PASS ... de_ch20_fix.pdf ua2` (veraPDF PDF/UA-2); 0 overfull boxes in `de_ch20_fix.log`.
- HTML: `build\html_de_ch20_fix`, German pass 12 pages, 0 problems, still split 0.
- English fallbacks: 0.
- Plus-signed values (orchestrator's `de_values.py` fix): Table 20.5 now prints „(+3,1)“ and „(+1,74)“; no plus-signed
  value with a decimal point is left in the PDF text. The 20.2 solution vectors (semicolons) are in this build.
- `numbers_de.py ch20`: 13 files, 0 with problems.
- `collisions_de.py de_ch20_fix.pdf`: 9 candidates, all false hits (orbital labels „O 2s“, „H 1s“, Figure 20.1,
  Table 20.1 and the basis-set count in 20.3).
