# Fluency fixes, Chapter 4 (German edition)

- Fixer: German fix applier (`translations/de/agents/fixer_de.md`, version 2, with the changes of
  `translations/de/agents/fluency_run_brief.md`, prompt version 1, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch04/fluency_flags.md` (118 flags: 56 should-fix, 62 suggestions)
- Method: a Python script parsed every flag, checked that each **Now** text occurs exactly once in its file, that
  **Now** and **Proposed** carry the same `\val`, `\SI`, `\ref`, `\label`, `\term` and the same digits, and then
  replaced the texts in flag order (exact string replacement, line endings kept). Each flag was read in its
  paragraph first and judged against criteria (a)–(d) of the brief; the meaning was checked against `book/src/ch04_*.tex`
  where the rewrite reorders or adds a connective (F1, F44, F78, F80, F117 among others).
- The uncommitted English 2.1 edits in `ch04_02.tex` (`checks/v21_changes.md`, "Second set") were left as they are;
  every flag on that file still matched exactly, and the edits sit on top of them.

## Result

All 118 **Now** texts were found exactly once; no flags overlapped (F11/F12, F24/F25 and F70/F71 touch neighboring
text and were applied in order without conflict).

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Flags | 56 | 62 | 118 |
| Applied | 55 | 61 | 116 |
| Not applied | 1 | 1 | 2 |

### Not applied

| Flag | Severity | Reason |
| --- | --- | --- |
| F79 (ch04_03.tex:440) | suggestion | "For OS" item of the checker (wording of "grow without bound" against the term base); left as it is. |
| F99 (ch04_04.tex:393–394) | should-fix | (b): the proposed "die Anordnungen der Wasserstoffatome, die nach den beiden Eisregeln zulässig sind" still has a relative "die" that can point to two plural nouns, and the nearer one ("Wasserstoffatome") is the wrong antecedent; "allen" after the semicolon has the same two candidates. The proposal removes the subject/object ambiguity of the current "die die … zulassen" but not this one. Left for the chapter lead or OS. |

### Applied (116)

ch04_opener.tex: F1.
ch04_01.tex: F2–F27.
ch04_02.tex: F28–F54.
ch04_03.tex: F55–F78, F80–F84.
ch04_04.tex: F85–F98, F100–F106.
ch04_01_practice.tex: F107. ch04_02_practice.tex: F108–F110. ch04_04_practice.tex: F111–F113.
ch04_01_solutions.tex: F114, F115. ch04_03_solutions.tex: F116, F117. ch04_04_solutions.tex: F118.

Judged and applied, with a note:

- F28 (key idea, 4.2): "die Summe der Wärmeportionen, die es … aufnimmt": "die" can grammatically point to "Summe" or
  "Wärmeportionen", but both readings say the same thing and the nearer noun is the intended one.
- F40 (4.2): the kept clause "Herleitung~…, aus der Gl.~… folgte" can point to the derivation or the equation; both
  readings are true and the clause is unchanged from the current text.
- F70, F71 (4.3): "so ist er ein kleiner Carnot-Prozess" and "Diese bilden einen Zickzackweg": personal or
  demonstrative pronouns, not relatives; the strip and the outer edges are the only sensible antecedents.
- F89 (4.4): "Diese Lücke füllt das Debyesche $T^3$-Gesetz" is object-first, as is usual when "diese" links to the
  sentence before; no pronoun, and the meaning is unambiguous.
- F78 (4.3): "den Druck des Dampfs" for the refrigerant after it has evaporated; matches the English "its pressure".

## Checks after applying

- `python -I tools\numbers_de.py ch04` (from `translations/de`): 13 files, 0 with problems.
- Every edited file: braces balanced (as at HEAD), the sequence of `\begin`/`\end` environments identical to HEAD,
  `\val`/`\ref`/`\label`/`\term` unchanged and the same number of `\SI` and `$`, except: `ch04_02.tex` lacks six `\val`
  and six `\SI` against HEAD (the earlier English 2.1 edits of today, not these flags; no flag changes a macro), and
  `ch04_04.tex` has two more `$` (F96 writes "$n$-Octan" as subject).
- Not built: the chapter lead runs the print and HTML build and the gate.
