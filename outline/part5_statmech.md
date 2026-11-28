# Outline, Part V Statistical mechanics (Chapters 25–27, 48 pages)

Draft 0.1, 2026-11-11, for the editor-in-chief's review. Renumbered on 2026-11-13 for the
split of Chapters 13 and 14 approved by the editor-in-chief (`outline/part3_quantum.md`,
draft 0.2): every chapter and section number here rose by 2, and references into Part III
follow its draft 0.2; nothing else changed.

Draft 0.2, 2026-11-15, for the editor-in-chief's review. Draft 0.2 revises draft 0.1 in five ways,
each explained where it applies: (1) titles follow the revised `CLAUDE.md` rule 4 (standard names
of the field stay; short plain titles preferred; 2026-11-15); (2) every section now builds on what
Parts I–IV actually contain (`work/book_map.md`, regenerated 2026-11-15, and the merged Part IV
sources), cites it by its real section number and no longer teaches it again; (3) in Chapter 25 the
vibrational and electronic partition functions move from Section 25.4 to Section 25.2, because the
book already sums the oscillator ladder (Section 13.2) and uses its heat capacity (Section 13.3), so
draft 0.1 would have taught the same sum twice inside Part V and a third time in the book; Section
25.4 becomes the section on mean energies and heat capacities; (4) Sections 26.2, 27.1 and 27.2 drop
results that Sections 11.1 and 25.4 now own and take up the ones the merged book left to Part V;
(5) every promise that Parts I–IV make to Part V is assigned to a named section (list below). Page
budgets are unchanged. The section structure (storylines, subsections, boxes, figures, practice,
what each section owns, registry needs) is in `outline/part5_sections.md`. Writers draft from this
file only after it is approved: the section titles, scope and math notes are then binding; page
counts are targets (± 1 page per section). Approved on 2026-11-15 with the decisions below.

**How pages are counted.** As in Part I: a section is 4–6 printed pages
(`spec/style_guide.md` §13); each chapter adds about 3 pages for its opener, chapter summary and
exercises. Section pages plus that overhead equal the chapter budget in the plan doc. Part V stays
at 48 pages of the book's about 525 (`spec/formatting.md` §1).

**Math notes** list the first use, in this chapter, of each technique the text explains
(`spec/style_guide.md` §5a). A later chapter that needs the same technique explains it again
briefly where it is first used there.

**Part V closes the book** by connecting the energy levels of Parts III and IV back to the
thermodynamics of Part I and the rates of Part II. Symbols follow `spec/notation.md` §7 and §8:
*q* and *Q* are partition functions, heat is written in words wherever *q* means a partition
function, and the reaction quotient is *Q*<sub>r</sub>.

**What earlier chapters already teach (cite, do not teach again):**
- *S* = *k*<sub>B</sub> ln *W*, microstates and the basic assumption that every microstate of an
  isolated system is equally probable (Section 4.1); residual entropy of CO and Pauling's count for
  ice (Section 4.4); calorimetric absolute entropies and Trouton's rule with its exceptions
  (Sections 4.2 and 4.4);
