# Editor log: Section 17.1 The energy levels and spectrum of hydrogen

Editor agent (claude-opus-5-5), prompt editor_common_v4 + orchestrator brief of 2026-11-15, sandbox
`sandboxes/s171`. Files edited: `src/ch17_01.tex`, `src/ch17_01_practice.tex`,
`src/ch17_01_solutions.tex`, `compute/ch17/ch17_01.py` (and its outputs). No registry change.

Root fixes from the brief, each applied once at the cause:

- **Opening k_BT comparison** (science S1, pedagogy P7): the sentence that treated |V(a0)| = 27.2 eV as
  the energy that frees the electron is gone; the opening keeps −27.2 eV only as the size of the Coulomb
  energy at a0. The one k_BT comparison left is the 10.2 eV step (absorption paragraph).
- **Citations** (S2, S4, P4, P5): quantization now credited to the harmonic oscillator (15.3); the radial
  operator is "stated here without derivation" (the particle on a sphere never needs it); 16.3 is cited
  for L̂² only.
- **"Held less tightly"** (S3, P6): replaced by a sentence about where the centrifugal wall rises; the
  n-only paragraph now says the energy does not depend on l "although ... the wells of Figure 17.1
  differ in depth".
- **Central algebra** (P1, P2, P3, P10): the Derivation shows both product-rule terms; after Eq. 17.3 a
  display substitutes a0 into −e²/(8πε0a0) and arrives at −hcR∞, where R∞ (Eq. 17.4) is now defined, so
  the answer to the section's question is shown, not asserted; E_h = 2hcR∞ follows in a clause; the
  compromise paragraph minimizes E(a) in two display lines. New Practice item P17.1
  (`prc-ch17-hyd-constants`): a0 and R∞ from five-figure constants, plus the units of R∞.
