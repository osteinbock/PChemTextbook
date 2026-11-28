# Chapter 8 editor log: the chapter reader's flags

Chapter editor, 2026-11-13. Flags: `work/ch08/flags_chapter.json` (26). Working copy:
`sandboxes/c08/`. Files changed: `src/ch08_opener.tex`, `src/ch08_01.tex`, `src/ch08_02.tex`,
`src/ch08_02_exercises.tex`, `src/ch08_02_solutions.tex`, `src/ch08_03.tex`,
`src/ch08_03_exercises.tex`, `src/ch08_03_solutions.tex`, `src/ch08_04.tex`,
`src/ch08_04_exercises.tex`, `compute/ch08/ch08_01.py` to `ch08_04.py`. No figure changed.

Totals: 19 accepted, 2 rejected, 5 deferred to the part editor or editor-in-chief.

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| C1 | accept | Gas nonideality is the fugacity of 5.4; 7.5 has no gas activities | 8.2 "activities depart from p_B/p°" now cites `sec-ch05-fugacity` |
| C2 | accept | One pKa and one Ka for acetic acid; pKa to two decimals (chapter rule) | `ch08_04.py` P3 rounds the registry pK to 4.76 and takes Ka from it; 8.4 P "acetic" now prints pKa 4.76, Ka 1.7 × 10⁻⁵, as 8.3 does. Later results unchanged |
| C3 | accept | One printed form for RT ln 10, three figures as Section 5.4 and 8.1 print it | `ch08_03.py`: RT ln 10 = 5.71 (sig, 3), every derived value recomputed from it (pKsp 9.74, 7 × 5.71 = 39.97); 8.3 Math note cites 8.1 for the tenfold step and keeps the change of base |
| C4 | accept | CO₂ in air as 7.2 (426 ppm, 2025) and Table 1.x (4.32 × 10⁻⁴ bar) print it | `ch08_01.py` and `ch08_02.py` compute from the printed 426 ppm; 8.1 Quick example prints 4.32 × 10⁻⁴ bar; 8.2 P "kiln" prints "426 ppm … in 2025" and 4.32 × 10⁻⁴ bar (T₂ stays 797 K) |
| C5 | accept | Near-duplicate exercises; Δ_vap G° should print once | 8.2 E "boil" now starts from the measured 0.0317 bar (citing E8.x of 8.1) and practices only the van 't Hoff step and the Clausius–Clapeyron link; old part (a) and the keys e5-S, TS, G, K, Tb removed; solution rewritten (370.1 K against 372.8 K) |
| C6 | accept | The sealed tube opens 8.1 only | 8.2 opens on the ammonia converter (pressure and temperature); the 8.2 Worked example refers to "the sealed tube of Section 8.1" instead of introducing it again |
| C7 | accept | "Converters run hot because the reaction is slow" once, in 8.2 | 8.1 paragraph ends on "not how fast it gets there", converter sentences cut; 8.4 In practice says "The temperature is needed for the rate (Section 8.2)" |
| C8 | accept | The loop and the purge belong to 8.4 | 8.2: the ammonia plant is a half-clause beside the esterification; the two argon-purge sentences cut. No pointer added (8.2 keeps its one forward pointer, to 8.4 on compositions) |
| C9 | accept | Operating ranges printed in three sections | 8.2 closing sentence keeps the compromise without the ranges (8.4 box owns them); 8.1's single clause on converter pressures left as is |
| C10 | accept | Product sign explained in 8.1 | 8.2 clause on Π cut |
| C11 | accept | b°, c° and the agreement of the two scales are 8.1's | 8.3 pH paragraph shortened to one clause citing 8.1; redefinitions with typed 1s removed |
| C12 | accept | y_B and Δν_g defined earlier in the chapter | 8.2 keeps only "where p is the total pressure" and "with Δν_g of Eq. 3.x" |
| C13 | defer | Notation decision (prime for the clinical pK′ and for transformed quantities); not guessed per instructions | none |
| C14 | accept | Q is 8.1's full quotient; 8.3's text writes Q/a_H⁺ⁿ | 8.3 solutions: P "transformed" writes RT ln(Q/a_H⁺ⁿ); E "exercise" names the concentration quotient instead of Q |
| C15 | defer | Local x in 8.3 and 8.4 is a notation choice for the part editor | none |
| C16 | accept | Stub contradicted 8.3, had no number, wrong prerequisite form | Opener rewritten: "Why it matters" (≈65 words, K falls about 6 × 10⁹-fold to 700 K yet 30% ammonia at 200 bar, through \val; buffer pH, solubility and ATP work stated without claiming K sets them); "Before you start" (≈60 words) lists Sections 1.1, 1.4, 3.1, 3.2, 4.4, 5.1, 5.3, 5.4, 6.3, 7.1, 7.2, 7.5 by \ref |
| C17 | accept, no change | 8.1 makes no promise to Chapter 9 and need not (orchestrator: the 9.1 packet does not bind 8.1) | none in Chapter 8; orchestrator to tell the Chapter 9 editors that 9.1 introduces Δ_rG = −zFE on its own terms |
| C18 | defer | Precision of Δ_rG° across Part I (0.01 in Chapter 8, 0.1 in Chapter 5) is the part editor's call; 8.2 and 8.4 agree with each other | none |
| C19 | reject | The three-figure constants are the same tabulated values in 8.2 and 8.4 (4.23, 28.4); two figures would print one quantity two ways and spoil the slope in 8.2 E "shift" | none |
| C20 | accept | One rounding per quantity | `ch08_03.py`: E "body" uses 55.815 kJ mol⁻¹ as the Quick example; `ch08_02.py`: R printed as 8.3145, as 8.3 (all 8.2 results unchanged) |
| C21 | accept | Hard rule 1 | Years 1908, 1913 through \val (s84-hist-bosch, s84-hist-plant, asserted against the registry statement); 8.3 misconception prints c° through \val{s83-cstd}; 8.4 P "acetic" writes b° without a typed value; 8.3 pH paragraph no longer types b°, c° (C11) |
| C22 | accept | K of N₂O₄ is worked in Example 8.1 | 8.4 Method: "The equilibrium constant, K = 0.15, is that of Example 8.x" |
| C23 | accept | Part (b) was answered in the text | 8.3 E "ammonium" (b): ΔΔ_rG° of the ammonium ion and acetic acid from their pKa values, 5.71 × 4.48 = 25.6 kJ mol⁻¹; new keys s83-e1-dpk, s83-e1-ddG |
| C24 | reject | The print build shows no line break after × in any m × 10ᵉ of Chapter 8 (checked with PyMuPDF on every Chapter 8 page; the only text line ending in × is the product −0.510 × 0.100 in Example 8.x, which grouping would not touch); the brace habit is invisible to readers | none |
| C25 | defer | Bare ν depends on the Chapter 7 notation row | none |
| C26 | defer | Which ATP Δ_rG′ Chapter 9.3 compares with is outside Chapter 8 | none |

