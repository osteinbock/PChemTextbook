# Editor log, Section 23.2 Fluorescence and phosphorescence

Editor agent, 2026-11-15 (editor_common_v4 + writer_part4_2026-11-15 + 23.2_editor.md). Sandbox
`sandboxes/s232`. Files changed: `src/ch23_02.tex`, `src/ch23_02_practice.tex`,
`src/ch23_02_solutions.tex`, `compute/ch23/ch23_02.py`, `figures/src/ch23_02_jablonski.tex`
(redrawn), and the two registry entries the writer added (`species.GFP_S65T.quantum_yield_fpbase`,
`materials.fret_dna_benchmark.benchmark_results_hellenkamp`). No heading renamed; no forward
pointer added (the section has none).

## Science (8 flags: 8 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| S1 | accept | R0/2 and 2R0 are the flat ends (0.985, 0.015); the registry's Hellenkamp note gives the measured range | Range paragraph rewritten: the efficiency changes between R0/2 and 2R0 (Figure 23.3) but fixes the distance well only nearer R0; the curve flattens toward both ends; in the benchmark 0.6 to 1.6 R0 (3.76 to 10.0 nm) to within 0.6 nm. Values added to the writer's registry entry (`ruler_range_R0`, `ruler_range_error`) and computed in the script (`s232-ru-*`). "Probably somewhat narrower in practice" dropped. Figure 23.3 caption: the band "holds nearly the whole fall" |
| S2 | accept | At half quenching the molecule lives tau0/2; "one encounter quenches it" read as every molecule quenched | Sentence now: 1.3 encounters in the time tau0 it lives without quencher; with k_q[Q]tau0 = 1 quenching competes on equal terms with the molecule's own decay, so half are quenched |
| S3 | accept | Figure drew IC and ISC as energy-losing drops against the text | Figure 23.1 redrawn: IC S2 -> S1 and ISC S1 -> T1 horizontal to a level of the same energy, then VR; caption adds one sentence (the wavy arrows down to S0 stand for crossing plus relaxation); long description updated |
| S4 | accept | 376 and 375 nm coincide within the reading | Text: the 0-0 bands "coincide within the ±1 nm to which the spectra can be read, as they must for a transition between the same two levels" (±1 from the registry conditions, `s232-an-read`) |
| S5 | accept | 18.4 gives Delta S = 0 for light only | Two sentences: the rule forbids the change in emission because light acts on charges, not spins, and the forces that couple states without light act on charges as well |
| S6 | accept | Condition of the yield equation unstated | "Nearly every absorbed photon brings the molecule to the lowest level of S1, so this number is the radiative share" |
| S7 | accept | Film vs solution changed two things | P23.6 (oxygen) compares the same polymer film with and without air; solution adjusted |
| S8 | accept | t/tau rounded to 3.4 before the exponential | t/tau printed to three figures (3.45); e^-3.45 = 0.032, 3.2% (assert added) |

## Pedagogy (17 flags: 15 accepted, 2 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | Display re-taught 12.2's calculation | Display removed; the text cites 12.2's printed k_d = 7.43e9 L mol-1 s-1 at 298.15 K (Eq. 12.12); the script still recomputes it as a check |
| P2 | accept | tau and Phi_F give k_F and the nonradiative sum only | "gives the radiative rate constant and the sum of the nonradiative ones" |
| P3 | accept | = S4 | see S4 |
| P4 | accept | = S3 | see S3 |
| P5 | accept | Reciprocal step skipped | Eq. 23.4 gets the middle line 1/(1 + 1/(k_T tau_D)); the text names both steps and writes 1/(k_T tau_D) = (r/R0)^6 |
| P6 | accept | C23.1(b) asked for the printed half-quenching value | C23.1(b) now asks for the concentration that leaves one quarter of NATA's fluorescence (0.171 mol/L) |
| P7 | accept | No Practice item trained Eqs. 23.1-23.2 | New P23.3 `prc-ch23-flu-heavy`: a heavy-atom solvent raises anthracene's k_ISC by a stated 2.0e8 s-1; new lifetime 2.6 ns and yield 0.17, both falling by the same factor. Practice items now 8 |
| P8 | accept | The verdict holds only near R0 | C23.3 solution: "Near R0, where this efficiency lies, ... so here R0 matters more" |
| P9 | accept | = S1 | see S1 |
| P10 | accept | Yield-ratio step not written | Inline step Phi_F,0/Phi_F = k_F tau0/(k_F tau) = tau0/tau before Eq. 23.3 |
| P11 | accept | RT not printed | "about 3.3 times RT, which is 2.48 kJ/mol at 298 K" |
| P12 | accept | nm-to-cm step first met here | nu_abs = 1/(492 x 10^-7 cm) shown |
| P13 | accept | Phi_F is a share of photons | "the share of absorbed photons that comes back" |
| P14 | accept | Temperature hedged twice | One hedge kept ("if the measurements were made near that temperature"); "the source does not state the temperature" dropped |
| P15 | accept | Text printed P23.5's interpretation | Text ends at the slope: "and P23.5 asks what this suggests about where they sit" |
| P16 | reject | No triplet lifetime is stored; sourcing one is registry work, not an edit | none (a candidate for the registry agent) |
| P17 | reject | Checker allows leaving it; C23.3(b) still needs the numbers | none |

