# Editor log: Section 22.3 Vibrations of diatomic molecules

Editor, sandbox `sandboxes/s223`, 2026-11-15. Brief: `work/prompts/part4_checks/22.3_editor.md` with
`editor_common_v4.md` and `writer_part4_2026-11-15.md`. Files edited: `src/ch22_03.tex`,
`src/ch22_03_practice.tex`, `src/ch22_03_solutions.tex`, `compute/ch22/ch22_03.py` (outputs and figures
regenerated). No registry change, no heading renamed (the five subsection headings state the physics and
match no checked commercial heading; the section title is a standard name).

Root causes fixed once: (1) the HCl band values come from the full constant set, Eq. 22.3 alone gives
slightly different numbers (P1, S1, S6, N3, N4, P2); (2) HF and CO bands are two-term values (N1, N2, S5,
P10); (3) comma keys inside plain math (B1-B3, N5); (4) the 40-point Birge-Sponer line's two errors (P3,
S8, Y19); (5) printed results from printed exponents (P5, N7, Y11).

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| P1 | accept | 3.465 um is the fundamental's wavelength, not nu_e's | "absorbs strongly a little below this value, at 3.465 um"; "about" dropped |
| P2 | accept | x_e gap 0.01739 vs 0.01766 unexplained | Example: the same further terms put x_e nu_e 0.83 cm-1 below 52.8186, so x_e is a little smaller than Table 22.1's |
| P3 | accept | the "two errors" paragraph named the error of the five-point line, not of the 40-point line | Rewritten: past the last point the real spacings fall below the extended line (area too large); the tail beyond the line's zero is missing (area too small); five-point line kept as the pointer to C22.1 |
| P4 | accept | no item trained Delta v = +-1; P22.3(b) handed the factor 2 | P22.3 now asks (b) to show the 0->2 integral vanishes and find the 2:1 ratio of squared integrals from the y psi_v relation, (c) the hot-band strength; solution and Answer line extended |
| P5 | accept | "14 times" vs 8.9e-7 = e^-13.94 | Hot-band sentence prints e^(-2885.98/207.1) = e^-13.94 and the ratio from that printed exponent (8.8e-7), script asserts text and P22.3 agree |
| P6 | accept | cm-1 to kJ/mol never shown | Clause at the first conversion: N_A hc of Example 19.1 turns each cm-1 into 11.963 J/mol (new key s223-hcNA) |
| P7 | accept | formatting.md 5a: Math note at the chapter's first series expansion; no Chapter 22 packet owns one | Two-sentence Math note after the dipole expansion (value plus slope times step; e^-u ~ 1 - u) |
| P8 | accept | Math note 1 came before the step and repeated its result | Moved after Eq. 22.4; its last sentence now explains Eq. 22.4 instead of anticipating it |
| P9 | accept | P22.4(b) asked for what the text prints | (b) now: predict Delta G(7/2) from the pattern and check with Eq. 22.4; new keys s223-p4-dG3, -8wxe, script asserts both routes agree |
| P10 | accept (wording) | CO Your turn is circular (bands from the two constants) | "(computed from its two leading constants alone)" and the answer bracket says it returns Table 22.1's constants within rounding; no registry terms added (brief) |
| P11 | accept | how a UV spectrum gives Cl2's ground-state levels was unexplained | "from the ultraviolet light that excited molecules emit as they fall back onto the many levels of the ground-state ladder" (the registry's resonance-series source) |
| P12 | accept | "common reference state for bromine" unclear | "with the elements in their reference states at zero", as Example 19.1 |
| Y1 | accept | two short sentences in a row | Merged into the N_A hc sentence and "The well found from thermochemistry is shallower" |
| Y2 | accept | short pair; "Both" vague and narrower than the Overtones subsection | One sentence: both come from the ways a real bond departs from the harmonic model |
| Y3 | accept | restates the lead; meta comment | Sentence deleted |
| Y4 | accept | four values and a split subject | Two values (v = 0 and v = 2) and the percentage |
| Y5 | accept | could be read as "a dipole makes it absorb" | "In HF and CO, too, the dipole changes with the bond length, and both absorb" |
| Y6 | accept | run of seven values for a detour | Kept the claim, the v = 10 midpoint and r_e; script asserts "more than twice as far" |
| Y7 | accept | "divide by hc to match" | "by dividing each energy by hc" |
| Y8 | accept | "Their force constants are those of Table 15.3" false for HBr, Cl2; "near 0.01766" | x_e for HCl and CO named; "The force constants of five of these molecules are in Table 15.3" |
| Y9 | accept | "Chlorine molecules are the element in its reference state"; atoms vs atom | "Gaseous Cl2 is the reference state of chlorine ... of the Cl atom" |
| Y10 | accept | x meant both the stretch and v + 1/2 | Derivation written in v + 1/2 throughout; the integral over Delta G d(v + 1/2) (also fixes a 320 px overflow) |
| Y11 | accept | 14 printed twice | Second occurrence replaced by the exponent (with P5) |
| Y12 | accept | nu_e printed a third time | "drawn from its nu_e and x_e nu_e = 52.8186 cm-1" |
| Y13 | accept | clumsy pointer sentence | "Carbon dioxide has no dipole moment either, and Section 22.5 explains why it absorbs nonetheless" |
| Y14 | accept | three numbers on the opening claim | Only the sum (now 99.0%, with N10) |
| Y15 | accept | "about"/"near" before four-figure values | Dropped at 3.465 and 1.764 um |
| Y16 | accept | vague "This" sentence | Merged: "No band lies at the harmonic wavenumber of Section 15.3; it is found by ..." |
| Y17 | accept | dangling "in the stretch"; "far ... far" | "measures not how strong the bond is but rather how far ..."; "much weaker" |
| Y18 | accept | gerund subject delays the term | "A Birge-Sponer extrapolation plots ..., extends ..., and takes ..." |
| Y19 | accept | same as P3 | See P3 |
| Y20 | accept | connective balance | Two "therefore" -> "hence" (dipole paragraph, Derivation) |
| Y21 | accept | both causes of overtones are the standard account, not a guess | "probably" removed |
| Y22 | accept | "its ladder" has no antecedent in the chapter summary | Key idea: "its vibrational levels close up" |
| Y23 | accept | "Hermite functions" is a second name | "oscillator wavefunctions" |
| Y24 | accept | "Dunham coefficients" jargon in a caption | "computed from a fit that represents the measured levels up to v = 40" |
| Y25 | accept in part | the bromine phrase (as P12) | Phrase replaced; the opening question kept, because a practice item addresses the student with a real question, not a rhetorical one |
| Y26 | accept | Figure 22.2 alt text 166 characters | Shortened to 149 characters (with B8) |
| S1 | accept | HCl overtones and hot band come from the full constants, not Eq. 22.3; hot-band gap 103.97, not 105.64 | "For HCl, computed with the small further terms of its full set of constants"; hot band "below the fundamental by 2x_e nu_e = 105.64 cm-1 in Eq. 22.3 and by 103.97 cm-1 with the full set of constants" (new keys s223-hcl-2wxe, -dhot) |
| S2 | accept | a nonlinear dipole gives overtones even in a parabolic well | "A bond with a perfectly parabolic well and a dipole that grows in proportion to the stretch ..." |
| S3 | accept | v = 40 is the fit's range, not the limit of what is measured | "A fit to those measured levels represents them up to v = 40"; "spacings that cover only the lowest 82.2%"; caption likewise |
| S4 | accept | "no infrared light at all" too absolute (O2 electronic band, collision-induced absorption) | Entry: "neither absorbs infrared light as it vibrates"; caption: "the vibrations of the homonuclear molecules absorb no infrared light" |
| S5 | accept (wording) | CO and HF band centers are two-term values | Table note says which rows use which terms; Your turn says "computed from its two leading constants alone" (no registry terms added, per the brief) |
| S6 | accept | same as P1 | See P1 |
| S7 | accept | "H + Cl" label sits at the Morse limit, 14% above the real limit | Label "Morse limit"; long description "the dissociation limit of this Morse well" |
| S8 | accept | same as P3 | See P3 |
| N1 | accept | table note claimed cubic terms for HF (and CO), which use two constants | Note now per molecule: HF and CO from nu_e and x_e nu_e alone (Eq. 22.3); the others with the cubic term, HCl also the quartic |
| N2 | accept (wording) | CO bands two-term, stated as facts | See S5 and P10 |
| N3 | accept | same root as S1 | See S1; the "2x_e nu_e" sentence for the fundamental stays as the model statement it is |
| N4 | accept | same as P1 | See P1 |
| N5 | accept | comma keys in plain math print "19, 470" | Same fix as B1-B3 |
| N6 | accept | D_0(HBr) at 0.1 kJ/mol | dec(D0_hbr, 1) = 362.4; D_e 378.1 unchanged |
| N7 | accept | solution must follow its printed exponent | Ratio now e^-13.94 = 8.8e-7 in P22.3's solution, Answer line and the text |
| N8 | accept | hcN_A printed 11.9627, Chapters 19-20 print 11.963 | One key s223-hcNA = 11.963, used in the text and P22.5's solution (E_0 from the printed factor) |
| N9 | accept | 17.7 kJ/mol vs Table 15.3's harmonic 17.89 | "the zero-point energy from all the vibrational constants" |
| N10 | accept | 1.1 prints the sum as 99.0% | s223-air-sum = 99.0 from the registry mole fractions |
| N11 | accept | C22.1's Answer line lacked the cm-1 value asked for | "Answer: 28,330 cm-1 (338.9 kJ/mol), 42% too high" |
| B1 | accept | 19,470 in plain math | Math closed before \val, unit as ~\si{\per\centi\metre}; PDF now reads "19,470 cm-1" |
| B2 | accept | 38,796 in plain math (P22.5 solution) | Same fix |
| B3 | accept | 28,330 in plain math (C22.1 solution) | Same fix, also in the Answer line |
| B4 | accept | "zero at 66.0" ran past the axes | Label right-aligned inside the axes; rendered and checked |
| B5 | accept | underfull line before the unbreakable nu_e value | Reworded ("For H35Cl the harmonic wavenumber is 2990.9463 cm-1"); no underfull or overfull box left in ch22_03 |
| B6 | accept | v upright in figures | Italic v (mathtext) in "v = 0", "v + 1/2" and the Delta G axis label; G-tilde stays plain Unicode |
| B7 | accept | ASCII stand-ins in the Birge CSV headers | "v + ½", "ΔG̃/cm⁻¹", "Fitted straight line/cm⁻¹" |
| B8 | accept | Figure 22.1 long description 164 words, Figure 22.2 alt text 166 characters | Long description trimmed to 141 words; alt text 149 characters |

Counts: pedagogy 12 accepted; style 25 accepted, 1 accepted in part (Y25); science 8 accepted; numbers 11
accepted; build 8 accepted. Rejected: none as a whole (only the rhetorical-question half of Y25).
Deferred: none.

Open for the editor-in-chief (not deferred flags, carried over from the writer note): measured band origins
of H35Cl and 12C16O (1-0, 2-0) would replace the computed band centers of the Worked example and the Your
turn; the WebBook notes to HF (note 10) and CO (note 76) hold the higher terms that would make Table 22.1's
HF and CO rows the band centers rather than two-term values.

Checks after editing: compute script 208 values, all asserts pass; si_comma_check 0 hits; prose_stats
3,204 words (target 3,200), median 20, 0 short openers, 1.6 colons per 1,000, 0 short pairs; print
PDF/UA-2 PASS (veraPDF), no overfull or underfull box in ch22_03, no undefined reference; column_gaps
pages 10-14: 0; headless axe over all 39 pages of the short book (156 runs): 0 violations, no page wider
than 320 px (a first run found the Derivation's integral too wide at 320 px; written as the integral of
Delta G d(v + 1/2), fixed). Both figures rendered and inspected.
