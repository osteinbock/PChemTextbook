# Editor log, Chapter 5 (version 2 fix step)

Chapter lead acting as fix editor (Opus 5.5, claude-opus-5-5), 2026-11-22. Flags from `ch05_science.json` (1),
`ch05_numbers.json` (3), `ch05_style.json` (11), `ch05_build.json` (0).

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 (suggestion) | reject | The triage wording of PC-231 is applied as asked; the answer still states the figures it keeps (1.5 GPa, two), which the prompt and the text of 5.3 use. Adding a reason would reopen the precision point the reviewer raised. | none |
| numbers N1 (should-fix) | accept | D25 is decided (formatting.md §7) and Chapter 5 had five grouped four-digit values, one of them in a key this edit touched. | compute/ch05/ch05_04.py: s54-e3-RT, s54-e6-C, s54-e6-Bsq, s54-p3-ratio, s54-p3-RT ungrouped (2494, 2500, 1781, 5000, 2494.34); changelog D25 rows |
| numbers N2 (suggestion) | accept | The series note contradicted the new R_series field; a later script following it would bring back the bias. | species.H2.isotherm_300K.eos_R_note points to R_series, in the sandbox and book registries (one Edit each) |
| numbers N3 (suggestion) | reject | Both brackets are the values the two solutions compute and print; the comparison in C5.7(c) reads correctly with 508.3 K. | none |
| style S1 (should-fix) | accept | "that heat" pointed to the hydrogen reaction's heat. | P5.1 (new): "…while the most work from glucose exceeds the heat of its own combustion"; "the most electrical work the hydrogen cell can deliver" |
| style S2 (should-fix) | accept | Same as numbers N1. | as N1 |
| style S3 (should-fix) | accept | D23 rule; five openers missed. | commas in the 5.1 Key idea, the Fig. 5.1 caption, ch05_02.tex:422, ch05_03.tex:35 and :130 |
| style S4 (should-fix) | accept | "is often taken to be" can read as a convention of the book. | "It is easy to mistake the internal pressure of a liquid for the pressure that …" |
| style S5 (should-fix) | accept | The sentence did not parse. | "A common reading of fugacity is that it is a correction factor …" |
| style S6 (suggestion) | accept, own wording | The second clause lacked a verb; the reviewer's standard-state wording of PC-556 is kept. | "…can run, and it sets the most non-expansion work that this change can deliver." |
| style S7 (suggestion) | accept | Three clauses with the new condition buried at the end. | "…so the crossover is an estimate. It holds for pure calcite and lime with the carbon dioxide at 1 bar." |
| style S8 (suggestion) | reject | 34 words is "about 30" (formatting.md §4); the proposed 29-word version drops "large only for gases", which v1 had and the triage kept. | none |
| style S9 (suggestion) | accept | "reversible or not" belongs to "change". | "any infinitesimal change, reversible or not, between neighboring equilibrium states" |
| style S10 (suggestion) | accept | "known as" should name the test. | "which makes the equality of the mixed derivatives the test for exactness, known as Euler's criterion …" |
| style S11 (suggestion) | accept | Letter: "your" → "the review's"; serial comma. | letter PC-829 entry |

Totals: science 0/1/0, numbers 2/1/0, style 10/1/0 (accepted/rejected/deferred), build 0 flags. Nothing deferred to
the editor-in-chief beyond `work/v2/questions/ch05.md`. Values changed by the fix step: none (D25 reformats four keys
without changing them). Rebuild and gate results are in the changelog's build note.
