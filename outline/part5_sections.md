# Part V Statistical mechanics: section structure (draft 0.1)

Draft 0.1, 2026-11-15, for the editor-in-chief's review, built on the chapter outline
`outline/part5_statmech.md` (draft 0.2). For each section: the key idea, the entry (how the first
paragraph hooks the reader), the storyline in one paragraph, the subsections in order (one step of
the storyline each, with a first sentence or an aim; titles are working titles in the book's plain
style), the worked example and its Your turn, the other boxes, the figures and tables, the practice
items and challenges in outline, what the section cites, what it owns (so that parallel writers do
not overlap), and the registry values it needs. Numbers are only named, never given: they come from
the section scripts and the registry.

The editor-in-chief's decisions of 2026-11-15 are applied: no Lagrange multipliers (Section 25.1) and the kinetic
salt effect dropped (Section 27.2).

Registry marks: **(E)** the entry exists in `book/registry/data.json` (checked 2026-11-15; key in
brackets), **(N)** a new entry the registry agents must find and source. Constants (*k*<sub>B</sub>,
*h*, *c*, *N*<sub>A</sub>, *m*<sub>u</sub>) and the standard pressure exist and are not repeated
below.

Box rules (`spec/formatting.md` §5): at most about four per section, never two of a kind back to back,
at least one Worked example where a quantitative relation is introduced, about one A look back per
chapter. Entries vary within a chapter (puzzle, striking number, historical episode, result first).
Practice: 4–8 items and 1–3 challenges per section (`spec/style_guide.md` §13), contexts varied
across biology, the atmosphere, materials, energy and the laboratory; every answer from the script.

**Symbols used here** follow the proposals in decision 8 of `outline/part5_statmech.md`:
*N*<sub>*i*</sub> populations, *ε*<sub>*i*</sub> molecular levels, *g*<sub>*i*</sub> degeneracies,
*q* and *Q*, *β*, *Λ*, *σ* (symmetry number), *Θ*<sub>R</sub> and *Θ*<sub>V</sub>, *K*<sup>‡</sup>,
*κ*. Heat is written in words in every Part V section.

---

## Chapter 25 Partition functions

**Storyline of the chapter.** Among all the ways that molecules can share a fixed energy, one
distribution, exponential in the energy, has overwhelmingly the most arrangements (25.1); its
normalizing sum, the partition function, counts how many states a molecule can reach at a given
temperature, and for widely spaced levels (electronic states, vibrations) it is a short sum
(25.2); for closely spaced levels (translation, rotation) the sum becomes an integral, and the
symmetry of the molecule and the spins of its nuclei decide which rotational states exist (25.3);
the derivative of ln *q* gives the mean energy and with it the heat capacity of a gas at every
temperature, the payoff that connects the levels of Parts III and IV to the measurements of
Part I (25.4).

**Opener, Before you start:** *S* = *k*<sub>B</sub> ln *W* and microstates (Section 4.1); Stirling's
approximation (Section 7.2); the Boltzmann factor (Section 11.1); the mean energy of an oscillator
(Section 13.2); particle in a box (Section 15.1); harmonic oscillator and zero-point energy
(Section 15.3); rigid rotor (Section 16.3); spin functions of two particles (Section 18.3); term
symbols (Section 18.4); point groups (Section 21.1); level populations (Sections 22.1 and 22.2);
nuclear spin statistics (Section 22.4); normal modes (Section 22.5).

### 25.1 The Boltzmann distribution (4 pages)

