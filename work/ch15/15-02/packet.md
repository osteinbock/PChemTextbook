# Section packet: 15.2 Boxes in more dimensions, and tunneling

Chapter 15 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 15 are written at once. You work only in your sandbox
`sandboxes/s152/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and classical physics is recalled, not assumed
(outline header). This is the longest section of Chapter 15 and the one with a third-party image.

## 1. Assignment

- **Section:** 15.2 *Boxes in more dimensions, and tunneling*, Chapter 15 *Confinement, tunneling and
  vibration*, the second of three.
- **Length:** the outline gives 6 pages (one more than draft 0.2 gave it, for the quantum corral); word target
  6 × 800 = 4,800 words ± 20 percent (3,840–5,760) including boxes, not counting Practice items, Challenges and
  solutions (`spec/style_guide.md` §13). Aim for the target itself: the outline asks the writers of Chapters 13–17
  to write to the word target rather than stop early. A writer who ends below it says why in the writer note. A
  fair split: about 300 words on the entry and lead; 450 on the two-dimensional box by separation of variables
  (Math note 1); 450 on degeneracy, the square and the cube, and its lifting (Table 1); 450 on quantum dots with
  the Quick example; 550 on the finite barrier, the decaying exponential (Math note 2) and the forbidden region,
  with Figure 1; 450 on transmission through a thin barrier and the misconception; 650 on the scanning tunneling
  microscope, its first measurement and the Worked example; 450 on hydrogen tunneling in lipoxygenase; 750 on
  the In practice box on the quantum corral (Math note 3 inside it or just before it) with Figures 2 and 3.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 15.2 | Boxes in more dimensions, and tunneling | 6 | Two- and three-dimensional boxes by separation of variables; degeneracy and how breaking the symmetry lifts it; quantum dots; a finite barrier: penetration into the forbidden region and tunneling; the scanning tunneling microscope and proton tunneling; the quantum corral as an In practice box, told without misrepresenting it: the ripples are not interfering atomic wavefunctions but the standing waves of the copper surface's own electrons (a nearly free two-dimensional electron gas in a surface state of Cu(111)), scattered by the iron atoms of the ring; the microscope maps the density of these electrons at energies near the Fermi energy; a particle in a circular box reproduces the main rings, but the real walls are leaky and partly absorbing, and a full description treats the iron atoms as scatterers (multiple-scattering models); the 48-atom ring built at IBM in 1993 described in words, with a CC BY 4.0 STM image of a circular corral on Ag(111) from an open-access paper beside our own computed circular-box figure, whose caption says what the model leaves out (decision 2) | Separation of variables (a product of functions); decaying exponentials; standing waves in a circle described in words (Bessel functions named, evaluated by the compute script as it evaluates sines) |

  **"Proton tunneling" becomes "hydrogen tunneling"** (registry flag N8 and the registry note): the only stored
  enzyme example, soybean lipoxygenase, transfers a hydrogen atom, a proton and an electron moving together,
  and its source calls it hydrogen tunneling. Say so in a clause; never call it proton tunneling.

  The title check found the chapter title "clear" (closest: Atkins 7D.3 "Confined motion in two and more
  dimensions"). Avoid these subsection headings (Atkins 7D–7E, Levine 2–3, Engel & Reid 4–5, from memory, not
  from a checked contents page; the style checker checks): "Confined motion in two and more dimensions",
  "Motion in two dimensions", "Motion in three dimensions", "The particle in a three-dimensional box",
  "Degeneracy" alone, "Tunnelling" or "Tunneling" alone, "Tunneling through a barrier", "The scanning tunneling
  microscope" alone, "Penetration into a barrier". Standard names ("Quantum dots", "Separation of variables")
  are acceptable; headings that state the physics are better ("Energies that add, one direction at a time",
  "Equal sides, equal energies", "Color set by size", "Inside a wall", "Through a thin wall", "A current that
  measures a distance", "Hydrogen through the barrier").
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch15_opener.tex` is the orchestrator's,
  do not edit it): "confining electrons to a few nanometers sets the color of a quantum dot, letting them leak
  through a barrier lets a microscope image single atoms, and a quantum spring explains why no molecule ever
  stops vibrating." **You deliver its first two clauses**: the dot's color from its size (with the stored
  1.8–3 eV and 12–115 Å, §5) and the microscope (the current through a vacuum gap of about 1 nm, sensitive enough
  that a tip of a single atom images single atoms, §5). Keep "a few nanometers" consistent with the stored sizes.

## 2. Neighbors

