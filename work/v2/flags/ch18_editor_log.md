# Chapter 18, version 2: decisions on the checkers' flags

Fix step by the chapter lead (Opus 5.5, high effort), 2026-11-22. Flags in `ch18_science.json`, `ch18_numbers.json`,
`ch18_style.json`, `ch18_build.json` (build: no flags).

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 / style S1 | accept | "needs only two results" was not true: three side remarks of 18.2 still point to 18.1 | ch18_02: "rests mainly on two results of Section 18.1"; opener as in style S2 |
| science S2 | accept | 17.3 defines parity only for an orbital, so the parity of a level needed one clause | ch18_04: "differ in parity (Section 17.3), the product of the parities of the occupied orbitals"; P18.24(b): "(both even, since two odd p orbitals give an even product)" |
| science S3 | reject | The item asks the student to give the section's symmetry argument in words, which is what a conceptual item checks; a new case would make it a new problem | none |
| numbers N1 | reject | The label in the first column follows the marked rows already merged for Chapter 5 (PC-833); the values are right and the HTML table reads well | none |
| style S2 | accept | Awkward pronouns, and the field ran long | opener: "Section 18.1 can also be read last, because Section 18.2 restates its main results." |
| style S3 | accept | The letter lacked the book-wide changes | letter: section "Changes not tied to an item of this chapter" (D47, passes 1–2, D24, pass 5, pass 15) |
| style S4 | accept | Missed D23 comma | ch18_03: "Within a p subshell, the electrons" |
| style S5 | accept | The new sentence restated the H₁₂ = 0 limit given a few lines later | ch18_01: "…the secular equation, which holds for H₁₂ = 0 as well (the first of the two limits below)." |
| style S6 | accept | Unclear "they" | 18.1 concept answer: "the contributions of the two sides cancel" |
| style S7 | accept | Odd construction | 18.1 concept item: "starting from what the first-order correction averages" |

Counts: science 2 accepted, 1 rejected; numbers 0 accepted, 1 rejected; style 7 accepted, 0 rejected; build 0 flags.
Deferred: none.

Gate after the fixes (print rebuilt by the build checker from the final sources; HTML rebuilt after the fix edits):
print build with no undefined references, veraPDF PDF/UA-2 PASS, axe 0 violations (124 runs), `tools/v2_reflow_check.py`
on the nine changed pages 0 FAIL (6 OVERHANG, 2 OK-SCROLL, as in v1), compare.py 40 differences, 0 untraced.