- **Key idea:** Of all the ways that many molecules can share a fixed energy, the configuration with
  populations falling exponentially with energy has by far the most microstates, and the ratio of two
  populations is exp(−Δ*ε*/*k*<sub>B</sub>*T*), the factor of Section 11.1.
- **Entry (puzzle):** Sections 11.1 and 22.1 used the Boltzmann factor as a rule; why should
  populations fall exponentially with energy rather than in any other way, and why does the same
  factor hold for molecules, atoms and nuclear spins alike?
- **Storyline.** Section 4.1 counted the ways to place molecules in two halves of a box; here the
  boxes become energy levels and the count acquires a constraint, a fixed total energy. A small
  example, enumerated by the script, shows that the configurations that share the energy are far
  from equally weighted and that the heaviest has populations close to an exponential. For large
  *N* that configuration dominates so completely that it is the equilibrium state, which is why populations
  are sharp. The shape of the populations then follows without calculus of constraints: a molecule moves from
  level *j* to level *i* while a large surroundings at temperature *T* gives up the energy difference Δ*ε*. The
  surroundings' count of microstates changes by the factor exp(−Δ*ε*/*k*<sub>B</sub>*T*), from
  *S* = *k*<sub>B</sub> ln *W* (Section 4.1) and d*S* = heat/*T* for a reversible exchange (Eq. 4.8), so the
  populations obey *N*<sub>*i*</sub>/*N*<sub>*j*</sub> = (*g*<sub>*i*</sub>/*g*<sub>*j*</sub>)
  exp(−(*ε*<sub>*i*</sub> − *ε*<sub>*j*</sub>)/*k*<sub>B</sub>*T*). This route keeps the promise of Section 4.1
  that the dependence is exactly 1/*T*: the 1/*T* of Eq. 4.8 is the 1/*T* of the exponent, and *β* =
  1/*k*<sub>B</sub>*T* is simply a name for it, with no separate identification step. The Boltzmann factor of
  Section 11.1 is this ratio.
- **Subsections:**
  1. *Molecules on a ladder of levels.* "A configuration says how many molecules occupy each level,
     and many microstates belong to each configuration." (Configurations, the weight
     *W* = *N*!/∏*N*<sub>*i*</sub>!, the count of Section 4.1 generalized.)
  2. *One configuration outweighs the rest.* Aim: the enumerated example (Figure 1), then the
     growth of the dominance with *N* in words, with the factorial handled by Stirling's
     approximation (Math note, Section 7.2 recalled).
  3. *Populations from a ratio.* "A molecule that moves up from level *j* to level *i* takes the energy
     difference from the surroundings, and the surroundings' count of microstates falls by the factor
     exp(−Δ*ε*/*k*<sub>B</sub>*T*)." (Derivation box; Math note: the exponential and the logarithm as inverse
     functions, so that a ratio of counts follows from an entropy difference.)
  4. *Where the 1/T comes from.* Aim: the entropy change of the surroundings is −Δ*ε*/*T* (Eq. 4.8), so with
     *S* = *k*<sub>B</sub> ln *W* the count changes by exp(−Δ*ε*/*k*<sub>B</sub>*T*); *β* = 1/*k*<sub>B</sub>*T* is
     only a shorthand. The check against 3/2 *k*<sub>B</sub>*T* of Section 1.2 is left to Section 25.4.
  5. *Ratios of many populations.* Aim: the Boltzmann factor of Section 11.1, with degeneracies as in Eq. 22.1,
     recovered for any pair of levels and so for all; the normalizing sum is named here and defined in
     Section 25.2.
- **Worked example:** the most probable configuration of a small system (a few molecules sharing a
  few quanta on an evenly spaced ladder): list the configurations, their weights and probabilities,
  and compare the heaviest with the exponential. *Your turn:* the same molecules with one more
  quantum.
- **Boxes:** Derivation: the ratio of two populations from the surroundings' count of microstates; Worked example (above);
  Common misconception: "It is tempting to think of temperature as a property of each molecule";
  *β* belongs to the distribution, and a single molecule has an energy, not a temperature; A look
  back (for the chapter): Boltzmann's counting of 1877 and the formula later cut on his tombstone
  (text only unless an image under PD or CC BY is found).
- **Figures and tables:** Figure 1, the weights of all configurations of the worked example as bars,
  the heaviest marked (computed; message: one configuration outweighs the rest); Figure 2, the
  peak of *W* narrowing as *N* grows, in the relative populations (computed; message: for
  macroscopic *N* only the most probable configuration matters). Not a copy of Figure 4.2, which
  shows positions in a box, not energies.
- **Practice:** P1 (Math skill) Stirling against the exact ln *N*! for growing *N*; P2 weights of two
  named configurations of a small system; P3 the population ratio of two levels at two temperatures
  from *β*; P4 which configuration of a small system is most probable at a given energy; P5 the
  temperature at which a stated ratio of two populations holds (a laboratory thermometer context);
  P6 the meaning of a negative *β* for the inverted populations of a laser (Section 23.3), in words.
  **Challenges:** C1 apply the ratio argument to a level of degeneracy 3 and to a shift of the zero of energy, and show
  that the normalized populations do not change; C2 show for the enumerated system that the relative width of the weight
  distribution falls as *N* grows (script data).
- **Cites:** Sections 4.1 (*W*, *S* = *k*<sub>B</sub> ln *W*, equal probability), 4.2 (Eq. 4.8), 7.2 (Stirling),
  11.1 (Boltzmann factor), 22.1 (Eq. 22.1 with degeneracies), 23.3 (inversion), 1.2.
- **Owns:** configurations and weights over energy levels; the ratio argument for the
  Boltzmann distribution; *β* as the name of 1/*k*<sub>B</sub>*T*; the term *Boltzmann distribution*, *configuration*, *weight*,
  *most probable configuration*.
- **Registry:** constants only (E). History: Boltzmann 1877 paper and the tombstone formula (N).

### 25.2 The molecular partition function (4 pages)

- **Key idea:** The partition function *q*, the sum of the Boltzmann factors of a molecule's states,
  is the number of states the molecule can effectively reach at a given temperature; for widely
  spaced levels it is a short sum that grows from the ground degeneracy toward the number of states.
- **Entry (striking number):** at room temperature an iodine molecule spreads over a few
  vibrational levels while a nitrogen molecule sits almost entirely in its lowest one; one number
  per molecule, computed here, says how many vibrational states each one uses (values from the
  script).
- **Storyline.** The normalizing sum of Section 25.1 is the partition function. It is read as the
  effective number of states, and its two limits make the reading concrete: at low temperature only
  the ground level counts and *q* is its degeneracy; at high temperature every state counts. The
  zero of energy is put at the lowest state, so *q* is a pure count. A two-level system with
  degeneracies, a halogen atom with its fine-structure doublet (levels and their *J* from Section
  18.4), shows the whole idea in one line and is also the electronic partition function that
  Section 26.3 needs. Electronic partition functions of molecules are nearly always the ground
  degeneracy (O<sub>2</sub>'s triplet, Section 19.3). The evenly spaced ladder is the harmonic
  oscillator; its sum is the geometric series that Section 13.2 used for the oscillator's mean
  energy, here given its name, *q*<sub>V</sub>, and the vibrational temperature *Θ*<sub>V</sub>.
  N<sub>2</sub> and I<sub>2</sub> stand at the two ends. A polyatomic molecule has one factor per
  normal mode (Section 22.5).
- **Subsections:**
  1. *The sum that normalizes the populations.* "The fraction of molecules in state *i* is its
     Boltzmann factor divided by the sum over all states, and that sum is the partition function."
     (Definition over states and over levels with *g*<sub>*i*</sub>.)
  2. *How many states are within reach.* Aim: the two limits, *q* → *g*<sub>0</sub> as *T* → 0 and
     *q* → the number of states as *T* → ∞; the zero of energy at the ground state; Math note:
     e<sup>−*x*</sup> for large and small *x* (Eq. 0.9).
  3. *Two levels.* Aim: the halogen atom's ground and excited fine-structure levels, their
     degeneracies from *J*, the fraction in the upper level against temperature (Figure 1).
  4. *Electronic states.* Aim: why *q*<sub>E</sub> is almost always the ground degeneracy; the
     triplet of O<sub>2</sub> and its first excited singlet (registry) as the test.
  5. *An evenly spaced ladder: vibration.* "The levels of a harmonic oscillator, counted from
     *v* = 0, form a ladder with equal steps, and its partition function is a geometric series."
     (Math note: the sum of a geometric series; Section 13.2 recalled; *Θ*<sub>V</sub>; the
     zero-point energy kept out of *q* and returned in Section 26.3; a product over normal modes.)
- **Worked example:** the electronic partition function of the halogen atom and the fraction of atoms
  in its upper level at room temperature and at a flame temperature. *Your turn:* the fraction of
  O<sub>2</sub> molecules in the first excited singlet state at a stated high temperature.
- **Boxes:** Quick example: *q*<sub>V</sub> of N<sub>2</sub> and I<sub>2</sub> at room temperature from
  *Θ*<sub>V</sub>; Worked example (above); Common misconception: "Some students expect the
  partition function to count all the states a molecule has"; it counts only those within reach
  of *k*<sub>B</sub>*T*, and it changes with temperature.
- **Figures and tables:** Figure 1, *q* of the two-level atom and the fraction in its upper level
  against temperature (computed; message: *q* climbs from the ground degeneracy toward the total
  number of states); Figure 2, populations of the vibrational ladder of N<sub>2</sub> and I<sub>2</sub>
  at room temperature as bars (computed; message: a low frequency spreads molecules over many
  levels); Table 1, *Θ*<sub>V</sub> and *q*<sub>V</sub> at room temperature for several diatomic
  molecules (computed from registry constants).
- **Practice:** P1 *q*<sub>E</sub> of an atom from its ground term (Section 18.4); P2 the fraction of
  Cl<sub>2</sub> molecules in *v* = 1 in a chlorination reactor; P3 (Math skill) the geometric sum
  for a ladder of five levels and for an infinite ladder; P4 *Θ*<sub>V</sub> from a wavenumber and
  the temperature at which a stated fraction leaves *v* = 0; P5 *q*<sub>V</sub> of CO<sub>2</sub> as a
  product over its four modes (registry wavenumbers); P6 the effect of moving the zero of energy to
  the bottom of the well on *q* and on the populations. **Challenges:** C1 the two-level *q* and
  populations of nuclear spins in a magnet compared with the excess of Section 24.1 (written in
  words for the spin states, which meet *β*); C2 the temperature of a gas in a flame from the
  measured ratio of the two fine-structure populations.
- **Cites:** Sections 25.1, 13.2 (Eq. 13.9 and the geometric series of `chl-ch13-pho-mean`), 15.3, 18.4, 19.3, 22.5,
  24.1, 0.3 (Eq. 0.9).
- **Owns:** the definition of *q* and its reading as the effective number of states; the zero of
  energy; electronic and vibrational partition functions; *Θ*<sub>V</sub>; the two-level system.
  Section 25.4 owns the mean energy and heat capacity of these same systems.
- **Registry:** diatomic constants of N<sub>2</sub>, I<sub>2</sub>, Cl<sub>2</sub>, HCl, CO, F<sub>2</sub>,
  HF (E: `diatomic_constants_X_huber_herzberg`); O<sub>2</sub> electronic states (E:
  `electronic_states_huber_herzberg`); CO<sub>2</sub> vibrational wavenumbers (E:
  `vibrational_frequencies_cccbdb`); the fine-structure levels of Cl and I atoms (N: NIST ASD energy
  levels, ground and first excited level with *J*); a flame temperature (N, `materials`).

### 25.3 Translation and rotation (4 pages)

- **Key idea:** Translational and rotational levels lie so close together that their sums become
  integrals; a molecule in an ordinary gas reaches an enormous number of translational states, a cold light
  atom only a few, and symmetry and nuclear spin decide which rotational states exist.
- **Entry (result first):** a nitrogen molecule in a liter of room air can reach a number of
  translational states so large that the chance of two molecules sharing one is negligible, while a
  helium atom at its boiling point has only a few to choose from (ratios from the script); this
  is the reason Section 4.2 found helium and hydrogen far below Trouton's rule.
- **Storyline.** A molecule's energy is a sum of translational, rotational, vibrational and
  electronic parts, so *q* is a product. The translational part uses the box levels of Section 15.1;
  the steps are so small that the sum becomes a Gaussian integral, and the result is the volume
  divided by the cube of a thermal wavelength *Λ*. *q*<sub>T</sub>/*N* is the number of states per
  molecule; it is enormous for an ordinary gas and small for helium and hydrogen at their boiling
  points, which keeps the promise of Section 4.2 (the entropy numbers follow in Section 26.2). The
  rotational part uses the rotor levels of Section 16.3; at ordinary temperatures it too becomes an
  integral, giving *T*/*σΘ*<sub>R</sub>. Normalizing the rotational populations of Section 22.2 by
  *q*<sub>R</sub> gives fractions. The symmetry number *σ* counts the rotations of the point group
  (Section 21.1), and for H<sub>2</sub> its origin is visible: the two protons' spins (counted as in
  Section 18.3, with the exchange argument of Section 22.4) allow only even *J* with one spin state
  and only odd *J* with the other three, which makes ortho- and para-hydrogen two different gases
  whose ratio changes with temperature but converts only slowly without a catalyst.
