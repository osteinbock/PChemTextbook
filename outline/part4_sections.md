# Part IV Spectroscopy: section structure (draft 0.1)

Draft 0.1, 2026-11-15, for the editor-in-chief's review, built on the approved chapter outline
`outline/part4_spectroscopy.md` (draft 0.2). For each section: the key idea, the entry (how the first
paragraph hooks the reader), the subsections in order (one step of the storyline each; titles are
working titles in the book's plain style), and the likely figures, tables and boxes. The context
packets will turn each block into a writer's assignment with registry values, labels and the
Practice items; numbers here are only named, never given, because they will come from the scripts.

Box rules (`spec/formatting.md` §5): at most about four per section, never two of a kind back to back,
at least one Worked example where a quantitative relation is introduced, about one A look back per
chapter. Entries vary within a chapter (puzzle, striking number, historical episode, result first).

---

## Chapter 21 Molecular symmetry

**Storyline of the chapter.** Symmetry is a set of moves that leave a molecule looking unchanged
(21.1); the moves can be written as matrices whose traces, collected in a table, sort every orbital and
vibration into a few kinds (21.2); and an integral over a whole molecule vanishes unless its integrand
contains the fully symmetric kind, which is all a selection rule is (21.3).

### 21.1 Symmetry operations and point groups (4 pages)

- **Key idea:** A molecule's symmetry is the set of operations that leave it indistinguishable from
  itself; that set forms a group, and the group alone tells whether the molecule can be polar or chiral.
- **Entry (puzzle):** CO<sub>2</sub> and SO<sub>2</sub> are both triatomic with polar bonds, yet only
  one has a dipole moment; the answer needs no calculation, only a look at the shape.
- **Subsections:**
  1. Moves that leave a molecule unchanged (elements and operations: E, C<sub>n</sub>, σ, i,
     S<sub>n</sub>; water and ammonia drawn).
  2. Operations that combine (doing two in a row; the group table of C<sub>2v</sub>; Math note: what
     makes a set a group).
  3. Naming the group with a flow chart (H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene,
     C<sub>60</sub>).
  4. What the group forbids (polarity: a dipole must lie in every element; chirality: no improper
     rotation).
- **Figures and tables:** Figure 1, the symmetry elements of H<sub>2</sub>O and NH<sub>3</sub> (TikZ);
  Figure 2, the flow chart for assigning point groups; Table 1, the C<sub>2v</sub> group table.
- **Boxes:** Worked example: assigning the point groups of three molecules (one with a trap, such as
  allene); Common misconception: "a molecule with polar bonds must be polar"; A look back (for the
  chapter): the shapes of crystals and the naming of symmetry before molecules were drawn (only if an
  image under PD or CC BY fits).

### 21.2 Representations and character tables (4 pages)

- **Key idea:** Each symmetry operation acts on orbitals or displacements as a matrix; the traces of
  those matrices, the characters, sort everything a molecule has into a few symmetry species listed in
  the character table.
- **Entry (result first):** the labels 1b<sub>1</sub> and 3a<sub>1</sub> that Section 20.1 gave water's
  orbitals without explanation are rows of a table with four columns; this section reads that table.
- **Subsections:**
  1. Operations as matrices (the three 2p orbitals of oxygen in water; Math note: multiplying matrices).
  2. Keeping only the trace (characters; why the trace does not depend on the basis chosen; Math note:
     the trace).
  3. Reading a character table (C<sub>2v</sub> and C<sub>3v</sub>; the labels A, B, E, T, subscripts and
     primes; the x, y, z and rotation columns).
  4. Taking a representation apart (the reduction formula, used on a small basis).
- **Figures and tables:** Table 1, the C<sub>2v</sub> character table; Table 2, the C<sub>3v</sub>
  character table; Figure 1, the effect of C<sub>2</sub> and the two mirror planes on oxygen's 2p
  orbitals.
- **Boxes:** Worked example: reducing the representation of water's two O–H bond stretches (A<sub>1</sub>
  + B<sub>2</sub>); Quick example: one character from a 3 × 3 matrix; Common misconception: "an E label
  means the energy E".

