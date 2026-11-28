# Fluency fixes, Chapter 23 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the differences of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch23/fluency_flags.md` (130 flags: 65 should-fix, 65 suggestions)
- Method: a Python script parsed every flag, matched each **Now** exactly once in its file (all ten ch23 files
  are LF, UTF-8; written back unchanged in encoding and line endings), compared `\val`, `\SI`, `\ref`, `\label`,
  `\term` and digit runs between **Now** and **Proposed**, and replaced in place. Every proposal was read in
  context; the doubtful ones (F23, F25, F36, F51, F57, F58, F59, F63, F72, F82, F86, F93, F108, F111, F115,
  F116, F130) were checked against `book/src/ch23_*.tex`.
- Not built or gated (the chapter lead runs the build and gate).

## Applied (129)

All flags F1–F130 except F120, each as written, with one exception:

- **F89** (`ch23_03.tex:89–90`) applied with the commas German requires around an infinitive group with "ohne"
  (the proposal dropped them): "Aus diesen Banden fallen die Ionen innerhalb kurzer Zeit, ohne Licht
  auszusenden, in ein viel langlebigeres Niveau, ein \term{metastabiles Niveau}." The flag's point (the
  defining term next to its noun) is kept.

Notes on the checks:

- F25 removes a repeated `$\mathrm{N_2^+}$` (the only digit-run difference, the subscript 2); no `\val` or
  number changes. The meaning matches the English ("with each state's own constants and repeated for N₂⁺").
- No flag's **Now** text had been changed by another agent today: all 130 were found exactly once.
- No proposal leaves an ambiguous relative pronoun (criterion b); none changes a `\val`, `\SI`, label, `\ref`,
  `\term` or number (criterion c); none changes what the sentence says against the English (criterion d).

## Not applied (0 apart from "for OS")

None.

## For OS (1, left as is)

- **F120** (`ch23_03_practice.tex:17–18`, should-fix): the English is ambiguous about which value "a value
  chosen for this item" refers to (the pulse energy or the ruby wavelength). The checker's proposal reads it
  as the pulse energy; listed "for OS", so not applied.

## Counts

| | flags | applied | not applied | for OS |
| --- | --- | --- | --- | --- |
| should-fix | 65 | 64 (F89 with added commas) | 0 | 1 (F120) |
| suggestion | 65 | 65 | 0 | 0 |
| **Total** | **130** | **129** | **0** | **1** |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch23` (run from `translations/de`): all ten files ok
(`\val` counts 110, 13, 92, 113, 35, 130, 117, 50, 215, 5), "numbers_de: 10 file(s), 0 with problems".

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 23 -Job de_flu_ch23`, then `.\gate_de.ps1 -Chapters 23 -Job de_flu_ch23`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 44 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 2; numbers_de 0 problems; English fallbacks 0.
- Pages: 23 (last gated build of this chapter: 23).