- **Subsections:**
  1. *A product of four factors.* "When a molecule's energy is a sum of independent parts, its
     partition function is the product of one factor per part."
  2. *Translation: the thermal wavelength.* Aim: from the box levels of Section 15.1 to
     *q*<sub>T</sub> = *V*/*Λ*<sup>3</sup> (Math notes: replacing a sum by an integral; the Gaussian
     integral); *Λ* as the quantum size of a molecule.
  3. *How many states per molecule.* Aim: *q*<sub>T</sub>/*N* for air and for helium and hydrogen at
     their boiling points; the link to Trouton's exceptions (Section 4.2).
  4. *Rotation.* Aim: *q*<sub>R</sub> as a sum, its high-temperature form, *Θ*<sub>R</sub>; fractions in
     each level (Section 22.2's populations normalized; *J*<sub>max</sub> cited, not derived).
  5. *Symmetry numbers.* Aim: why a homonuclear molecule has half the rotational states; *σ* as the
     number of proper rotations of the point group (H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub> from
     Section 21.1); the nonlinear rotor stated with its three moments.
  6. *Two kinds of hydrogen.* Aim: ortho and para from spin and exchange; the equilibrium fraction of
     para-hydrogen against temperature (Figure 2); slow conversion and its catalysts.
- **Worked example:** *q*<sub>T</sub> and *q*<sub>R</sub> of N<sub>2</sub> in room air, and the number of
  translational states per molecule. *Your turn:* the same for HCl, whose *Θ*<sub>R</sub> is larger.
- **Boxes:** Worked example (above); Quick example: *q*<sub>T</sub>/*N* of helium at its normal boiling
  point; Common misconception: "Some students read the symmetry number as a correction for counting
  the same molecule twice"; it removes rotational states that the spins of identical nuclei forbid;
  In practice: ortho–para conversion in liquid-hydrogen storage, where the heat released by
  conversion boils off stored liquid unless a catalyst converts the gas before it is liquefied
  (numbers from the script, source in the registry).
- **Figures and tables:** Figure 1, *q*<sub>R</sub> of N<sub>2</sub> as the exact sum and as the
  high-temperature form against temperature (computed; message: the integral is accurate once *T*
  is several times *Θ*<sub>R</sub>); Figure 2, the equilibrium fraction of para-hydrogen against
  temperature (computed from the H<sub>2</sub> constants; message: cold hydrogen is mostly para, warm
  hydrogen settles at the spin-count ratio); Table 1, *Θ*<sub>R</sub>, *σ* and *q*<sub>R</sub> at room
  temperature for several molecules (computed).
- **Practice:** P1 *Λ* for an electron, a helium atom and a protein at body temperature (scale of
  quantum effects); P2 *q*<sub>T</sub>/*N* for argon in a light bulb; P3 the symmetry numbers of
  NH<sub>3</sub>, C<sub>6</sub>H<sub>6</sub>, CO<sub>2</sub> and CH<sub>4</sub> from their point groups; P4 the
  fraction of N<sub>2</sub> molecules in one named *J* level of room air; P5 *q*<sub>R</sub> of
  H<sub>2</sub>O from its rotational constants; P6 the equilibrium ortho fraction of hydrogen at the
  boiling point of liquid nitrogen. **Challenges:** C1 derive the Maxwell–Boltzmann distribution of
  Section 1.2 from the translational Boltzmann distribution (one direction first, then the sphere of
  directions); C2 the ortho:para ratio of D<sub>2</sub> (nuclear spin 1) at high temperature, and why
  it differs from that of H<sub>2</sub>.
- **Cites:** Sections 1.2, 4.2, 15.1, 16.3, 18.3, 21.1, 22.2 (`eq-ch22-rot-pop`, `eq-ch22-rot-jmax`, *J*<sub>max</sub>,
  the misconception about *J* = 0, which is not repeated), 22.4 (nuclear spin statistics for
  N<sub>2</sub> and O<sub>2</sub>, not repeated), 12.2 (the Gaussian).
- **Owns:** factorization of *q*; *q*<sub>T</sub>, *Λ*; *q*<sub>R</sub>, *Θ*<sub>R</sub>, symmetry number;
  ortho- and para-hydrogen and their equilibrium; the derivation of the Maxwell–Boltzmann
  distribution (as a challenge). The heat capacity of hydrogen is owned by Section 25.4.
- **Registry:** H<sub>2</sub>, D<sub>2</sub>, N<sub>2</sub>, HCl constants (E); He, H<sub>2</sub> normal
  boiling points (E: `saturation_enthalpies`); molar masses (E for He, Ar, N<sub>2</sub>, H<sub>2</sub>);
  rotational constants of H<sub>2</sub>O (N; NH<sub>3</sub>, CH<sub>4</sub>, CO<sub>2</sub> are E:
  `rotational_constants_cccbdb`); nuclear spins of H-1 and H-2 (E: `spin_parity_nubase2020`);
  ortho–para conversion in liquid-hydrogen storage, with the conversion heat compared with the
  enthalpy of vaporization (N, `materials`).

### 25.4 Mean energy and heat capacity (5 pages)

- **Key idea:** The mean energy of a molecule is the slope −d ln *q*/d*β*, so each kind of motion adds
  its share to the heat capacity only once *k*<sub>B</sub>*T* reaches its level spacing, and
  equipartition is the high-temperature limit.
- **Entry (historical episode):** in the 1920s the measured heat capacity of hydrogen gas fell
  below every model as it was cooled, and the puzzle was solved only when Dennison treated ortho-
  and para-hydrogen as two gases that do not interconvert (registry history entry).
