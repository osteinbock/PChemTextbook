# Fluency fixes, Chapter 5 (German edition)

- Role: German fix applier (`translations/de/agents/fixer_de.md`, with the differences of
  `translations/de/agents/fluency_run_brief.md`, step 2)
- Model: Claude Opus 5.5 (`claude-opus-5-5`), high effort
- Date: 2026-11-24
- Input: `translations/de/checks/ch05/fluency_flags.md` (F1–F103: 47 should-fix, 56 suggestions)
- Method: a Python script read the flag file and replaced each **Now** with its **Proposed** by exact match
  (line endings of each file kept: CRLF, LF and the mixed `ch05_04.tex` unchanged). Every **Now** was found
  exactly once; no flags overlap. Each flag was read in context before applying and judged against criteria
  (a)–(d) of the brief; the doubtful ones were checked against `book/src/ch05_*.tex`.
- Already in the working tree, untouched: the English 2.1 edit in `ch05_02.tex` (the ΔU sentence after the
  van der Waals derivation, `v21_changes.md`, "Second set"). It is still in place; no flag touched it.

## Result

| | should-fix | suggestion | total |
| --- | --- | --- | --- |
| Applied | 47 | 56 | 103 |
| Not applied | 0 | 0 | 0 |

Not applied by reason: (a) Now text gone 0; (b) ambiguous pronoun 0; (c) `\val`/`\SI`/label/`\ref`/`\term`/number
changed 0; (d) meaning changed 0. The "For OS" item (legend-style captions, `ch05_02.tex` Joule–Thomson figure, a
book-wide convention) was not a flag and was not applied.

## Per flag

All applied as written: F1–F103.

Checked against the English and kept as written (notes, not reasons to skip):

- F7: "Mehr lässt $\Delta A=…$ nicht zu" renders "the most that ΔA allows".
- F13, F30, F102: the new personal or demonstrative pronoun ("sie beträgt", "Diese liegt", and "Sie liegt" in the
  following sentence) points to the nearest noun or the subject; the other candidate (Umwandlung, Verdampfung) gives
  no sense.
- F14, F71: the relative clauses "die dieselbe Reaktion … freisetzt" and "die die Wärme aufnimmt" were already in the
  Now text; the rewrite does not add them, and F71 now puts "der Umgebung" directly before its clause.
- F58: the product $TS_\mathrm{m}$ is named two sentences earlier ("das Produkt $TS_\mathrm{m}$ wächst schneller").
- F69, F75: the new subjects ("die Gleichung"; "Reaktortemperatur …, für die Beispiel … ermittelt hat") say what
  the English says ("a calorimetric reaction enthalpy carries …"; "the converter whose ΔrH° Example … found").
- F91 (borderline under (b), applied): after the rewrite the clause "das sich wie ein ideales Gas verhält" stands
  after "beschrieben"; it follows "das reine Gas bei $p^\circ$" directly, which is the reading the English has ("the
  pure gas at p° behaving as an ideal gas"). "eines Gases" earlier in the sentence is the only other neuter noun,
  as it was in the Now text.

## Checks after applying

- `python -I tools\numbers_de.py ch05` (from `translations/de`): 13 files, 0 with problems.
- Every edited file against `HEAD`: braces balanced, `\begin`/`\end` environments unchanged, `\val`, `\ref`,
  `\label`, `\term`, `\index` keys unchanged, `$` parity and parentheses balanced. The only key difference is in
  `ch05_02.tex` and comes from the earlier English 2.1 edit (four `\val` keys removed, one `\ref` added), not from
  this run.
- No build run (the chapter lead builds and gates).

Files edited: `translations/de/src/ch05_opener.tex`, `ch05_01.tex`, `ch05_01_practice.tex`,
`ch05_01_solutions.tex`, `ch05_02.tex`, `ch05_02_practice.tex`, `ch05_02_solutions.tex`, `ch05_03.tex`,
`ch05_03_practice.tex`, `ch05_03_solutions.tex`, `ch05_04.tex`, `ch05_04_practice.tex`, `ch05_04_solutions.tex`.
No strings file was named by a flag.
