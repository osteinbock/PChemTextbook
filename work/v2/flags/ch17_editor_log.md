# Chapter 17: fix step (chapter lead, 2026-11-22)

Checkers: science 0 flags, numbers 3, style 17, build 0. Accepted 20, rejected 0, deferred 0.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| N1 | accept | The printed limit (122.453) and NIST's value (122.454) gave 0.001 by subtraction, the page said 0.002 | P17.5(b): the prediction is 9 × 13.5984 eV, the item's datum, printed exactly (s171-p3-pred 122.386 → 122.3856); the limit (s171-p3-inf 122.453 → 122.4523) and NIST's value (new key s171-p3-ie4, 122.4544) print to four decimals, and the gap is 0.0021 eV (s171-p3-gap). Asserts check that the printed product and difference follow from the printed numbers |
| N2 | accept | 11.464/3.73 gave 3.07, the page said 3.08 | Example 17.3: the 4p constant prints to four figures, 3.727 cm⁻¹ (s173-na4p-zeta), two thirds of the table's 5.59; 11.464/3.727 = 3.08 |
| N3 | accept | The two printed five-figure values gave 0.053%, the page said 0.052% | C17.3: s171-c2-rm1, -x and -acc print to six figures (2.72093, 5.44334, 5.44617 × 10⁻⁴), which the six-figure data justify; an assert checks that the printed pair gives the printed 0.052% |
| S1 | accept | "turns out" is listed throat-clearing | "That constant contains nothing but constants of nature: …" |
| S2 | accept | "replaces μ by" contradicted "changes no equation" | "A nucleus free to move only makes μ slightly smaller, the reduced mass 0.99946 m_e for hydrogen, and changes no equation, …" |
| S3 | accept | The merge dropped the antecedent of "a growth of this kind" | "What remains grows with the nuclear charge. For He⁺, the evaluated ionization energy exceeds Z²(μ/m_e)hcR∞ by 4.5 parts in 10⁵, roughly four times the excess of hydrogen." |
| S4 | accept | Two adjacent "that"s pointed to different quantities | "Apart from these small departures, the levels …" |
| S5 | accept | The new sentence repeated the collision point after its consequence, with an intensifier | The two sentences become one verdict: "Rydberg atoms are hence fragile, because a single collision or even a weak electric field strips the electron away, and they survive only where collisions are rare, …" |
| S6 | accept | 1/n³ stated twice | 17.2: "Because the spacing falls as 1/n³, atoms …" → "Accordingly, atoms …" |
| S7–S13 | accept | Introductory commas (D23) missed | 17.2 "At large n, the levels also crowd together"; 17.3 "In a uniform field, this energy"; new conceptual answer "In a cold cloud, almost every atom"; 17.1 "For a one-electron atom, it is −E₁"; 17.3 "On the ring of Section 16.1, the wavefunction"; P17.x solution "For a d electron, l = 2"; Fig. 17.7 long description "Between the magnet and the plate, the beam divides" |
| S14 | accept | 42-word first sentence in the new conceptual answer | Split: "The vectors l and s have sharp lengths but no sharp directions. In each level, j, l, and s fix their dot product, and with it the angle between them, …" |
| S15 | accept | The letter implied 17.1 became shorter | OS [102] letter entry now says the merge saved about what the clarity rewrites added |
| S16 | accept | Letter numbering ambiguous | A first line states the numbering convention; "the new challenge C17.1" |
| S17 | accept | "Laplacian" is a name the book never gives | The new challenge says "the operator ∇² = …" |

Rebuilt after the fixes: compute scripts rerun (figures unchanged, v1 files kept), print and HTML, veraPDF, axe, 320 px reflow check, regression comparison; results in the lead's report.