- **Storyline.** The derivative of ln *q* with respect to *β* is the mean energy. Applied to
  translation it returns 3/2 *k*<sub>B</sub>*T* of Section 1.2, a check on *β* = 1/*k*<sub>B</sub>*T*;
  applied to the vibrational ladder it returns Eq. 13.9 in one line. Every mode whose spacing is
  far below *k*<sub>B</sub>*T* contributes ½*k*<sub>B</sub>*T* per square term, which is
  equipartition. The heat capacity follows from the temperature derivative (chain rule from *β* to
  *T*). For N<sub>2</sub> the vibrational share at room temperature is small, which closes the
  account of Section 2.3, while CO<sub>2</sub>'s low bending mode contributes already, which explains
  its heat-capacity ratio in Table 2.2. Adding the four contributions gives *C*<sub>*V*,m</sub> of a
  diatomic gas from a few kelvin to thousands of kelvin (Figure 1), compared with tabulated values.
  The vibrational term is Einstein's function of Section 13.3 for one oscillator; a two-level
  system gives a peak instead of a step (Schottky). Hydrogen closes the section: its measured heat
  capacity follows the curve of a fixed ortho:para mixture, not that of equilibrium hydrogen.
- **Subsections:**
  1. *The mean energy from ln q.* "Weighting each energy by its population and adding gives a sum that
     equals minus the derivative of ln *q* with respect to *β*." (Math note: derivative of the
     logarithm of a function.)
  2. *Two checks.* Aim: translation gives 3/2 *k*<sub>B</sub>*T*; the ladder gives Eq. 13.9.
  3. *Equipartition and where it fails.* Aim: ½*k*<sub>B</sub>*T* per square term; rotation reaches
     it, vibration of stiff bonds does not.
  4. *Heat capacity, motion by motion.* Aim: *C*<sub>*V*,m</sub> as d⟨*ε*⟩/d*T* times *N*<sub>A</sub>
     (Math note: the chain rule from *β* to *T*); the diatomic curve; N<sub>2</sub> and CO<sub>2</sub>
     at room temperature; one paragraph on Einstein's solid as three oscillators per atom.
  5. *A peak instead of a step.* Aim: the two-level heat capacity of the atom of Section 25.2.
  6. *The heat capacity of hydrogen.* Aim: rotational heat capacity of para, ortho and a fixed
     mixture against measured data (Figure 2).
- **Worked example:** *C*<sub>*V*,m</sub> of N<sub>2</sub> at room temperature and at a high temperature,
  term by term, compared with the tabulated *C*<sub>*p*,m</sub> − *R*. *Your turn:* the vibrational
  contribution of CO<sub>2</sub>'s doubly degenerate bend at room temperature, and the heat-capacity
  ratio it implies (Table 2.2).
- **Boxes:** Worked example (above); Common misconception: "Some students expect each kind of motion
  to switch on at one temperature"; the contribution rises smoothly over a range near *Θ*;
  Quick example: the rotational contribution to *C*<sub>*V*,m</sub> of N<sub>2</sub> at room temperature
  is *R*, since *T* is far above *Θ*<sub>R</sub>; In practice: gas-phase heat-capacity tables
  (JANAF, NIST) are computed this way from spectroscopic constants rather than measured
  (registry source; the agreement for N<sub>2</sub> in a number).
- **Figures and tables:** Figure 1, *C*<sub>*V*,m</sub> of N<sub>2</sub> against temperature on a
  logarithmic axis, translation, rotation and vibration stacked, tabulated points overlaid
  (computed from the constants; message: each motion adds its share once *T* passes its
  characteristic temperature); Figure 2, the rotational heat capacity of hydrogen computed for
  equilibrium, para and the fixed high-temperature mixture, with measured points (message: hydrogen
  behaves as a mixture frozen at its room-temperature ratio).
- **Practice:** P1 ⟨*ε*⟩ of the two-level atom at two temperatures; P2 *C*<sub>*V*,m</sub> of argon,
  N<sub>2</sub> and CO<sub>2</sub> by equipartition and with vibration included (the atmosphere's heat
  capacity); P3 the temperature at which the vibrational share of N<sub>2</sub> reaches a stated
  fraction of *R*; P4 (Math skill) −d ln *q*/d*β* for *q* = *a*/*β*<sup>*n*</sup>; P5 the heat-capacity
  ratio of H<sub>2</sub>O vapor from its modes, compared with a tabulated value; P6 the Schottky peak
  temperature of a two-level system with a stated gap; P7 Einstein's function of Section 13.3 from the
  vibrational term (graphite or copper). **Challenges:** C1 *C*<sub>*V*,m</sub> of I<sub>2</sub> against
  temperature and why it reaches the classical value early; C2 the heat released when normal
  hydrogen relaxes to equilibrium at a low temperature, compared with its enthalpy of vaporization
  (links to the In practice of Section 25.3).
- **Cites:** Sections 1.2 (Eq. 1.11), 2.3, 2.4 (Table 2.2), 13.2 (Eq. 13.9, equipartition), 13.3
  (Eq. 13.19), 25.2, 25.3.
- **Owns:** ⟨*ε*⟩ = −d ln *q*/d*β*; equipartition as a limit; molecular heat capacities of gases,
  including hydrogen's anomaly and the Schottky peak; the term *equipartition theorem* (the term
  *equipartition of energy* is Section 13.2's).
- **Registry:** N<sub>2</sub> JANAF table (E: `janaf_table`, to about a thousand kelvin; extension to
  several thousand kelvin N); CO<sub>2</sub> and H<sub>2</sub>O heat capacities (E: `cp_shomate`,
  `janaf_table_gas`); measured heat capacities of normal and para hydrogen gas at low temperatures
  (N); history: Dennison's 1927 explanation of the heat capacity of hydrogen (N); the source of
  gas-phase thermodynamic tables computed from spectroscopic constants (N, may be the JANAF
  introduction already cited).

---

## Chapter 26 Thermodynamics from molecular properties

**Storyline of the chapter.** A whole sample has a partition function of its own; for independent
molecules it is built from *q*, with a factor *N*! because identical molecules cannot be told apart,
and its energy is sharp because the sample is large (26.1); the entropy follows from it, and for
simple gases the statistical value agrees with the calorimetric one of Chapter 4 except where a
crystal kept a residual entropy (26.2); the Helmholtz and Gibbs energies follow too, and with them
equilibrium constants computed from spectra alone (26.3).

**Opener, Before you start:** *U*, *S*, *A* and *G* (Sections 2.1, 4.1, 5.1); residual entropy
(Section 4.4); the standard molar Gibbs energy of a gas (Section 5.3); entropy of mixing
(Section 7.2); *K* and the van 't Hoff equation (Sections 8.1, 8.2); indistinguishable particles
(Section 18.3); *D*<sub>0</sub> (Section 19.1); the partition functions of Chapter 25.

### 26.1 The canonical ensemble (4 pages)