## Deferred questions

- C13: keep the prime only for transformed quantities and name the clinical constant in words, or
  give it another mark?
- C15: accept the two local uses of x (8.3, 8.4), or write ξ/mol in 8.4?
- C18: one precision for Δ_rG° across Part I (0.01 or 0.1 kJ mol⁻¹)?
- C25: follows the Chapter 7 decision on the bare ν.
- C26: tell the Chapter 9 editors which Δ_rG′ of ATP (298.15 K or 310 K) 9.3 compares with.

## Build

Compute scripts rerun (all four exit 0); figures rebuilt. The shortened pH paragraph (C11) left an
11.5% gap in the left column of printed page 145, because the unbreakable Kw Quick example moved
to the next column. Fixed by moving the unchanged paragraph on the base of a conjugate pair
(K_a K_b = K_w) from after the Quick example to before it, where it follows the definition of K_w.
The first axe run found no violations but a 9 px horizontal overflow at 320 px on Ch8.S3: the
numbered display of eq-ch08-eqs-prime with its merged number (8.13). Set as two `align` lines
(formatting.md, reflow rule); text unchanged.

## Forward pointers after this pass

8.1: one (to 8.4, real gases at converter pressures). 8.2: one (to 8.4, compositions). 8.3: one
(to 8.4, the exact quadratic and water's ions). 8.4: none. Each is delivered by its target.

## Checks (final build)

veraPDF: PASS, PDF/UA-2 (book_print.pdf). No undefined references. column_gaps.py on printed pages
136–155: 0 columns over 10%. axe-core over 18 pages (Ch8, its four sections, exercise and solution
pages, index) at 320 px and 1000 px, details closed and open: 72 runs, 0 violations, no horizontal
overflow at 320 px.