## Style (29 flags: 28 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| ST1 | accept | Appositive list unmarked, no serial comma | Key idea: "paths---emission, internal conversion, and intersystem crossing---so" |
| ST2 | accept | Serial comma | C23.1: "intersystem crossing, and quenching" |
| ST3 | accept | Circular "because" | "Of a singlet and a triplet that share one excited configuration, the triplet lies lower, ... so T1 lies below S1" |
| ST4 | accept | Halves did not fit the subject | "Phosphorescence is not a sluggish fluorescence but rather emission against the spin rule, which spin-orbit coupling bends only slightly" |
| ST5 | accept | Anthropomorphic, vague | "heavy atoms and dissolved oxygen affect it far more than they affect fluorescence" |
| ST6 | accept | Awkward | "The rule rests on a comparison of rates rather than on a law of nature, so it has exceptions, though rare ones" |
| ST7 | accept | Cause given twice; absorption restated | "Emission from the bottom of S1 accordingly lies at longer wavelength than absorption. Absorption ends ..., while emission starts ..." |
| ST8 | accept | Odd word | "reorient" |
| ST9 | reject | The brief settles N5 the other way: shared constants print as Chapters 0 and 13-20 do (hc 1239.8 eV nm, eN_A 96.485) | see N5 |
| ST10 | accept | = S4 | see S4 |
| ST11 | accept | "and so on" split verb and object | "each path takes the share ... that its rate constant has in the sum, k_F/(...) for fluorescence" |
| ST12 | accept | "Sum in place of k" said twice | "the lifetime 1/k of Section 10.2, now for the whole decay" |
| ST13 | accept | = P2 (science part); formulas kept in the text, where they are derived, and in the Method | see P2 |
| ST14 | accept | "Closes the second half" odd | "the second of the two observations the diagram had to explain, and the share of absorbed photons that comes back is Phi_F" |
| ST15 | accept | Repetition | "the fraction of molecules still excited" |
| ST16 | accept | °C without K | Your turn "20 °C (293 K)"; P23.5 "at 298.15 K"; the text line went with P14 |
| ST17 | accept | Garden path | With P10: "The ratio of the two quantum yields is therefore ..." |
| ST18 | accept | = P6 | see P6 |
| ST19 | accept | = P14 | see P14 |
| ST20 | accept | = P15 | see P15 |
| ST21 | accept | Unusual verb | "differ" |
| ST22 | accept | Double appositive | "the efficiency of transfer (its quantum yield)" |
| ST23 | accept | Limits said three times | "Well inside R0 ... almost never happens" dropped |
| ST24 | accept | Two ideas in one paragraph | New paragraph at "The efficiency is measured most directly ..." |
| ST25 | accept | = S1 | see S1 |
| ST26 | accept | "We" thin | "We now take the two equations to their limits to see what they mean for a real molecule"; "We can compare this rate constant with the ceiling that diffusion sets" |
| ST27 | accept | Odd word | "every path between them" |
| ST28 | accept | IUPAC typography | \textit{N}-acetyl-\textsc{l}-tryptophanamide |
| ST29 | accept | Two "at" phrases | P23.2 reworded |

## Numbers (12 flags: 11 accepted, 1 rejected)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| N1 | accept | = S4 | see S4 |
| N2 | accept | "1500 on either side" depended on rounding 396.5 up | Second emission peak printed as stored (396.5 nm); spacings from the printed wavelengths at three figures, 1490 and 1450 cm-1, "alike within the same reading"; forcing assert removed |
| N3 | accept | 20 labs did not all measure the Atto 647N helices | In practice: a blind test by 20 laboratories; most measured the same helices with Atto 647N or Alexa Fluor 647 as acceptor; the R0 sentence says "For the Atto 647N pair". Registry conditions updated |
| N4 | accept | Missing 10^3 L/m^3 | Resolved by P1 (display replaced by 12.2's printed value) |
| N5 | accept | eN_A at four figures matched neither rule | Printed 96.485 kJ/mol (and hc 1239.8 eV nm kept), as Chapters 0 and 13-20; results unchanged |
| N6 | accept | ±1 nm maxima allow two figures | P23.1 solution: 1480 cm-1 "about 1500 cm-1 is all it justifies", 0.18 eV; answer "about 1500 cm-1, or 0.18 eV" |
| N7 | accept | Distances at two figures, results at three | Distances printed as 5.00 and 6.00 nm (stated choice) |
| N8 | reject | Consistent with the printed inputs; "almost 0.9 nm" is fine | none |
| N9 | accept | "Purified protein in aqueous buffer" not on the page | Registry conditions: "medium, buffer and temperature not stated on the page" |
| N10 | accept | Attribution better supported than stated | Registry conditions: low-peak shift reported with Fig. 2 (sample 1, Atto 550/Atto 647N); not all labs measured every sample |
| N11 | accept | Slope ±0.3 carries two figures | k_q printed as 5.8 x 10^9 L mol-1 s-1 (ratios unchanged: 0.78, 4.5) |
| N12 | accept | = P6 | see P6 |

## Build (3 flags: 3 accepted)

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| B1 | accept | "Phosphorescence" touched T1 | Figure redrawn taller; the label clears T1 and the S0 levels by 6-12 pt |
| B2 | accept | Labels 5.6-7.5 pt after scaling | Drawn near column width (259.7 pt natural); measured in book_print.pdf: labels 8.0 pt, state letters 9.0 pt |
| B3 | accept | CSV headers read poorly | "Yield ratio, NATA in water", "Yield ratio, native spectrin", "Transfer efficiency (R0 = 6.26 nm)" |

## Editor's own minimal fixes (rule-based, no flag)

- A sentence opened with a cross-reference ("Figure 23.2 draws the line ..."): now "The line in Figure 23.2 is drawn ...".
- prose_stats found two short paragraph openers after the edits; both lengthened (ST7 and ST26 sentences).

## Deferred to the editor-in-chief

None.