- **Key idea:** A sample at fixed temperature has a canonical partition function *Q*, from which its
  energy follows as from *q*; for independent identical molecules *Q* = *q*<sup>*N*</sup>/*N*!, because
  swapping two molecules does not make a new state.
- **Entry (puzzle):** Chapter 25 treated one molecule at a time, but a liquid's molecules interact
  and a sample's energy is shared; how does the counting extend to a whole sample, and why does a
  macroscopic sample at fixed temperature have one definite energy when its molecules do not?
- **Storyline.** An ensemble is a large imagined collection of copies of the sample, each in contact
  with the same heat bath; the Boltzmann distribution of Section 25.1, applied to the copies, gives
  the probability of each state of the whole sample and its partition function *Q*. The energy is
  −∂ln *Q*/∂*β*. Its spread about the mean falls as *N*<sup>−1/2</sup>, so for a mole it is far below
  any measurement, which is why thermodynamics can speak of *the* energy. For independent molecules
  *Q* factors into *q*'s; for distinguishable ones (atoms on lattice sites) it is *q*<sup>*N*</sup>, for
  identical molecules in a gas *q*<sup>*N*</sup>/*N*! (indistinguishability from Section 18.3, valid
  because *q*<sub>T</sub>/*N* is large, Section 25.3). Interactions enter *Q* through the potential
  energy; one paragraph shows how the second virial coefficient of Section 1.3 follows from the
  intermolecular potential.
- **Subsections:**
  1. *Copies of a sample.* "An ensemble is an imagined collection of copies of a system, each in the
     same macroscopic state and each free to be in any of its microstates."
  2. *The partition function of the sample.* Aim: *Q* and *U* = −∂ln *Q*/∂*β* at fixed *V* (Math note:
     a partial derivative with the volume held fixed, Section 2.5 recalled).
  3. *Why the energy is sharp.* Aim: relative fluctuations as *N*<sup>−1/2</sup>.
  4. *Independent molecules.* Aim: *Q* = *q*<sup>*N*</sup> and *Q* = *q*<sup>*N*</sup>/*N*!; the
     condition *q*<sub>T</sub>/*N* ≫ 1 (Math notes: logarithm of a power; Stirling again, briefly).
  5. *Molecules that interact.* Aim: the configuration integral in words and *B*(*T*) from the
     potential (Section 1.3); the well depth written in words.
- **Worked example:** how sharp is the energy of a mole of argon at room temperature: the relative
  fluctuation from *C*<sub>*V*</sub>. *Your turn:* the same for a nanoparticle of a stated number of
  atoms, where the spread becomes measurable.
- **Boxes:** Worked example (above); Common misconception: "It is tempting to think that the *N*! is a
  bookkeeping trick"; leaving it out gives an entropy that is not extensive and a mixing entropy for
  two samples of the same gas (Section 7.2), which experiment rules out; Derivation: *Q* = *q*<sup>*N*</sup>/*N*!
  for independent indistinguishable molecules (when occupancies are low).
- **Figures and tables:** Figure 1, the probability distribution of the sample's energy for growing
  *N* (computed; message: the peak narrows as *N*<sup>−1/2</sup>); Figure 2, *B*(*T*) of argon from the
  Lennard-Jones parameters against the measured values of Table 1.3 (computed; message: the
  potential predicts the virial coefficient), placed with the challenge if the page budget is tight.
- **Practice:** P1 ln *Q* for a mole of argon with and without the *N*!; P2 *Q* for a lattice of
  distinguishable two-level sites (a magnetic solid) and its energy; P3 the condition
  *q*<sub>T</sub>/*N* ≫ 1 checked for electrons in a metal (fails) and for nitrogen (holds); P4 (Math
  skill) ∂ln *Q*/∂*β* for *Q* = *q*<sup>*N*</sup>/*N*!; P5 the energy fluctuation of a protein's hydration
  shell of stated size. **Challenges:** C1 *B*(*T*) of argon from the Lennard-Jones potential by numerical
  integration, compared with Table 1.3 and the Boyle temperature of Section 1.3; C2 show that without
  the *N*! the entropy of two joined samples of one gas exceeds the sum of their entropies.
- **Cites:** Sections 1.3 (virial coefficients, Lennard-Jones potential, Boyle temperature), 2.5,
  7.2, 18.3, 25.1, 25.3, 25.4.
- **Owns:** ensembles, *Q*, energy fluctuations, *Q* = *q*<sup>*N*</sup>/*N*!, the statistical route to
  *B*(*T*); the terms *ensemble*, *canonical ensemble*, *canonical partition function*.
- **Registry:** Ar Lennard-Jones parameters (E: `kinetics/collision_parameters/lennard_jones_svehla`);
  Ar second virial coefficients (E: the data behind Table 1.3); Ar heat capacity (E:
  `cv_298K_1bar`).

### 26.2 Statistical entropy (4 pages)

- **Key idea:** The entropy of an ideal gas follows from its partition function alone, and for most
  gases it agrees with the calorimetric entropy of Chapter 4; where it is larger, as for CO and ice,
  the difference is the residual entropy the crystal kept.
- **Entry (striking result):** the standard molar entropy of argon in the CODATA tables can be
  reproduced, to the figures printed there, from nothing but its mass and the temperature (agreement
  from the script).
- **Storyline.** With *U* from Section 25.4 and *Q* from Section 26.1, *S* = *U*/*T* + *k*<sub>B</sub> ln *Q*
  follows from *S* = *k*<sub>B</sub> ln *W* of the dominant configuration; this completes the formula of
  Section 4.1. For a monatomic gas the result is the Sackur–Tetrode equation, checked against the
  tabulated entropies of the noble gases and used to show, in numbers, why helium and hydrogen fall
  below Trouton's rule (Section 4.2). Rotation and vibration add their contributions; N<sub>2</sub> is
  reproduced from its constants. The statistical entropy of CO exceeds the calorimetric value by
  about *R* ln 2, the residual entropy counted in Section 4.4, and that of water vapor exceeds the
  calorimetric value by Pauling's count; the comparison was how residual entropy was found. Mixing two
  gases (Section 7.2) raises the count of translational states, which is where its entropy comes
  from.
- **Subsections:**
  1. *Entropy from the partition function.* "The entropy of a sample is its energy divided by the
     temperature plus *k*<sub>B</sub> times the logarithm of its partition function." (Derivation from
     *S* = *k*<sub>B</sub> ln *W* and the Boltzmann distribution; Math note: logarithms of products and
     powers.)
  2. *A monatomic gas: the Sackur–Tetrode equation.* Aim: the formula, the noble gases against the
     tables, the dependence on mass, temperature and pressure (Math note: derivatives of ln *T*<sup>*n*</sup>).
  3. *Rotation and vibration.* Aim: their contributions for N<sub>2</sub>; translation dominates.
  4. *Two routes to the same entropy.* Aim: statistical against calorimetric; CO and ice; the
     residual entropy as the difference (Figure 1).
  5. *Mixing as a count.* Aim: Eq. 7.9 seen as the growth of the volume each gas can occupy.
- **Worked example:** the standard molar entropy of argon from the Sackur–Tetrode equation, compared
  with the tabulated value. *Your turn:* neon, and the reason its entropy is lower.
- **Boxes:** Worked example (above); Common misconception: "Some students expect most of a gas's
  entropy to sit in its rotations and vibrations, because those are its molecular features"; for
  N<sub>2</sub> translation supplies most of it (numbers from the script); A look back (for the
  chapter): Sackur and Tetrode in 1912 and the first check of the Planck constant against an entropy
  (only with a confirmed source; text only otherwise); Quick example: the rotational entropy of
  N<sub>2</sub> at room temperature.
- **Figures and tables:** Figure 1, statistical and calorimetric standard entropies of several gases
  side by side, with CO and H<sub>2</sub>O standing out (message: the two routes agree except where a
  crystal kept a residual entropy); Table 1, the contributions to *S*<sub>m</sub>° of N<sub>2</sub>, CO and
  CO<sub>2</sub> by motion (computed).
- **Practice:** P1 *S*<sub>m</sub>° of krypton or xenon from Sackur–Tetrode (gas-filled windows); P2 how
  *S*<sub>m</sub> of argon changes when the pressure is raised tenfold, compared with Section 4.2's
  isothermal result; P3 the entropies of vaporization of helium and hydrogen at their boiling points
  from the vapor's Sackur–Tetrode entropy and the liquid's tabulated entropy (the Trouton promise,
  in numbers); P4 the rotational entropy of HCl and of H<sub>2</sub>O; P5 the residual entropy of CO from
  the statistical and calorimetric values; P6 the vibrational entropy of I<sub>2</sub> at room
  temperature, and why it is large. **Challenges:** C1 the statistical entropy of water vapor and the
  measured residual entropy of ice against Pauling's count (Derivation 4.4); C2 the entropy of
  HD against that of H<sub>2</sub> and D<sub>2</sub>, separating the mass effect from the symmetry
  number.
- **Cites:** Sections 4.1, 4.2 (Trouton's exceptions), 4.4 (residual entropy, Derivation 4.4; the CO
  count is not repeated), 7.2 (Eq. 7.9), 25.3, 25.4, 26.1.
- **Owns:** *S* from *Q*; the Sackur–Tetrode equation; rotational and vibrational entropies;
  statistical against calorimetric entropy; the terms *statistical entropy*, *Sackur–Tetrode
  equation*. *U* and *C*<sub>*V*</sub> are Section 25.4's.
