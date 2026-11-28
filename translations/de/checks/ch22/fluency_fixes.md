# Fluency fixes, Chapter 22 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of the run brief
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch22/fluency_flags.md` (F1–F183: 54 should-fix, 129 suggestions)
- Decisions file `translations/de/checks/decisions_2026-11-24.md` ended with DONE before this run; it lists
  Chapter 22 as unchanged. The Chapter 22 sources had no uncommitted changes when this run started.
- Not built or gated here (the chapter lead runs the build and gate).

## Method

A Python script read each flag's Now and Proposed blocks and searched for the Now text in the named file, with each
line break matching CRLF or LF. Each replacement used the line ending of the matched passage, and the files were
written back as UTF-8 bytes. Before applying, the script checked that every Now text occurs exactly once in its
file. It also checked that Now and Proposed contain the same multiset of `\val{…}`, `\ref`/`\eqref`/`\label`/`\term`
keys, `\SI` commands and digits. All 183 passed both checks. Each flag was also read in context for criteria (b)
and (d) of the brief, and I compared the English in `book/src/` wherever a proposal moves or rewords content
(including F32, F66, F94, F98, F99, F129, F132, F150, F159, F165, F171). A second run of the script found every
applied Proposed text in place. Line-ending counts per file match HEAD (no LF lines added to CRLF files), with no
BOM added.

## Applied (182)

F1–F82, F84–F183, each exactly as written.

Notes on cases I checked against the English:
- F129 ("beide stammen aus denselben gemessenen Konstanten"): the English "which comes from the same measured
  constants" means the same constants that generated the table's lines, so naming both values keeps the meaning.
- F159 ("Dieses Verhältnis der doppelten Sauerstoffmasse zur Kohlenstoffmasse hält den Schwerpunkt fest"): the
  English identifies the factor with the mass ratio, and "Dieses Verhältnis" keeps that identification.
- F132 and F171: in both, the old pronoun pointed to the wrong noun ("er" pointed to the laser instead of the
  frequency factor of the previous sentence, and "sie" to the bending mode instead of the surface). The proposals
  name the intended noun.
- F165 ("dabei sind … zu berücksichtigen") renders "allowing for" within the step-by-step procedure, so the meaning
  is unchanged.
- No proposal leaves an ambiguous relative pronoun. The new relatives use intransitive verbs, passive voice or a
  pronoun with only one possible referent (F7, F14, F39, F55, F80, F94, F119, F130, F134, F135, F136).

## Not applied (0)

None. Every Now text was still in its file, no proposal changes a protected token, and none changes what the
sentence says.

## For OS (1, left unapplied)

- **F83** (ch22_03.tex:20–21, should-fix). The relative clause in "Abschätzung der Steifigkeit der Bindung, die
  Abschnitt … umgerechnet hat" is ambiguous; the English ("the stiffness of the bond, which Section 15 turned into a
  force constant") is open in the same way. The proposal takes "Steifigkeit"; it awaits OS's confirmation.

## Counts

| | flags | applied | not applied | for OS |
| --- | --- | --- | --- | --- |
| should-fix | 54 | 53 | 0 | 1 |
| suggestion | 129 | 129 | 0 | 0 |
| **total** | **183** | **182** | **0** | **1** |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch22` (after applying): `numbers_de: 16 file(s), 0 with problems`
(every file "ok").

## Files changed

`translations/de/src/ch22_opener.tex`, `ch22_01.tex`, `ch22_01_practice.tex`, `ch22_01_solutions.tex`,
`ch22_02.tex`, `ch22_02_practice.tex`, `ch22_02_solutions.tex`, `ch22_03.tex`, `ch22_03_practice.tex`,
`ch22_03_solutions.tex`, `ch22_04.tex`, `ch22_04_practice.tex`, `ch22_05.tex`, `ch22_05_practice.tex`,
`ch22_05_solutions.tex` (326 insertions, 331 deletions). Nothing in `strings/` (no flag names a string). Nothing
committed.

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 22 -Job de_flu_ch22`, then `.\gate_de.ps1 -Chapters 22 -Job de_flu_ch22`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 52 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 6; numbers_de 0 problems; English fallbacks 0.
- Pages: 36 (last gated build of this chapter: 36).
