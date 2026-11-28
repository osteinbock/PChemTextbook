# Editor log: Section 8.3 Equilibria in solution and in biochemistry

Editor, Chapter 8 wave, 2026-11-12. Sandbox `sandboxes/s83/`. Files edited: `src/ch08_03.tex`,
`src/ch08_03_exercises.tex`, `src/ch08_03_solutions.tex`, `compute/ch08/ch08_03.py` (and its outputs).
Before building, `book/opchem-print.sty` was copied over the sandbox's older copy (breakable boxes,
`\opchemterm`), as the orchestrator asked; the HTML binding already matched `book/`.

Orchestrator's root points, all handled: the entropy claim limited to the two acids whose ionization
creates new charges, with the ammonium ion as the enthalpy-dominated contrast (water is a third
counterexample, which is why the claim is limited to the acids shown rather than to "acids that create
charges"); phosphate called a consistency check; "one reason"; the glucose sentence gives only the
positive standard value and leaves the verdict to the cellular ratio; new AgCl exercise (E8.5);
log rules named at the weak-acid pH, at neutral pH, at the activity correction and in the Math note;
the limiting law displayed (by `\ref` to 7.5) before its first use; the 310 K chain printed step by
step; the two quotients and the three apparent constants separated (quotient written
$Q/a_\mathrm{H^+}^n$, constants named in words, K' kept once for ATP); P_i defined; precision of x,
[CO2] and P8.2; −285.830 and −10.90 as CODATA prints them (Chapters 3 and 5 print −285.8, which would
not reproduce 55.815, so the CODATA decimals were used); the AgCl figure; the split parenthesis; one
forward pointer (8.4) kept; the style points.

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | General claim false (ammonium, water) | Claim limited to acetic acid and the phosphate pair ("whose ionization creates new charges"); added the ammonium ion, ΔrH° 51.95 of 52.77 kJ/mol, as the contrast (key s83-nh-dH) |
| science S2 | accept | Tables and pKa share the same ionization data | "shows how well this works" → "shows how the calculation runs"; "good agreement" → "agreement"; "closer than the tables promise" dropped; one sentence calls it a consistency check; the scale lesson (1.5 kJ/mol = 0.26 pKa unit) kept |
| science S3 | accept | Convention is one reason, not the reason | "It is one reason why ..." |
| science S4 | accept | Direction judged from ΔrG′° | Sentence now gives only the positive standard value and the apparent constant; the cellular ratio carries the verdict |
| science S5 | accept | "Mainly" wrong at pMg 3 and for phosphate at pH 7 | P8.1(b): "In a solution without magnesium, ... can be written for single species as" |
| science S6 | accept | Overstated | "fails as soon as a solution holds appreciable amounts of ions" |
| numbers N1 | accept | pH to two decimals gives two figures | x = 1.3 × 10⁻³ (text) and 3.0 × 10⁻³ (E8.3, new concentration) |
| numbers N2 | accept | 0.23 has two figures | [CO2] 1.2 and 0.92 mmol/L, ratio 20, P8.2 6.2, ratios 16 and 3.1; each pH computed from the printed ratio (7.40, 7.53, 7.30, 6.59; P8.2(b) was 6.60) |
| numbers N3 | accept | Same point as science S2 | See S2 |
| numbers N4 | accept | Inputs printed with fewer decimals than CODATA | 285.830 and 10.90 |
| numbers N5 | accept | Axis label lacked its quantity symbol | "Solubility of AgCl, b_Ag+/(mol kg⁻¹)" |
| style S1 | accept | Serial comma | Added in the key idea, proton convention, Quick example, Ksp sentence, "ATP, ADP, and phosphate", table conditions, "pH, pMg, and ionic strength", red-cell list |
| style S2 | accept | Circular acetic-acid paragraph | Paragraph now translates the measured pKa 4.76 into Ka and ΔrG° = 4.76 × 5.708 = 27.2 kJ/mol (computed from the printed values), then says that tables run the other way; ac-TS now 27.6 |
| style S3 | accept | "dilute water" | "a dilute aqueous solution" |
| style S4 | accept | "on the other hand" contrasts nothing | Kw temperature sentence ends its own paragraph; new paragraph "The base of a conjugate pair needs no table of its own." |
| style S5 | accept | Mechanical "because" | "We check the approximation with this result, which gives ..." |
| style S6 | accept (partly) | "we" rate low | "we obtain" (Henderson–Hasselbalch), "We check", "We obtain the relation" |
| style S7 | accept | Surplus forward pointer | Clause "reappears later in the section" cut; P_i now points back to the pair instead |
| style S8 | accept | Said twice | "the Math note's step per pH unit times 7" cut |
| style S9 | accept | No antecedent | "Coupling matters even more at the concentrations a cell holds." |
| style S10 | accept | Two K′ back to back | Constants of the uncoupled and coupled reactions named in words; K′ kept once, for ATP hydrolysis |
| style S11 | accept | Comma and attachment | "adds 5.0 mmol/L of hydrogen ions, which react with bicarbonate ..., to the plasma of ..." |
| style S12 | accept | Hook hard to parse | "keeps its ATP so far from hydrolysis equilibrium that the ratio of products to ATP is only 3 × 10⁻¹⁰ of its equilibrium value" |
| style S13 | accept | Symbol repeated | "chemists quote pKa = −log10 Ka instead, where ..." |
| style S14 | accept | Connective balance | "The tables hence fix one ion" |
| style S15 | accept | Idiom | "the buffer still works" |
| style S16 | accept | "times less" | "lower than in pure water by a factor of about 600" |
| style S17 | accept | Three terms, not two | "Every term of the last equation is an energy per mole ..." |
| style S18 | accept | Said twice | "the stoichiometric numbers of the ions in the dissolution are ν+ and ν−" |
| style S19 | accept | 40-word sentence | Split; second half rewritten so that no sentence opens with a cross-reference |
| pedagogy P1 | accept | No exercise on Ksp, limiting law, salt or common-ion effect | New E8.5 (exr-ch08-eqs-wash): AgCl washed with 2.00 mmol/kg K2SO4 (I with a doubly charged ion, salt effect, +9.5%) and 1.00 mmol/kg CaCl2 (common ion, 1.0 × 10⁻⁷ mol/kg, factor 130); registry Ksp only; full solution; keys s83-ws-* |
| pedagogy P2 | accept | Same as science S1 | See S1 |
| pedagogy P3 | accept | Log rules unnamed | Weak-acid pH: rules for the logarithm of a product and of a square root named; neutral pH: Kw = a_H+², logarithm of a square |
| pedagogy P4 | accept | Limiting law used before written | Law displayed (unnumbered, cited to 7.5) in the pH paragraph with A_DH; line pH = −log10(c/c°) − log10 γ± with the product rule; Worked example now cites the law instead of restating it |
| pedagogy P5 | accept | Same as science S4 | See S4 |
| pedagogy P6 | accept | 310 K not reproducible | ΔrH′° = −30.88 and implied ΔrS′° = 5.40 printed; ΔrG′°(310 K) = −30.88 − 310 × 5.40 × 10⁻³ = −32.55; RT = 2.577; −32.55 − 2.577 × 8.78 = −55.18 kJ/mol (was −55.2 unexplained) |
| pedagogy P7 | accept | Q for two quotients | Derivation writes the reduced quotient as Q/a_H+^n; the misconception box says "the quotient of concentrations" in words; no new symbol |
| pedagogy P8 | accept | P_i undefined | Defined at the hydrolysis equation, pointing back to the H2PO4−/HPO4²− pair |
| pedagogy P9 | accept | Rules in the Math note unnamed | "a power of a power multiplies the exponents"; ln Ka = (ln 10) log10 Ka = −(ln 10) pKa; still four sentences |
| pedagogy P10 | accept | Undoing the log not shown | γ± = 10^−0.0510 = 0.889 |
| pedagogy P11 | accept | Entropies not printed | Phosphate entropies 92.5 and −33.5, AgCl ΔrS° written out (73.45 + 56.60 − 96.25 = 33.80) |
| pedagogy P12 | accept | Same as style S2 | See S2 |
| pedagogy P13 | accept | E8.3 reproduced the text's numbers | Ammonia at 0.500 mol/L: pOH 2.53, pH 11.46, x 3.0 × 10⁻³, 0.60% |
| pedagogy P14 | reject | The short guided rederivation practices the log rules the section teaches; (b) and (c) apply and explain; the packet lists this problem | none |
| pedagogy P15 | accept | Why I = x; apparent contradiction | I = x explained (two ions of charge 1 at x); "the hydrogen-ion concentration ... larger, while the activity of the hydrogen ion stays fixed"; γ± now 0.959 and 4.3% from the two-figure x |
| pedagogy P16 | accept | No shared intermediate in the example | "when an enzyme couples it to an exergonic one" |
| pedagogy P17 | accept | Rearrangement not shown | Apparent constant written as ([Glc6P]/[Glc])/([Pi]/c°) in words, then the ratio |
| pedagogy P18 | reject | The orchestrator confirms Section 8.4 delivers the pointer; it is the section's only forward pointer | none |
| build B1 | accept | Old style file | `book/opchem-print.sty` copied in; column gaps rerun (see report) |
| build B2 | accept | Parenthesis split across math pieces | E8.1 solution: RT written once in one piece, then ΔrG°/RT = 52.77 × 10³ J/mol / RT = 21.29 |
| build B3 | accept | Typed exponents in long description | Exponents and abscissas from mant_exp() and script constants, with an assert |
| build B4 | accept | Pure-water line hidden under the KNO3 curve | Pure-water solubility drawn as an open circle at zero added salt (on top of both curves), labeled with a leader; x axis from −0.3; caption and long description updated |
| build B5 | accept (partly) | Short split display | Eq. 8.x (ΔrG′° relation) set on one line; the display above keeps its split (now longer, with Q/a_H+^n) |
| build B6 | accept | Same as style S11 | See S11 |

Registry flags (`work/ch08/flags_registry.json`): N3 already handled by the writer (pKw from the
IAPWS formula); N1, N2, N4 do not concern this section.

Headings: "Acid ionization constants", "The pH and the ion product of water", "Weak acids and buffers",
"Solubility products", "The biochemical standard state", "Coupled reactions" kept as standard names or
plain descriptions under the standing title rule; no rename.

Builds after editing (from SB): compute script reruns with all asserts; `build_figures.ps1` exit 0
(AgCl figure rendered and checked); `build_print.ps1` exit 0, `PASS ... book_print.pdf ua2`, no
undefined references, section on pp. 115–119; `tools/column_gaps.py --pages 115-121`: 0 columns over
10% (the 27.3% gap of B1 is gone with the breakable boxes); `build_html.ps1` "Conversion complete: No
obvious problems" (the two MathParser warnings of B2 are gone). First axe run: 0 violations, but the
new E8.5 solution overflowed at 320 px (two ionic-strength lines and the Ksp line); those were
shortened (I/b° without the unit, no ×1², quotient without the unit), and the rerun gave 14 pages,
56 runs, 0 violations, no 320 px overflow, no math wider than 300 px on Ch8.S3, Ch8.Sx2, Chx1.Sx7.
prose_stats: 3,256 words (target 3,200), median 20, 1 short opener (the Worked example's "(a)" line),
0.9 colons per 1,000.

Counts: science 6 accepted; numbers 5 accepted; style 19 accepted; pedagogy 16 accepted, 2 rejected;
build 6 accepted. Nothing deferred.
