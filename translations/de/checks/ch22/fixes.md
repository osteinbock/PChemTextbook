# Fixes applied: German Chapter 22

Fixer: role `translations/de/agents/fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort,
2026-11-22. Flags: `checks/ch22/lang_flags.md` (L1–L19). No earlier fixer run (all chapter files untracked, no
`fixes.md`).

## Applied (exact Now → Proposed, by script; each read in context first)

L1, L2, L5 (`ch22_03.tex`); L3 (`ch22_02_solutions.tex`); L4, L7, L8, L14, L17 (`ch22_05.tex`); L6, L10, L12
(`ch22_02.tex`); L9 (`strings/ch22_03.py`, alt text still 149 characters); L11, L13, L18 (`ch22_04.tex`);
L15, L16 (`ch22_01.tex`); L19 (`ch22_04_practice.tex`). 19 of 19.

## For OS items (provisional choices from the orchestrator's brief)

1. „Fingerprint-Bereich“: applied (L8). The row in `checks/ch22/terms_new.md` still says „Fingerabdruckbereich“;
   that file is outside this role's edit scope, left for the orchestrator.
2. Beehive board: translator's „Bienenstockbrett“ kept (no flag proposes a replacement).
3. 22.4 Aus-der-Praxis title: shortened to the checker's noun phrase „Pigmentbestimmung ohne Probe“
   (`ch22_04.tex`, `\begin{practice}`). `checks/ch22/titles.md` row not updated (outside scope).
4. N_o/N_u kept; the stil_de.md §4a row is for OS.

## Not applied / skipped

None. No proposal touched a `\val`, `\label`, `\ref` key or typed a number.

## Build

`python -I translations/de/compute/run_de.py ch22_03` (figure strings), then
`.\build_de.ps1 -Chapters 22 -Job de_ch22_fix`: print and HTML done (12.4 min). veraPDF:
`PASS …\de_ch22_fix.pdf ua2`. 0 English fallbacks, 0 overfull boxes in `de_ch22_fix.log`. German HTML pass:
0 problems, still split 0. `numbers_de.py ch22`: 16 files, 0 with problems.

## Collisions

`collisions_de.py de_ch22_fix.pdf`: 2 candidates, both false hits. „A = 0,800 bei 451,0 nm 0,8“ (figure label
against an axis tick, as the checker found). „auf 3458,16 GHz −19,82 GHz = 3438,34 GHz“ (ch22_02_solutions,
prc-ch22-rot-distort b): a subtraction in an untouched sentence, not a unit-then-number trap.
