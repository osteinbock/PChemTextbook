# Fixes applied: German Chapter 15

Fixer: `fixer_de.md` version 2, Claude Opus 5.5 (`claude-opus-5-5`), high effort, 2026-11-22.
Flags: `checks/ch15/lang_flags.md` (L1–L18).

## Earlier run

A first fixer run (role version 1, Sonnet) was stopped within minutes under OS's Opus rule. It had already
written its edits (files dated 17:23) and built `de_ch15_fix.pdf`, but left no `fixes.md`. The chapter is not
in git, so I checked each flag against the files (Now text absent, Proposed text present once) and compared the
printed text of the checker's `de_ch15.pdf` (pre-fix) with my rebuild, word by word.

## Result

- **Applied, all 18** (L1–L18), each exactly as proposed and found correct; nothing to repair.
  - L18 (for OS): the checker's proposal „Rand der Wand" was used in all 8 places (ch15_02.tex 296, 297,
    300, 301, 324, 330, caption 350; ch15_02_solutions.tex 93), with case adjusted („dem hinteren Rand der
    Wand", „den hinteren Rand der Wand erreicht").
  - L8, L9 (provisional semicolon rule): applied in `strings/ch15_02.py` and `strings/ch15_03.py`;
    `run_de.py ch15_02` and `ch15_03` rerun.
  - OS items 1 and 2 (translator notes 2 and 3): kept „Ansatz" and the STM gloss, as the brief says. No
    edit needed.
- **Not applied / skipped:** none.
- **Other changes found:** the earlier run joined the source lines of the L2 sentence (ch15_02.tex:38) and of
  the L15 item (ch15_02.tex:452) into single lines. Whitespace only, no effect on the output; left as is.
  The PDF word diff shows no other text change beyond the 18 flags (only line-break and math-glyph order shifts).
- Not done here (outside this role): adding „Volumenkristall" to the term base (For OS item 5).

## Build

`.\build_de.ps1 -Chapters 15 -Job de_ch15_fix2`: exit 0, 17.3 min.
- veraPDF: `PASS ...\de_ch15_fix2.pdf ua2`.
- English fallbacks: 0. German HTML pass: 0 problems, still split 0.
- Overfull boxes: 0.
- Warning (pre-existing, not from a flag): `s153-fig2-alt` alt text of 158 characters.
- `collisions_de.py de_ch15_fix2.pdf`: 2 candidates, the same false hits the checker reported (numerator and
  denominator of κ = (1 eV / 0,0381 eV nm²)^½ and the 5 eV case).
- `numbers_de.py ch15`: 10 files, 0 with problems.
