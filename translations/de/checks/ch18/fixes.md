# Fixes applied: German Chapter 18

Fixer: `translations/de/agents/fixer_de.md` v2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
An earlier fixer run (Sonnet, v1, stopped by the orchestrator) had already edited the files and left no
`fixes.md`. The chapter is not yet in git, so each flag was checked in the files against its Now and Proposed text
(script, white space normalized): Now text absent, Proposed text present once.

## Applied

All 12 flags, L1–L12, as proposed (every sub-replacement of L1, L2, L3 and L6 checked separately; 20 in all).
All were found applied by the earlier run; contexts read and correct, with one repair:

- **L5** (ch18_04.tex:108–109): the proposal, applied literally, leaves the relative clause without its comma
  („mit sechs Spinorbitalen von denen zwei …"). Repaired to „mit sechs Spinorbitalen, von denen zwei ausgewählt
  werden, anstelle der Moleküle:".

## For OS items (orchestrator's provisional choices)

1. „Nullstelle": kept (term base G, locked).
2. L3 („sich mischen"): applied.
3. Derivation title: the flag gives a noun phrase, so shortened to „Die Testenergie als obere Schranke"
   (ch18_01.tex:89; already done by the earlier run).

## Not applied / skipped

None. No proposal touched a `\val`, `\label`, `\ref` or `\eqref` key or typed a number.

## Build (`-Job de_ch18_fix2`)

- Print `de_ch18_fix2.pdf`: veraPDF `PASS … ua2`; 0 overfull boxes in the log.
- HTML `build\html_de_ch18_fix2`: German pass 0 problems, still split 0.
- English fallbacks: 0.
- `numbers_de.py ch18`: 13 files, 0 with problems.
- `collisions_de.py de_ch18_fix2.pdf`: 5 candidates, the same 5 false hits the checker listed (Ions braucht 14,0-mal;
  level labels in Figure 18.6 and Table 18.3; 1 eV den 8065,54 cm⁻¹). No new collision.
