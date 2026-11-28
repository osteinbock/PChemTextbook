# Fluency fixes, Chapter 25 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of the run
  brief `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch25/fluency_flags.md` (F1–F156: 45 should-fix, 111 suggestions)
- Started after `translations/de/checks/decisions_2026-11-24.md` ended with "DONE". The decisions agent's earlier
  edits to `ch25_01.tex`, `ch25_02.tex` and `ch25_03.tex` were left as they were; every **Now** text was still an
  exact, unique substring of its file, so criterion (a) did not arise.
- Method: one Python script parsed the flags, checked each **Now** for a unique match, checked that **Now** and
  **Proposed** hold the same `\val`, `\SI`, `\ref`, `\eqref`, `\label`, `\term`, `\engl` tokens and digits (all 156
  equal), and replaced the text exactly. All thirteen files are UTF-8 with LF line endings; they were read and
  written as bytes, so encoding and line endings are unchanged. Each proposal was read in its context; doubtful
  ones were compared with `book/src/ch25_*.tex`.
- Not built and not gated (the chapter lead runs the build and gate).

## Applied (153)

Should-fix (44): F2, F3, F9, F10, F13, F15, F16, F19, F24, F29, F30, F34, F35, F36, F37, F40, F42, F46, F47, F48,
F51, F54, F59, F68, F72, F75, F83, F90, F97, F98, F99, F105, F107, F112, F114, F118, F119, F129, F133, F139,
F142, F147, F148, F154.

Suggestions (109): F1, F4–F8, F11, F12, F14, F17, F18, F20–F23, F25–F28, F31–F33, F38, F39, F41, F43–F45, F49,
F50, F52, F53, F55–F58, F60–F67, F70, F71, F73, F74, F76–F82, F84–F89, F91–F96, F100, F101, F103, F104, F106,
F108–F111, F113, F115–F117, F120–F128, F130–F132, F134–F138, F140, F141, F143, F145, F146, F149–F153, F155, F156.

Checks on the context that confirmed a proposal: F38 (a display follows, so "ausgeschrieben lautet sie" leads into
it); F46 (the antecedent "die wahrscheinlichste Konfiguration" is what the English "near it" means); F48 (English:
"x … positive at every positive temperature", so the proposal is right that $x$ is meant); F72 ("Diese Temperatur"
is the characteristic vibrational temperature named just before); F75 (`\ref{chl-ch13-pho-mean}` is a challenge
item, so "in \ref{…}" reads correctly); F129 ("sie" can only be the zero-point energy); F130, F132, F146 (the added
"also", "Dadurch", "daher" state the consequence that the English gives by "so that" or word order).

## Not applied (3)

- **F102** (should-fix, ch25_03.tex:255–257, criterion b). The proposal ends "erlaubt sind nur die Produkte aus einer
  Rotations- und einer Kernspinwellenfunktion, die diese Symmetrie haben". The plural relative "die … haben" can point
  to "die Produkte" or to the pair "einer Rotations- und einer Kernspinwellenfunktion", the nouns it directly follows;
  the English says "only those products … that have the symmetry". The sentence is unchanged. A rewrite without the
  ambiguity, for the lead or OS, would start from the product, for example "erlaubt sind nur Produkte mit dieser
  Symmetrie, jeweils aus einer Rotations- und einer Kernspinwellenfunktion gebildet".
- **F144** (suggestion, ch25_04.tex:439–441). The flag's reason is that "oft bei wenigen Kelvin" seems to describe
  the levels; the proposal's new sentence "Dort liegen sie oft bei wenigen Kelvin" has the same problem, since "sie"
  can be the maxima, the ions or the low levels. The pronoun is personal, not relative, but it leaves the ambiguity
  the flag sets out to remove, so the sentence is unchanged.
- **F69** (suggestion, ch25_02.tex:226): listed "For OS" in the flag file ("einige Elektronenvolt" adds a quantifier
  the English implies only by the plural). Not applied.

## For OS

- F69, as above.

## Counts

| Severity | Flags | Applied | Not applied |
| --- | --- | --- | --- |
| should-fix | 45 | 44 | 1 (F102) |
| suggestion | 111 | 109 | 2 (F69 for OS, F144) |
| **Total** | **156** | **153** | **3** |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch25`, run from the repository root after applying:
`numbers_de: 13 file(s), 0 with problems` (every file "ok").

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 25 -Job de_flu_ch25`, then `.\gate_de.ps1 -Chapters 25 -Job de_flu_ch25`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 48 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 4; numbers_de 0 problems; English fallbacks 0.
- Pages: 30 (last gated build of this chapter: 29).