### 21.3 Symmetry and selection rules (4 pages)

- **Key idea:** An integral over all of space vanishes unless the product in it contains the totally
  symmetric species, so symmetry alone decides which orbitals mix and which transitions a spectrum can
  show.
- **Entry (striking result):** a molecule with N atoms has 3N − 6 vibrations, yet for many of them no
  infrared band ever appears; the reason is one line of a character table.
- **Subsections:**
  1. Integrals that vanish (odd functions recalled from Section 22.1's Math note as the
     one-dimensional case; the general rule; Math note: direct products).
  2. Orbitals built to match the symmetry (water's orbitals of Section 20.1 derived from symmetry-
     adapted combinations of the hydrogen 1s orbitals).
  3. Counting vibrations by symmetry (water: 2A<sub>1</sub> + B<sub>2</sub>; the method on a second
     molecule).
  4. Which vibrations a spectrometer sees (infrared: the species of x, y, z; Raman: the species of the
     quadratic functions; used in Section 22.5; electronic selection rules for Chapter 23).
- **Figures and tables:** Figure 1, the two symmetry-adapted combinations of water's H 1s orbitals and
  the O orbitals they meet; Table 1, water's normal modes with species and activity.
- **Boxes:** Worked example: the vibrations of NH<sub>3</sub> or CH<sub>2</sub>O by symmetry and their
  infrared activity; Common misconception: "a symmetry-forbidden transition never shows up at all"
  (weak bands through vibronic coupling, qualitatively); In practice: symmetry in a
  computational-chemistry output (Psi4's labels of water's modes from Section 20.4).

---

## Chapter 22 Rotational and vibrational spectra

**Storyline of the chapter.** Light is absorbed, emitted or scattered when it couples two levels, with
a strength set by the transition dipole (22.1); rotation gives lines spaced by twice the rotational
constant, from which bond lengths follow (22.2); vibration gives one strong band per oscillator,
anharmonic in its overtones (22.3); the rotation riding on the vibration splits the band into branches,
and Raman scattering shows what absorption misses (22.4); larger molecules vibrate in normal modes
whose symmetry decides what the spectrum shows (22.5).

### 22.1 Absorbing and scattering light (5 pages)

- **Key idea:** A molecule absorbs or emits light only between two levels whose energy gap matches the
  photon and whose transition dipole is not zero; how many molecules can absorb is set by the Boltzmann
  population of the lower level.
- **Entry (result first):** the same molecule, CO, absorbs in the microwave, the infrared and the
  ultraviolet, photon energies more than ten thousand times apart, because rotation, vibration and
  electrons each have their own ladder (ratios from the script; corrected 2026-11-15 after the
  registry agent computed the factor for CO).
- **Subsections:**
  1. Three ways light and a molecule meet (absorption, spontaneous and stimulated emission; scattering,
     with Raman in one paragraph; the units of Section 13.1 cited).
  2. How much light is absorbed (Beer–Lambert as a spectroscopist uses it, from Section 10.1; molar
     absorption coefficient; Math note: log<sub>10</sub> of a ratio).
  3. Why some transitions are forbidden (the transition dipole moment; Math note: the integral of an odd
     function vanishes; the atomic rule Δl = ±1 of Section 17.3 recalled as an example).
  4. How many molecules are ready to absorb (populations from the Boltzmann factor, Section 11.1;
     rotational levels well populated at room temperature, excited vibrations hardly).
  5. Why lines have widths (Doppler broadening and lifetime broadening; the uncertainty argument of
     Section 14.4 cited).
- **Figures and tables:** Figure 1, a level diagram with absorption, emission and Raman scattering;
  Figure 2, an absorbance spectrum with the Beer–Lambert reading marked; Table 1, the regions of the
  spectrum with the molecular motion each probes.
- **Boxes:** Worked example: concentration from an absorbance; Quick example: the Doppler width of a
  line; Common misconception: "a stronger absorption means a larger energy gap"; In practice: a
  breathalyzer or a pulse oximeter read by the Beer–Lambert law (registry source).