- Stirling's approximation, as a Math note (Section 7.2); the ideal entropy and Gibbs energy of
  mixing (Section 7.2); d*S* = heat/*T* for a reversible exchange (Section 4.2, Eq. 4.8);
- *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) and the van 't Hoff equation (Sections 8.1, 8.2); the
  standard molar Gibbs energy of a gas (Section 5.3); *A* = *U* − *TS* (Section 5.1);
- heat capacities of gases and their rise with temperature, 5/2 *R* and 7/2 *R* (Section 2.3); the
  heat-capacity ratio and CO<sub>2</sub>'s low value (Section 2.4); the Maxwell–Boltzmann
  distribution, stated without derivation, and ⟨½*mv*²⟩ = 3/2 *k*<sub>B</sub>*T* (Section 1.2);
  virial coefficients and the Lennard-Jones potential (Section 1.3);
- the Boltzmann factor as a fraction of molecules, collision theory with the steric factor, the
  Eyring equation stated without derivation, Δ<sup>‡</sup>*G* = Δ<sup>‡</sup>*H* − *T*Δ<sup>‡</sup>*S*,
  and *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction in solution (Section 11.1);
  the Arrhenius equation (Section 10.4); the Lindemann mechanism (Section 10.5);
- the mean energy of an oscillator, ⟨*E*⟩ = *hν*/(e<sup>*hν*/*k*<sub>B</sub>*T*</sup> − 1), and
  equipartition in the blackbody argument (Section 13.2); the Einstein heat capacity of solids and
  the Einstein temperature (Section 13.3);
- particle in a box (Section 15.1), degeneracy, tunneling and the term *kinetic isotope effect*
  with the soybean lipoxygenase case (Section 15.2); the harmonic oscillator, reduced mass and
  zero-point energy (Section 15.3); the rigid rotor and its 2*J* + 1 states (Section 16.3);
- indistinguishable particles and the symmetric and antisymmetric spin functions of two spin-½
  particles (Section 18.3); term symbols and the degeneracy 2*J* + 1 of an atomic level
  (Section 18.4); *D*<sub>0</sub> and *D*<sub>e</sub> (Section 19.1); O<sub>2</sub>'s triplet ground
  state (Section 19.3);
- point groups and their rotations (Section 21.1); level populations with degeneracy, the
  three ladders of CO and why microwave lines are weak (Section 22.1); rotational populations, the
  most populated level *J*<sub>max</sub> and the misconception "the most populated level is
  *J* = 0" (Section 22.2); nuclear spin statistics for N<sub>2</sub> and O<sub>2</sub>
  (Section 22.4); 3*N* − 6 and normal modes (Section 22.5); the two-level population excess of
  nuclear spins (Section 24.1).

**Promises made to Part V, and where they are kept:**

| Made in | Promise | Kept by |
| --- | --- | --- |
| 4.1 | "Chapter 25 develops the formula [*S* = *k*<sub>B</sub> ln *W*] in full" | 25.1 (*W* of the dominant configuration, Stirling) and 26.2 (*S* from *Q*) |
| 4.1 | "The statistical treatment shows that the dependence is exactly 1/*T*" | 25.1 (the exponent Δ*ε*/*k*<sub>B</sub>*T* follows from d*S* = heat/*T*, Eq. 4.8, so *β* = 1/*k*<sub>B</sub>*T* needs no separate identification) |
| 4.2 | The low entropies of vaporization of H<sub>2</sub> and He are "a special case that the statistical treatment of Chapter 25 explains" | 25.3 (few translational states per molecule in a cold light vapor), with the numbers in a 26.2 practice item; the wording can stay |
| 4.4 | "The entropy of the gas computed from molecular properties (Chapter 26) exceeded the calorimetric entropy" | 26.2 |
| 1.2 | The Maxwell–Boltzmann distribution "stated here without derivation" (not a forward promise) | 25.3, a challenge |
| 2.3, 2.4 | Vibrations "take up energy only once the temperature is high enough"; CO<sub>2</sub>'s low heat-capacity ratio (not forward promises) | 25.4 |
| 11.1 | The Eyring equation, "which this section states without derivation" | 27.1 |

No promise needs rewording.

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 25 | Partition functions | 4 | 17 | 3 | 20 |
| 26 | Thermodynamics from molecular properties | 3 | 13 | 3 | 16 |
| 27 | Transition-state theory | 2 | 9 | 3 | 12 |
| | **Part V** | **9** | **39** | **9** | **48** |

---

## Chapter 25 Partition functions (20 pages)

*Why it matters (idea):* at room temperature almost every N<sub>2</sub> molecule in the air is in
its lowest vibrational level but spread over many rotational levels; one formula, the
Boltzmann distribution, predicts these populations and with them the heat capacity of air.
(Ratios and counts from the section scripts; N<sub>2</sub> rather than CO, whose three ladders
Section 22.1 already compared.)

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 25.1 | The Boltzmann distribution | 4 | Configurations of molecules over levels at fixed number and energy; the weight *W* = *N*!/∏*N*<sub>*i*</sub>! (the count of Section 4.1 generalized from two boxes to many levels); why one configuration dominates when *N* is large (the reason populations are sharp); the Boltzmann distribution from the ratio of two populations (Derivation, skippable): a molecule moves from level *j* to level *i* while a large surroundings at temperature *T* gives up the energy difference, the surroundings' count of microstates changes by the factor exp(−Δ*ε*/*k*<sub>B</sub>*T*) (from *S* = *k*<sub>B</sub> ln *W*, Section 4.1, and d*S* = heat/*T*, Eq. 4.8), so *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>) exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*), which keeps the promise of Section 4.1 that the dependence is exactly 1/*T* (*β* = 1/*k*<sub>B</sub>*T* needs no separate identification); the Boltzmann factor of Section 11.1 recovered | Factorials and Stirling's approximation (Section 7.2 recalled); the exponential and the logarithm as inverse functions (a ratio of counts from an entropy difference) |
| 25.2 | The molecular partition function | 4 | Definition of *q* as the normalizing sum; *q* as the effective number of accessible states; degeneracies *g*<sub>*i*</sub>; the limits *T* → 0 and *T* → ∞; the zero of energy; a two-level system with degeneracies (a halogen atom's fine-structure doublet; levels and *J* from Section 18.4); electronic partition functions and degenerate ground states (O<sub>2</sub>'s triplet, Section 19.3); the uniform ladder as the vibrational partition function, *Θ*<sub>V</sub>, and why N<sub>2</sub> sits in *v* = 0 while I<sub>2</sub> does not (the sum is that of Section 13.2, now given a name); polyatomic molecules as a product over normal modes (Section 22.5) | The sum of a geometric series; e<sup>−*x*</sup> for large and small *x* (Eq. 0.9) |
| 25.3 | Translation and rotation | 4 | Factorizing *q* into translational, rotational, vibrational and electronic parts; the translational partition function from the levels of Section 15.1 and the thermal wavelength *Λ*; *q*<sub>T</sub>/*N* as the number of states per molecule, and why it is small for a cold light vapor (He and H<sub>2</sub> at their boiling points, keeping the promise of Section 4.2); the rotational partition function, its high-temperature form and *Θ*<sub>R</sub>; normalized rotational populations (the unnormalized ratio and *J*<sub>max</sub> are cited from Section 22.2); the symmetry number as the count of rotations of the point group (Section 21.1); ortho- and para-hydrogen from the spin counts of Section 18.3 and the spin statistics of Section 22.4, their equilibrium ratio against temperature and their slow conversion | Replacing a sum by an integral; the Gaussian integral |
| 25.4 | Mean energy and heat capacity | 5 | The mean energy ⟨*ε*⟩ = −d ln *q*/d*β*; 3/2 *k*<sub>B</sub>*T* of Section 1.2 and the oscillator energy of Eq. 13.9 recovered in one line each; equipartition as the high-temperature limit; *C*<sub>*V*,m</sub> from d⟨*ε*⟩/d*T*; why vibrations add little to the heat capacity of N<sub>2</sub> at room temperature and much to that of CO<sub>2</sub> (Sections 2.3 and 2.4); the heat capacity of a diatomic gas from a few kelvin to thousands, compared with tabulated data; the vibrational term as Einstein's function of Section 13.3 for one oscillator; the two-level (Schottky) peak; the heat capacity of hydrogen and the ortho–para puzzle | Derivative of the logarithm of a function; changing the variable from *β* to *T* (chain rule) |

## Chapter 26 Thermodynamics from molecular properties (16 pages)

*Why it matters (idea):* the entropy of a gas and the equilibrium constant of a reaction,
measured in Part I by calorimetry, can be computed from a molecule's mass, bond length and
vibrational frequency; for simple gases the two routes agree within the experimental error, and
where they disagree, as for CO, the difference is the residual entropy of Section 4.4.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 26.1 | The canonical ensemble | 4 | Ensembles in words; the canonical ensemble and its partition function *Q*; *U* = −∂ln *Q*/∂*β*; why the energy of a macroscopic sample is sharp (relative fluctuations falling as *N*<sup>−1/2</sup>); *Q* = *q*<sup>*N*</sup> for distinguishable and *q*<sup>*N*</sup>/*N*! for indistinguishable independent molecules (indistinguishability from Section 18.3); interacting molecules in principle: the second virial coefficient from the intermolecular potential (Section 1.3), one paragraph and a challenge | Stirling's approximation (again, briefly); the logarithm of a power; a partial derivative with the volume held fixed |
| 26.2 | Statistical entropy | 4 | Entropy from *Q*; the Sackur–Tetrode equation and the standard molar entropies of the noble gases; rotational and vibrational contributions and the entropy of N<sub>2</sub> against tabulated values; statistical and calorimetric entropies compared, and the residual entropies of CO and ice (Section 4.4) as their difference; the entropy of mixing (Section 7.2) seen as a count; the Trouton exceptions of Section 4.2 in numbers. *U* and *C*<sub>*V*</sub> are cited from Section 25.4, not derived again | Logarithms of products and powers; derivatives of ln *T*<sup>*n*</sup> with respect to temperature |
| 26.3 | Equilibrium constants from partition functions | 5 | *A* = −*k*<sub>B</sub>*T* ln *Q*; pressure, enthalpy and Gibbs energy from *Q*; the standard molar Gibbs energy from *q* (Section 5.3's *G*<sub>m</sub>° now computed) checked against tables; *K* from standard molar partition functions and the difference in ground-state energies, Δ*E*<sub>0</sub> from *D*<sub>0</sub> (Section 19.1); worked cases: the dissociation of I<sub>2</sub> and the isotope exchange H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD (symmetry numbers and zero-point energies); why *K* changes with *T* as the van 't Hoff equation (Section 8.2) says | Exponentials of energy differences; ratios of partition functions |

## Chapter 27 Transition-state theory (12 pages)

*Why it matters (idea):* replacing hydrogen by deuterium in a C–H bond can slow a reaction
several-fold without changing the electronic structure at all; only a theory that counts the
quantum states of the activated complex explains it.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 27.1 | Rate constants from partition functions | 5 | The activated complex of Section 11.1 in quasi-equilibrium with the reactants; *K*<sup>‡</sup> from partition functions (Section 26.3); motion along the reaction coordinate as a very loose vibration or a translation over the top, giving the factor *k*<sub>B</sub>*T*/*h*; derivation of *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>; the transmission coefficient; two atoms: collision theory (Eq. 11.3) recovered; the steric factor as a ratio of partition functions, estimated by counting and compared with Table 11.1; the thermodynamic form, Eq. 11.5, now derived | The limit of a vibrational partition function for a very low frequency |
| 27.2 | Entropy of activation and isotope effects | 4 | Δ<sup>‡</sup>*S* read as a ratio of state counts; bimolecular reactions: the standard concentration in Δ<sup>‡</sup>*G*° and *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* in the gas (the unimolecular case of Section 11.1 cited); primary kinetic isotope effects from zero-point energies and their upper limit at room temperature; secondary effects in a sentence; tunneling (Section 15.2) as a transmission coefficient above 1; where transition-state theory fails (recrossing, κ below 1, nonequilibrium reactant populations); the temperature dependence of an isotope effect compared with a measured case | Ratio of two exponentials; d ln *k*/d*T* applied to the Eyring equation |

---

## Title check

Checked on 2026-11-11 against Atkins (12th ed.), Engel & Reid (4th ed.; quantum sections from
the 2nd ed.), McQuarrie & Simon and Levine (6th ed.); sources, method and the limits of the
check are recorded once, in the Title check section of `outline/part2_kinetics.md`. Numbers in the
first column are those of the renumbering of 2026-11-13. Draft 0.2's titles were checked on
2026-11-15 against the same contents pages.

**Draft 0.2 (2026-11-15), under the revised rule 4** (rename only borrowed wording; standard
names of the field stay, alone or combined, even when a commercial heading uses them):

| No. | Draft 0.1 title | Draft 0.2 title | Note |
| --- | --- | --- | --- |
| 25 | From energy levels to populations | Partition functions | Standard name. McQuarrie & Simon 18 reads "Partition Functions and Ideal Gases". The plan doc's "The Boltzmann distribution and partition functions" is one word from McQuarrie & Simon 17, "The Boltzmann Factor and Partition Functions", so it stays renamed |
| 25.1 | Counting arrangements: why one distribution wins | The Boltzmann distribution | Standard name; word for word Atkins 13A and Engel & Reid 13 |
| 25.2 | What the partition function counts | The molecular partition function | Standard name; Atkins 13B reads "Molecular partition functions". Scope changed (vibrational and electronic parts moved here) |
| 25.3 | Counting translational and rotational states | Translation and rotation | Standard names, shortened; Atkins 13B.2 has "The translational contribution" and "The rotational contribution" |
| 25.4 | Vibration, electronic states and the mean energy | Mean energy and heat capacity | Scope changed; Atkins 13D.2 reads "The mean energy of a system", Engel & Reid 15.3 "Heat Capacity" |
| 26 | Thermodynamics from molecular properties | (kept) | "Statistical thermodynamics" (Engel & Reid 15, Atkins Focus 13) would duplicate the part title, Statistical mechanics |
| 26.1 | Systems of many molecules | The canonical ensemble | Standard name; word for word Atkins 13D, Engel & Reid 14.1 and Levine 22.2 |
| 26.2 | Entropy and heat capacity computed from molecular states | Statistical entropy | Shortened; heat capacity now owned by 25.4; no commercial title found |
| 26.3 | Equilibrium constants computed from molecular data | Equilibrium constants from partition functions | Standard names, parallel to 27.1; McQuarrie & Simon 24-8 is a sentence ("We Can Calculate Equilibrium Constants in Terms of Partition Functions") |
| 27 | Reaction rates revisited: the activated complex | Transition-state theory | Standard name; word for word Atkins 18C. The plan doc's "Reaction rates revisited: transition-state theory" shortened |
| 27.2 | Enthalpy and entropy of activation, and isotope effects | Entropy of activation and isotope effects | Shortened; the enthalpy of activation is Section 11.1's. Atkins 18C.2(a) "Activation parameters" and 18C.3 "The kinetic isotope effect" are not joined |

Kept: 27.1 "Rate constants from partition functions".

**Draft 0.1 renamings (2026-11-11), kept for the record:**

| No. | Draft title | Closest title found | New title (draft 0.1) |
| --- | --- | --- | --- |
| 25 | The Boltzmann distribution and partition functions (plan doc) | "The Boltzmann Factor and Partition Functions" (McQuarrie & Simon 17); "The Boltzmann Distribution" (Engel & Reid 13; Atkins 13A) | From energy levels to populations |
| 25.1 | Configurations, weights and the most probable distribution | "Configurations and weights" and "The most probable distribution" (Atkins 13A) | Counting arrangements: why one distribution wins |
| 25.2 | The molecular partition function | "Molecular partition functions" (Atkins 13B) | What the partition function counts |
| 25.3 | Translational and rotational contributions | "The translational contribution", "The rotational contribution" (Atkins 13B) | Counting translational and rotational states |
| 25.4 | Vibrational and electronic contributions and the mean energy | the same pattern in Atkins 13B; "The mean energy of a system" (Atkins 13D.2) | Vibration, electronic states and the mean energy |
| 26 | Thermodynamic functions and equilibrium constants (plan doc) | "Ideal-Gas Thermodynamic Properties and Equilibrium Constants" (Levine) | Thermodynamics from molecular properties |
| 26.1 | Ensembles and the canonical partition function | "The canonical ensemble" (Atkins 13D; Engel & Reid 14.1; Levine 22.2); "Ensemble and Molecular Partition Functions" (Engel & Reid 14) | Systems of many molecules |
| 26.2 | Internal energy, entropy and heat capacity | "The internal energy and the entropy" (Atkins 13E) | Entropy and heat capacity computed from molecular states |
| 26.3 | Gibbs energy and equilibrium constants | "Equilibrium constants" (Atkins 13F.2) | Equilibrium constants computed from molecular data |
| 27 | Reaction rates revisited: transition-state theory (plan doc) | "Transition-state theory" (Atkins 18C) | Reaction rates revisited: the activated complex |
| 27.1 | The Eyring equation from partition functions | "The Eyring equation" (Atkins 18C.1) | Rate constants from partition functions |
| 27.2 | Activation parameters and isotope effects | "Activation parameters" (Atkins 18C.2); "The kinetic isotope effect" (18C.3) | Enthalpy and entropy of activation, and isotope effects |

## Decisions (2026-11-15)

1. **Titles:** the draft 0.2 titles are approved as listed.
2. **Vibration and electronic states in Section 25.2:** approved (change 3 above).
3. **Lagrange multipliers: dropped (decided).** Section 25.1 derives the Boltzmann distribution from the
   ratio of two populations, with the surroundings' count of microstates; no Lagrange multipliers anywhere in Part V.
   **Reversed by D8 (OS, 2026-11-21):** Section 25.1 now has an optional Derivation box that finds the most probable
   configuration with Lagrange multipliers (*α* and *β*, `spec/notation.md` §7); the reservoir route stays the main
   line, and a challenge part repeats the result with the multipliers.
4. **Ortho- and para-hydrogen:** kept as in draft 0.2 (about a page in Section 25.3, the heat-capacity figure in 25.4).
5. **Heat capacities of solids:** as recommended (one paragraph in Section 25.4; Debye's model stays out).
6. **Real gases and liquids:** as recommended (one paragraph and a challenge in Section 26.1; no section).
7. **Kinetic salt effect: dropped** from Section 27.2; its half page goes to isotope effects and where transition-state
   theory fails. Subsection, practice items, Eq. 7.28 citation, owned terms and registry rows are removed.
8. **Symbols:** the proposals are approved as listed (thermal wavelength *Λ*; symmetry number *σ*; populations
   *N*<sub>*i*</sub>; levels *ε*<sub>*i*</sub> and ⟨*ε*⟩; *K*<sup>‡</sup> and Δ<sup>‡</sup>*G*°; *κ*; Δ*E*<sub>0</sub>;
   *β* = 1/*k*<sub>B</sub>*T*) as scoped reuse, never two meanings in one section. Capital Greek letters used as quantum
   numbers or term labels print upright (the TeX default); local symbols defined inside a single Challenge are fine.
9. **Registry values not yet held:** as listed at the end of `outline/part5_sections.md`; the registry agents can
   collect them before the packets.
