# Editor log: Section 26.2 Statistical entropy

Editor agent, 2026-11-15. Sandbox `sandboxes/s262`. Brief: `work/prompts/part5_checks/26.2_editor.md` with
`editor_common_v4.md` and `writer_part5_2026-11-15.md`. Files edited: `src/ch26_02.tex`, `src/ch26_02_practice.tex`,
`src/ch26_02_solutions.tex`, `compute/ch26/ch26_02.py` (and its outputs `compute/out/ch26_02.tex`,
`figures/ch26_02_routes.{pdf,svg,csv}`).

## Science

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | One configuration does not outweigh all others; nearly all microstates belong to configurations indistinguishable from it | Sentence now says so and that ln W of the most probable configuration equals ln of the total to a negligible fraction |
| S2 | accept | CO's residual entropy is frozen-in orientations (4.4), not an equilibrium degenerate ground state | Third-law paragraph: S → k_B ln(number of lowest states), zero for one; CO keeps Nk_B ln 2 "not because its lowest state is degenerate but rather because" its molecules freeze in; not at equilibrium |
| S3 | accept | Calorimetric route integrates C_p/T and adds ΔH/T | "It integrates C_p/T over the crystal and over the liquid … and adds the enthalpies of fusion and vaporization, each divided by the temperature of its transition" |
| S4 | accept | Heat capacities do not add up to an entropy; comparison was at the boiling point, no gas heat capacity | CO sentence: calorimetric entropy built up to the boiling point from solid and liquid heat capacities and enthalpies of transition, 4.6 below the statistical entropy at that temperature |
| S5 | accept | The book holds only a secondary quotation, so it cannot say the measurement states no uncertainty | Caption: "the source quoted for carbon monoxide gives none"; CSV "not available" |
| S6 | accept | Giauque–Stout measured from 15 K; below is extrapolation | Caption: "measured at low temperatures and extrapolated to absolute zero" |
| S7 | accept | 81.6 K is not "ordinary" | "at temperatures far above it" |
| S8 | accept | Printed 4.22 K gives 37.5 | Script uses the printed boiling point; 37.5 |
| S9 | accept | k_BT/pΛ³ ≈ 7.5 for He at 4.22 K; correction lowers S | Clause: the condition holds only marginally and the vapor is denser than ideal; both lower the entropy, so an upper estimate (no q_T/N printed, 25.3's number) |
| S10 | accept | Registry note: agreement approximate | "close to Planck's value" |
| S11 | defer | True, but the registry holds no calorimetric gas entropy where the routes agree (N2, HCl in paywalled JACS) | None; question for OS (below) |
| S12 | accept | Hydrogen boils at 20.37 K | Solution prints the boiling point from the script |
| S13 | accept | Table prints S_V(N2) as 0.00 | P26.6(c) now prints the 0.0012 J K⁻¹ mol⁻¹ itself; script asserts the ratio exceeds 1000 |

## Numbers

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| N1 | accept | Printed 272 pm and 2.78 nm³ give 138 | Script forms the ratio from the printed inputs (also T = printed 20.37 K): 138, ln 4.927, S_T 61.7; asserted within 0.1 of the unrounded value |
| N2 | accept | Two-figure input 4.6 | ln w = 0.55, w = 1.7 (Answer line follows) |
| N3 | accept | The share was of all vibration, the sentence names the bend | Bend printed as 2.85 (three figures) and its share 1.3% computed from it |
| N4 | accept | Claims must be asserted | Asserts: Ar, He, Kr, Xe equal to the tables at the printed three decimals; He Δ_vap S < Trouton/4 |
| N5 | accept | Answer line omitted part (a) | Answer gives Λ and S° |
| N6 | accept | Same as S13 | See S13 |
| N7 | accept | Same as S12 | See S12 |
| N8 | reject (no change) | A note for the chapter reader: 51.85 here vs 51.8 in 25.3, same B_e | Passed on in this log |
| N9 | accept | Chapters 4, 5, 8 print 197.660 and 130.680 | New key s262-co-tab3 (text), P26.5 and C26.2 print three decimals; asserted against s44-e6-Sco, s51-S-co, s51-S-H2, s81-S-h2; Table 26.1 keeps two decimals |
| N10 | accept | Same as B1 | See B1 |

## Style

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| St1 | accept | Announcement; "roads" vs "routes" | Lead states what follows ("Here the same entropy follows from the partition function…"); "routes" throughout |
| St2 | accept | Promised three steps not marked; split subject | Steps marked First, Second, Third, told in order |
| St3 | accept | "but each weighted" | "each weighted by its Boltzmann factor" |
| St4 | accept | "as well, as"; "the same" repeated | Third-law paragraph rewritten (with S2) |
| St5 | accept | Interleaved rules; power rule restated | Math note keeps only the product rule, used for the split into motions |
| St6 | accept | "single" ground state | "nondegenerate" in text, table note, two solutions |
| St7 | accept | "limit of its own" ambiguous | "holds only while every atom has many translational states" |
| St8 | accept | Choice of constants does not make the molecule a rigid rotor | "which treats the molecule as a rigid rotor and a harmonic oscillator" |
| St9 | accept | Throat-clearing opener | Paragraph opens with its point (dividing by σ leaves the nuclear spins out) |
| St10 | accept | Isotope convention said twice | Isotopes left to Example 26.1; sentence shortened |
| St11 | accept | Vague "for its vibration" | "for the anharmonicity of its vibration" |
| St12 | accept | "its rotational constant" refers to the bend | "the rotational constant of CO2" |
| St13 | accept | Off-topic sentence, "no symmetry number" | Moved to the Table paragraph: "its symmetry number is 1 rather than 2" |
| St14 | accept | Same as S3, S4 | See S3, S4 |
| St15 | accept | Dangling modifier; hard parse; idiom | "In terms of states, every molecule…"; "With x_J n moles of each gas J, the gains add up to"; "sees to this" gone (P6) |
| St16 | accept | "measurement … had measured" | "had found" |
| St17 | accept | g_0 with two meanings | Sample's lowest states now in words; g_0 only for the electronic ground level |
| St18 | accept | Serial commas | Six places in the text |
| St19 | accept | Serial commas | Practice items |
| St20 | accept | Serial commas | C26.2 solution and Answer |
| St21 | accept | Anthropomorphism | "each molecule took, independently of the others, one of…" |
| St22 | accept | Same as S12 | See S12 |
| St23 | accept | Singular verb with a quantity | "comes from mass" |
| St24 | accept (partly) | Fingerprint thin | One "Notice that" where it guards a misreading (the tabulated CO value is itself statistical); no other additions |

## Pedagogy

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| P1 | accept | Elementary steps of the main derivation | Stirling line shown with the cancellation, N ln N = Σ N_i ln N, ln a − ln b, ln e^x = x, Σ N_i ε_i = U, N ln q = ln q^N |
| P2 | accept | k_BT² ∂ln q/∂T appeared without source | Chain-rule sentence with dβ/dT = −1/k_BT² |
| P3 | accept (in words) | The carry-over to Q was asserted | Two sentences map copies → molecules, states E_i of the sample → molecular states, fractions e^(−βE_i)/Q; no new symbol for the number of copies (26.1's symbol is not in notation.md and its draft is outside this brief) |
| P4 | accept | Entry implied a calorimetric table | Opening says the argon value "was computed, not measured with a calorimeter"; the later sentence now reads "Agreement this close is expected" |
| P5 | defer | Same registry gap as S11 | None |
| P6 | accept | Retold 26.1's misconception with a second rounding | One sentence citing Section 26.1; the 11.53 J/K (s262-gibbs) removed |
| P7 | accept | Re-derived 26.1's ln Q | ln Q = N ln(q/N) + N cited from 26.1, and the step to Eq. 26.2 named (N taken out as a common factor) |
| P8 | reject | Each point is cited and the packet asks for this comparison and history in these paragraphs | None |
| P9 | accept (partly) | The long description gave P26.5(b)'s answer | "about 80 percent of the count" removed from the long description; P26.1(c) and P26.5(c) kept (they practice the comparison and the subtraction in a new context) |
| P10 | reject | Six practice items and two challenges cover four of five subsections; a new item goes beyond a minimal edit | None; a mixing or S_E item is a candidate for the chapter reader |
| P11 | reject | q_R is one line on the way to the new quantity S_R | None |
| P12 | reject | C26.1(b) combines the counts with the model shortfall of (a), which 4.4 does not | None |
| P13 | accept | Same as S13 | See S13 |
| P14 | accept | U/T as 0/0; step to Eq. 26.5 | U falls exponentially, faster than T; "after the energy is divided by T and with ln[1/(1 − x)] = −ln(1 − x)" |
| P15 | accept | Same as St1 | See St1 |
| P16 | accept | Same as S12 | See S12 |

## Build

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| B1 | accept | Mathtext label broke into glyph tspans; S, R upright; 7–7.5 pt labels | Plain-text label pieces (a small helper places "Δ", italic "S", "/(J K⁻¹ mol⁻¹)" end to end), italic R in the count labels, all labels 8 pt; DejaVu Sans supplies the superscript minus Arial lacks |
| B2 | accept | Dashed line hid the ice error bar | Count line drawn under the error bar (zorder), error bar 1.2 pt with wider caps |
| B3 | accept | Number on the Λ line | Label and number on the S° line, \notag on the Λ line |
| B4 | reject | Cosmetic wrap of two header cells at 320 px; table fits, headers marked | None |

## Also changed (no flag)

- Three sentences that opened with a cross-reference (rule of the common block) were reworded: "Section 4.1 wrote…",
  "Section 25.1 counted…", "Section 4.4 counted R ln 2…".
- Unused keys s262-he-qb, s262-co-W, s262-gibbs removed from the script.

## Deferred to the editor-in-chief

1. **S11, P5: no calorimetric gas entropy where the two routes agree.** The text says "for most substances the two
   routes agree within the uncertainty of the calorimetry" without one case, because the registry holds none
   (N2: Giauque and Clayton, JACS 55, 4875, 1933; HCl: Giauque and Wiebe, JACS 50, 101, 1928; both paywalled). With
   library access one value (N2 at its boiling point or at 298 K) would give the sentence its number and Figure 26.1 a
   third bar near zero. Keep the sentence as is until then?

## Notes for the chapter reader

- N8: the Quick example prints q_R(N2) = 51.85 (four figures, a step of the example); 25.3 prints 51.8. Both from B_e.
- P10: no practice item uses the mixing subsection or S_E = R ln g_0.
- Θ_R from B_e (Part V convention) is right and stated; the B_0 remark for N2 stays.