**Who owns what in Chapters 13–15.** Chapters 13 and 14 and the other two sections of Chapter 15 are
written at the same time as yours. In SB they are heading-only placeholders, so cite them only as
`Section~\ref{…}`, never their equations, figures, boxes or `\val` keys. What each will establish comes
from the approved outline; if a merged section later differs, the chapter reader reconciles.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency *ν* = 1/period, speed *λν*; angular frequency *ω* = 2π*ν* and angular wavenumber *k* = 2π/*λ*; the wavenumber *ν̃* = 1/*λ* in cm⁻¹; superposition, interference, **standing waves** (named there as needed in 15.1); the sine in radians | 13.1 `sec-ch13-waves` |
| Blackbody radiation, Planck, Wien; the photon, *E* = *hν* = *ħω*; *h* and *ħ* = *h*/2π and why the book writes each where it does | 13.2 `sec-ch13-photons` |
| Line spectra as evidence of discrete levels; the Balmer formula as data; **Einstein's model of a solid in outline** (oscillators that take up energy in steps *hν*; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T*, a Math note there) | 13.3 `sec-ch13-discrete` |
| The de Broglie relation *p* = *h*/*λ* = *ħk*; electron diffraction; the double slit; why a baseball shows no diffraction | 13.4 `sec-ch13-matterwaves` |
| The time-independent Schrödinger equation (motivated, not derived); **the free particle** (e<sup>i*kx*</sup>, sin *kx*); complex numbers and Euler's formula (taught there); the second derivative of sin *kx* and e<sup>i*kx*</sup>; the time-dependent equation and stationary states | 14.1 `sec-ch14-schrodinger` |
| The Born interpretation, \|*ψ*\|² as a probability density; normalization; **conditions on acceptable wavefunctions** (continuous, single-valued, finite); the probability of finding a particle in a region as an integral; Copenhagen in brief | 14.2 `sec-ch14-born` |
| Operators and eigenvalue equations; the momentum operator −i*ħ* d/d*x* and the Hamiltonian; Hermitian operators; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of outcomes | 14.3 `sec-ch14-operators` |
| Commutators; the uncertainty principle with numbers for an electron in an atom and a baseball; the postulates in one table; a nod to Dirac notation | 14.4 `sec-ch14-uncertainty` |
| **The free particle revisited; the one-dimensional box with infinite walls: boundary conditions, *E*<sub>*n*</sub> = *n*²*h*²/8*mL*², normalized sine wavefunctions, nodes; zero-point energy (term) and the misconception "all motion stops at absolute zero"; the correspondence principle (term); cyanine dyes and the polyene β-carotene as boxes of π electrons; Math notes on boundary conditions and on ∫sin²** | **15.1** `sec-ch15-box` |
| **Two- and three-dimensional boxes by separation of variables; degeneracy (term) and its lifting; quantum dots; a finite barrier, the decaying exponential, penetration into the classically forbidden region (term) and tunneling (term); the scanning tunneling microscope; hydrogen tunneling in an enzyme; the quantum corral (In practice), with the circular box and Bessel functions named** | **15.2** `sec-ch15-tunneling` |
| **The classical oscillator recalled (Hooke's law, force constant, *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup>, turning points); reduced mass for a vibrating pair; the quantum oscillator: *E*<sub>*v*</sub> = (*v* + ½)*hν*, its zero-point energy, wavefunctions (Hermite polynomials named) and the probability beyond the turning points; molecular vibrations of diatomic molecules (force constants, zero-point energies, isotopes)** | **15.3** `sec-ch15-oscillator` |
| Rotation: the particle on a ring (no zero-point energy, a point 16.1 makes against 15.1), angular momentum as a vector, the particle on a sphere and the rigid rotor (moments of inertia of diatomics, using 15.3's reduced mass) | Chapter 16, written in parallel |
| Variation and perturbation methods tried on the box and the oscillator; Hückel theory and the colors of polyenes compared with the box of 15.1; vibrational spectra, force constants in wavenumbers and anharmonicity; the statistical treatment of vibrational and translational states; kinetic isotope effects and tunneling corrections in rate theory | 18.1, 20.2, 22.3, 25.3–25.4, 27.2 (later; no pointers to them) |

**Chapter 15's shared examples, so that no calculation is done twice.** 15.1: an electron in a box of
molecular size, cyanine dyes and β-carotene, a gas molecule in a box of laboratory size. 15.2: square
and cubic boxes, CdSe quantum dots, the STM gap, H against D through a barrier, soybean lipoxygenase,
the Cu(111) and Ag(111) corrals. 15.3: every diatomic molecule (H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO,
N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>), nuclide masses, reduced masses, force constants and vibrational
zero-point energies.

**One set of rules for the whole chapter** (all three packets carry them):

- **Units.** Bond lengths in pm (as Chapter 0 prints the ethane bond), boxes, dots, gaps and corrals in nm;
  the registry stores Å: convert in the script and never print Å. Energies of electrons in eV (meV for
  surface states), with J where a derivation is in SI; energies of molecular motion per molecule in J (or zJ)
  and per mole in kJ mol⁻¹; frequencies in Hz with prefixes; masses in kg in derivations and nuclide masses
  in u (the unified atomic mass unit, *m*<sub>u</sub>, named once). The registry stores vibrational constants
  in cm⁻¹ (wavenumbers, 13.1's *ν̃*): convert in the script with *ν* = *cν̃* and print cm⁻¹ at most once per
  quantity, beside the frequency; wavenumber spectroscopy belongs to Chapter 22.
- **Temperatures as stored.** Room-temperature comparisons with *k*<sub>B</sub>*T* at 298 K (25 °C; write
  298.15 K only where the standard temperature is meant, `spec/formatting.md` §7); the corrals at 4 K
  (Cu(111)) and about 4.7 K (Ag(111)); lipoxygenase at 30 °C (303 K). Never print a temperature the
  registry does not hold.
- **Constants.** *h*, *c*, *e*, *k*<sub>B</sub>, *N*<sub>A</sub>, *m*<sub>e</sub>, *m*<sub>p</sub>, *m*<sub>u</sub>
  from `constants`; *ħ* = *h*/2π computed (no stored *ħ*); *R* = *k*<sub>B</sub>*N*<sub>A</sub> where needed.
  A shared intermediate the registry agent checked: *ħ*²/2*m*<sub>e</sub> = 3.80998 eV Å² (convert to nm²).
- **Measured against computed.** Absorption maxima, band gaps, barrier heights, corral radii, surface-state
  energies, vibrational constants and kinetic isotope effects are measured; box energies, model wavelengths,
  decay constants, force constants and zero-point energies are computed. Captions and text say which, and
  a computed curve says what it was computed for ("computed for a box of length …").
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with mantissa and exponent as two
  keys. In matplotlib labels write °, * and ħ as plain Unicode characters, never mathtext.