- **Registry:** *S*<sub>298</sub> of Ar, He, Ne, N<sub>2</sub>, CO, CO<sub>2</sub>, HCl, H<sub>2</sub>O, Cl<sub>2</sub>,
  I<sub>2</sub> (E: `S_298_g`); Kr, Xe molar masses and *S*<sub>298</sub> (N); He and H<sub>2</sub>
  saturation entropies at the normal boiling point (E: `saturation_enthalpies`); the calorimetric
  entropy of CO gas (Clayton and Giauque, 1932) (N; the history entry `giauque-co-residual` exists
  but holds no value); ice residual entropy (E: `ice_residual_entropy_measured`); history: Sackur and
  Tetrode, 1912 (N).

### 26.3 Equilibrium constants from partition functions (5 pages)

- **Key idea:** The equilibrium constant of a gas reaction is a ratio of standard molar partition
  functions times the Boltzmann factor of the difference in ground-state energies, so spectra and a
  dissociation energy fix *K* at every temperature.
- **Entry (result first):** iodine vapor heated in a quartz bulb dissociates into atoms as the temperature rises, and the fraction dissociated can be predicted from its vibrational wavenumber, its
  bond length and its dissociation energy alone (comparison with tabulated *K* from the script).
- **Storyline.** *A* = −*k*<sub>B</sub>*T* ln *Q* turns the partition function into the Helmholtz
  energy, and pressure, enthalpy and Gibbs energy follow; *pV* = *nRT* drops out as a check. The
  standard molar Gibbs energy of a gas, which Section 5.3 wrote as *G*<sub>m</sub>°, now has a value
  from *q*, checked against the tabulated Gibbs-energy function of N<sub>2</sub> or CO. Inserting this
  into Δ<sub>r</sub>*G*° = −*RT* ln *K* (Section 8.1) gives *K* as a ratio of standard molar partition
  functions with the ground-state energy difference Δ*E*<sub>0</sub>, which comes from *D*<sub>0</sub>
  (Section 19.1). The dissociation of I<sub>2</sub> shows the parts at work: the atoms bring
  translation and electronic degeneracy, the molecule brings rotation and vibration, and the bond
  energy sets the temperature scale. The isotope exchange H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD shows the
  opposite case: no bond is broken, and *K* comes from symmetry numbers and zero-point energies. The
  slope of ln *K* in 1/*T* reproduces the van 't Hoff equation (Section 8.2).
- **Subsections:**
  1. *The Helmholtz energy and everything that follows.* "The Helmholtz energy is −*k*<sub>B</sub>*T*
     times the logarithm of the partition function, and its derivatives give the pressure and the
     entropy." (*p* from ∂*A*/∂*V*; the ideal gas law recovered; *H* and *G*.)
  2. *The standard molar Gibbs energy of a gas.* Aim: *G*<sub>m</sub>° from *q*/*N*<sub>A</sub> at *p*°,
     with the ground-state energy; checked against tables.
  3. *K from partition functions.* Aim: the general formula; Δ*E*<sub>0</sub> from *D*<sub>0</sub>; Math
     notes: exponentials of energy differences, ratios of partition functions.
  4. *Iodine falls apart.* Aim: the worked case and Figure 1.
  5. *Isotopes trade places.* Aim: H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD; the high-temperature limit set by
     the symmetry numbers; the zero-point correction at room temperature; compared with measurement.
  6. *K and temperature again.* Aim: the van 't Hoff slope from the formula.
- **Worked example:** *K* for I<sub>2</sub>(g) ⇌ 2I(g) at a stated high temperature from molecular
  data, compared with the tabulated value, and the fraction dissociated at a stated pressure. *Your
  turn:* the same at a second temperature, and the Δ<sub>r</sub>*H*° implied by the two values.
- **Boxes:** Worked example (above); Quick example: the high-temperature limit of *K* for
  H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD from symmetry numbers alone; Common misconception: "It is tempting
  to think that a reaction that breaks no bond and releases no energy must have *K* = 1"; the
  isotope exchange shows why not; In practice: where the gas-phase entries of thermodynamic tables
  come from, with N<sub>2</sub>'s tabulated Gibbs-energy function reproduced (registry source).
- **Figures and tables:** Figure 1, ln *K* of I<sub>2</sub> dissociation against 1/*T*, computed from
  partition functions, with tabulated points (message: spectra predict the equilibrium constant over
  the whole range); Figure 2, the contributions to ln *K* of the isotope exchange (symmetry,
  masses, zero-point energy) against temperature (computed; message: the zero-point term fades as
  *T* rises).
- **Practice:** P1 *p* = *Nk*<sub>B</sub>*T*/*V* from *A* = −*k*<sub>B</sub>*T* ln *Q*; P2 *G*<sub>m</sub>° of argon
  at room temperature from *q*; P3 *K* for Cl<sub>2</sub> ⇌ 2Cl in a flame, including the chlorine atom's
  excited fine-structure level (Section 25.2); P4 the fraction of I<sub>2</sub> dissociated in a halogen
  lamp at a stated temperature and pressure; P5 *K* for H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD at room
  temperature; P6 how ln *K* of a dissociation changes when *D*<sub>0</sub> is replaced by
  *D*<sub>e</sub>, and why only *D*<sub>0</sub> is right. **Challenges:** C1 Δ<sub>r</sub>*H*° and
  Δ<sub>r</sub>*S*° of I<sub>2</sub> dissociation from the temperature dependence of the computed *K*,
  compared with the tables; C2 the equilibrium ¹⁶O¹⁸O fraction of an isotopically mixed oxygen sample
  (atmospheric isotope chemistry), from the same reasoning as HD.
- **Cites:** Sections 5.1 (*A*), 5.3 (Eq. 5.27, *G*<sub>m</sub>°), 8.1 (Eq. 8.4), 8.2 (Eq. 8.7), 19.1
  (*D*<sub>0</sub>, *D*<sub>e</sub>, Eq. 19.3), 25.2 (electronic partition functions, the atom's
  doublet), 25.3 (symmetry numbers), 26.1, 26.2. The reaction quotient, where needed, is
  *Q*<sub>r</sub>.
- **Owns:** *A*, *p*, *H* and *G* from *Q*; *G*<sub>m</sub>° from *q*; *K* from partition functions;
  Δ*E*<sub>0</sub>; the iodine and isotope-exchange cases; the term *standard molar partition
  function*.
- **Registry:** I<sub>2</sub> constants and Gibbs table (E: `diatomic_constants_X_huber_herzberg`,
  `janaf_gibbs_table_gas`); I and Cl atom formation enthalpies at 0 K for *D*<sub>0</sub> (E:
  `dHf_0_g_cccbdb`); I atom fine-structure levels (N, shared with 25.2); I(g) JANAF formation table
  for the comparison of *K* (N); H<sub>2</sub> and D<sub>2</sub> constants (E); HD constants (N:
  Huber–Herzberg); a measured *K* of H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD near room temperature (N);
  N<sub>2</sub> or CO Gibbs-energy function (E: `janaf_table`, `janaf_gibbs_table`); O<sub>2</sub>
  isotopologue data for C2 (N, optional; drop C2 if not found); a halogen-lamp operating temperature
  (N, optional).

---

## Chapter 27 Transition-state theory