- **13.3 repeats** (S13, S14, S15, P8, P9, S35, P11, science S7): series limit and reduced mass in plain
  text with citations (13.3, 15.3); the inversion display dropped; λ∞ of 13.3 identified as 4/R_H; R_H
  stated to agree with 13.3's 4/λ∞ "to the four figures printed there"; air/vacuum cut to one sentence
  citing 13.3 (3 parts in 10⁴ matches 13.3's 364.600 nm against 364.705 nm); absorption cut to one
  clause citing 13.3; "His constant" removed; 13.3's open additive constant now fixed at zero.
- **Heading rename:** "Every line is a difference of two levels" → "Two series from one ladder"
  (near-repeat of 13.3's "Each line is a jump between two levels"; not a commercial match).

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | |V(a0)| is not the ionization energy | k_BT sentence at the opening removed |
| science S2 | accept | 16.3 gives only L̂² | radial part stated without derivation; 16.3 cited for L̂² |
| science S3 | accept | contradicts E depending on n alone | sentence replaced |
| science S4 | accept | box is quantized by its walls | oscillator (15.3) cited |
| science S5 | accept | room-temperature hydrogen gas is H₂ | "a cold gas of hydrogen atoms" |
| science S6 | accept | only the first seven Balmer lines are visible | caption: "the first seven ... in the visible" |
| science S7 | accept | must match 13.3's final text | λ∞ = 4/R_H; R_H agrees with 13.3's 4/λ∞ to four figures; air fit smaller by ~3 in 10⁴; no "his constant" |
| science S8 | accept | 122.453 eV lies below NIST's 122.454 eV | P17.4(b) and its solution reworded (infinite-mass limit within 0.001 eV; real nucleus gives most, relativity likely the rest) |
| science S9 | accept | exact only for rR | clause "Strictly, it is the product rR ..." |
| science S10 | accept | n1 ≥ 4 not excluded | "n1 = 3 or higher" |
| science S11 | accept | relativity alone overshoots | relativity and spin would deepen 1s by 1.3 in 10⁵ (α²/4, script); smaller effects take back about a fifth (asserted 0.15–0.25 in script) |
| science S12 | accept | the terms give the wavenumber | lead rewritten |
| science S13 | accept | series limit and reduced mass termed in 13.3 and 15.3 | both plain, with citations |
| science S14 | accept | 16.3 writes \varphi | \varphi throughout |
| science S15 | accept | bare R collides with gas constant | Eq. 17.6 written with (μ/m_e)R∞; R_H for hydrogen; P17.6 and solutions in full |
| science S16 | accept | ratio does not follow from printed eV | comparison moved to cm⁻¹ (see N1) |
| numbers N1 | accept | 1.1 not reproducible from 13.5983/13.5984 | eV to five figures ("agrees to these five figures"); 109,677.58 against 109,678.77 cm⁻¹ gives 1.1 (asserted) |
| numbers N2 | accept | last column not reproducible | four decimals; assert that the column follows from printed cells; tabcolsep 4.5 pt to fit |
| numbers N3 | accept | two precisions of one value | ion eV values removed from the text (style S10); 122.454 eV prints only in P17.4 |
| numbers N4 | accept | 13.4 prints 52.92 pm | a0 printed as 52.92 pm (sig 4) |
| numbers N5 | accept | air values only identify the line | 486.1 and 434.0 nm |
| numbers N6 | accept | 13.3 prints 364.6 nm (air) | "364.7 nm in vacuum" |
| numbers N7 | accept | item and solution used different figures | C17.2 gives 5.4462 × 10⁻⁴ |
| numbers N8 | accept | same as science S6 | caption fixed |
| numbers N9 | accept | stale docstring; air fraction mixed levels | docstring corrected; airfrac from shell rows (2.76–2.83 × 10⁻⁴, still "3") |
| numbers N10 | accept | commas only from 10,000 in this chapter | 1312 kJ mol⁻¹ |
| numbers N11 | accept | the only typed decimal | key s171-ex-quarter from 1/2² |
| style S1 | accept | "turns out" | removed |
| style S2 | accept | weak "In it,"; wavenumber, not wavelength | lead sentence rewritten |
| style S3 | accept | stacked short sentences, forward promise | one sentence; "reduced mass of the last subsection" removed |
| style S4 | accept in part | "met below" dropped; a0's origin kept as "a length that the Derivation of this section obtains", an internal reference the opening needs | line 93 and line 35 reworded |
| style S5 | accept | stilted subject, unclear "Its" | rewritten as suggested |
| style S6 | accept | dangling participle | "When we insert ..." |
| style S7 | accept | unclear "It"; L²/(2I) | rewritten |
| style S8 | accept | azimuth wording | "angle φ of rotation about the z axis" |
| style S9 | accept | list of four energies | only the ground level kept |
| style S10 | accept | six numbers in one sentence | ratios only |
| style S11 | accept | therefore/thus 7 vs accordingly/hence 3 | now accordingly 4, hence 3, therefore 3, thus 1 |
| style S12 | accept | term used before definition | "one-electron ions" at first mention |
| style S13 | accept | duplicate \term | plain text, cite 13.3 |
| style S14 | accept | near-repeat of 13.3 heading | renamed "Two series from one ladder" |
| style S15 | accept | re-teaches 13.3's algebra | display dropped |
| style S16 | accept | bare R | see science S15 |
| style S17 | accept | convoluted | rewritten ("The formula of Eq. 17.4 hence shows what sets ... but is not an independent test") |
| style S18 | accept | restriction stated twice | "For the Coulomb potential, and not in general, ..." |
| style S19 | accept | play on "sign" | "as evidence that" |
| style S20 | accept | tense clash, short opener | rewritten as suggested |
| style S21 | accept | Eq. 17.5 is not derived | "Every equation of this section carries the nuclear charge Ze" |
| style S22 | accept | two ideas in one paragraph | new paragraph at the ladder |
| style S23 | accept in part | real repeats | dropped "Zero is the top of the ladder ...", "lies at −E_h/2", second "crowd together"; kept the zero-of-energy line in the box and "r alone" in the Math note, where they are needed |
| style S24 | accept | uneven hedging | remainder now quantified (relativity 1.3, a fifth back); line 393 "same origins" |
| style S25 | accept | an energy does not lie in the UV | "the Lyman line of lowest energy" |
| style S26 | accept | algebra misdescribed | intermediate form and rearrangement named |
| style S27 | accept | two seven-figure numbers | difference only |
| style S28 | accept | "that is why"/"which is why" | first one rewritten |
| style S29 | accept | sign | "The magnitude of the Coulomb energy ..." |
| style S30 | accept | number under ten in prose | key s171-f2-nvis-w ("seven") in text, caption and long description |
| style S31 | accept | "the small rest" | "remainder" in both solutions |
| style S32 | accept | self-contradiction | C17.3 solution rewritten |
| style S33 | accept | alt with no message; 194-word long description | new alt (≤150 characters, asserted); long description 147 words (50–150 asserted for both figures) |
| style S34 | accept | label touches curve; "visible" overstates | l = 0 label moved; panel (a) label "visible and near ultraviolet" |
| style S35 | accept | duplicate term with 15.3 | plain, cite 15.3 |
| pedagogy P1 | accept | the central substitution was asserted | display a0 → −hcR∞; E_h = 2hcR∞ in a clause |
| pedagogy P2 | accept | product rule shown only as result | both terms written |
| pedagogy P3 | accept | minimization asserted | E(a), dE/da = 0, cite 1.2 and the power rule; KE and PE at the minimum |
| pedagogy P4 | accept | wrong citation | oscillator |
| pedagogy P5 | accept | wrong citation | see science S2 |
| pedagogy P6 | accept in part | contradiction | sentence replaced; clause added to the n-only paragraph; nothing about which n an l first appears (17.2's) |
| pedagogy P7 | accept | factor-of-2 confusion | see science S1 |
| pedagogy P8 | accept | duplicate term | see style S13 |
| pedagogy P9 | accept | re-teaches 13.3 | 13.3's λ∞ and open constant delivered; absorption and air cut to citations |
| pedagogy P10 | accept | central result never practiced | new P17.1 (a0, R∞, units) |
| pedagogy P11 | accept in part | duplicate term and argument | plain term, cite 15.3; paragraph shortened, kept the 0.054% and the m_N → ∞ limit the packet asks for |
| pedagogy P12 | accept | silent steps | (2/r)dR/dr fades; decaying exponential cited to 15.2 |
| pedagogy P13 | accept | factoring hidden | E = −(1/2a)ħ²/(μa) written |
| pedagogy P14 | accept | 1/(1+x) not in 0.3 | clause on value and slope at x = 0 |
| pedagogy P15 | accept | technique already met | separation of variables cited to 15.2 |
| pedagogy P16 | accept | \varphi | see science S14 |
| pedagogy P17 | accept | skipped step | intermediate equation added |
| build B1 | accept | label against curve and ticks | moved to (3.6, −8.6); rendered and checked |
| build B2 | accept | labels touch lines | offset 14 nm |
| build B3 | accept | labels beside wrong lines | n = 3, 4, "5, 6, …" and ∞ spread out with thin leaders |
| build B4 | accept | underscore read aloud | CSV headers in words |
| build B5 | accept | value outside plotted range | long description says the curve enters at about 2.7 a0 and −27.2 eV is below the range |
| build B6 | accept | "7" in words | see style S30 |

**Counts.** Science 16 accepted, 0 rejected, 0 deferred. Numbers 11, 0, 0. Style 35 accepted (2 in
part), 0, 0. Pedagogy 17 accepted (2 in part), 0, 0. Build 6, 0, 0.

**Deferred questions for the editor-in-chief:** none. For the chapter reader: the notation batch is the
writer's list (R∞, R_H, E_h, V, V_eff, Y_l^{m_l}, R_nl, m_N, n1/n2, λ_calc/λ_meas); λ∞ is now reused
from 13.3; \term{reduced mass} and \term{series limit} are left to 15.3 and 13.3.

**Checks after editing (2026-11-15).** Compute script reruns with all asserts (new: printed-input
checks for the opening pair, the cm⁻¹ excess, every table row, P17.1, the alt and long-description
lengths). si_comma_check: 0 hits. Print: PASS ua2 (veraPDF); no undefined references; the two overfull
boxes are the ch19/ch20 opener stubs; column_gaps pages 13–18: 0. prose_stats: 3,844 words, median 21,
1 short opener (the table header, a tool artifact), 1 colon (0.3 per 1,000). HTML: "Conversion
complete: No obvious problems" (a first build warned on the P17.1 solution, where a bracket split
across two inline math pieces did not parse; rewritten as numerator and denominator); Ch17.S1 has 3
box titles as h3; table cells right-aligned; φ is \varphi. axe (`audit_all.js`, FILTER
`/^(Ch17\.S1|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs, 0 violations;
at 320 px only Chx1.html overflows (known front-matter page). axe.min.js removed; my tab closed.
