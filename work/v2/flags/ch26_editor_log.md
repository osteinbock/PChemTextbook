# Chapter 26: fix step (lead, 2026-11-22)

Flags from `ch26_science.json`, `ch26_numbers.json`, `ch26_style.json`, `ch26_build.json`. Changelog and letter updated
for every change; compute scripts rerun (figures unchanged, v1 files kept); regression 92 differences, 0 untraced.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1 | accept | A non-integer count also follows from independent but unequal orientation odds | P26.11(a) solution: "… an effective one: the molecules did not freeze independently into equally likely orientations." |
| science S2 | accept | 1.439 × 0.03737 = 0.05378, not the printed 0.05377 | Example 26.3 prints hc/k_B as 1.4388 K cm (new key `s263-hck5`); Θ_R 0.05377 and Θ_V 308.6 now follow |
| science S3 | accept | Printed inputs did not give the printed results at the last figure (chlorine Θ_R/Θ_V; Example ΔE₀/RT) | Chlorine computed from the data the item prints, steps with one guard figure; Example prints RT = 8.3145 kJ/mol (new key `s263-we-RT5`) so 148.82/8.3145 = 17.899 and e^−17.899 = 1.685 × 10⁻⁸ |
| numbers N1 | accept | 70.88 − 54.75 + 1 ≠ 17.12 | ln q and ln N print with three decimals (70.878, 54.755) |
| numbers N2 | accept | 154.846 − 19.14 ≠ 135.70 | ΔS prints as 19.144 (8.314 × 2.3026) |
| numbers N3 | accept | 1.17 × 10⁹/2^{3/2} ≠ 4.15 × 10⁸ | Example steps with one guard figure: Λ 4.901 pm, q_T 1.173 × 10⁹, 4.147 × 10⁸, q_R 9299, q_V 3.766; the script asserts that each printed step reproduces the next |
| numbers N4 | accept | Same for chlorine | q_T 1.0844 × 10⁹, 3.834 × 10⁸, Θ_R 0.3511, q_R 2991, q_V 3.140, RT 17.460; count × factor gives the printed K (asserted) |
| numbers N5 | accept | P26.16 still chained the printed K | K/q_E² from full precision, 2.00 × 10⁻⁴; the solution divides 3.193 × 10⁻³ (new keys `s263-p4-Kw-m/e`) |
| numbers N6 | accept in part | q_R and ΔE₀/RT fixed under N3/S3; the 4% gap is the full-precision 3.7% (1 − 3.076/3.193), which D24 rounds from full precision | none beyond N3/S3 |
| numbers N7 | accept | Stale docstrings and comments | Docstrings of the three scripts state the v2 rule; value comments updated |
| numbers N8 | accept | `s263-h-RT` is internal | Changelog row reworded (no printed value) |
| style S1 | accept | Variance passage still a chain, forward pointers to the display | Rewritten as the flag proposes, "Side by side," then the display |
| style S2 | accept | Opener field 79 words | One sentence for entropy and K, "lowest levels of products and reactants"; about 68 words |
| style S3 | accept | Concept answer 73 words, comma splice | Answer rewritten, 60 words |
| style S4 | accept | "it" ambiguous | "did not live to see that explanation" |
| style S5 | accept | D23 | "For the translational states, it is …" |
| style S6 | accept | Letter numbering | Header lists all three shifts; D47 entry marks v2 numbers |
| style S7 | accept | Letter omitted printed changes | D24 entry lists 12.1 → 12.2, 3% → 4%, the guard-figure steps and RT 8.314 |
| style S8 | accept | "zero for" hung off "thermal reach" | "…; this is zero for …" |
| style S9 | accept | Pronouns | "Tabulated entropies leave this factor out, because an ordinary reaction keeps every nucleus and the factor cancels" |
| style S10 | accept | D23 | ", and, because of the $N!$, it is"; "at a fixed volume, we may" |
| build B1 | defer | Eq. 26.6 line 2 still `ltx_math_unparsed` (as in v1). The tested fixes either drop the × at the line break or widen a row already at the 320 px limit; the display renders correctly. Left to the book-level MathML pass (pass 11), with the builder's tested source forms in `ch26_build.json` | none |
| build B2 | defer | H₂/HD/D₂ zero-point display unparsed (as in v1); a PC-813 site of the book-wide pass 11, which the lead brief skips | none |

Totals: science 3 accepted; numbers 7 accepted, 1 accepted in part; style 10 accepted; build 2 deferred (to pass 11).
Gate: print build without undefined references; veraPDF PDF/UA-2 PASS; axe 0 violations and 320 px 0 failures on the
changed pages (build checker, after the fixes); compare.py 0 UNTRACED.