**Storyline of the chapter.** Section 11.1 stated the Eyring equation; here it is derived by treating
the activated complex as a molecule in equilibrium with the reactants, with one vibration replaced
by motion over the pass, so the rate constant is *k*<sub>B</sub>*T*/*h* times a ratio of partition
functions, which recovers collision theory for atoms and explains the steric factor (27.1); the same
ratio, read as an entropy, explains why bimolecular reactions have negative entropies of activation,
and the zero-point energies in it explain why deuterium slows reactions that break C–H bonds (27.2).

**Opener, Before you start:** collision theory, the activated complex and the Eyring equation
(Section 11.1); the Arrhenius equation (Section 10.4); tunneling and the kinetic isotope effect
(Section 15.2); zero-point energy (Section 15.3); partition functions
and *K* (Sections 25.2, 25.3 and 26.3).

### 27.1 Rate constants from partition functions (5 pages)

- **Key idea:** Treating the activated complex as being in equilibrium with the reactants, with
  motion along the reaction coordinate crossing the top at a rate set by *k*<sub>B</sub>*T*/*h*,
  makes a rate constant a ratio of partition functions.
- **Entry (result first):** for two atoms that react on contact, the partition-function formula
  gives back, term for term, the collision-theory rate constant of Section 11.1; for molecules it
  gives the steric factor that collision theory could only measure.
- **Storyline.** The activated complex of Section 11.1 sits at a saddle point; transition-state
  theory treats it as a species in equilibrium with the reactants, with an equilibrium constant
  *K*<sup>‡</sup> written in partition functions exactly as in Section 26.3. One of its vibrations is
  not a vibration but the motion over the pass. Treated as a vibration of very low frequency, its
  partition function becomes *k*<sub>B</sub>*T*/*hν*, and the frequency cancels against the rate of
  crossing, leaving *k*<sub>B</sub>*T*/*h* (a second route treats it as a translation across a short
  top). The rate constant is *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>, with a transmission
  coefficient *κ* for complexes that recross. For two atoms the ratio of partition functions reduces
  to the collision-theory expression with a cross-section; for molecules, rotations of the
  reactants become vibrations of the complex, and the count of states lost gives the steric factor,
  compared by order of magnitude with Table 11.1. Writing *K*<sup>‡</sup> through a standard Gibbs
  energy of activation gives Eq. 11.5, which Section 11.1 stated without derivation.
- **Subsections:**
  1. *The activated complex as a molecule.* "Transition-state theory treats the activated complex as
     a molecule in equilibrium with the reactants, except for one motion that carries it over the
     pass." (*K*<sup>‡</sup> in partition functions, from Section 26.3.)
  2. *The motion over the pass.* Aim: the low-frequency limit (Math note: the limit of a vibrational
     partition function for a very low frequency, e<sup>*x*</sup> ≈ 1 + *x*, Eq. 0.9) and the factor
     *k*<sub>B</sub>*T*/*h*.
  3. *The rate constant.* Aim: Derivation of *k* = *κ*(*k*<sub>B</sub>*T*/*h*)*K*<sup>‡</sup>; the
     transmission coefficient.
  4. *Two atoms: collision theory again.* Aim: Eq. 11.3 recovered; the cross-section appears (the
     symmetry number is written in words in this section).
  5. *Molecules: the steric factor counted.* Aim: rotations exchanged for vibrations; the estimate
     against Table 11.1 (Math note on order-of-magnitude estimates cited from Section 0.3).
  6. *The Eyring equation, derived.* Aim: from *K*<sup>‡</sup> to Δ<sup>‡</sup>*G* and Eq. 11.5.
- **Worked example:** the steric factor of a reaction of Table 11.1 estimated by counting the
  rotational and vibrational states lost and gained, compared with the measured one. *Your turn:* a
  second reaction of the table.
- **Boxes:** Derivation: the rate constant from the activated complex; Worked example (above); Common
  misconception: "Some students read *k*<sub>B</sub>*T*/*h* as a vibrational frequency of the activated
  complex"; it is the rate at which complexes cross the top and holds for every reaction at a given
  temperature; A look back (for the chapter): Eyring's and Evans and Polanyi's papers of 1935 (only
  with a confirmed source; text only unless an image under PD or CC BY is found).
- **Figures and tables:** Figure 1, the potential-energy profile with the activated complex's levels
  drawn across the pass and the reaction coordinate marked (schematic, TikZ; message: one vibration
  of the complex is the motion over the top); Table 1, steric factors from counting against the
  measured values of Table 11.1 (computed; message: counting states gets the order of magnitude).
- **Practice:** P1 *k*<sub>B</sub>*T*/*h* at body temperature and in a combustion engine; P2 the
  translational and rotational partition functions of a linear activated complex from a stated
  geometry; P3 show that for two atoms the TST rate constant reduces to Eq. 11.3 (Math skill: canceling
  factors); P4 the steric factor estimate for a reaction of two nonlinear molecules; P5 how *k* changes
  if *κ* is a stated fraction below 1; P6 a first-order rate constant from a given Δ<sup>‡</sup>*G* at
  two temperatures (the enzyme-catalysis context of Section 11.2). **Challenges:** C1 derive *k*<sub>B</sub>*T*/*h*
  by treating the top of the pass as a short one-dimensional box (Section 15.1) crossed at the mean
  one-way speed; C2 compare the TST and collision-theory rate constants for F + H<sub>2</sub> with a
  stated activated-complex geometry and the measured value (Section 11.1).
- **Cites:** Sections 0.3, 1.2 (*σ* = π*d*²), 10.4, 11.1 (Eqs. 11.3–11.5, Table 11.1, Figure 11.2, the
  misconception about intermediates, which is not repeated), 11.2, 15.1, 25.2, 25.3, 26.3.
- **Owns:** the derivation of the Eyring equation; *K*<sup>‡</sup>; the transmission coefficient; the
  steric factor as a ratio of partition functions; the terms *transition-state theory* (named in
  Section 11.1 but not marked as a term there; checked 2026-11-15) and *transmission coefficient*.
- **Registry:** collision parameters (E: `collision_parameters`); the reactions and steric factors of
  Table 11.1 (E: the entries behind it, `F_H2`, `F_CH4`, `OH_CH4`); a computed or published
  activated-complex geometry and frequencies for F + H<sub>2</sub> or H + H<sub>2</sub> (N, for C2 and
  P2); history: Eyring 1935, Evans and Polanyi 1935 (N).

### 27.2 Entropy of activation and isotope effects (4 pages)

- **Key idea:** The entropy of activation counts the states the reactants lose in forming the
  complex, and the zero-point energies in the same partition functions make bonds to hydrogen break
  several times faster than bonds to deuterium.
- **Entry (striking application):** a drug whose C–H bonds at the site of metabolism are replaced by
  C–D bonds lasts longer in the body, and one such deuterated drug is approved for use; the reason is
  a zero-point energy (registry source; numbers from the script).
- **Storyline.** Section 11.1 read Δ<sup>‡</sup>*S* as the width of the pass for a first-order reaction.
  For a bimolecular reaction two molecules become one complex, translational and rotational states
  are lost, and Δ<sup>‡</sup>*S* is negative; it also depends on the standard concentration, so
  Δ<sup>‡</sup>*G*° carries one, and in the gas *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* (the
  first-order result *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* of Section 11.1 is cited, not derived
  again). The measured pre-exponential factor of OH + CH<sub>4</sub> gives its Δ<sup>‡</sup>*S*. In the
  ratio *K*<sup>‡</sup>(H)/*K*<sup>‡</sup>(D) almost everything cancels except the zero-point energy of the
  stretch that becomes the reaction coordinate, which gives a primary isotope effect with an upper
  limit at room temperature, compared with measurement; secondary effects are smaller. Section 15.2
  showed that tunneling can make the effect far larger; here it appears as a transmission coefficient
  above 1. The temperature dependence of the effect and its comparison with a measured C–D case use the
  space. The section ends with where the theory fails: recrossing, nonequilibrium populations of the reactants
  (Section 10.5), and complexes too floppy to count.
- **Subsections:**
  1. *What the entropy of activation counts.* "When two molecules join into one activated complex,
     the states of their separate translations and rotations are lost, and the entropy of
     activation is negative." (Δ<sup>‡</sup>*S* from the ratio of partition functions; standard
     concentration.)
  2. *Bimolecular reactions in the gas.* Aim: *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + 2*RT* (Math note:
     d ln *k*/d*T* applied to the Eyring equation); Δ<sup>‡</sup>*S* of OH + CH<sub>4</sub> from its *A*.
  3. *Heavy hydrogen reacts more slowly.* Aim: the primary isotope effect from zero-point energies
     (Math note: ratio of two exponentials); its upper limit; its temperature dependence; secondary effects in a sentence.
  4. *Through the barrier.* Aim: tunneling as *κ* > 1, citing the lipoxygenase case of Section 15.2
     in words (its decay constant is not written here).
  5. *Where the theory fails.* Aim: recrossing, nonequilibrium reactant populations (Section 10.5), floppy
     complexes.
