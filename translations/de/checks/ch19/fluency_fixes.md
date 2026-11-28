# Fluency fixes, Chapter 19 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2), with the differences of the run brief
  `translations/de/agents/fluency_run_brief.md` (prompt version 1, 2026-11-24)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch19/fluency_flags.md` (F1–F171; 80 should-fix, 91 suggestions)
- Started after `translations/de/checks/decisions_2026-11-24.md` ended with "DONE".
- Method: a Python script parsed every flag (Where, Severity, Now, Proposed), checked that each Now text occurs
  exactly once in its file, compared the `\val`, `\SI`, `\label`, `\ref`/`\eqref`, `\term` and number tokens of Now and
  Proposed (no difference in any flag), and replaced in place. Each file's encoding (UTF-8, no BOM) and line endings
  were kept: 10 files CRLF, 3 files LF (`ch19_opener`, `ch19_02_solutions`, `ch19_03_solutions`); the two LF-only
  lines 43–44 in the mixed `ch19_03_practice.tex` were restored to LF after the write.
- Every Proposed text was read against its German context; where the meaning could shift, against the English in
  `book/src/ch19_*.tex` (F34, F42, F109, F117, F120, F121, F131, F167, among others).
- No build or gate (the chapter lead runs them).

## Applied

169 flags, each exactly as written except F34 (one word, see below):

F1–F28, F31–F171.

All Now texts were still present and unique, including F127 (`ch19_04.tex:395`), a line changed earlier today by
another agent; the checker had written that flag against the current text.

**F34, applied with the modal kept.** English: "at an energy cost that two additional bonds can repay." The
proposal "doch zwei zusätzliche Bindungen bringen sie wieder ein" turns "can repay" into a fact; applied as
"Das kostet Energie, doch zwei zusätzliche Bindungen können sie wieder einbringen."

## Not applied

| Flag | Severity | Reason |
| --- | --- | --- |
| F29 | suggestion | Listed "for OS" by the checker (reading of the English "it" in "it has no counterpart in classical physics": rest of the bond or swapped term) |
| F30 | should-fix | Listed "for OS" by the checker (reading of the English "none" in "has none to offer": no unpaired electron or no pair) |

No flag was set aside for a missing Now text (a), an ambiguous relative pronoun in the Proposed text (b), a changed
`\val`, `\SI`, label, `\ref`, `\term` or number (c), or a change of meaning (d).

## For OS (left as they are)

1. F29 (`ch19_01.tex:280`): "…, und er hat in der klassischen Physik kein Gegenstück." The checker proposes
   "; dieser Teil der Bindung hat …", reading "it" as the rest of the bond.
2. F30 (`ch19_01.tex:282–284`): "…, wie Helium, hat keines anzubieten, …". The checker proposes "Ein Atom wie Helium,
   dessen Elektronen schon alle gepaart sind, hat kein ungepaartes Elektron anzubieten; …" (or "kein Elektron für ein
   Paar", if "none" means no pair).

## Counts

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 80 | 91 | 171 |
| Applied | 79 | 90 | 169 |
| Not applied ("for OS") | 1 | 1 | 2 |

## numbers_de

`python -I translations/de/tools/numbers_de.py ch19`: 13 files, 0 with problems (`\val` counts: 19.1 117, practice 34,
solutions 75; 19.2 118, 22, 114; 19.3 123, 28, 93; 19.4 140, 26, 149; opener 1).

## Files changed

`translations/de/src/ch19_opener.tex`, `ch19_01.tex` … `ch19_04.tex`, `ch19_01_practice.tex` … `ch19_04_practice.tex`,
`ch19_01_solutions.tex` … `ch19_04_solutions.tex`. No strings file, nothing else; nothing committed.
`ch19_04.tex` already carried another agent's uncommitted edit of today (line 392–395 and line-ending normalization of
lines 83 and 250–257); it was left as it was.

## Build and gate (chapter lead, 2026-11-24)

- `.\build_de.ps1 -Chapters 19 -Job de_flu_ch19`, then `.\gate_de.ps1 -Chapters 19 -Job de_flu_ch19`: build without errors, no LaTeX fix needed; **GATE PASSED**.
- veraPDF PDF/UA-2 PASS, /Lang de-DE; axe-core 48 runs, 0 violations; reflow FAIL 0, OVERHANG 0, OK-SCROLL 6; numbers_de 0 problems; English fallbacks 0.
- Pages: 30 (last gated build of this chapter: 30).
