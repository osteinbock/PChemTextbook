# Fixes applied: German Chapter 17

Fixer: `translations/de/agents/fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch17/lang_flags.md` (L1–L20). No earlier fixer run on this chapter.

## Applied

All 20 flags, every part, by script (exact string replacement, each Now text found exactly once):
L1 (error), L2 (a)–(e), L3, L4, L5 (a)–(c), L6 (a)–(c), L7, L8, L9, L10 (a)–(b), L11, L12, L13 (a)–(b), L14,
L15, L16, L17 (a)–(b), L18, L19, L20. Each read in context first; none was wrong, none typed a number or touched a
`\val`, `\label` or `\ref`.

## "For OS" items (provisional choices from the orchestrator's brief)

1. $r_\mathrm{w}$ kept (no change).
2. „Geschwindigkeitskonstante(n) der spontanen Emission" kept (no change).
3. Spin angular momentum is „Eigendrehimpuls": `ch17_03.tex` keyidea („trägt einen Eigendrehimpuls, den Spin …")
   and the definition in „Ein eigener Drehimpuls" („trägt jedes Elektron einen Eigendrehimpuls, den
   \term{Elektronenspin} …"). „innerer Drehimpuls" stays once, in the misconception box, where the English says
   "intrinsic angular momentum". The subsection title „Ein eigener Drehimpuls" ("An angular momentum of its own") is
   unchanged.

## Orchestrator's extra item

`ch17_03.tex`, alt text of the spectroscope photo: „aus dem 19.~Jahrhundert" → „aus dem neunzehnten Jahrhundert"
(the English writes "nineteenth-century"; `numbers_de.py` had flagged the typed 19).

## Skipped / not applied

None.

## Build (`build_de.ps1 -Chapters 17 -Job de_ch17_fix`)

- Print `de_ch17_fix.pdf`: veraPDF `PASS … ua2`; 0 overfull boxes in the log.
- HTML `build\html_de_ch17_fix\`: German pass 0 problems; 4 LaTeXML MathParser warnings (`ch17_02.tex` l. 219,
  `ch17_02_solutions.tex` l. 38, lines not touched by the fixes).
- English fallbacks: 0.
- No figure strings edited, so `run_de.py` was not needed.
- `numbers_de.py ch17`: 10 files, 0 with problems.
- `collisions_de.py de_ch17_fix.pdf`: 6 candidates, all false hits: the term symbols 2s ²S₁/₂, 3s ²S₁/₂, 4p ²P₁/₂
  etc., whose superscript 2 pdftotext prints as a separate number.