### 22.2 Rotational spectra (4 pages)

- **Key idea:** A polar molecule absorbs microwaves in lines spaced by twice its rotational constant,
  and the spacing gives its bond length to better than a thousandth of a nanometer.
- **Entry (historical episode):** the CO line from the Orion Nebula of Section 16.3; the same spacing
  measured on Earth gives the bond length of a molecule nobody can touch.
- **Subsections:**
  1. Rotational levels in wavenumbers (from Section 16.3; the rotational constant *B̃*).
  2. Linear, symmetric and spherical rotors in brief (moments of inertia of polyatomic molecules; Math
     note).
  3. Only polar molecules, one step at a time (gross selection rule; ΔJ = ±1; lines at 2*B̃*(J + 1)).
  4. From line spacing to bond length (worked through for CO).
  5. Lines that close up and lines that grow and fade (centrifugal distortion; intensities from the
     degeneracy 2J + 1 and the Boltzmann factor; the most intense line).
- **Figures and tables:** Figure 1, a computed rotational spectrum of CO at room temperature (stick
  spectrum with intensities); Table 1, rotational constants and bond lengths of a few diatomic molecules
  from the registry.
- **Boxes:** Worked example: bond length of CO from the line spacing; Common misconception: "the most
  populated level is J = 0"; In practice: molecules identified in space by their rotational lines (count
  and source from the registry).

### 22.3 Vibrations of diatomic molecules (4 pages)

- **Key idea:** A molecule absorbs infrared light when its vibration changes its dipole; the main band
  gives the force constant, and the anharmonic overtones give the depth of the well.
- **Entry (puzzle):** N<sub>2</sub> and O<sub>2</sub>, most of the air, absorb no infrared light at all,
  while a trace of CO<sub>2</sub> warms the planet; a diatomic molecule's selection rule explains half of
  this (the rest comes in Section 22.5).
- **Subsections:**
  1. Vibrational levels in wavenumbers (from Section 15.3; force constants from band positions).
  2. A changing dipole, one step at a time (gross selection rule; Δv = ±1).
  3. Real bonds are anharmonic (the Morse curve of Section 19.1; *x*<sub>e</sub>; levels closing up; Math
     note: a quadratic in the quantum number).
  4. Overtones (weak bands near twice and three times the fundamental).
  5. Dissociation energy from the levels (Birge–Sponer extrapolation; compared with Section 19.1's
     *D*<sub>0</sub>; Math note: extrapolating a line to its zero).
- **Figures and tables:** Figure 1, Morse levels in the well with the harmonic levels for comparison;
  Figure 2, a Birge–Sponer plot for a molecule with measured levels (registry); Table 1, fundamentals,
  force constants and anharmonicities of HCl, CO and others.
- **Boxes:** Worked example: force constant of HCl from its band; Derivation: the Birge–Sponer area as
  the well depth; Common misconception: "a weak overtone means a weak bond".

### 22.4 Vibration–rotation bands and Raman spectra (4 pages)

- **Key idea:** The rotation that rides on a vibration splits a band into P and R branches; Raman
  scattering, governed by the polarizability, shows rotations and vibrations that absorption cannot.
- **Entry (result first):** the HCl band at high resolution is two combs with a gap in the middle, and
  every tooth is doubled; both facts are read in this section (the gap and the chlorine isotopes).
- **Subsections:**
  1. Rotation on top of vibration (the P and R branches; why a diatomic has no Q branch).
  2. Reading the HCl band (the gap, the spacing, the isotope doubling; two rotational constants; Math
     note: combination differences).
  3. Light that comes back with a different color (Raman scattering; polarizability; Stokes and
     anti-Stokes lines and their intensities).
  4. Raman rules (rotational ΔJ = ±2; vibrational Raman; why N<sub>2</sub> and O<sub>2</sub> show up
     here).
  5. Lines that alternate in strength (nuclear spin statistics, briefly).