- **Worked example:** the primary H/D isotope effect for breaking a C–H bond at room temperature from
  the C–H stretching wavenumber and the reduced-mass scaling (Section 15.3), compared with a measured
  value. *Your turn:* the same effect at a higher temperature, and why it shrinks.
- **Boxes:** Quick example: Δ<sup>‡</sup>*S* of OH + CH<sub>4</sub> from its measured pre-exponential
  factor; Worked example (above); Common misconception: "It is tempting to think that deuterium
  reacts more slowly because the heavier atom moves more slowly over the barrier"; the main cause is
  the lower zero-point energy of the C–D bond, which raises the barrier measured from the ground
  level; In practice: a deuterated drug and its longer half-life (registry source).
- **Figures and tables:** Figure 1, the barrier with the zero-point levels of C–H and C–D in the
  reactant and the activated complex (computed levels on a schematic profile; message: the
  difference in zero-point energy becomes a difference in barrier).
- **Practice:** P1 Δ<sup>‡</sup>*S* from a measured *A* for a unimolecular and a bimolecular reaction, and
  the sign of each; P2 Δ<sup>‡</sup>*H* from *E*<sub>a</sub> for a gas-phase bimolecular reaction; P3 the
  maximum primary isotope effect for O–H against O–D at body temperature (enzyme context); P4 the
  temperature dependence of a primary isotope effect between two temperatures; P5 whether a
  measured isotope effect well above the zero-point limit points to tunneling (Section 15.2).
  **Challenges:** C1 the isotope effect of OH + CH<sub>4</sub> against OH + CD<sub>4</sub>, computed from
  the C–H and C–D stretches and compared with the evaluated rate constants, and what the
  difference suggests; C2 the activation parameters of the uncatalyzed sucrose hydrolysis of
  Section 11.1 read as a count of states lost (water held near the reacting site), stated with its
  limits.
- **Cites:** Sections 10.4 (Eq. 10.20), 10.5 (Lindemann), 11.1 (Eq.
  11.6, *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT*, sucrose), 15.2 (tunneling, the term *kinetic isotope
  effect*, lipoxygenase; not repeated), 15.3 (zero-point energy, reduced mass), 22.5 (group frequency
  of C–H), 27.1.
- **Owns:** Δ<sup>‡</sup>*S* as a count; the standard concentration in TST; *E*<sub>a</sub> =
  Δ<sup>‡</sup>*H* + 2*RT*; primary and secondary isotope effects from zero-point energies; the
  limits of TST; the terms *primary isotope effect*, *secondary isotope
  effect*.
- **Registry:** OH + CH<sub>4</sub> Arrhenius data (E: `kinetics/OH_CH4`); OH + CD<sub>4</sub> rate
  constants from the same IUPAC or JPL evaluation (N); C–H stretching wavenumbers (E: CH<sub>4</sub>
  `vibrational_frequencies_cccbdb`; a C–D stretch of CD<sub>4</sub> or CHD<sub>3</sub>, N); a measured
  primary C–H/C–D isotope effect without tunneling for the worked example (N); a deuterated drug and
  its pharmacokinetics (N, `materials`); soybean lipoxygenase (E); sucrose hydrolysis (E); standard
  concentration *c*° (N, `standards`: a definition, not a measurement).

---

## Open points for the editor-in-chief

1. **Entries.** Each chapter mixes entry types (Chapter 25: puzzle, striking number, result first,
   historical episode; Chapter 26: puzzle, striking result, result first; Chapter 27: result first,
   striking application). Tell me which you would change.
2. **A look back boxes**, one per chapter: Boltzmann's counting (Chapter 25), Sackur and Tetrode
   (Chapter 26), Eyring and Evans–Polanyi (Chapter 27), each text only unless an image under PD or CC
   BY exists. Dennison and hydrogen's heat capacity is the entry of Section 25.4 instead of a box.
3. **Worked examples avoid earlier ones.** CO's three ladders (Section 22.1), CO's rotational
   populations (Section 22.2) and the sucrose Eyring numbers (Section 11.1) are cited, never reused;
   Chapter 25's examples use N<sub>2</sub>, halogen atoms, I<sub>2</sub> and hydrogen.
4. **Interactive candidates** (HTML Try it): populations on a ladder with a temperature slider (25.1),
   *C*<sub>*V*,m</sub>(*T*) of a diatomic gas with *Θ*<sub>R</sub> and *Θ*<sub>V</sub> sliders (25.4), the
   equilibrium fraction of para-hydrogen (25.3), ln *K* of I<sub>2</sub> dissociation (26.3), the
   isotope effect against temperature (27.2).
5. **Parallel writing.** The "Owns" lines fix the boundaries; the only sequential dependence is that
   each packet quotes the symbols and labels of the section before it, which the packets can fix in
   advance (for example `eq-ch25-...` labels for *q*, *Λ* and ⟨*ε*⟩).
6. **Term checks.** "Transition-state theory" is named in Section 11.1 but is not marked as a term
   there (checked 2026-11-15), so Section 27.1 defines it with `\term` and the index has one
   defining place.

## Registry values Part V needs that the registry does not yet hold

| Kind | Entry | Sections |
| --- | --- | --- |
| Atomic levels | Cl and I fine-structure levels (ground and first excited, with *J*), NIST ASD | 25.2, 26.3 |
| Diatomic constants | HD (Huber–Herzberg) | 26.3, 26.2 C2 |
| Polyatomic constants | H<sub>2</sub>O rotational constants; a C–D stretching wavenumber (CD<sub>4</sub> or CHD<sub>3</sub>) | 25.3, 27.2 |
| Thermochemical tables | N<sub>2</sub> JANAF table extended to several thousand kelvin; I(g) JANAF formation table | 25.4, 26.3 |
| Heat capacities | low-temperature heat capacities of normal and para hydrogen gas | 25.4 |
| Entropies | calorimetric entropy of CO gas (Clayton and Giauque, 1932); Kr and Xe *S*<sub>298</sub> and molar masses | 26.2 |
| Equilibrium | measured *K* of H<sub>2</sub> + D<sub>2</sub> ⇌ 2HD near room temperature; O<sub>2</sub> isotopologue data (optional) | 26.3 |
| Kinetics | OH + CD<sub>4</sub> rate constants (IUPAC or JPL); a measured primary C–H/C–D isotope effect without tunneling; an activated-complex geometry and frequencies for F + H<sub>2</sub> or H + H<sub>2</sub> | 27.1, 27.2 |
| Materials | a flame temperature; ortho–para conversion in liquid-hydrogen storage; a deuterated drug's pharmacokinetics; a halogen-lamp temperature (optional) | 25.2, 25.3, 27.2, 26.3 |
| Standards | standard concentration *c*° | 27.2 |
| History | Boltzmann 1877 and the tombstone formula; Dennison 1927; Sackur and Tetrode 1912; Eyring 1935 and Evans and Polanyi 1935 | 25.1, 25.4, 26.2, 27.1 |
