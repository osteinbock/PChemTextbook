# Version 2: organization and plan seed (2026-11-21)

Read with `process_diary_v2.md` (which holds the editor-in-chief's full instructions). Version 1 is frozen at git tag
`v1.0`; never edit it. Version 2 is built on `main` and released as tag `v2.0`.

## Files

| Path | What |
| --- | --- |
| `book/` | the English source, edited in place toward v2 (v1 is recoverable from the tag) |
| `work/v2/reviews/` | links and extracted item lists: GPT findings (PC-xxx, 896) and OS comments ([001]–[161]) |
| `work/v2/triage/chNN.md` | one table per chapter: item ID, quote, verdict (change / no change / discuss), reason, files |
| `work/v2/discuss.md` | items that need OS's decision, grouped (publication details, Lagrange multipliers, TST via R = TS‡ → P, figures and licenses, house-style rules) |
| `work/v2/reply_letter.md` | the letter: every review item answered by ID, with the change made or the reason for none; plus "changes not requested" with their reason |
| `work/v2/changelog.md` | per-chapter list of changes with item IDs (traceability; feeds the letter) |
| `work/v2/regression/` | v1 inventories (equations, examples, values, problem–solution pairs, labels, citations) and the v2 comparison |
| `releases/` (ignored by git) | built PDFs; published as GitHub Release assets for v1.0 and v2.0 |

## Translations (later)

Keep the English tree as the single source of computed numbers: `compute/` and `registry/` stay shared, and a
translation is a parallel tree `translations/<lang>/` (`de`, `zh-Hans`) with its own `src/` (translated LaTeX), its
own string table for script-generated text (alt texts, long descriptions, captions written by scripts) and locale
settings (siunitx decimal comma for German; CJK fonts for LuaLaTeX and LaTeXML for Chinese). Rules for v2 that make
this easier: no prose generated inside scripts except through one string function; numbers only through `\val`.

## Plan seed (for the fresh orchestrator session after the reset)

1. Extract both reviews into item lists by chapter (one cheap agent; no edits).
2. Triage by chapter (about 10 agents, one per chapter group): read the items and the v1 sources, write
   `triage/chNN.md` with a verdict per item and the broad checks the item suggests elsewhere. OS reads `discuss.md`.
3. Regression inventory of v1 (one agent, scripted).
4. After OS's ok: chapter editors apply the "change" verdicts with traceable notes; then per chapter a science and
   numbers checker and a build/accessibility checker (veraPDF, axe with per-element 320 px check), then the book-wide
   passes (Oxford comma and title punctuation, box-title separator, equation line breaks, problem-label spacing,
   inline-math density), then the regression comparison, the letter, and the full build.