- **Figures and tables:** Figure 1, the computed HCl fundamental band with both isotopes; Figure 2, a
  rotational Raman spectrum (computed, N<sub>2</sub> or O<sub>2</sub>) with Stokes and anti-Stokes sides.
- **Boxes:** Worked example: *B̃*<sub>0</sub> and *B̃*<sub>1</sub> from the HCl band by combination
  differences; Common misconception: "Raman lines are emission from excited molecules"; In practice:
  Raman spectroscopy in a museum or a pharmacy (identification without touching the sample; registry
  source).

### 22.5 Normal modes of polyatomic molecules (4 pages)

- **Key idea:** A molecule of N atoms vibrates in 3N − 6 normal modes (3N − 5 if linear); their symmetry
  decides which absorb infrared light, which scatter Raman light, and why CO<sub>2</sub> warms the planet.
- **Entry (puzzle closed):** the question of Section 22.3: CO<sub>2</sub> is nonpolar, yet it absorbs
  infrared light; two of its four vibrations make a dipole as they move.
- **Subsections:**
  1. Counting the ways to move (3N − 6 and 3N − 5; Math note: counting degrees of freedom).
  2. The modes of water and carbon dioxide (drawn; water's three bands computed with Psi4 in Section 20.4
     now assigned).
  3. What symmetry lets the spectrum show (infrared and Raman activity from Section 21.3; the exclusion
     rule for molecules with a center of inversion).
  4. Groups that keep their frequency (C=O, O–H, C–H stretches in organic spectra; why they transfer).
  5. Greenhouse gases (the bending mode of CO<sub>2</sub> and Earth's outgoing infrared).
- **Figures and tables:** Figure 1, the normal modes of H<sub>2</sub>O and CO<sub>2</sub> with arrows
  (computed displacements); Figure 2, Earth's outgoing infrared with the CO<sub>2</sub> bend window
  (registry data, or a schematic if no open data set is found); Table 1, group frequencies.
- **Boxes:** Worked example: assigning an infrared spectrum of a small organic molecule (data from an
  open database through the registry); Common misconception: "a molecule without a dipole cannot absorb
  infrared light"; In practice: the greenhouse effect in numbers (registry source).

---

## Chapter 23 Electronic spectroscopy

**Storyline of the chapter.** An electron jumps to a higher orbital so fast that the nuclei have no time
to move, which shapes the band (23.1); what the molecule does with that energy next, light or heat, sets
fluorescence, phosphorescence and energy transfer (23.2); a population kept upside down turns emission
into a laser, and an excited molecule can also react (23.3).

### 23.1 Electronic transitions in molecules (4 pages)

- **Key idea:** An electronic transition happens at a fixed nuclear geometry, so the band's vibrational
  structure measures how much the bond changes in the excited state.
- **Entry (striking observation):** β-carotene is orange and benzene is colorless; Section 20.2 gave the
  reason from Hückel levels, and this section adds why the color is a broad band, not a line.
- **Subsections:**
  1. Labels for molecular states (Σ, Π, multiplicity, g and u of Section 19.3; O<sub>2</sub>'s triplet
     ground state named).
  2. Rules for electronic jumps (spin, parity; from Section 21.3).
  3. Faster than the nuclei (the Franck–Condon principle; vibrational structure; Math note: the square of
     an overlap integral as a relative intensity).
  4. Where color comes from (chromophores: π → π\*, n → π\*, d–d and charge transfer; transition-metal
     colors qualitatively).
- **Figures and tables:** Figure 1, two potential curves with a vertical transition and the computed
  Franck–Condon intensities; Figure 2, absorption bands of a few dyes or of β-carotene (registry data);
  Table 1, chromophores with typical wavelengths and absorption coefficients.
- **Boxes:** Worked example: Franck–Condon factors for two displaced harmonic wells (computed);
  Common misconception: "the color of a substance is the color it absorbs"; A look back (for the
  chapter): the first synthetic dye (only if an image under PD or CC BY fits).

### 23.2 Fluorescence and phosphorescence (4 pages)

- **Key idea:** An excited molecule loses its energy through competing first-order paths, emission,
  internal conversion and intersystem crossing, so lifetimes and quantum yields are rate constants in
  disguise.
- **Entry (result first):** a green fluorescent protein absorbs blue light and emits green, a few
  nanoseconds later; both the color shift and the delay are read from one diagram.
- **Subsections:**
  1. The Jablonski diagram (singlets, triplets; internal conversion, fluorescence, intersystem crossing,
     phosphorescence).
  2. Emission from the lowest excited state (Kasha's rule; the Stokes shift; the mirror image of
     absorption and emission).
  3. Lifetimes and quantum yields (competing first-order processes from Chapter 10; Math note: rate
     constants add).
  4. Quenching (the Stern–Volmer plot).
  5. A ruler for nanometers (Förster energy transfer; Math note: the steepness of 1/r<sup>6</sup>).
- **Figures and tables:** Figure 1, the Jablonski diagram (TikZ); Figure 2, a Stern–Volmer plot from
  registry data; Figure 3, FRET efficiency against distance (computed).
- **Boxes:** Worked example: quantum yield and radiative rate constant from a measured lifetime;
  Common misconception: "phosphorescence is slow fluorescence"; In practice: FRET in a protein or a DNA
  experiment (registry source).

### 23.3 Lasers and photochemistry (4 pages)

- **Key idea:** A laser needs more molecules in an upper level than in a lower one, which stimulated
  emission then amplifies; light can also drive reactions, with a quantum yield counting product per
  photon.
- **Entry (historical episode):** the first laser, a ruby rod in 1960 (registry history entry), and why
  it needed three levels.
- **Subsections:**
  1. Turning a population upside down (stimulated emission; inversion; Math note: steady-state rate
     equations for level populations).
  2. Three-level and four-level lasers (why four is easier).
  3. What makes laser light special (coherence, monochromaticity, short pulses; pulsed lasers for fast
     kinetics, Section 10.1).
  4. Light-driven reactions (the quantum yield of a reaction; chain reactions with yields above one).
  5. Ozone and vision (stratospheric ozone formation and destruction; retinal isomerization).
- **Figures and tables:** Figure 1, three- and four-level schemes side by side; Figure 2, computed
  populations reaching inversion in a four-level scheme.
- **Boxes:** Worked example: the photon count and quantum yield of a photochemical reaction; Common
  misconception: "a laser makes light out of nothing" (energy bookkeeping of the pump); In practice:
  ozone and the ultraviolet the stratosphere removes (registry source).

---

## Chapter 24 Magnetic resonance

**Storyline of the chapter.** Nuclear spins in a field split into levels a tiny gap apart, and
radio waves at the Larmor frequency flip them (24.1); the electrons around each nucleus shift that
frequency and neighboring spins split it, which is how an NMR spectrum maps a molecule (24.2); pulses
and relaxation turn the same physics into modern NMR, MRI and, for unpaired electrons, EPR (24.3).

### 24.1 Nuclear spins in a magnetic field (4 pages)

- **Key idea:** A nucleus with spin is a small magnet whose levels split in a field; radio waves at the
  Larmor frequency flip it, and the tiny population difference sets the sensitivity.
- **Entry (striking number):** the gap NMR detects is less than a millionth of a bond energy (ratio from
  the script), and an excess of only a few nuclei per million makes the whole signal.
- **Subsections:**
  1. Nuclei with spin (spin quantum number I; magnetic moment; nuclear g-factor and magnetogyric ratio;
     by analogy with Section 17.3).
  2. Levels in a field and the resonance condition.
  3. A spin that precesses (the Larmor frequency; precession explained here, where it is first needed).
  4. Why stronger magnets see more (population difference; Math note: the small-x approximation).
- **Figures and tables:** Figure 1, the two levels of a proton against field strength with the
  resonance marked; Table 1, spins, magnetogyric ratios and natural abundances of common nuclei (registry).
- **Boxes:** Worked example: the resonance frequency of <sup>1</sup>H and <sup>13</sup>C in a given
  magnet, and the population excess; Common misconception: "the spins all line up with the field"; A
  look back (for the chapter): the first NMR signals of 1946 (only if an image under PD or CC BY fits).

### 24.2 Chemical shifts and spin–spin coupling (4 pages)

- **Key idea:** Electrons shield each nucleus by a few parts per million, which spreads a molecule's
  nuclei across the δ scale, and neighboring spins split each signal into a multiplet that counts them.
- **Entry (result first):** the NMR spectrum of ethanol: three signals in a 3:2:1 ratio, two of them split
  into patterns that say which group sits next to which.
- **Subsections:**
  1. Electrons that shield (shielding; the δ scale; why it is field-independent).
  2. What sets a shift (electronegativity, ring currents, typical ranges).
  3. Neighbors that split a signal (coupling constants; first-order multiplets; Math note: binomial
     coefficients and Pascal's triangle).
  4. Equivalent nuclei (chemical and magnetic equivalence; second-order spectra, briefly).
  5. Signals that merge (chemical exchange and coalescence as a rate measurement, Chapter 10).
- **Figures and tables:** Figure 1, a computed first-order spectrum of ethanol (or ethyl acetate) with
  the multiplets labeled; Figure 2, coalescence of two lines as the exchange rate rises (computed);
  Table 1, typical <sup>1</sup>H shifts.
- **Boxes:** Worked example: assigning a simple spectrum from shifts, integrals and multiplets; Quick
  example: a shift in hertz from δ and the spectrometer frequency; Common misconception: "the splitting
  comes from the protons on the same carbon"; In practice: a rate constant from coalescence (registry
  source).

### 24.3 Pulsed NMR, MRI, and EPR (4 pages)

- **Key idea:** A short radio pulse tips the net magnetization, whose decaying signal holds every
  frequency at once; relaxation times give MRI its contrast, and the same physics with electron spins is
  EPR.
- **Entry (striking application):** an MRI scanner tells gray matter from white without any dye, using
  only how fast the water protons forget a pulse.
- **Subsections:**
  1. The net magnetization and the rotating frame (the vector model; 90° and 180° pulses).
  2. A signal that holds every frequency (free-induction decay; the Fourier transform as splitting a
     signal into its frequencies, taught here beyond a Math note).
  3. Forgetting a pulse (longitudinal and transverse relaxation, *T*<sub>1</sub> and *T*<sub>2</sub>;
     Math note: exponential relaxation).
  4. Pictures from spins (MRI: field gradients, contrast from *T*<sub>1</sub> and *T*<sub>2</sub>).
  5. Unpaired electrons (EPR: the electron's g from Section 17.3; hyperfine coupling; radicals and spin
     labels) (decision 3: kept as a short subsection).
- **Figures and tables:** Figure 1, the magnetization tipped by a 90° pulse in the rotating frame (TikZ);
  Figure 2, a computed free-induction decay and its Fourier transform; Figure 3, an EPR hyperfine pattern
  (computed, the methyl radical).
- **Boxes:** Worked example: *T*<sub>1</sub> from an inversion-recovery series (computed data); Common
  misconception: "MRI images the protons' positions directly"; In practice: MRI contrast agents
  (registry source).

---

## Open points for the editor-in-chief

1. **Entries.** Each chapter mixes entry types as required; tell me which entries you would change.
2. **A look back boxes** (one per chapter at most) are proposed for Chapters 21, 23 and 24, each only if
   an image under PD or CC BY exists; they can be text only.
3. **Data that need sources** before packets: rotational and vibrational constants (NIST, CCCBDB),
   an HCl band and a Birge–Sponer data set, dye absorption spectra, a Stern–Volmer data set, NMR shifts
   and couplings for one molecule, Earth's outgoing infrared spectrum. The registry agents find them; a
   figure falls back to a computed or schematic version where no open data set exists.
4. **Interactive candidates** (HTML Try it): a rotational spectrum with a temperature slider (22.2), a
   Morse well with *x*<sub>e</sub> (22.3), the HCl band with resolution (22.4), coalescence with an
   exchange-rate slider (24.2), a free-induction decay and its spectrum (24.3).
