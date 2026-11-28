# Outline, Part III Quantum mechanics (Chapters 13–20, 162 pages)

**Titles changed after the book was written (2026-11-15, editor-in-chief):** the titles of
Chapters 19 and 20 and of Sections 18.1–20.4 were shortened to match the rest of the book (for
example "Bonds between two atoms", "Polyatomic molecules and computation", "Term symbols and Hund's
rules"), and two standard names were restored under the revised rule 4: Section 15.3 "The harmonic
oscillator" and Section 20.2 "Hückel theory and aromaticity". The current titles are in `book/src` and `work/chNN/chapter_plan.json`; the tables below
keep the titles the writers worked from.

Draft 1.2, 2026-11-13, approved by the editor-in-chief (all decisions below settled on
2026-11-13; see `spec/CHANGELOG.md`). Draft 1.1 added two of his requests to draft 1.0: one or two
sentences on relativistic effects in heavy atoms (Section 18.3) and an AI assistant as a helper
for the electronic-structure calculation (Section 20.4). Draft 1.2 makes that helper optional and
assumes only a free chat assistant. Part III belongs to
semester 2. Draft 0.2 was a revision of draft 0.1 (2026-11-11) after his comments of
2026-11-13: Chapter 13 gets more room and the additions he listed
(an opening section on waves, Fraunhofer lines, wave–particle duality, Wien's law with stars and
the cosmic background radiation, the time-dependent Schrödinger equation briefly, a short nod to Dirac notation and
Hilbert space, the Born interpretation with the Copenhagen interpretation), the rotation
material reminds students of the classical physics and explains the cross product, and the
one-electron atom gains the Stern–Gerlach story and Rydberg atoms. Chapters 13 and 14 of draft
0.1 are each split in two (see "The split of Chapters 13 and 14" below), so Part III now has eight chapters and every later chapter number rises by 2. Following
the approved Part II outline, "runnable Python in the web edition" is now static code and a
figure, a candidate for the interactives pass. The section titles, scope and math notes are
binding; page counts are targets (± 1 page per section).

**How pages are counted.** As in Part I: a section is 4–6 printed pages
(`spec/style_guide.md` §13); each chapter adds about 3 pages for its opener, chapter summary and
practice and challenges (4 pages for chapters with 18 or more section pages). Section pages plus that
overhead give the chapter totals below. They exceed the plan doc's 118 pages for Part III by
44, which raises the book's budget from about 594 to about 638 pages; Part I is printing at
about 87 percent of its budget, so the printed book still projects below the plan's 593 pages.

**Math notes** list the first use, in this chapter, of each technique the text explains
(`spec/style_guide.md` §5a). A later chapter that needs the same technique explains it again
briefly where it is first used there. Techniques that need more than four sentences and are not
in Chapter 0 (complex numbers, operators, the cross product, determinants, matrices and their
eigenvalues) are taught as part of the Scope of the section that first needs them.

**Classical physics is recalled, not assumed** (editor-in-chief, 2026-11-13). Where a quantum
model rests on a classical quantity (angular frequency, moment of inertia, angular momentum,
rotational energy, the cross product), the section first recalls the classical picture in a
paragraph or two, with the symbols the quantum treatment then uses.

**Semester 2 starts here.** Students arrive with Part I (Sections 1.2 and 4.1: the
Maxwell–Boltzmann distribution, *S* = *k*<sub>B</sub> ln *W*) and Part II, but no quantum
mechanics beyond general chemistry. Symbols follow `spec/notation.md` §5: *p* is momentum and
*Z* the atomic number throughout this part.

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 13 | The evidence for quanta | 4 | 19 | 4 | 23 |
| 14 | Wavefunctions, operators, and measurement | 4 | 19 | 4 | 23 |
| 15 | Confinement, tunneling, and vibration | 3 | 16 | 3 | 19 |
| 16 | Rotation and angular momentum | 3 | 14 | 3 | 17 |
| 17 | The one-electron atom | 3 | 16 | 3 | 19 |
| 18 | Electron configurations and the periodic table | 4 | 16 | 3 | 19 |
| 19 | Chemical bonding: valence-bond and molecular-orbital theory | 4 | 18 | 4 | 22 |
| 20 | Larger molecules and electronic-structure calculations | 4 | 17 | 3 | 20 |
| | **Part III** | **29** | **135** | **27** | **162** |

Draft 0.1 numbers, for reference: Chapters 13 and 14 of this draft were Chapter 13; Chapters 15
and 16 were Chapter 14; Chapters 17–20 were Chapters 15–18.

---

## Chapter 13 The evidence for quanta (23 pages)

*Why it matters (idea):* the color of a star gives its surface temperature, the faint
microwave glow left over from the early universe gives the temperature of space, and the dark
lines in sunlight name the elements of the Sun; classical physics explains none of these
readings, and one idea, that energy comes in quanta, explains all of them.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.1 | Waves: wavelength, frequency, and speed | 4 | A wave seen two ways: as a snapshot in space (wavelength *λ*) and as a history at one place (period *T*, frequency *ν* = 1/*T*); its speed as distance over time, built up from "one wavelength passes in one period": *c* = Δ*x*/Δ*t* = *λ*/*T* = *λν*; angular frequency *ω* = 2π*ν* and angular wavenumber *k* = 2π/*λ*, and why physicists use them (sin(*kx* − *ωt*) moves to the right at *ω*/*k*); the spectroscopist's wavenumber *ν̃* = 1/*λ* in cm<sup>−1</sup>, kept clearly apart from *k*; superposition, interference from a path difference, and standing waves (needed in Sections 13.4, 14.1 and 15.1); the electromagnetic spectrum from radio waves to X-rays, with the speed of light; every quantity explained in the flow of the text with a physical example (a water wave, a guitar string, visible light), never as a list of equations; interactive candidate: a traveling wave with sliders for *λ* and *ν* and a moving marker that shows Δ*x*/Δ*t* (static equivalent: a snapshot and a history side by side) | Taught here: the sine of an angle in radians; a function of position and time read as a snapshot (fixed *t*) and as a history (fixed *x*); radians per second versus cycles per second; reciprocal units (cm<sup>−1</sup>) |
| 13.2 | Light comes in packets | 5 | Blackbody radiation; the classical prediction and its failure at short wavelengths; Planck's quantization and his distribution; Wien's displacement law, read on the colors of stars (the Sun, a red and a blue star) and on the cosmic microwave background (about 2.7 K, peak near 1 mm); the photoelectric effect and the photon, *E* = *hν* = *ħω*; photon momentum; *h* and *ħ* = *h*/2π, and why the book writes each where it does | Limits of a function for small and large arguments (e<sup>*x*</sup> − 1 ≈ *x* recovers the classical result); finding the maximum of a function, solved numerically for Wien's law |
| 13.3 | Discrete energies in atoms and solids | 5 | Fraunhofer's dark lines in sunlight, briefly (absorption by atoms in the Sun's atmosphere; candidate image: Fraunhofer's own plate of the solar spectrum, decision 2); emission line spectra and the Balmer formula as data (explained in Section 17.1); line spectra as evidence of discrete energy levels; heat capacities of solids at low temperature: Einstein's model in outline, linking to the Debye *T*<sup>3</sup> law of Section 4.4 | A formula as a difference of two terms, 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T* |
| 13.4 | Electrons as waves | 5 | The de Broglie relation, *p* = *h*/*λ* = *ħk*; electron diffraction (Davisson and Germer, G. P. Thomson); the double-slit experiment with single electrons, the pattern built up one dot at a time; wave–particle duality and complementarity; why a baseball shows no diffraction, with numbers | Orders of magnitude from *λ* = *h*/*p*; interference from a path difference (Section 13.1), with sin *θ* ≈ *θ* for small angles |

## Chapter 14 Wavefunctions, operators, and measurement (23 pages)

*Why it matters (idea):* quantum mechanics predicts the lines of atomic spectra to as
many digits as they can be measured, yet it tells only how probable each outcome of a single measurement is; its rules fit
on one page, and this chapter states them, shows how to use them and says what they mean.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.1 | The Schrödinger equation | 5 | The time-independent Schrödinger equation, motivated from a standing wave and the de Broglie relation (not derived); the free particle; the time-dependent Schrödinger equation, briefly: how a wavefunction evolves, and why a stationary state has a probability density that does not change in time | Complex numbers: real and imaginary parts, complex conjugate, modulus, Euler's formula (taught here, beyond a Math note); the second derivative of sin *kx* and e<sup>i*kx*</sup>; separating the time from the position variable |
| 14.2 | What the wavefunction tells us | 5 | The Born interpretation: \|*ψ*\|<sup>2</sup> as a probability density; normalization; conditions on acceptable wavefunctions; the Copenhagen interpretation in brief (probabilities are fundamental, a measurement gives one outcome, complementarity) and the Bohr–Einstein debate; other interpretations exist and predict the same measurements (one sentence); the 1927 Solvay conference, where the debate took place, in words (its photograph is not free to use until 2033; decision 2) | Probability density and the probability of finding a particle in a region (an integral); normalizing a wavefunction |
| 14.3 | Operators and what a measurement returns | 5 | Operators and eigenvalue equations; the momentum and energy operators; Hermitian operators and why observables are real; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of the possible outcomes; a measurement leaves the system in an eigenstate | An operator as an instruction; the eigenvalue equation; orthogonal functions (the integral of a product vanishes) |
| 14.4 | Uncertainty, the postulates, and Dirac notation | 4 | Commutators; the Heisenberg uncertainty principle, with numbers for an electron in an atom and a baseball; the postulates collected in one table; a short, accessible nod to Dirac notation and Hilbert space: a wavefunction as a vector in a space of functions, ⟨*φ*\|*ψ*⟩ as shorthand for the overlap integral, ⟨*ψ*\|*Â*\|*ψ*⟩ for an expectation value (the book keeps writing integrals) | Expanding a commutator; vectors and the dot product as the picture behind ⟨*φ*\|*ψ*⟩ |

## Chapter 15 Confinement, tunneling, and vibration (19 pages)

*Why it matters (idea):* confining electrons to a few nanometers sets the color of a quantum
dot, letting them leak through a barrier lets a microscope image single atoms, and a quantum
spring explains why no molecule ever stops vibrating.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 15.1 | The particle in a box | 5 | The free particle revisited; the one-dimensional box: boundary conditions, energies and wavefunctions; zero-point energy (misconception: all motion stops at absolute zero); nodes; the correspondence principle at large quantum number; conjugated polyenes and the colors of cyanine dyes | Boundary conditions fix the allowed solutions; integrating sin<sup>2</sup> for normalization |
| 15.2 | Boxes in more dimensions and tunneling | 6 | Two- and three-dimensional boxes by separation of variables; degeneracy and how breaking the symmetry lifts it; quantum dots; a finite barrier: penetration into the forbidden region and tunneling; the scanning tunneling microscope and proton tunneling; the quantum corral as an In practice box, told without misrepresenting it: the ripples are not interfering atomic wavefunctions but the standing waves of the copper surface's own electrons (a nearly free two-dimensional electron gas in a surface state of Cu(111)), scattered by the iron atoms of the ring; the microscope maps the density of these electrons at energies near the Fermi energy; a particle in a circular box reproduces the main rings, but the real walls are leaky and partly absorbing, and a full description treats the iron atoms as scatterers (multiple-scattering models); the 48-atom ring built at IBM in 1993 described in words, with a CC BY 4.0 STM image of a circular corral on Ag(111) from an open-access paper beside our own computed circular-box figure, whose caption says what the model leaves out (decision 2) | Separation of variables (a product of functions); decaying exponentials; standing waves in a circle described in words (Bessel functions named, evaluated by the compute script as it evaluates sines) |
| 15.3 | Quantized vibration | 5 | The classical oscillator recalled: Hooke's law, the force constant, angular frequency *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup> and frequency, energy and turning points; reduced mass; the quantum oscillator: equally spaced energies with zero-point energy, wavefunctions, probability beyond the classical turning points; molecular vibrations as the main application (spectra in Chapter 22) | Frequency and angular frequency, *ω* = 2π*ν* (recalled briefly from Section 13.1); even and odd functions and their integrals; the Gaussian function |

## Chapter 16 Rotation and angular momentum (17 pages)

*Why it matters (idea):* the microwave spectrum of a molecule in interstellar space, the ring
currents of benzene and the shapes of atomic orbitals all follow from one quantity, angular
momentum, and from the rule that it comes in fixed amounts.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 16.1 | Motion on a ring | 5 | Classical rotation in a plane recalled: angle, angular velocity *ω*, moment of inertia *I* = *mr*<sup>2</sup>, angular momentum *L* = *Iω*, rotational energy *E* = *L*<sup>2</sup>/2*I* (in analogy to *p*<sup>2</sup>/2*m*); the particle on a ring: cyclic boundary condition, quantized angular momentum, the quantum number *m*<sub>*l*</sub>, two-fold degeneracy; π electrons of a cyclic molecule as a particle on a ring | Radians and angular velocity (recalling *ω* from Section 13.1, now for rotation); periodic functions and e<sup>i*mφ*</sup> |
| 16.2 | Angular momentum as a vector | 5 | The cross product: its size, the right-hand rule and its components; classical angular momentum **L** = **r** × **p**; the quantum operators for the components; why the components do not commute, so that only *L*<sup>2</sup> and *L*<sub>*z*</sub> have sharp values together; the vector model and space quantization | The cross product (taught here, beyond a Math note); components of a vector |
| 16.3 | Motion on a sphere and the rigid rotor | 4 | The particle on a sphere; spherical harmonics and the quantum numbers *l* and *m*<sub>*l*</sub>, with their shapes (the s, p and d patterns that return in Section 17.2); the rigid rotor, its energies and the moment of inertia of a diatomic molecule, as the model for molecular rotation (spectra in Chapter 22) | Spherical polar coordinates and the volume element |

## Chapter 17 The one-electron atom (19 pages)

*Why it matters (idea):* the hydrogen atom is the only atom whose Schrödinger equation is
solved exactly, and its orbitals are the alphabet in which all of chemistry's electronic
structure is written.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 17.1 | The energy levels and spectrum of hydrogen | 5 | The Coulomb potential; separating the radial from the angular motion (angular part from Section 16.3); energies proportional to −1/*n*<sup>2</sup>; the Rydberg constant; the Lyman and Balmer series (the Balmer formula of Section 13.3 explained); ionization energy; hydrogen-like ions and the *Z*<sup>2</sup> scaling; the reduced-mass correction | Spherical polar coordinates (again, briefly); an effective potential as the sum of two terms |
| 17.2 | Shapes and sizes of orbitals | 6 | The quantum numbers *n*, *l*, *m*<sub>*l*</sub> and their allowed values; radial wavefunctions and radial nodes; the radial distribution function and the most probable radius; the mean radius grows as *n*<sup>2</sup>; Rydberg atoms: at *n* near 100 an atom is about a micrometer across, the size of a bacterium (numbers from the compute script), made in laboratories with lasers (*n* of several hundred) and detected in interstellar gas by radio astronomy (*n* near 1000); real p and d orbitals as combinations of the complex ones; boundary-surface plots (misconception: electrons move in orbits like planets) | The volume of a thin spherical shell, 4π*r*<sup>2</sup>d*r*; finding a maximum by setting the derivative to zero; scaling with a power (*n*<sup>2</sup>) |
| 17.3 | Electron spin and the fine structure of spectra | 5 | The Stern–Gerlach experiment of 1922 and its story in an A look back box: the silver trace on the plate made visible only by sulfur from a cheap cigar, and the postcard Gerlach sent to Bohr with the photograph of the split trace (the photograph of the split trace is a firm candidate image, requested by the editor-in-chief, in its 1922 published form; license in decision 2; the story's details from a checked source in the registry); spin quantum numbers *s* and *m*<sub>*s*</sub>; spin magnetic moment; spin–orbit coupling and the quantum number *j*; the fine structure of hydrogen and the sodium D lines; selection rules Δ*l* = ±1 in words (parity); one-electron term symbols | Adding two angular momenta in the vector model |

## Chapter 18 Electron configurations and the periodic table (19 pages)

*Why it matters (idea):* the periodic table, written down from chemical behavior decades before
the electron was known, follows from two quantum rules: electrons repel each other, and no two
can share a state.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 18.1 | Variation and perturbation: two ways to approximate | 4 | Why most quantum problems need approximations; the variation principle: any trial function gives an energy at or above the true ground-state energy, so the best parameter is the one that minimizes it (a trial function for a system the student already knows, such as the particle in a box or the harmonic oscillator, compared with the exact answer); linear trial functions lead to secular equations (used again in Section 19.2); first-order perturbation theory: the energy shift as the average of a small extra term, with an example from Chapters 15–16 (a box with a sloped floor, or a slightly anharmonic oscillator); second order named, not developed; when to use which method | Minimizing a function of one parameter; an upper bound; expanding in a small parameter and keeping the first-order term |
| 18.2 | Two electrons: estimating the energy of helium | 4 | Why electron repulsion prevents an exact solution; the orbital approximation; the helium ground-state energy by both methods of Section 18.1: first-order perturbation theory, and the variation principle with an effective nuclear charge, each compared with experiment; what the effective nuclear charge means physically; shielding and penetration | Integrals over the coordinates of two electrons, in words; percent deviation from experiment |
| 18.3 | The Pauli principle and the order of filling | 4 | Indistinguishable electrons and antisymmetric wavefunctions; the Pauli exclusion principle; the two-electron Slater determinant; the building-up principle and its exceptions (Cr, Cu); periodic trends in ionization energy and atomic radius, with numbers; for heavy atoms, one or two sentences on relativistic effects: inner electrons move at a sizable fraction of the speed of light, the s orbitals contract, and this explains the color of gold and the low melting point of mercury (relativistic effects appear nowhere else in the book); exchange as a consequence of antisymmetry, qualitatively | The 2 × 2 determinant; swapping two rows changes the sign |
| 18.4 | Labeling atomic states: term symbols and Hund's rules | 4 | Russell–Saunders coupling; total *L*, *S*, *J*; term symbols for a configuration (carbon 2p<sup>2</sup>); Hund's rules; selection rules; singlet and triplet helium; atomic emission and absorption spectrometry in analysis | Counting microstates of a configuration |

## Chapter 19 Chemical bonding: valence-bond and molecular-orbital theory (22 pages)

*Why it matters (idea):* liquid oxygen hangs between the poles of a magnet and liquid nitrogen
pours straight through; the simple Lewis structures of the two molecules cannot explain the
difference, and molecular orbitals explain it in one diagram.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 19.1 | Potential-energy curves and the electron-pair bond | 4 | The Born–Oppenheimer approximation; the molecular potential-energy curve, bond length, *D*<sub>e</sub> and *D*<sub>0</sub>; valence-bond theory of H<sub>2</sub>: spin pairing and resonance in brief; σ and π bonds; hybridization and bond angles (sp, sp<sup>2</sup>, sp<sup>3</sup>) | Reading the minimum and curvature of a curve |
| 19.2 | One electron, two nuclei: the LCAO method | 5 | Linear combination of atomic orbitals; overlap, Coulomb and resonance integrals; the secular equations and the bonding and antibonding energies; why the antibonding orbital is raised more than the bonding one is lowered; the variation principle as the justification | Two linear equations and the condition that their determinant vanishes |
| 19.3 | Bond order and magnetism in diatomic molecules | 5 | σ and π molecular orbitals; g and u labels from inversion symmetry (named, not yet group theory); s–p mixing and the change in orbital order between N<sub>2</sub> and O<sub>2</sub>; bond order compared with bond lengths and dissociation energies; the paramagnetism of O<sub>2</sub>; photoelectron spectra as evidence for orbital energies | — |
| 19.4 | Unequal sharing: bonds between different atoms | 4 | Heteronuclear diatomic molecules: unequal atomic-orbital energies and coefficients; electronegativity (Pauling and Mulliken scales); dipole moments from the orbital picture, compared with measured values (HF, CO); the ionic limit | Weighted averages and normalization with two unequal coefficients |

## Chapter 20 Larger molecules and electronic-structure calculations (20 pages)

*Why it matters (idea):* a laptop now predicts the structure and vibrational frequencies of a
medium-sized molecule in minutes; knowing what the calculation assumes decides whether to trust
its numbers.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 20.1 | Two views of the same bonds: hybrids and delocalized orbitals | 4 | Hybrid (localized) and delocalized molecular orbitals as two views of one wavefunction; the molecular orbitals of H<sub>2</sub>O and its photoelectron spectrum; bond angles from orbital energies (a Walsh diagram for AH<sub>2</sub>, qualitatively) | A linear combination as a change of basis, in words |
| 20.2 | π electrons: delocalization and aromaticity | 4 | The Hückel approximations; secular determinants for ethene, butadiene and benzene; delocalization energy; aromaticity and the 4*n* + 2 rule; the HOMO–LUMO gap and the colors of polyenes, compared with the box model of Section 15.1 | Matrices and their eigenvalues; finding eigenvalues numerically (static code and a figure, a candidate for the interactives pass) |
| 20.3 | Mean-field orbitals and the choice of basis | 4 | The Hartree–Fock idea: each electron in the average field of the others; iterating to self-consistency; Slater and Gaussian basis functions; minimal, split-valence and polarized basis sets; Koopmans' theorem and ionization energies; what Hartree–Fock misses | Iterating to a fixed point; convergence |
| 20.4 | Beyond the mean field: correlation, density functionals and predictions | 5 | Correlation energy; post-Hartree–Fock methods named and ranked (MP2, coupled cluster); density functional theory in words (the density as the variable, exchange–correlation functionals); geometry optimization, vibrational frequencies and reaction energies; accuracy against computational cost; a worked calculation shown as input and output (static code; a candidate for the interactives pass); the book's own setup instructions are complete without any assistant; a short passage on a free AI chat assistant as an optional helper when something goes wrong: the student pastes the command or error message into the chat and copies the suggested fix back (no agent that runs commands on the student's computer, no paid plan, and no product named, since products change); the numbers come from the quantum chemistry program, never from the assistant, and the student checks them (the computed geometry against an experimental structure, the frequencies against a measured spectrum); one Practice item has students run the calculation, with or without an assistant, and record what they checked and how | Power-law scaling of cost with molecular size on a log–log plot |

---

## The split of Chapters 13 and 14 (approved)

**Approved by the editor-in-chief on 2026-11-13 ("approve D"):** Chapter 13 of draft 0.1 is
split into Chapters 13 and 14, and Chapter 14 of draft 0.1 into Chapters 15 and 16, so Part III
is Chapters 13–20 and the book ends with Chapter 27. Record of the options shown to him: A, no
split (143 pages, Chapters 13–18); B, Chapter 13 split only (155); C, Chapter 14 split only
(145); D, both split (157, recommended and approved; 162 after the approximation-methods
section of 2026-11-13 was added to Chapter 18 and Section 15.2 grew by a page for the quantum
corral).

**Numbers that change with the split** (not edited here; for the editor-in-chief or the session
that owns each file):
- Plan doc: Part III 13–18 becomes 13–20, Part IV 19–22 becomes 21–24, Part V 23–25 becomes
  25–27; Part III pages 118 become 162, and the semester-2 chapter count rises from 13 to 15.
- `CLAUDE.md` (book structure line) and `spec/formatting.md` §1 (items 5 and 6, "the
  quantitative treatment is Chapter 25") carry the same chapter ranges; `spec/notation.md` §8
  names Chapter 24 twice (the *q* and *Q* rows; it becomes Chapter 26).
- Approved outlines: `outline/part1_thermodynamics.md` names Chapter 23 twice (becomes 25);
  `outline/part2_kinetics.md` names Chapter 25 three times (becomes 27) and Chapter 21 twice
  (becomes 23).
- Written sections: `book/src` has three references to Chapter 23 (becomes 25).
- `outline/part4_spectroscopy.md` and `outline/part5_statmech.md` are renumbered in this
  revision (Chapters 21–24 and 25–27), with their references into Part III.

## From the first quanta to the hydrogen atom: pages compared with Atkins

The editor-in-chief finds this stretch too short in Atkins and wants it longer here. Atkins
12th edition, from its published table of contents (another printing puts Focus 8 two
pages earlier, which does not change the spans): Topics 7A–7F, 54 pages; end-of-Focus-7
exercises, 12; Topic 8A Hydrogenic atoms, 12 (with its checklists); together 66 pages of Topic
text, and 81 for the whole span, pp. 237–317, with the exercises and the Focus openers. Atkins treats spin only later, in Topics 8B and
8C.

| Span | Text pages | With chapter overhead (ours) or exercises and openers (Atkins) |
| --- | --- | --- |
| Atkins 12th, 7A–8A | 66 | 81 |
| Draft 0.1, Chapters 13–15 | 51 | 61 |
| Draft 0.2, Chapters 13–17 | 84 | 101 |
| Draft 0.2, without the spin section 17.3 (as Atkins counts) | 79 | 96 |

To reach these numbers, Section 13.1 on waves was added and five sections that draft 0.2 first
set at 4 pages are now 5 or 6: 13.3, 13.4, 14.2, 15.2 (6, with the quantum corral) and 16.2, each with more than four topics or with material the editor-in-chief
added. Our pages are targets: if this stretch printed at the 87 percent Part I is printing at,
the 84 text pages would come to about 73, above Atkins's 66 but not by much. Writers
in Chapters 13–17 should therefore write to the word target (`spec/style_guide.md` §13) rather
than stop early. The page sizes of the two books were not compared.

---

## Title check

Checked on 2026-11-11 against Atkins (12th ed.), Engel & Reid (4th ed.; quantum sections from
the 2nd ed.), McQuarrie & Simon and Levine (6th ed.); sources, method and the limits of the
check are recorded once, in the Title check section of `outline/part2_kinetics.md`. Numbers in
this section are those of draft 0.1 unless marked.

**Renamed in this file (draft 0.1):**

| No. (0.1) | Draft title | Closest title found | New title |
| --- | --- | --- | --- |
| 13 | Origins and postulates of quantum mechanics (plan doc) | "The origins of quantum mechanics" (Atkins 7A); "Some Postulates and General Principles of Quantum Mechanics" (McQuarrie & Simon 4); "The Quantum-Mechanical Postulates" (Engel & Reid 3) | Quanta and wavefunctions (draft 0.1; split in draft 0.2) |
| 14.1 | The particle in a box | "The Particle in a One-Dimensional Box" (Engel & Reid; Levine); "The Schrödinger Equation and a Particle in a Box" (McQuarrie & Simon 3) | Why confinement quantizes energy (draft 0.1); restored to "The particle in a box" in draft 0.2 by the editor-in-chief (standard name) |
| 14.3 | The harmonic oscillator | "The harmonic oscillator" (Atkins 7E.1), identical | Quantized vibration |
| 14.4 | Rotation in a plane | "Rotation in two dimensions" (Atkins 7F.1); "... for Rotation in Two Dimensions" (Engel & Reid 7.2) | Motion on a ring |
| 14.5 | Rotation in three dimensions | "Rotation in three dimensions" (Atkins 7F.2), identical | Motion on a sphere and angular momentum (draft 0.1; split in draft 0.2) |
| 15 | The hydrogen atom (plan doc) | "The Hydrogen Atom" (Engel & Reid 9; McQuarrie & Simon 6), identical | The one-electron atom |
| 15.2 | Atomic orbitals and their shapes | "Atomic orbitals and their energies" (Atkins 8A.2) | Shapes and sizes of orbitals |
| 16 | Many-electron atoms (plan doc) | "Many-electron atoms" (Atkins 8B; Engel & Reid 10), identical | Electron configurations and the periodic table |
| 16.1 | Helium: approximating what cannot be solved exactly | "The Schrödinger Equation for the Helium Atom Cannot Be Solved Exactly" (McQuarrie & Simon 6-7); "Helium: The Smallest Many-Electron Atom" (Engel & Reid 10.1) | Two electrons: estimating the energy of helium |
| 16.2 | The Pauli principle and the building-up of atoms | "The building-up principle" (Atkins 8B) | The Pauli principle and the order of filling |
| 16.3 | Term symbols and atomic spectra | "Atomic Term Symbols Are Used to Describe Atomic Spectra" (McQuarrie & Simon 8); "Atomic spectra" (Atkins 8C) | Labeling atomic states: term symbols and Hund's rules |
| 17.1 | Potential-energy curves and valence-bond theory | "Valence-bond theory" (Atkins 9A) | Potential-energy curves and the electron-pair bond |
| 17.2 | Molecular orbitals of the hydrogen molecule-ion | "Molecular orbital theory: the hydrogen molecule-ion" (Atkins 9B) | One electron, two nuclei: the LCAO method |
| 17.3 | Second-period diatomic molecules | "Period 2 diatomic molecules" (Atkins 9C) | Bond order and magnetism in diatomic molecules |
| 17.4 | Polar bonds | "Polar bonds and electronegativity" (Atkins 9D.1) | Unequal sharing: bonds between different atoms |
| 18 | Polyatomic molecules and computational chemistry (plan doc) | "Computational chemistry" (Atkins 9F; Engel & Reid 15); "Bonding in Polyatomic Molecules" (McQuarrie & Simon 10) | Larger molecules and electronic-structure calculations |
| 18.1 | Localized and delocalized orbitals in polyatomic molecules | "How Different Are Localized and Delocalized Bonding Models?" (Engel & Reid 13.6) | Two views of the same bonds: hybrids and delocalized orbitals |
| 18.2 | π electrons and the Hückel method | "The Hückel approximation" (Atkins 9E.1); "... Conjugated and Aromatic Molecules: The Hückel Model" (Engel & Reid 13.7) | π electrons: delocalization and aromaticity |
| 18.3 | Self-consistent fields and basis sets | "Self-consistent field orbitals" (Atkins 8B.4) and "Basis functions and basis sets" (Atkins 9E.3) | Mean-field orbitals and the choice of basis |
| 18.4 | Electron correlation, density functional theory and computed properties | "Electron correlation" and "Density functional theory" (Atkins 9E.3; 9F.5) | Beyond the mean field: correlation, density functionals and predictions |

**New titles in draft 0.2** (2026-11-13, same sources and method; numbers of draft 0.2):

| No. | Title | Closest title found | Verdict |
| --- | --- | --- | --- |
| 13 | The evidence for quanta | none close | clear |
| 13.1 | Waves: wavelength, frequency, and speed | "Classical Waves and the Nondispersive Wave Equation" (Engel & Reid 2.2, 2nd ed.); "Time- and frequency-domain signals" (Atkins) | clear |
| 13.2 | Light comes in packets | none close | clear |
| 13.3 | Discrete energies in atoms and solids | "Cohesive Energies of Solids" (Levine), unrelated | clear |
| 13.4 | Electrons as waves | none close | clear |
| 14 | Wavefunctions, operators, and measurement | "Operators and observables" (Atkins 7C) | clear |
| 14.1 | The Schrödinger equation | "The Schrödinger equation" (Atkins 7B.1); "The Schrödinger Equation" (Engel & Reid 2), identical | kept: the standard name of an equation, under the title principle of 2026-11-12 |
| 14.2 | What the wavefunction tells us | "The Physical Meaning Associated with the Wave Function" (Engel & Reid); "The wavefunctions" (Atkins) | clear |
| 14.3 | Operators and what a measurement returns | "Operators and observables" (Atkins 7C) | clear |
| 14.4 | Uncertainty, the postulates, and Dirac notation | "The uncertainty principle" and "The postulates of quantum mechanics" (Atkins 7C.3, 7C.4) | clear; standard names joined in our own order |
| 15 | Confinement, tunneling, and vibration | "Confined motion in two and more dimensions" (Atkins 7D.3) | clear |
| 16 | Rotation and angular momentum | "Quantization of angular momentum" (Atkins 7F.1); "Angular Momentum" (Levine) | clear; standard names |
| 16.2 | Angular momentum as a vector | "Angular momentum" (Atkins 7F.2; Levine) | clear; standard name with our own wording |
| 16.3 | Motion on a sphere and the rigid rotor | "(Optional Review) Angular Motion and the Classical Rigid Rotor" (Engel & Reid 7.7) | clear |
| 18.1 | Variation and perturbation: two ways to approximate | "Approximation Methods" (McQuarrie & Simon 7); "The variation principle" (Atkins 9D.2); "Both Perturbation Theory and the Variational Method Can Yield Excellent Results for Helium" (McQuarrie & Simon 8-2) | clear; standard names with our own wording |

Unchanged titles keep their draft 0.1 verdicts under their new numbers (15.1–15.3, 16.1,
17.1–17.3, 18.2–18.4, Chapters 17–20 and their other sections).

## Decisions for the editor-in-chief

**All decisions settled by the editor-in-chief (2026-11-13).** Decisions 1, 3, 5 and 10 and
old decision 4 (Dirac notation: a short, accessible nod in Section 14.4; the book keeps writing
integrals) as recorded below; decisions 2, 4, 6–9 and 11 by accepting the orchestrator's
recommendations: the image choices in decision 2 (for the corral, the CC BY 4.0 Ag(111) image
with our computed figure); the renamed titles of Chapters 18 and 20; symmetry after bonding,
software chosen later, the topics left out of version 1 and the symbols to propose (6–9; he may
revisit 6–8); the waves section as a full 4-page section (11). The items below keep the
draft's wording, with the outcome added.

1. **Split Chapters 13 and 14:** settled, option D approved (2026-11-13).
2. **Historical images:** settled as recommended below (2026-11-13). License status below;
   each would still be checked on its file page and recorded in `registry/images.json` by the
   writer (`spec/figures_and_accessibility.md` §1a: public domain in the US and in the country of
   origin, or CC0 or CC BY; CC BY-SA case by case). Checked on 2026-11-13 on the Commons file
   pages and the holders' catalogs:
   - **Fraunhofer's solar spectrum (Section 13.3): usable.** Fraunhofer died in 1826, so the
     work is public domain everywhere. Cleanest file: "Fraunhofer solar spectrum with sodium D
     line, 1817" on Wikimedia Commons (black and white, the region around the sodium D lines,
     from his 1817 paper; tagged public domain in the US and in the country of origin). The
     hand-colored original etching with his eye-sensitivity curve (Deutsches Museum archive,
     also on Commons) is tagged CC BY-SA 4.0 by the museum and the uploader; that claim covers
     only the reproduction and is probably not enforceable (US law; German §68 UrhG since
     2021), but the safe route is to use it under CC BY-SA with credit, a case-by-case choice.
     The Commons file named "Fraunhofer lines.jpg" is a modern diagram, not his drawing.
   - **Solvay conference photograph, 1927 (Section 14.2): not usable now.** Public domain in
     the US (published 1927), but the photographer, Benjamin Couprie, died in 1962 (one
     source), so it is protected in Belgium until January 1, 2033. All Commons copies are
     tagged "public domain" for a wrong reason and are under an open deletion request since
     August 2026. The draft names the conference in words; a later edition can add the photo.
   - **Stern–Gerlach split trace (Section 17.3): usable with a caveat, as the figure published
     in 1922, not the postcard.** The postcard to Bohr (Niels Bohr Archive) was unpublished
     in 1922 and Gerlach died in 1979, so it is protected until 2050; Commons has no copy. The
     photograph of the split trace published by Gerlach and Stern in *Zeitschrift für Physik*
     in 1922 is public domain in the US. In Germany it is public domain if it counts as a
     simple photograph (protection of 50 years from publication, §72 UrhG), which a record of
     a silver deposit on a plate likely is, but German courts set a low bar for a
     photographic work (life plus 70, again 2050). Not on Commons; we would scan it from the
     journal ourselves. Not verified: whether the published picture is the same as the one on
     the postcard. Recommendation: use the published figure; the postcard and the cigar story
     are told in words.
   - **Quantum corral (Section 15.2), requested by the editor-in-chief: the IBM image is not
     usable.** IBM never released the 1993 image of the 48-iron-atom ring on Cu(111) under a
     free license; English Wikipedia hosted it in 2008 under a permission from IBM that was
     then treated as non-free, and deleted it in 2012; IBM's site terms forbid reuse, and the
     figure in *Science* also carries the journal's rights. Commons has no copy. A permission
     route exists (IBM newsroom or IBM Research Almaden communications), but only a CC BY
     release would meet our rule. Proposed instead, both usable now:
     (a) **NIST's elliptical corral of cobalt atoms on Cu(111)** (Commons "Co ellipse.png",
     about 2004), public domain as a work of the US government (not verified: that all four
     NIST authors were federal employees); same surface, same standing waves of surface
     electrons;
     (b) **our own figure**, the electron density of a particle in a circular box of the IBM
     corral's radius, from the section's compute script, beside a line plot across the
     diameter. Its caption must say what the model leaves out: the real ring is a leaky,
     partly absorbing wall of individual atoms, and the microscope maps the density of
     surface electrons near the Fermi energy, so the box gives the rings' spacing but not
     their exact heights. The 1993 paper goes into the registry like every source, not into
     the text (`CLAUDE.md` rule 7).
     Also found: CC BY 4.0 STM images of a 12-atom circular corral on Ag(111) in an open-access
     *Nature Communications* paper (2020), usable if the figure carries no third-party credit;
     and a CC BY-SA photograph of a sculpture modeled on the IBM figure (not recommended).
     **Decided (2026-11-13):** the CC BY 4.0 Ag(111) corral image (the writer checks the
     figure for a third-party credit line and records it in `registry/images.json`), beside our
     own computed circular-box figure with a caption on what the model leaves out. The NIST
     ellipse is recorded as an alternative only, its public-domain status not verified.
3. **Mathematics for the second semester:** settled (2026-11-13, "yes"). Complex numbers (14.1),
   operators (14.3), the cross product (16.2), determinants (18.3, 19.2) and matrix eigenvalues
   (20.2) are taught inside those sections.
4. **Four chapter titles differ from the plan doc** (draft 0.1 Chapters 13, 15, 16, 18),
   renamed by the title check above: "The hydrogen atom" and "Many-electron atoms" are chapter
   titles word for word in Engel & Reid and elsewhere, and the other two join commercial titles
   (Atkins Topic 7A "The origins of quantum mechanics"; Atkins Topic 9F "Computational
   chemistry"). Approve the new titles, or keep the plan doc's. **Settled (2026-11-13):** the
   editor-in-chief keeps "The one-electron atom" (Chapter 17) and approves "Electron
   configurations and the periodic table" (18) and "Larger molecules and electronic-structure
   calculations" (20); draft 0.1's Chapter 13 title is gone with the split.
5. **Approximation methods:** settled (2026-11-13). The variation principle and first-order
   perturbation theory get their own 4-page section (18.1), applied to helium in Section 18.2;
   term symbols stay in Chapter 18 (Section 18.4). Chapter 18 grows from 15 to 19 pages.
6. **Symmetry comes after bonding** (Chapter 21). Chapters 19 and 20 use the labels σ, π, g and
   u descriptively; Section 21.3 revisits the H<sub>2</sub>O orbitals with group theory.
7. **Computational chemistry software** for the worked calculation in Section 20.4 is a choice
   for the part editor; the print edition shows the input and the output. Added in draft 1.1
   (editor-in-chief, 2026-11-13: "we are in the LLM age"): ease of installation on Windows, Mac
   and Linux is a criterion for the choice, and students may use an AI assistant for setup
   (Section 20.4). Draft 1.2 (editor-in-chief: "do we assume too much for this AI assistant?
   students might use free versions"): the setup instructions stand on their own; the assistant
   is an optional free chat helper; and the package and route that need the least installing
   are preferred, including a free browser notebook if it needs no paid account.
8. **Left out of version 1:** the classical wave equation as a separate topic, entanglement and
   quantum information, time-dependent perturbation theory beyond the transition dipole of
   Chapter 22, and relativistic effects, except one or two sentences on heavy atoms in Section
   18.3 (added in draft 1.1: "we can add sentence or two for heavy atoms").
9. **Symbols to propose in `spec/notation.md`:** Coulomb and resonance integrals *α* and *β*
   (*β* is 1/*k*<sub>B</sub>*T* in Part V, *α* the expansion coefficient in Part I; different
   parts), effective nuclear charge *Z*<sub>eff</sub>, Rydberg constant *R*<sub>∞</sub>
   (not *R*, the gas constant), radial wavefunction (*R*<sub>*n,l*</sub> collides with the gas
   constant; propose *R*<sub>*nl*</sub>(*r*) with a note), spherical harmonics
   *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>, total quantum numbers *L*, *S*, *J* (total spin
   *S* in Section 18.4 and the overlap integral *S* in Section 19.2 never meet in one section,
   which `spec/notation.md` §8 allows), the angular momentum operator, force constant
   *k*<sub>f</sub> (not *k*, the rate constant), angular velocity and angular frequency *ω*,
   moment of inertia *I*, angular momentum **L** (bold vector) and *L* (magnitude; also the
   total orbital quantum number of Section 18.4), Dirac brackets.
10. **Standard names under the title principle** (new in draft 0.2). Draft 0.1 renamed some
    titles that are standard names of models, before the editor-in-chief's title principle of
    2026-11-12 (keep standard names even when a commercial heading matches). Under that
    principle these could return: "The particle in a box" (15.1), "The harmonic oscillator"
    (15.3), "The hydrogen atom" (Chapter 17). **Settled (2026-11-13):** 15.1 returns to "The
    particle in a box" (a standard name, kept under the title principle although Engel & Reid
    and Levine use near-identical headings); 15.3 stays "Quantized vibration" and Chapter 17
    stays "The one-electron atom"; no other standard-name reverts.
11. **A section on waves (13.1)** (new in draft 0.2, at the editor-in-chief's request). It costs 5
    pages: the 4-page section, and one more page of chapter overhead because Chapter 13 now has
    19 section pages. The pages are added to the book, not taken from another section. A
    cheaper alternative is one page on waves at the start of Section 13.2 (which grows to 6
    pages; 1 page added in all), but one page cannot build up each quantity with an example
    and leaves superposition and standing waves to Sections 13.4 and 14.1.

The decisions of draft 0.1 are renumbered: old 1 is now 3, old 2 is 4, old 3 is 5, old 5–8
are 6–9; old 4 is settled. Decisions 6–9 and 11 are approved as written (2026-11-13; the
editor-in-chief may revisit 6–8), the waves section as a full 4-page section.

**Decision added 2026-11-14 (editor-in-chief):** the electronic-structure program for Chapter 20 is
Psi4 (open source, free, Python-driven). Section 20.4's setup instructions and worked
calculation use Psi4; Section 20.3 uses Psi4 where it shows a calculation. Static listings only
(no runnable code in the book).
