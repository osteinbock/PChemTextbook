# Chapter 25, version 2: editor log (fix round)

Chapter lead (Opus 5.5), 2026-11-22. Flags from `ch25_science.json` (0), `ch25_numbers.json` (2),
`ch25_style.json` (14) and `ch25_build.json` (3). Every accepted flag is a changelog row in the "Fix round" table
of `work/v2/changelog/ch25.md`; the letter is updated where an entry changed.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science (none) | — | The science checker re-derived the new Derivation, C25.2(e), the q_x display and the changed values and found no error | — |
| N1 (should-fix) | accept | With P() returning unrounded values, theta() used the full hc/k_B, so the products printed in P25.11 and P25.12 did not follow from the printed 1.43878 K cm | theta() multiplies by the printed constant; P25.11 Θ_V printed as 2273.55 K (six figures, so that 2273.55/298 = 7.629 reproduces); P25.12 bend 959.67 K, x = 3.2204 |
| N2 (suggestion) | accept | The new assertions compared the full-constant gap with itself | hc_p built from the printed five-figure h and c |
| S1 (should-fix) | accept | D23 | "For a large sample, nearly all …" |
| S2 (should-fix) | accept | "very" is on the list of words to avoid; "in it" was ambiguous | Sentence split; "very close" → "close"; "in it" → "in the state" |
| S3 (should-fix) | accept | First use of partial derivatives in the chapter (formatting §5a) | One-sentence Math note in Derivation 25.1 |
| S4 (should-fix) | accept | 41 words, "reach" twice, an announcement | Clause cut to "…box of that size (Section 15.1)." (OS [141]'s hint kept) |
| S5 (should-fix) | accept | Mechanical "values of … values of" | "If the fractions of two configurations give different values of this sum, their values of ln W hence differ …" |
| S6 (should-fix) | accept | D23 applied only in part | Nineteen commas added (listed in the changelog) |
| S7 (suggestion) | accept | The mixture has no curve; its heat capacity does | "…and its heat capacity gives a third curve" |
| S8 (suggestion) | accept | Three "hence" in the new Derivation | "With the levels fixed, and with them the volume, …" |
| S9 (suggestion) | accept | Key idea 38 words against about 30 | "…it rises from the ground degeneracy toward the total as T grows" |
| S10 (suggestion) | accept | Parallel with the Key idea | Commas around "with energies measured from the lowest level" |
| S11 (suggestion) | accept | "its slowest vibrations" repeated the noun | "the slowest of them" |
| S12 (suggestion) | accept | Letter placement wording and PC-732's unclear restriction | Letter OS [004] and PC-732 entries reworded |
| S13 (suggestion) | accept | Letter did not mention passes 1–2, the 298 K change or the D8 prerequisite | Closing paragraph of the letter extended |
| S14 (suggestion) | accept | "takes 5/2 R per mole" named a heat for a heat capacity | "the molar heat capacity of nitrogen at constant volume is about 5/2 R" (letter OS [136] updated) |
| B1 (error) | accept | The new ∂ln W/∂N_i display widened Ch25.S1 to 396 px at 320 px | Display on three aligned lines, broken at both equals signs |
| B2 (should-fix) | accept | The F display overhung its box by 14 px | Display on two aligned lines |
| B3 (suggestion) | accept | Fig. 25.5 CSV changed in the fourth figure, not listed | Changelog row added (no source change) |

Deferred to the editor-in-chief: none.
