# Writer note: Section 26.3 Equilibrium constants from partition functions

Writer agent (Claude Opus 5.5, `claude-opus-5-5`), 2026-11-15. Brief: `work/prompts/part5_writers/26.3.md`
with `writer_common_v4.md` and `writer_part5_2026-11-15.md`. Sandbox `sandboxes/s263`.

## Storyline (written before drafting; kept from the packet with one change)

- **Question:** Part I measured equilibrium constants and tabulated Gibbs energies; can *K* be computed
  instead from what a spectrum and a dissociation energy say about the molecules, at any temperature?
- **Answer:** *A* = −*k*B*T* ln *Q*, so the standard molar Gibbs energy of a gas follows from *q*; inserted
  into Δr*G*° = −*RT* ln *K*, it makes *K* a ratio of standard molar partition functions times
  e^(−Δ*E*0/*RT*). This reproduces the tabulated *K* of iodine's dissociation over 13 powers of ten and
  explains why an exchange that breaks no bond has *K* near 4, and why *K* changes with *T* as van 't Hoff says.
- **Steps (one subsection each):**
  1. From the partition function to the Gibbs energy (*A*, *p*, *H*, *G*).
  2. The standard molar Gibbs energy of a gas (*q*m°, the zero-point energy returns in *H*m°(0), CO checked).
  3. The equilibrium constant as a ratio of partition functions (Eq. K, two Math notes, the role of *p*°, Δ*E*0 = *N*A*D*0).
  4. Iodine falls apart (Worked example, where dissociation sets in, Figure 1).
  5. Isotopes trade places (factors, measured *K*, Figure 2, Quick example, misconception).
  6. Why the equilibrium constant changes with temperature (Eq. vth from the molecules; iodine check; In practice).
- **Entry:** the result first (iodine at 1500 K and 1 bar is about half atoms, from four numbers); by the end
  of the first column the reader knows the section turns partition functions into *K*.
- Change from the packet: subsection 2's check uses a CO table I added (see Registry), and a short paragraph
  in subsection 3 explains why *K* depends on *p*° only through translation (Δν_g), which Chapter 27 also needs.

## Paragraph first sentences, in order

1. Iodine vapor sealed in a quartz bulb and heated to 1500 K at a pressure of 1 bar is no longer a gas of molecules.
2. Part I measured equilibrium constants and tabulated Gibbs energies; this section computes them from the molecules.
3. Two results of this chapter, the internal energy and the entropy of a sample, combine into its Helmholtz energy.
4. The fundamental equation dA = −S dT − p dV gives the pressure as p = −(∂A/∂V)_T, a partial derivative with the temperature held fixed.
5. The enthalpy and the Gibbs energy follow by adding pV.
6. The ratio q/N depends on the amount of gas only through the volume per molecule, which enters the translational factor.
7. The lowest level of a molecule lies above the bottom of its potential well by the zero-point energy.
8. The standard molar Gibbs energy of Section 5.3 now has a value, Eq. (Gm).
9. Tables of gas properties list the left side of Eq. (Gm) divided by −T, the Gibbs-energy function.
10. The standard reaction Gibbs energy is the sum of the standard molar Gibbs energies weighted by the stoichiometric numbers.
11. (Math note) The exponential turns a sum into a product.
12. The Boltzmann factor stands apart from the partition functions because each species counts its states from its own lowest level.
13. (Math note) Moving the zero of energy multiplies every Boltzmann factor of a molecule by the same number.
14. Each factor q_B,m°/N_A in Eq. (K) is a number of states per molecule at the standard pressure, and the exponential is the price in energy of reaching the products' lowest level.
15. The standard pressure enters K only through the translational factors.
16. For a dissociation A2 ⇌ 2A, the lowest level of the molecule lies below the separated atoms by D0, so ΔE0 = N_A D0.
17. The dissociation I2(g) ⇌ 2I(g) brings every factor of Eq. (K) into play.
18. (Worked example: iodine at 1000 K.)
19. The numbers of the example also show where the dissociation sets in.
20. The comparison of Figure 1 runs from 500 K, just above iodine's boiling point, to 2500 K.
21. In the exchange H2 + D2 ⇌ 2HD no bond is broken, and all three molecules have the same electronic structure and the same potential-energy curve.
22. At 298.15 K, the masses make the translational factor 1.193.
23. What remains of the equilibrium constant comes from the zero-point energies.
24. As the temperature rises, the zero-point term shrinks toward zero, and the vibrations begin to fill their excited levels.
25. (Quick example: the limit K → 4.)
26. Cooling runs the same reasoning the other way, because the zero-point term grows as 1/T.
27. (Misconception: K = 1 for an exchange that breaks no bond.)
28. The temperature dependence of K also follows from Eq. (K).
29. For iodine at 1000 K, each atom carries 3/2 RT of translation and RT of pV, and its electronic energy is negligible.
30. (In practice: isotopes as a thermometer.)

**Share of words before the main result** (Eq. `eq-ch26-equ-K`): 1054 of 3298 words, 32 percent (by
`tools/prose_stats.py` on the text up to the equation). The entry gives the iodine result in the first
paragraph, so the reader knows the destination long before the equation.

## Length

3298 words (`prose_stats.py`) against the target 4000 (5 pages × 800); the lower edge is 3200. I stopped
there because the scope of the outline row is covered (A, p, H, G from Q; G_m° checked against tables; K
with ΔE0 from D0; iodine and the exchange with symmetry numbers and zero-point energies; van 't Hoff from
the molecules) and every further paragraph I tried restated a step. The packet's split allowed 550 words
for the A/p/H/G floor and 750 for iodine; both came out shorter because the derivations are a few lines
each and the Worked example carries most of iodine's numbers. The unused pages return to the chapter.

## Decisions and things I was unsure about

- **A = −k_B T ln Q** is derived from 26.2's S = U/T + k_B ln Q and 26.1's U (both cited), as the packet's
  first option. The pressure uses dA = −S dT − p dV (Eq. 5.14) rather than a new Math note; the partial
  derivative is cited to 26.1 in a clause.
- **Zero-point energy delivered (25.2's promise):** said in subsection 2 (H_m°(0) is the energy of the lowest
  level) and again where ΔE0 = N_A D0.
- **CO check:** `species.CO.janaf_gibbs_table` holds only the formation columns (no gef, no H − H(298.15 K)), so
  the check the packet asked for was impossible with the stored data. I added the JANAF C-093 rows for 0,
  100, 298.15, 500, 1000, 1500, 2000 K (see Registry). Computed −[G − H(0)]/T: 168.50 and 204.09 J K⁻¹ mol⁻¹
  at 298.15 and 1000 K against 168.57 and 204.18 from the table (differences 0.07 and 0.09). The text says
  "tabulated", nothing about how tables are made (25.4 owns that).
- **The packet's claim that "the harmonic part nearly cancels, so the anharmonic terms matter" for the HD
  zero-point difference is not right.** The harmonic estimate is 54.79 cm⁻¹, the Huber–Herzberg value with
  anharmonicity and Y00 54.76 cm⁻¹; the harmonic part is 2.5 percent of ZPE(H2) and carries nearly all of
  ΔE0 (1/μ(HD) is the mean of the other two, and the square root is concave). The text says this instead,
  and the anharmonic correction changes K by 0.02 percent. Likewise the packet's §5 remark that the harmonic
  and anharmonic estimates "differ at the level that matters" does not hold for this K.
- **Iodine model:** rigid rotor with B̃e and harmonic oscillator with ν̃e (the Part V convention). The
  computed K is 4 percent above the table at 1000 K, 2 percent at 500 K and 15 percent at 2500 K. The
  anharmonic sum to the dissociation limit lowers K by 1.9 percent at 1000 K (about half the gap); I kept
  the harmonic model and said so in one sentence. "The rest comes from smaller effects that the tables
  include, such as the change of the rotational constant with the vibrational level" is stated as an
  example, not quantified; a checker may want it hedged or computed.
- **ΔE0 printed to 0.01 kJ/mol** (148.82) in the Worked example, with the reason in the text (it sits in an
  exponent); 148.8 in running text.
- **Tabulated iodine K** from 2 logKf(I) − logKf(I2(g)) at every T; the script asserts that the
  Gibbs-energy-function route (no reference state involved) gives the same ln K within 0.01.
- **Exchange model:** the printed K uses full rotational sums with nuclear-spin weights (B0 and D̃) and
  anharmonic vibrational sums for all three molecules (registry flag N5); the factor form in the text (B̃e
  ratio, vibration 1) agrees with it to the printed three figures at 298.15 K and 500 K (asserted).
- **Measured K (flag N4):** stored from UCRL-52391 Table 5, sector values 3.24, 3.32, 3.24 ± 0.03 at
  25.4 ± 0.4 °C (page images read). The third *quadrupole* value is 3.51 ± 0.02 on the page, not 3.31 as N4
  quotes. The text prints the range and mean (3.27) and says "measured". It is a laboratory report, not
  peer reviewed; the registry entry says so. "Without a catalyst the exchange is too slow ... at room
  temperature" rests on the report's p. 2 ("very slow because there is no catalyst").
- **In practice (paleothermometry):** source added (Daëron et al., Nat. Commun. 10, 429, 2019, CC BY,
  read in full text): Eq. 1, 1000 ln α = 17.57 × 1000/T − 29.13, and "0.20‰ per K at 20 °C"; Urey 1947 as
  the paper's ref. 1 and first sentence (Urey's paper itself not opened, so the box says only that he
  "predicted from thermodynamics" what the source says). The box prints 31 parts per thousand and 0.20
  parts per thousand per kelvin, both from the script, and the paper's caution that most natural carbonates
  are out of equilibrium. "Parts per thousand" in words, since the book has no per-mil sign yet. "Two
  water-filled caves" describes Devils Hole and Laghetto Basso (Corchia Cave); a checker may prefer "two
  cave pools".
- **Your turn** asks only K and the fraction at 1200 K; the ΔrH from two K values moved to C1 so that the
  Your turn, C1 and the last subsection do not compute the same number three times. The last subsection's
  check is ΔrH° = ΔE0 + (3/2)RT − U_vib at 1000 K, 154.2 against the tabulated 153.9 kJ/mol.
- **Forward pointer:** one, to 27.1 ("The same formula, applied to an activated complex, gives a rate
  constant in Section 27.1"), as the packet allows.
- **Practice:** P1 (Math skill) uses an excluded-volume q_T instead of the text's ideal-gas derivation, so it
  is not a repeat; P3 uses the measured flame temperature (DLR flame 22, 2100 K, `materials.flat_flame_ch4_air`);
  P4 is the electronic-degeneracy item at the Worked example's temperature; the halogen-lamp item was dropped
  (no stored lamp temperature, and the entry and Your turn already give fractions at other temperatures).
  C2 (¹⁶O¹⁸O) is kept: K = 3.994 by reduced-mass scaling; the fraction of ¹⁶O¹⁸O equals random pairing to
  three figures, and the item asks for the 0.15 percent excess of ¹⁸O₂ instead.
- **Figure 2** has four data series and a reference line, so the garnet palette applies. The measured
  point's bar (spread of three runs) is smaller than the marker.

## Registry values added to `sandboxes/s263/registry/data.json` (written with `tools/registry_json.dump`)

1. `species.CO.janaf_table_gas_rows`: NIST-JANAF C-093, rows 0, 100, 298.15, 500, 1000, 1500, 2000 K, all
   columns; https://janaf.nist.gov/tables/C-093.txt (formation columns agree with the existing
   `CO.janaf_gibbs_table` to every digit).
2. `species.HD.equilibrium_constant_measured_ucrl52391`: Pyper, Kelly, Magistad, Tsugawa, Roberts, Souers,
   UCRL-52391 (LLL, 1978), https://www.osti.gov/servlets/purl/5043666, Table 5 p. 10, sector and quadrupole
   K1 with 1σ, 25.4 ± 0.4 °C.
3. `history.urey-1947-carbonate-thermometry`: from Daëron et al. 2019 (introduction, ref. 1).
4. `materials.calcite_water_18O_daeron2019.fractionation_equation`: Daëron et al., Nat. Commun. 10, 429
   (2019), doi:10.1038/s41467-019-08336-5, Eq. 1–2 and the sensitivity sentence.

## Symbols proposed for `spec/notation.md` §9

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *q*m° (*q*B,m° with a species) | standard molar partition function, *q*/*n* for the gas at *p*°; *q*m°/*N*A is the number of states per molecule at *p*° | 26.3 | proposed |
| *H*m°(0) | standard molar enthalpy at absolute zero (a temperature argument, the reference of the Gibbs-energy function) | 26.3 | proposed |
| Δ*E*0 | molar difference in the energies of the lowest levels, products minus reactants (= Δr*H*°(0)) | 26.3 (outline decision 8) | listed in the packet |

## Interactives (none in the text)

An interactive would fit Figure 1 (ln K of iodine against 1/T with sliders for D0 and ν̃e, the tabulated
points fixed) and Figure 2 (the exchange factors with a temperature slider and a readout of K). The two
figures are their static equivalents.

## Builds and checks

- `build_figures.ps1`: all short-book compute scripts run; `ch26_03.py` asserts every printed chain
  (Worked example, P3, the factor form of the exchange against the full model, CO within 0.15, ΔrS in C1,
  the JANAF logKf route against the gef route).
- `build_print.ps1`: no undefined references; veraPDF **PASS** (PDF/UA-2). Section on PDF pages 14–18,
  solutions on page 45. `tools/column_gaps.py --pages 14-18`: 0 columns with a gap over 10 percent.
- `build_html.ps1` and the headless axe audit (`audit_s263.js`, FILTER as in the packet): 24 pages,
  96 runs, **0 violations, no page wider than 320 px**. The first audit found two reflow overflows
  (Ch26.S3: the G derivation, the Worked example's product, ΔE0, the HD factor product and ΔrH chains;
  the solutions page: two inline chains); all were split into aligned lines or at relation signs.
- `si_comma_check.py`: 0 siunitx hits in my files (the one plain-math hit is in Section 1.1's solutions).
- `prose_stats.py`: 3298 words, median sentence 20 words, 0 short paragraph openers, 0.9 colons per
  1,000 words; "hence" 0 in the section (1 in the solutions), "notice", "very", "really" 0.
- Figures rendered and inspected (labels clear of the lines after one round of fixes in Figure 1).
- Scratch files (registry addition, reflow edits, explorations, audit results) are in the session
  scratchpad, uniquely named `s263_*`; `axe.min.js` removed from `html/` after each audit.