- **Symbols shared by the chapter** (details in each packet's §4): *L* is the box length in Chapter 15 only
  (Chapter 16 uses *L* for angular momentum, so the two never meet in a section); *V*(*x*) is the potential
  energy (no volume appears in Chapter 15; write "the volume of the box" in words if needed); a degeneracy is
  written in words ("twofold degenerate"), because the symbol *g* is reserved for Part V and the *g*-factor
  of Part IV (`spec/notation.md` §8); *m* is the particle's mass, *m*<sub>e</sub> the electron's, *μ* the reduced
  mass; an effective mass is *m*<sub>eff</sub>, never *m*\* (the asterisk is the complex conjugate).
- **Words.** "Tunneling", "tunneled" (US spelling, one *l*); "hydrogen tunneling" for the enzyme (the stored
  example moves a hydrogen atom, not a bare proton; registry flag N8); "zero-point energy" with a hyphen.

**The sections before and after yours, verbatim from the outline.** Before: 15.1, "The particle in a box | 5 |
The free particle revisited; the one-dimensional box: boundary conditions, energies and wavefunctions;
zero-point energy (misconception: all motion stops at absolute zero); nodes; the correspondence principle at
large quantum number; conjugated polyenes and the colors of cyanine dyes | Boundary conditions fix the allowed
solutions; integrating sin<sup>2</sup> for normalization". After: 15.3, "Quantized vibration | 5 | The classical
oscillator recalled: Hooke's law, the force constant, angular frequency *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup> and
frequency, energy and turning points; reduced mass; the quantum oscillator: equally spaced energies with
zero-point energy, wavefunctions, probability beyond the classical turning points; molecular vibrations as the
main application (spectra in Chapter 22) | Frequency and angular frequency, *ω* = 2π*ν* (recalled briefly from
Section 13.1); even and odd functions and their integrals; the Gaussian function". Section 15.1 does not exist
yet: it will establish, for a box of length *L* with infinite walls, *E*<sub>*n*</sub> = *n*²*h*²/8*mL*² and
*ψ*<sub>*n*</sub> = (2/*L*)<sup>1/2</sup> sin(*nπx*/*L*), *n* = 1, 2, 3, …, and the terms zero-point energy, node and
correspondence principle.

**So in this section:** cite 15.1 by section for the one-dimensional results and write them inline where you
need them ("Section 15.1 found …"), never `\ref` its equations; cite 14.1 for the Schrödinger equation, 14.2 for
\|*ψ*\|² and the conditions on acceptable wavefunctions (continuity of *ψ* and of its slope at a finite wall), 14.3
for the Hamiltonian as a sum of terms. Number the two-dimensional energy (`eq-ch15-tun-2d`), the decaying
wavefunction inside a barrier with its decay constant (`eq-ch15-tun-kappa`, *κ* = [2*m*(*V*<sub>0</sub> − *E*)]<sup>1/2</sup>/*ħ*)
and the transmission estimate (`eq-ch15-tun-trans`, proportional to e<sup>−2*κd*</sup>); 15.3 may cite the forbidden
region by your section, and later chapters may cite the equations.

**Delivering.** 15.3 will cite you for the classically forbidden region (term here) when it computes the
oscillator's probability beyond its turning points: define the term in general words ("where the potential
energy exceeds the total energy"), not only for a rectangular barrier.

**After this section (forward links).** None needed; at most one pointer, only to the next few sections,
delivered there. Do not point to 27.2 (isotope effects in rate theory) or to Chapter 18.

## 3. Prerequisites the reader brings

General chemistry: semiconductors and band gaps in words, metals with free electrons, isotopes (deuterium),
the color of light against its wavelength. Calculus: exponentials and logarithms (Section 0.2), second
derivatives, partial derivatives (2.5). Chapter 10: the Arrhenius equation and plot, *E*<sub>a</sub> (10.4).
Chapter 11: enzymes and the turnover number *k*<sub>cat</sub> (11.2); a reaction runs over a pass between two valleys
(11.1, Figure 11.2). Chapters 13–14 (parallel): standing waves, *p* = *h*/*λ*, the Schrödinger equation, \|*ψ*\|²,
acceptable wavefunctions, operators. Section 15.1 (parallel): the one-dimensional box, *E*<sub>*n*</sub>, *ψ*<sub>*n*</sub>,
zero-point energy.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *e*, *m*<sub>e</sub>, *m*<sub>p</sub>** (*m*<sub>p</sub> is in the registry, not in notation §2; write it
as the proton mass in words at first use), ***k*<sub>B</sub>, *R*** (§2); ***ψ*, *Ĥ*, *E*, *n*, *p*** (§5); ***E*<sub>a</sub>**
(§4, 10.4's activation energy); ***T*** (§3).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 15 writers use the same
forms; the chapter reader collects one batch in `work/ch15/notation_proposals_ch15.md`):

- ***L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub>**, the side lengths of a box (15.1's *L*); ***n*<sub>*x*</sub>, *n*<sub>*y*</sub>,
  *n*<sub>*z*</sub>** their quantum numbers. Chapter 16 writes *L*<sub>*x*</sub> for a component of angular momentum: never
  in the same section, but say "the side lengths" in words where it reads well.
- Write the product wavefunction as *ψ*(*x*, *y*) = *ψ*<sub>*n*<sub>*x*</sub></sub>(*x*) *ψ*<sub>*n*<sub>*y*</sub></sub>(*y*), from 15.1's
  functions, not as *X*(*x*)*Y*(*y*) (*Y* is the spherical harmonic of 16.3).
- ***V*(*x*)** the potential energy (Chapter 14's form) and ***V*<sub>0</sub>** the height of a barrier; ***d*** its width
  (also the tip–sample distance of the STM); ***κ*** (kappa) the decay constant inside the barrier, in nm⁻¹ (*κ* is
  thermal conductivity in Part II and the transmission coefficient in Chapter 27: different parts).
- The transmitted fraction in words ("the fraction of the wave that gets through") or as a ratio of currents;
  **no *T*** for it (*T* is temperature, and this section has the Arrhenius equation).
- ***I*** for the tunneling current, if a symbol is needed (Chapter 16 uses *I* for the moment of inertia; never in
  the same section); ratios of currents need no symbol.
- ***m*<sub>eff</sub>** (`m_\mathrm{eff}`), an effective mass, the mass with which an electron in a crystal or a surface
  state moves as if free; **never *m*\***, because the asterisk marks the complex conjugate (`spec/notation.md`
  §1). The registry stores `m_eff_over_m_e` and "m*/m_e"; translate in the script.
- ***E*<sub>F</sub>** (`E_\mathrm{F}`), the Fermi energy (term), explained in a clause as the energy of the highest
  occupied electron states of the metal.
- ***r*** the distance from the corral's center and ***r*<sub>0</sub>** the corral radius (not *R*, the gas constant of
  the Arrhenius equation in this section, and not *a*<sub>0</sub>, the Bohr radius).
- ***m*<sub>H</sub>, *m*<sub>D</sub>** the masses of the hydrogen and deuterium atoms (from the nuclides ¹H and ²H).
- The kinetic isotope effect (term) in words, "the ratio of the turnover numbers with hydrogen and with
  deuterium", or as *k*<sub>cat,H</sub>/*k*<sub>cat,D</sub> (11.2's *k*<sub>cat</sub> with an upright label; propose it).
- Bessel functions **named in words** (as the outline asks), with no symbol in the text: *J* is a flux in Part II
  and the rotational quantum number in 16.3. The script evaluates them (`scipy.special`, installed; scipy 1.17)
  as it evaluates sines.

**Collisions:**

- ***k*:** no bare *k* in this section; the rate constant appears only as *k*<sub>cat</sub> (11.2), and the angular
  wavenumber is not needed (use *n*<sub>*x*</sub>, *n*<sub>*y*</sub> in the box and *κ* in the barrier).
- ***A*:** do not print the lipoxygenase pre-exponential factor with the symbol *A* unless you need it (10.4's *A*;
  no other *A* here); the absorbance does not appear.
- ***V*:** potential energy only (no volume: write "the volume of the box" in words).
- ***g*:** no symbol for a degeneracy (Part V only, `spec/notation.md` §8): "twofold degenerate", "three states of
  equal energy".
- ***θ*:** not needed (Celsius temperature is printed as °C with kelvin alongside).
- **° only for standard states;** 30 °C (303 K) as stored, 4 K and about 4.7 K for the corrals.

**Terms** (`\term` once each): separation of variables (or in Math note 1, as you prefer), degeneracy and degenerate
(the first place the book defines them), quantum dot, classically forbidden region, tunneling, scanning tunneling
microscope, kinetic isotope effect, effective mass, surface state, Fermi energy, quantum corral. Do not `\term`
zero-point energy, node, correspondence principle (15.1), activation energy, Arrhenius plot (10.4), turnover number,
enzyme, active site (11.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 15 and 16 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch15/registry_values.md` (it covers both chapters) and its numbers check `work/ch15/flags_registry.json`
(complete: 0 errors, 4 should-fix, 4 suggestions; every finding concerns every section: read it before you
finalize any number and say in your note how you handled those that touch you). For orientation: N1 (the 1970
CO record) and N5 belong to 16.3, N4 and N6 to 15.3. **Yours:**

- **N2 (should-fix): lipoxygenase temperatures per quantity.** The double mutant's row carries `T_C: 35`, but in
  the paper's Table 1 the 35 °C applies only to its kinetic isotope effect of 537 (pre-steady-state); its
  *k*<sub>cat</sub> (0.021 s⁻¹) and *E*<sub>a</sub> are at 30 °C, and the steady-state isotope effect at 30 °C is 729 (stored as
  `KIE_kcat_30C_steady_state`). **Compare like with like: the wild type's 81 at 30 °C against the double mutant's
  729 at 30 °C (steady state).** Never print the mutant's *k*<sub>cat</sub> or *E*<sub>a</sub> with 35 °C. If you print 537, say
  that it was measured at 35 °C by another method.
- **N3 (should-fix): the corral's laboratory is confirmed.** The Crossref record lists all three authors at the IBM
  Research Division, Almaden Research Center, San Jose; the registry note that says IBM is not named is wrong and
  will be corrected. You may write "at IBM" without a hedge (it is in the stored `_name` already).
- **N7 (suggestion):** a page locator of the STM history entry; no effect on your text.
- **N8 (suggestion): "hydrogen tunneling"**, §1.

Your keys:

- **Constants:** `constants.h`, `constants.e`, `constants.m_e`, `constants.m_p`, `constants.k_B`, `constants.N_A`,
  `constants.m_u`; `nuclides.H-1.relative_atomic_mass`, `nuclides.H-2.relative_atomic_mass` (for *m*<sub>H</sub>, *m*<sub>D</sub>);
  `standards.cal_th` (4.184 J, for kcal → kJ). Registry derive: *ħ*²/2*m*<sub>e</sub> = 3.80998 eV Å²; *m*<sub>p</sub>/*m*<sub>e</sub> = 1836.15.
- **Quantum dots:** `materials.quantum_dots_cdse.band_gap_range_nobel2023` (1.8 eV, the bulk value, to about 3 eV
  in the smallest dots; "tuned across nearly the entire visible range"; a rounded secondary value from the Nobel
  Committee's background), `size_range_murray_1993` (about 12 to 115 Å, room-temperature spectra in hexane; **the
  caption does not say whether these are diameters: write "sizes" or "about 1 to 12 nm across" only if you are
  sure "across" is fair; otherwise "particles from about 1 to 12 nm in size"**). Registry derive: 689 nm (1.8 eV)
  and 413 nm (3 eV). History: `history.quantum-dots-discovery` (Yekimov 1981: in CuCl nanocrystals in glass at
  4.2 K the absorption shifts to the blue in proportion to the inverse square of the average radius; Brus 1983,
  CdS colloids; Murray, Norris and Bawendi 1993, hot injection) and `history.quantum-dots-nobel-2023` (Bawendi,
  Brus and Yekimov, "for the discovery and synthesis of quantum dots"). Yekimov's 1/radius² is the box's 1/*L*²,
  measured: use it.
- **STM:** `materials.scanning_tunneling_microscope.barrier_height_binnig_rohrer` (expected about 5 eV, first
  measurement more than 4 eV; the relation sign before 5 eV is not legible in the lecture's text layer, so write
  "expected to be about 5 eV" and "more than 4 eV"), `tip_sample_distance_nobel1986` (about 10⁻⁷ cm, 1 nm,
  "about two atom diameters", a tip "formed of one single atom"). History: `history.stm-first-tunneling-1981`
  (Binnig and Rohrer, IBM Zurich Research Laboratory, the first clear exponential dependence of the current on
  the gap in the night of March 16, 1981; a barrier above 4 eV established tunneling through vacuum; later images
  of the 7 × 7 reconstruction of Si(111)) and `history.stm-nobel-1986` (half of the 1986 physics prize to Binnig
  and Rohrer "for their design of the scanning tunneling microscope"). Registry derive: *κ* = (2*m*<sub>e</sub>*V*<sub>0</sub>)<sup>1/2</sup>/*ħ*
  = 1.025 Å⁻¹ for 4 eV and 1.146 Å⁻¹ for 5 eV (10.25 and 11.46 nm⁻¹); the current falls by e<sup>−2*κ*×0.1 nm</sup> =
  0.129 and 0.101 per added 0.1 nm, about a factor of 10. Here *V*<sub>0</sub> − *E* is the barrier height measured from
  the electron's energy, which is what the measured "barrier height" means: say so in a clause.
- **Hydrogen tunneling:** `kinetics.soybean_lipoxygenase.hu_2014_table1` (wild type at 30 °C: *k*<sub>cat</sub> = 297 s⁻¹,
  *E*<sub>a</sub> = 2.1 kcal mol⁻¹ (8.8 kJ mol⁻¹, convert with `standards.cal_th`), pre-exponential factor 9 × 10³ s⁻¹,
  kinetic isotope effect 81 ± 5; double mutant: isotope effect 729 ± 26 at 30 °C, steady state; flag N2). The
  source says "hydrogen tunneling". Registry derive: *A* exp(−*E*<sub>a</sub>/*RT*) at 303.15 K = 276 s⁻¹ against the
  tabulated 297 s⁻¹, within the stated uncertainty of *A*. Mass scaling for the model: *κ* ∝ *m*<sup>1/2</sup>, so at the
  same barrier a hydrogen atom's *κ* is (*m*<sub>H</sub>/*m*<sub>e</sub>)<sup>1/2</sup> ≈ 42.9 times an electron's, and deuterium's
  (*m*<sub>D</sub>/*m*<sub>H</sub>)<sup>1/2</sup> ≈ 1.414 times hydrogen's (rough check; script). **No barrier height or width for the
  enzyme is stored**: any illustrative barrier is chosen, said so, and kept out of claims about the enzyme.
- **The corrals:** `materials.quantum_corral_cu111.ring_crommie_1993` (48 Fe atoms, radius 71.3 Å, Cu(111), 4 K;
  IBM Almaden, 1993) with `history.quantum-corral-ibm-1993` (moved one by one with the STM tip; the interior
  dominated by the states of an electron trapped in a round two-dimensional box; Science, October 8, 1993; "the
  first quantum corrals"); `materials.cu111_surface_state.fiete_heller` (*E*<sub>0</sub> ≈ −450 meV, the bottom of the
  surface-state band below *E*<sub>F</sub>; *m*<sub>eff</sub>/*m*<sub>e</sub> = 0.38; Fermi wavelength 29.5 Å; density about
  7 × 10¹³ cm⁻²); `materials.quantum_corral_ag111.circular_corral_li_2020` (the corral of the image: radius 4.5 nm,
  12 Fe atoms, about 4.7 K) and `ag111_surface_state_li_2020` (*E*<sub>0</sub> = −65 meV, *m*<sub>eff</sub>/*m*<sub>e</sub> = 0.42).
  Registry derive: Cu(111) *k*<sub>F</sub> = 0.2119 Å⁻¹ and *λ*<sub>F</sub> = 29.66 Å from *E*<sub>0</sub> and *m*<sub>eff</sub> (the review prints
  29.5 Å; print one of them consistently, said to be stored or computed); IBM corral as a circular box: the energy
  unit *ħ*²/2*m*<sub>eff</sub>*r*<sub>0</sub>² = 1.972 meV, lowest level (first zero of the Bessel function of order zero, 2.405)
  11.4 meV above the band bottom, and at the Fermi energy *k*<sub>F</sub>*r*<sub>0</sub> ≈ 15.1, so many states lie below *E*<sub>F</sub>;
  Ag corral: 4.48 meV, lowest level 25.9 meV above the band bottom, and (my rough check) *k*<sub>F</sub>*r*<sub>0</sub> ≈ 3.8, so
  only the lowest two or three states lie below *E*<sub>F</sub>; Ag(111) wavelength at −6 meV: 7.79 nm (the paper quotes
  about 7.8 nm).
- **The image** (registry note; `spec/figures_and_accessibility.md` §1a): the STM topograph of the circular corral,
  Fig. 1a of Q. Li et al., "Kondo-free mirages in elliptical quantum corrals", Nat. Commun. 11, 1400 (2020),
  doi:10.1038/s41467-020-15137-8, open access under CC BY 4.0 (Europe PMC PMC7075878). The registry agent checked
  the full-text XML: the caption carries no third-party credit line. You obtain the panel from the open-access
  article, check the license on the article page yourself, crop to panel a if needed (record the crop as the
  modification), look at it for marks and damage, save it in `SB/figures/thirdparty/`, record it in
  `SB/registry/images.json` with every field the existing entries carry (file, title, creator, date, source page,
  original URL, license and its URL, date checked, checked by, modification, release blockers), and place it with
  `\figphoto{file}{alt}{long description}`. If you cannot fetch or verify it, propose it in your note instead
  (writer common block). **Does it fit? Yes**: it is the image the editor-in-chief chose for this section
  (outline, decision 2), an image of a research result rather than a historical image, and the section tells
  the corral's story. But it is **not** the 1993 IBM corral: 12 Fe atoms on Ag(111), radius 4.5 nm, 2020. Caption
  and text must say what it shows and never present it as the IBM ring; the IBM corral is described in words. The
  NIST cobalt ellipse on Cu(111) is an alternative only (its public-domain status was not verified): do not use it.

**Missing.** No CdSe sizing curve (diameter against the first absorption) and no electron or hole effective masses
or bulk gap from a primary source (only secondary values were found; the registry stores neither): a quantum-dot
estimate may use a cube with the free-electron mass, labeled as a crude model that sets only the 1/*L*² scaling,
or you may propose an open primary source in your note. No metal work functions (the barrier height above stands
in). No ammonia inversion (not in the outline). No barrier height or width for hydrogen transfer in the enzyme,
and no semiclassical upper limit of an H/D isotope effect from zero-point energies: leave that limit out (rate
theory of isotope effects is Chapter 27's). The Murray sizes are not stated as diameters. A value you need that is
not there is proposed in your note with its source and added to SB's registry with full source, never typed into
the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s152-…}` from
`compute/ch15/ch15_02.py`. Values that earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys.

## 6. Math to explain at first use

1. **Separation of variables (a product of functions)**, at the two-dimensional box: inside the box the
   Hamiltonian is a sum of a term in *x* and a term in *y*; try *ψ*(*x*, *y*) = *ψ*<sub>*n*<sub>*x*</sub></sub>(*x*)*ψ*<sub>*n*<sub>*y*</sub></sub>(*y*);
   each second derivative acts on its own factor only, so dividing by the product splits the equation into two
   one-dimensional boxes, and the energies add. One to four sentences (the substitution itself is shown in the
   text or a short display).
2. **Decaying exponentials**, at the wavefunction inside a barrier: e<sup>−*κx*</sup> falls by the factor e (to about
   37 percent, script) each time *x* grows by 1/*κ*, by e² over twice that distance, and its logarithm falls on a
   straight line (Section 0.2's semi-log plot, cite); a second derivative of e<sup>−*κx*</sup> returns *κ*² times the
   function, which is why it solves the Schrödinger equation where *V*<sub>0</sub> > *E*. One to four sentences.
3. **Standing waves in a circle, in words**, at the corral: in a round box the waves that vanish at the rim are not
   sines but Bessel functions, their circular counterparts, which the compute script evaluates as it evaluates
   sines; instead of evenly spaced nodes they have rings of zero density, spaced by nearly half a wavelength away
   from the center. One to four sentences, no formula for the functions.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text.

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (Math notes in the flow, a Worked example with Your turn, an In practice box), 
`book/src/ch01_01.tex` and `book/src/ch04_03.tex` (`\figphoto` with alt text and long description, and its
`registry/images.json` entry), `book/src/ch10_04.tex` (the Arrhenius plot you cite), `book/src/ch11_02.tex` (an
enzyme with numbers; *k*<sub>cat</sub>), `book/src/ch05_04.tex` (an In practice box), their practice and solution files,
and `book/compute/ch12/ch12_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch15_02.tex` | replace the placeholder; starts `\section{Boxes in more dimensions, and tunneling}\label{sec-ch15-tunneling}` (numbers as 15.2) |
| `SB/src/ch15_02_practice.tex` | `\practicegroup{sec-ch15-tunneling}`, then `\practiceitem{prc-ch15-tun-…}{…}` and `\challengeitem{chl-ch15-tun-…}{…}` |
| `SB/src/ch15_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch15/ch15_02.py` | every number; writes `SB/compute/out/ch15_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch15_02_*`; TikZ sources (if any) in `SB/figures/src/`; the image in `SB/figures/thirdparty/` |
| `SB/registry/images.json` | the Ag(111) corral image's entry |
| `work/ch15/15-02/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P15.n and C15.n; your numbers follow
15.1's in the chapter); the record of the macros, file names and label prefixes is
`work/practice_challenges_conversion.md` (read it; it is authoritative). In your prose call them Practice items
and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `tun-`: `eq-ch15-tun-…`, `fig-ch15-tun-…`, `tab-ch15-tun-…`,
`ex-ch15-tun-…`, `der-ch15-tun-…`, `prc-ch15-tun-…`, `chl-ch15-tun-…`. `\val` keys start with `s152-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch15.tex`, the placeholders for 15.1 and 15.3, the opener, Chapters 0–14, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive
elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would go (candidates:
sliders for the barrier height and width that redraw the decaying wavefunction and the transmitted fraction; an
aspect-ratio slider that splits the square box's degenerate levels; static equivalents are Figure 1 and Table 1).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s152/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch15\.S2|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s152/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s152/src/ch15_02.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the two-dimensional Schrödinger equation with its two second derivatives, the separated energy
*E* = (*h*²/8*m*)(*n*<sub>*x*</sub>²/*L*<sub>*x*</sub>² + *n*<sub>*y*</sub>²/*L*<sub>*y*</sub>²), *κ* with its square root, the estimate e<sup>−2*κd*</sup>
with numbers, and any line with numbers and units; set them as `align` lines and check the 320 px reflow. Table 1
(levels of the square and the cube, or of the square and a stretched rectangle) needs a marked header row, at most
five or six columns, quantity-calculus or plain headings ("*n*<sub>*x*</sub>, *n*<sub>*y*</sub>", "*E*/(*h*²/8*mL*²)", "states of
equal energy"), and right-aligned numeric cells in HTML. The `\figphoto` image needs alt text and a long
description that says what the image shows (12 iron atoms on Ag(111), the ripples inside) and what it does not
(not the IBM ring). Check that MathML reads *κ*, e<sup>−2*κd*</sup>, *m*<sub>eff</sub>, *E*<sub>F</sub> and the subscripted quantum
numbers sensibly.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Energies that add, one direction at a time: the two-dimensional box, as text with Math note 1.** A particle in a
  rectangle *L*<sub>*x*</sub> × *L*<sub>*y*</sub> with infinite walls; separation (Math note 1); `eq-ch15-tun-2d`; the wavefunction
  is a product of two of 15.1's sines, with nodal lines instead of nodal points. Three dimensions in one sentence
  and one formula (a third term), for the cube and the quantum dot.
- **Equal sides, equal energies: degeneracy and its lifting, as text with Table 1** (`tab-ch15-tun-levels`). In a
  square, (*n*<sub>*x*</sub>, *n*<sub>*y*</sub>) = (1, 2) and (2, 1) have the same energy, 5*h*²/8*mL*²: two states, one energy,
  degenerate (term), because the square looks the same after a quarter turn. Stretch one side by a chosen 10
  percent and the pair splits (script); in a cube, (2, 1, 1), (1, 2, 1) and (1, 1, 2) give three states of equal
  energy. Message: symmetry makes degeneracy, and breaking it lifts it. (An accidental degeneracy of a 2:1 rectangle
  belongs in a Practice item, not in the text.)
- **Color set by size: quantum dots, as text with a Quick example.** A quantum dot (term) is a semiconductor crystal a
  few nanometers across in which an excited electron is confined in all three directions, so its energy rises above
  the bulk gap by a confinement term that grows as 1/*L*². Stored facts: CdSe absorbs from 1.8 eV (bulk, 689 nm)
  to about 3 eV in the smallest dots (413 nm), "across nearly the entire visible range", for particles of about
  12–115 Å (as stored, §5); Yekimov's 1981 shift in proportion to 1/radius² is the box's law, measured. A **Quick
  example** (3–5 lines): the ratio of confinement energies for the smallest and largest of the stored sizes,
  (115/12)², about 92 (script), or a cube with the free-electron mass, labeled as a crude model; say once that an
  electron in a crystal moves as if its mass were different from *m*<sub>e</sub> (effective mass, term; here or in the
  corral box), and that the book has no tabulated value for CdSe. Mention the 2023 prize in one clause.
- **Inside a wall: a finite barrier, as text with Math note 2 and Figure 1.** Picture: an electron of energy *E*
  meets a wall of height *V*<sub>0</sub> > *E* and width *d*. Inside, the Schrödinger equation has the decaying solution
  e<sup>−*κx*</sup> with `eq-ch15-tun-kappa`; continuity of *ψ* and its slope (14.2) joins it to the waves outside. The
  classically forbidden region (term): the wavefunction is not zero there, so the particle can be found where its
  potential energy exceeds its total energy. Meaning of *κ*: heavier particles and higher barriers decay faster.
  Limiting case: *V*<sub>0</sub> → ∞ gives *κ* → ∞ and 15.1's hard wall, *ψ* = 0.
- **Through a thin wall: tunneling, as text with the misconception.** If the barrier is thin, the decaying wave still
  has some amplitude at the far side and continues as a wave of the same wavelength: tunneling (term). For a barrier
  with *κd* ≫ 1 the transmitted fraction is roughly e<sup>−2*κd*</sup> (`eq-ch15-tun-trans`; state that a prefactor of order
  one is left out, and do not derive the exact result). Meaning: the fraction depends exponentially on width and on
  the square root of mass and barrier height.
- a **Common misconception**, worded as the wrong idea and opened differently from 15.1's "Some students": "It is
  tempting to think that a particle loses energy as it tunnels, because the wave that emerges from the barrier is
  smaller." Reply: the amplitude, and with it the probability of getting through, is smaller; the wavelength beyond
  the barrier is the same as before it, and so is the energy (Figure 1 shows it); a tunneling electron that is
  detected on the far side carries its full energy. This is a documented student difficulty with tunneling, not a
  straw man.
- **A current that measures a distance: the scanning tunneling microscope, as text with the history and a Worked
  example.** History from the registry only: the night of March 16, 1981, when Binnig and Rohrer at the IBM Zurich
  Research Laboratory first saw the current fall exponentially with the gap, and the barrier of more than 4 eV
  that showed the electrons crossed a vacuum; the 1986 prize. How it images: a tip kept about 1 nm from the surface
  (stored), the current held constant by moving the tip up and down, so the tip's path traces the surface; a tip
  ending in a single atom (stored) and the steep exponential let it resolve single atoms. A **Worked example**
  (`ex-ch15-tun-stm`): "How much does the tunneling current change when the tip moves 0.1 nm closer?" Method: *κ* from
  the barrier (expected about 5 eV; measured more than 4 eV: do both), ratio e<sup>2*κ*×0.1 nm</sup>. Answer: about 10
  (8 and 10, script). What the student would ask: why does the electron's own energy not appear? (The measured
  barrier height is already *V*<sub>0</sub> − *E*, the height above the electron's energy.) Your turn: the change for a
  0.05 nm step (chosen) at 5 eV (answer in brackets, from the script).
- **Hydrogen through the barrier: hydrogen tunneling in an enzyme, as text.** Mass enters *κ* as *m*<sup>1/2</sup>: at the
  same barrier a hydrogen atom's *κ* is about 43 times an electron's, so a hydrogen atom tunnels appreciably only
  through barriers tens of times thinner than those an electron crosses, and deuterium's exponent is larger by a
  factor of about 1.41 (script, from the nuclide masses). Soybean lipoxygenase-1, an enzyme that takes a hydrogen
  atom from a C–H bond of linoleic acid (the entry's `_name` and conditions; the deuterated substrate carries two D
  on that carbon), turns over 297 times
  a second at 30 °C with an activation energy of only 8.8 kJ mol⁻¹, and replacing the transferred hydrogen by
  deuterium slows it by a factor of 81; a double mutant raises the factor to 729 (both at 30 °C, flag N2). Read these
  as the accepted signature of hydrogen tunneling (hedged): the reaction passes through the barrier more than over
  it, so it depends weakly on temperature (cite 10.4 for *E*<sub>a</sub> and the Arrhenius plot, 11.1 for the pass) and
  steeply on the mass. Do not compute a "classical" isotope effect (Chapter 27's, and not stored).
- an **In practice** box (`\begin{practice}{Electrons fenced in by atoms}` or similar) on the quantum corral, told as
  the outline requires: in 1993 Crommie, Lutz and Eigler at IBM moved 48 iron atoms one by one with an STM tip into a
  ring of radius 71.3 Å (print 7.13 nm) on a copper surface, Cu(111), at 4 K, and saw rings of ripples inside. The
  ripples are not the iron atoms' wavefunctions interfering: they are standing waves of the copper surface's own
  electrons, a nearly free two-dimensional electron gas in a surface state (term) of Cu(111), with an effective mass
  of 0.38 *m*<sub>e</sub>, scattered by the iron atoms; the microscope maps the density of these electrons at energies
  near the Fermi energy (term, a clause). A particle in a circular box of the corral's radius (Math note 3) puts its
  lowest level 11.4 meV above the bottom of the band and many levels below *E*<sub>F</sub>, and reproduces the main rings;
  the real wall is a ring of separate atoms that leaks and partly absorbs electrons, so a full description treats each
  iron atom as a scatterer (multiple-scattering models, named in words). Then the image (Figure 2,
  `fig-ch15-tun-agcorral`, the Ag(111) corral of 2020, 12 iron atoms, radius 4.5 nm, about 4.7 K) beside the computed
  circular-box density (Figure 3, `fig-ch15-tun-corral`). The box may break across a page (`spec/formatting.md` §5);
  the figures float.

Box count: Quick example, Common misconception, Worked example, In practice, plus three Math notes; no two of a type
adjacent.

**History.** The STM night of 1981, the 1986 prize, the quantum-dot discoveries and the 2023 prize, and the 1993
corral are all in the registry (§5): state only what the entries say. No historical image (no free image of the
first STM or of the IBM corral exists; outline, decision 2). The Ag(111) image is a research image in the In practice
box.

Figures (three, plus the table):

1. **Through a thin wall** (`fig-ch15-tun-barrier`): the real part of the wavefunction of an electron meeting a
   rectangular barrier (chosen height and width, said so), oscillating on the left, decaying inside, oscillating
   again on the right with the same wavelength and a smaller amplitude; the barrier drawn as a shaded block,
   computed exactly in the script (for example by matching *ψ* and its slope at both faces; a transfer-matrix
   calculation is fine) and shown as \|*ψ*\|² or Re *ψ* (one, said which). Message: the wave decays inside the wall
   and emerges smaller but with the same wavelength. This figure also answers the misconception.
2. **The Ag(111) corral** (`fig-ch15-tun-agcorral`, `\figphoto`): Fig. 1a of Li et al. (2020), with the credit in
   `images.json` (the credits pages are generated from it and satisfy CC BY, so the caption carries no citation;
   check how 1.1 and 4.3 did it). Caption, finding first: "Iron atoms
   placed in a ring on a silver surface fence in its surface electrons, whose standing waves show as rings."
3. **The circular box** (`fig-ch15-tun-corral`): the electron density computed for a circular box of the Ag corral's
   radius with the Ag(111) effective mass, at the energy of the image (read the bias of Fig. 1a from its caption or
   Methods; if the image was taken near the Fermi energy, sum the states near *E*<sub>F</sub> with a chosen
   broadening, said so), as a gray-scale or single-hue map beside a line plot across the diameter, so that the two
   figures compare like with like. If the image's energy cannot be read, compute the state nearest *E*<sub>F</sub> and
   say so. Caption: what the model gets (the ring spacing) and what it leaves out (a leaky, partly absorbing wall of
   separate atoms; the measured map is a density of states near *E*<sub>F</sub>, so heights and widths differ). This follows
   decision 2, which first spoke of "the IBM corral's radius"; the decided wording (computed figure beside the Ag
   image) is better served by the Ag radius; say in your note which you chose and why, and put the IBM corral's
   numbers in the text and a Practice item.

Each figure with caption (finding first; "computed for …"), alt text and long description through `\val` (literal
Unicode), and CSV of the plotted data (not for the photograph).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the five lowest levels of a cube and how many states share each (Math skill: listing
the combinations); a rectangle with one side twice the other and its accidental degeneracy, (2, 2) and (4, 1);
the factor by which the confinement energy of a CdSe dot changes between the smallest and largest stored sizes;
the current change when the STM gap widens by 0.2 nm (Math skill: the exponential of a sum); *κ* for an electron and
for a hydrogen atom under the same chosen barrier, and the width at which the hydrogen atom's transmitted fraction
equals the electron's through 0.1 nm; the activation energy of lipoxygenase in kJ mol⁻¹ and the factor by which its
turnover would rise from 30 °C to a chosen higher temperature if the Arrhenius equation (10.4) held, compared with a
reaction of a chosen ordinary activation energy; the lowest levels of the IBM corral in meV above the band bottom
and how many lie below the Fermi energy. Challenges 1–3, for example: show by substitution that e<sup>−*κx*</sup> solves
the Schrödinger equation inside the barrier and derive *κ* (Math skill: the second derivative of an exponential);
in a crude one-barrier model, find the value of 2*κ*<sub>H</sub>*d* for which the ratio of the H and D transmitted fractions
equals the measured isotope effect of 81, and say what the model leaves out; show that the degeneracy of the cube's
level with *n*<sub>*x*</sub>² + *n*<sub>*y*</sub>² + *n*<sub>*z*</sub>² = 14 is six and why a stretched cube splits it. Each with a full worked
solution whose numbers come from the compute script. Vary contexts (materials, enzymes, microscopy). Avoid the
one-dimensional box itself (15.1), the oscillator (15.3) and rotation (Chapter 16).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification
after it rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** What happens to a confined particle when its box has more than one dimension, and when its walls
  are not infinitely high?
- **Answer:** The energies add direction by direction, so equal sides give equal energies and size alone tunes the
  color of a quantum dot; at a finite wall the wavefunction does not stop but decays exponentially, so a thin
  barrier passes a small fraction that changes about tenfold for every 0.1 nm of width, enough to image single
  atoms, to move hydrogen through an enzyme's barrier, and to let electrons leak through a fence of atoms.
- **Steps** (one per planned subsection; the corral is the In practice box at the end, where the two halves
  meet: a two-dimensional circular box whose walls leak):
  1. Energies that add, one direction at a time (separation of variables; `eq-ch15-tun-2d`).
  2. Equal sides, equal energies (degeneracy and its lifting; Table 1).
  3. Color set by size (quantum dots; Quick example).
  4. Inside a wall (finite barrier, decaying exponential, the forbidden region; Figure 1).
  5. Through a thin wall, and a current that measures a distance (tunneling, the misconception, the STM and its
     Worked example).
  6. Hydrogen through the barrier (lipoxygenase).
- **Entry (suggested): a historical episode.** In the night of March 16, 1981, Binnig and Rohrer saw the current
  between a metal tip and a surface fall exponentially as they widened the vacuum gap between them, a current that
  classical physics forbids (registry, `history.stm-first-tunneling-1981`). Two or three sentences, then the lead:
  a real box has walls of finite height and more than one dimension, and this section follows 15.1's wavefunction
  into both, returning to the microscope in step 5. 15.1 opens with an observation (dye colors) and 15.3 with a
  puzzle; do not open with the quantum dots' colors, which would echo 15.1's color entry. By the end of the first
  printed page the reader knows that the section covers boxes in more dimensions first and walls that leak second.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **0.2** `sec-ch00-calculus`: exponentials and their rules, the natural logarithm, "Straight lines from
  exponentials" (Eq. 0.6 `eq-ch00-clc-lin`, the semi-log plot) and the misconception about base-10 semi-log slopes.
  Math note 2 cites it; do not re-teach logarithms.
- **0.1** `sec-ch00-units`: conversion factors (the kilocalorie, `standards.cal_th`, multiplying by one): cite it in a
  clause for kcal → kJ if you show the conversion.
- **10.4** `sec-ch10-arrhenius`, Key idea verbatim: "A rate constant rises with temperature as
  $k=A\exp(-E_\mathrm{a}/RT)$, so $\ln k$ plotted against $1/T$ is a straight line whose slope, $-E_\mathrm{a}/R$,
  measures the barrier that a reaction must cross." Eq. 10.18 `eq-ch10-arr-arrhenius`; Figure 10.8 (one barrier
  seen from both sides). Your enzyme passes partly through that barrier: say so against 10.4's picture, hedged.
- **11.1** `sec-ch11-collisions`: the potential-energy surface and the pass (Figure 11.2 `fig-ch11-cls-surface`), the
  activated complex, the Eyring equation. Cite the pass in a clause; do not discuss transition-state theory.
- **11.2** `sec-ch11-catalysis`, Key idea verbatim: "A catalyst opens a lower pass between the same reactants and
  products, speeding both directions alike and leaving $K$ unchanged; an enzyme does so through a binding step that
  saturates." Terms there: enzyme, substrate, active site, turnover number *k*<sub>cat</sub>. Example 11.2
  (`ex-ch11-cat-ca`, carbonic anhydrase against the encounter limit) is taken.
- **12.2** `sec-ch12-liquids`: diffusion and encounter-limited reactions; not used here.
- **Taken examples and data:** no earlier section uses an STM, a quantum dot, a corral, a tunneling barrier or
  lipoxygenase. Do not reuse an earlier worked example.
