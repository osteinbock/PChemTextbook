# Fixes applied: German Chapter 14

Fixer: `translations/de/agents/fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch14/lang_flags.md` (13). Applied by a Python string-replacement script (line endings kept per file:
ch14_02, ch14_03, ch14_04 and strings/ch14_02.py are CRLF), each flag read in context first.

## Applied (13 of 13)

L1 (ch14_01.tex), L2 (ch14_01_solutions.tex), L3, L4 (ch14_02.tex), L5 (ch14_02_practice.tex), L6
(ch14_02_solutions.tex), L7–L12 (ch14_04.tex), L13 (ch14_04_solutions.tex): each Now text found once and replaced by
the Proposed text exactly. No `\val`, `\label`, `\ref` or number touched.

## "For OS" items, provisional choices from the orchestrator's brief

1. **Born interpretation:** „Bornsche Wahrscheinlichkeitsinterpretation" kept at its first use (the `\term` in 14.2,
   line 26); the six later uses read „Bornsche Deutung" / „Bornschen Deutung" (ch14_02.tex five, ch14_03.tex one).
2. §3b table entry: not a chapter-file change; left for the term base.
3. **Example 14.4 title:** „Geschwindigkeitsunschärfe eines Elektrons im Atom" (ch14_04.tex).
4. **„doppelt so groß"** (14.2 misconception box, English "twice the density"): word value `s142-mc-sum` „zwei" →
   „doppelt" in `strings/ch14_02.py`, and `\val{s142-mc-sum} Mal so groß` → `\val{s142-mc-sum} so groß` in
   ch14_02.tex. The `\val` key stays.

Also: the stale comment in `strings/ch14_02.py` about a decimal comma in the figure number was updated. After the
`strings/common.py` fix, `python -I translations/de/compute/run_de.py ch14_02` writes „Abbildung 14.3" in the long
description of the packet figure (checked in `build/compute/out/ch14_02_de.tex`).

## Not applied / skipped

None.

## Checks

- `numbers_de.py ch14`: 13 files, 0 with problems.
- Build `.\build_de.ps1 -Chapters 14 -Job de_ch14_fix` (19.8 min, print and HTML): veraPDF
  `PASS ...\de_ch14_fix.pdf ua2`; 0 overfull boxes in `de_ch14_fix.log`; 0 English fallbacks; HTML German pass
  0 problems, still split 0.
- `collisions_de.py de_ch14_fix.pdf`: 0 candidates.
- No LaTeX errors from the replacements; nothing repaired.
