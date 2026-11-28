# Chapter 8, version 2: the lead's decisions on the checkers' flags

Lead (Opus 5.5, high effort), 2026-11-21. Flags in `ch08_science.json`, `ch08_numbers.json`, `ch08_style.json`.
The build checker could not be started (the session's limit of 20 concurrent agents was reached while the other
chapter leads ran); the lead ran its checks itself (see the changelog, "Build"), so there is no `ch08_build.json`.

**One rule for the guard-digit flags (science S1–S6, numbers N1–N8).** All three checkers found the same thing: the
D24 recomputations of the PC-031 sites gave results that the printed intermediates of the same displayed step no
longer reproduce. Resolved so that every displayed step reproduces its printed result. Where one more printed
figure in the intermediate restores the chain, the intermediate now carries that guard digit and the D24 value
stays (P8.17(a), P8.21, C8.10). Where the difference comes only from the fifth figure of RT or RT ln 10, or from
intermediates that the inputs justify only to two figures, the v1 value stays, because it is the one the shown
inputs give (P8.2, P8.4(a), P8.11, P8.18, C8.6(b) and its twin in the 8.3 text, C8.7(b)). Numbers are v1's.

| flag | decision | reason | change |
| --- | --- | --- | --- |
| science S1, numbers N2 | accept (v1 value) | 7 × 5.71 = 39.97; RT ln 10 is printed to three figures throughout 8.3 | `s83-prime-7`, `s83-p1-d` back to 39.97 |
| science S2, numbers N3 | accept (guard digit) | the pure-water value enters (a) with a guard digit | P8.17(a) solution divides 1.34 × 10⁻⁵ (new key `s83-ws-s0g-m`) by 0.913, = 1.5 × 10⁻⁵ |
| science S2, numbers N1 | accept (v1 value) | the item asks for the change from the box's printed −54.26; making the box itself unrounded (−54.25) would ripple into the box, `s83-mc-ratio` and the ATP count, which no item asks for | `s83-e5-dG` back to −53.70 |
| science S2, numbers N4 | accept (v1 value) | the 0.23 coefficient gives [CO₂] and the ratios two figures (v1 flag N2), so 6.10 + log₁₀ 3.1 = 6.59 is the justified result; 6.60 would need a third figure the input does not have | `s83-p2-pHb`, `s83-p2-dpb` back to 6.59, 0.81 |
| science S3, numbers N5 | accept (guard digit) | K in (a) printed to three figures, which the 164.38 kJ/mol input justifies | `s84-e2-K-mant` 3.6 → 3.56; then K/4 = 8.9 × 10⁻¹³ and x = 9.6 × 10⁻⁵ follow |
| science S3, numbers N6 | accept (full precision) | C8.10 now uses K_a = 10^−4.76 and K_w = 10^−13.99 unrounded, printed with a guard digit | K_a 1.74 × 10⁻⁵, K_w 1.02 × 10⁻¹⁴, a_H+ 1.32 × 10⁻⁶ (pH 5.88) and 1.62 × 10⁻⁷ (pH 6.79), a_OH− 6.3 × 10⁻⁸ (v1's value restored), 39% and 99% unchanged |
| science S4, numbers N8 | accept (v1 values) | the difference is the fifth figure of RT; the section prints RT = 2.479 kJ/mol as the value to use | `s81-e2-*` and `s81-sum-lnf-n2o4` back to v1 (−6.43; −39.446) |
| science S5, numbers N7 | accept (v1 value) | −1.904/(−4.167 × 10⁻⁴) = 4569 K; Δ_rH° is −38.0 kJ/mol either way | `s82-e4-slope` back to 4569 |
| science S6 | accept | 17.1 from a two-figure K/K_φ claims a figure it does not have | `s84-p2-Qx` printed 17 |
| style S1 | accept | "because" attached to the wrong clause; "following … following" | PC-895 paragraph: "darker after the push than before, once it is back at room temperature. Part of the nitrogen dioxide has combined …, but the remaining brown molecules are crowded into a smaller volume. … The fading seen after a quick push comes instead from cooling, because the compression warms the gas and more dinitrogen tetroxide forms as it returns to room temperature." |
| style S2 | accept | misattached relative clause; awkward singular | "list for each reactant one transformed Gibbs energy of formation, a single value that accounts for all of its species … where pMg is −log₁₀ of the free Mg²⁺ concentration in mol L⁻¹ at the stated ionic strength, and the tables define pH in the same way" |
| style S3 | accept in part; deferred to OS | the decision on x against ξ/mol is question 2 | one clause at the definition (8.4): "x = ξ/mol, without a subscript, which keeps it apart from a mole fraction x_B" |
| style S4 | accept | idiom | "so the ratio, and with it the pH, stays the same" |
| style S5 | accept | an axis names a quantity | ordinate "Free Ag⁺ molality, b_Ag+/(mol kg⁻¹)"; alt text "Graph of free silver-ion molality over AgCl, …" |
| style S6 | accept | the editor-in-chief asked for unrequested changes to be noted in the letter | letter entries for NEW-ch08-1, NEW-ch08-2, D47, D24, D23 and OS [013] |
| style S7 | accept | the phrase "of its own" three times | "This holds for independent reactions only. … and so adds no further condition." |
| style S8 | accept | names what is shared | "because the two reactions share carbon monoxide, water, and hydrogen" |
| style S9 | accept | "very" is on the avoid list | "at extreme dilution" |
| style S10 | accept | the qualifier belongs to the amounts | "With each amount in moles, so that every logarithm takes a pure number, and since …" |
| style S11 | accept | serial comma in the letter | three lists fixed |
