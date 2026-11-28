# Section packet: 15.3 Quantized vibration

Chapter 15 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 15 are written at once. You work only in your sandbox
`sandboxes/s153/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and classical physics is recalled, not assumed
(outline header). This section closes Chapter 15.

## 1. Assignment

- **Section:** 15.3 *Quantized vibration*, Chapter 15 *Confinement, tunneling and vibration*, the third of
  three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself: the outline asks the writers of Chapters 13–17 to write to the word target rather than stop
  early. A writer who ends below it says why in the writer note. A fair split: about 300 words on the entry and
  lead; 600 on the classical oscillator recalled (Hooke's law, force constant, *ω* and *ν* with Math note 1,
  energy, turning points); 350 on the reduced mass of a vibrating pair; 450 on the quantum energies and the
  zero-point energy; 400 on the Derivation (the ground state checked); 500 on the wavefunctions with Math notes 2
  and 3 and Figure 1; 350 on the probability beyond the turning points and the correspondence with Figure 2; 450
  on the Worked example (HCl); 400 on the eight molecules (Table 1) and the comparison with *k*<sub>B</sub>*T*; 250 on
  H<sub>2</sub> against D<sub>2</sub> and the misconception.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 15.3 | Quantized vibration | 5 | The classical oscillator recalled: Hooke's law, the force constant, angular frequency *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup> and frequency, energy and turning points; reduced mass; the quantum oscillator: equally spaced energies with zero-point energy, wavefunctions, probability beyond the classical turning points; molecular vibrations as the main application (spectra in Chapter 22) | Frequency and angular frequency, *ω* = 2π*ν* (recalled briefly from Section 13.1); even and odd functions and their integrals; the Gaussian function |

  The title was renamed by the title check ("The harmonic oscillator" is Atkins 7E.1 word for word), and the
  editor-in-chief kept "Quantized vibration" rather than return to the standard name (outline, decision 10).
  So do not use "The harmonic oscillator" as a subsection heading either. Also avoid (Atkins 7E, Engel & Reid 7,
  McQuarrie & Simon 5, Levine 4, from memory, not from a checked contents page; the style checker checks): "The
  energy levels", "The wavefunctions", "The properties of the oscillator", "Properties of the harmonic oscillator",
  "The classical harmonic oscillator", "The quantum-mechanical harmonic oscillator", "Mean values", "Vibrational
  motion". "Harmonic oscillator" is a standard term and fine in the text (`\term` it). Headings that state the
  physics are better ("A spring recalled", "Two atoms move as one mass", "A ladder of equal steps", "A bell and its
  relatives", "Beyond the turning points", "Molecules that never stop vibrating", "Same spring, different masses").
  "(spectra in Chapter 22)" in the scope fixes what stays out (selection rules, wavenumber spectroscopy,
  anharmonicity, overtones), not a pointer to print (§2).
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch15_opener.tex` is the orchestrator's,
  do not edit it): "confining electrons to a few nanometers sets the color of a quantum dot, letting them leak
  through a barrier lets a microscope image single atoms, and a quantum spring explains why no molecule ever
  stops vibrating." **You deliver the last clause**: every diatomic molecule in Table 1 keeps a zero-point energy of
  (1/2)*hν*, and its bond stretches by a measurable fraction of its length even at absolute zero (the HCl number,
  §10).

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

**The sections before and after yours, verbatim from the outline.** Before: 15.2, "Boxes in more dimensions, and
tunneling | 6 | Two- and three-dimensional boxes by separation of variables; degeneracy and how breaking the
symmetry lifts it; quantum dots; a finite barrier: penetration into the forbidden region and tunneling; the
scanning tunneling microscope and proton tunneling; the quantum corral as an In practice box […] | Separation of
variables (a product of functions); decaying exponentials; standing waves in a circle described in words (Bessel
functions named, evaluated by the compute script as it evaluates sines)". After: 16.1, "Motion on a ring | 5 |
Classical rotation in a plane recalled: angle, angular velocity *ω*, moment of inertia *I* = *mr*<sup>2</sup>, angular
momentum *L* = *Iω*, rotational energy *E* = *L*<sup>2</sup>/2*I* (in analogy to *p*<sup>2</sup>/2*m*); the particle on a ring:
cyclic boundary condition, quantized angular momentum, the quantum number *m*<sub>*l*</sub>, two-fold degeneracy; π
electrons of a cyclic molecule as a particle on a ring | Radians and angular velocity (recalling *ω* from Section
13.1, now for rotation); periodic functions and e<sup>i*mφ*</sup>". Sections 15.1 and 15.2 do not exist yet: 15.1 will
establish the box, the terms zero-point energy, node and correspondence principle, and the misconception "all
motion stops at absolute zero"; 15.2 the classically forbidden region (term) and tunneling.

**So in this section:** cite 15.1 for the terms zero-point energy and correspondence principle (do not `\term` them
again; do not repeat its misconception); cite 15.2 for the classically forbidden region (term there) when you
compute the probability beyond the turning points; cite 14.1 for the Schrödinger equation, 14.2 for normalization,
14.3 for the Hamiltonian, eigenvalues and orthogonality, 13.1 for *ω* = 2π*ν*, 13.3 for Einstein's oscillators with
steps *hν* and for the exponential suppression when *hν* ≫ *k*<sub>B</sub>*T*. Never `\ref` their equations.

Number the force law or the potential (`eq-ch15-osc-potential`, *V* = ½*k*<sub>f</sub>*x*²), the angular frequency
with the reduced mass (`eq-ch15-osc-omega`, *ω* = (*k*<sub>f</sub>/*μ*)<sup>1/2</sup>), the reduced mass itself if you display
it (`eq-ch15-osc-mu`), the energy levels (`eq-ch15-osc-energy`, *E*<sub>*v*</sub> = (*v* + ½)*hν*) and the ground-state
wavefunction (`eq-ch15-osc-psi0`). Later chapters cite them: 16.3 uses your reduced mass for the rigid rotor, 18.1
tries the variation method on the oscillator, 22.3 converts your levels to wavenumbers, 25.4 builds the
vibrational partition function on them, 27.2 the isotope effects on your zero-point energies.

**Delivering.** 13.3 tells Einstein's model with oscillators that take up energy in steps *hν*: in one sentence, say
that the quantum oscillator has exactly these steps and adds the zero-point energy that the 1907 model did not need
(hedged; the registry's `history.einstein-heat-capacity-1907` is bibliographic only, so make no claim about the
paper's content beyond what 13.3 says). 15.1 gave the first reason why atoms keep moving at absolute zero; you give
the oscillator's.

**After this section (forward links).** None needed; at most one pointer, only to the next few sections and
delivered there. The outline's "spectra in Chapter 22" is too far for a pointer: say nothing about spectra beyond
"vibrational constants measured from spectra". 16.3 will cite your reduced mass; you need not point to it.

## 3. Prerequisites the reader brings

General physics: Hooke's law, a mass on a spring, kinetic and potential energy, simple harmonic motion with sine
and cosine. General chemistry: bonds, isotopes, deuterium. Calculus: derivatives of sin, cos and exponentials,
the chain and product rules (0.2), the Taylor series (0.3, Eq. 0.11). Chapter 1: a potential-energy curve with a
well (1.3, Figure 1.6). Chapter 11: the reduced mass of a colliding pair (11.1, the formula before Eq. 11.1).
Chapters 13–14 (parallel): *ω* = 2π*ν*, *E* = *hν*, Einstein's oscillators, the Schrödinger equation, \|*ψ*\|²,
normalization, operators, expectation values. Sections 15.1–15.2 (parallel): zero-point energy, the classically
forbidden region.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *k*<sub>B</sub>, *N*<sub>A</sub>** (§2); ***ψ*, *Ĥ*, *E*, *μ*** (reduced mass), ***ν*** (frequency)
(§5); ***v*** the vibrational quantum number (§6, Part IV's symbol; Part III uses it here first: list it in your
note); ***ν̃*** wavenumber (§6; at most once per quantity, as the stored value); ***T*** (§3).

**Not in notation.md; use these forms and list them in your note** (the chapter reader collects one batch in
`work/ch15/notation_proposals_ch15.md`; the outline's decision 9 names *k*<sub>f</sub> and *ω*):

- ***k*<sub>f</sub>** (`k_\mathrm{f}`), the force constant (never *k*, the rate constant, nor the angular wavenumber of
  13.1).
- ***ω*** the angular frequency in rad s⁻¹ (13.1's quantity; Chapter 16 uses the same symbol for angular velocity, in
  the same unit).
- ***x*** the displacement from equilibrium, *x* = *r* − *r*<sub>e</sub>; ***r*** the bond length and ***r*<sub>e</sub>**
  (`r_\mathrm{e}`) its equilibrium value (Part IV's usage).
- ***x*<sub>tp</sub>** (`x_\mathrm{tp}`), the classical turning point (the amplitude of a classical oscillation of energy
  *E*, *x*<sub>tp</sub> = (2*E*/*k*<sub>f</sub>)<sup>1/2</sup>).
- ***y*** = *x*(*μω*/*ħ*)<sup>1/2</sup>, the scaled displacement, which is *x* in units of the ground state's turning point
  (worth saying: it makes the Gaussian's width physical). The vapor mole fraction *y*<sub>B</sub> of Part I always has a
  label.
- ***F*** for the restoring force, if a symbol is needed (Hooke's law *F* = −*k*<sub>f</sub>*x*); *F* is the Faraday constant
  in Chapter 9, a different part. Writing "the force −*k*<sub>f</sub>*x*" in words is equally good.
- ***E*<sub>*v*</sub>** the energy of level *v*; ***ψ*<sub>*v*</sub>** its wavefunction.
- **Hermite polynomials named in words.** Write the first wavefunctions out (*ψ*<sub>0</sub> ∝ e<sup>−*y*²/2</sup>,
  *ψ*<sub>1</sub> ∝ *y* e<sup>−*y*²/2</sup>, *ψ*<sub>2</sub> ∝ (2*y*² − 1) e<sup>−*y*²/2</sup>); if you need a symbol for the polynomial,
  propose *H*<sub>*v*</sub>(*y*) and say once that the Hamiltonian always carries its hat (enthalpy *H* belongs to Part I).
  Write normalization constants out, for example (*μω*/π*ħ*)<sup>1/4</sup>, rather than naming them *N*.
- ***m*<sub>H</sub>, *m*<sub>Cl</sub>, *m*<sub>C</sub>, *m*<sub>O</sub>** … the atomic masses in the reduced mass, from the nuclides; isotopes as
  `$^{35}\mathrm{Cl}$`, `$^{2}\mathrm{H}$` (the book's form, 10.2), D for ²H.
- **Never print *ω*<sub>e</sub>** (the registry's name for the harmonic wavenumber): it would collide with *ω*, the angular
  frequency. In the text the stored quantity is "the harmonic wavenumber *ν̃*, deduced from the spectrum" and is
  converted in the script to *ν* = *cν̃* and *ω* = 2π*cν̃*.

**Collisions:**

- ***v* quantum number against speed and rate (`spec/notation.md` §8, never two in one section):** this section has
  the quantum number, so **no speed symbol *v***: write the classical velocity as d*x*/d*t* or in words.
- **The period:** 13.1 wrote the period as *T*; here *T* is temperature (the *k*<sub>B</sub>*T* comparison), so write the
  period as 1/*ν* or "one period".
- ***k*:** *k*<sub>f</sub> and *k*<sub>B</sub> always with subscripts; no bare *k*.
- ***μ*:** reduced mass only (plain); chemical potential *μ*<sub>B</sub> and the dipole moment **μ** do not appear.
- ***x*:** displacement; the mole fraction *x*<sub>B</sub> always has a label and does not appear.
- **No *g*** (degeneracy does not arise; the one-dimensional oscillator's levels are single).
- **Θ<sub>V</sub>, the vibrational temperature, is Part V's**: do not print the registry agent's *θ*<sub>vib</sub> column.
- **° only for standard states;** 25 °C (298 K) for room temperature.

**Terms** (`\term` once each): Hooke's law, force constant, harmonic oscillator, turning point (classical turning
point), reduced mass (11.1 used it without the term: check `book/src/ch11_01.tex` lines 44–50 and term it here, where
it gets its own meaning for vibration), Hermite polynomials, isotopologue (if you use the word; or "isotopic
molecules"). Do not `\term` zero-point energy, correspondence principle (15.1), classically forbidden region,
tunneling (15.2), angular frequency (13.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 15 and 16 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch15/registry_values.md` (it covers both chapters) and its numbers check `work/ch15/flags_registry.json`
(complete: 0 errors, 4 should-fix, 4 suggestions; every finding concerns every section: read it before you finalize
any number and say in your note how you handled those that touch you). For orientation: N1, N5 belong to 16.3; N2,
N3, N7, N8 to 15.2. **Yours:**

- **N6 (suggestion): trailing zeros lost.** The diatomic entries have no `printed` field, so JSON drops trailing
  zeros: H<sub>2</sub>'s *B*<sub>e</sub> 60.8530 is stored as 60.853 and **D<sub>2</sub>'s harmonic wavenumber 3115.50 as 3115.5**.
  If your script sets significant figures from the stored digits, give D<sub>2</sub>'s value six figures explicitly and
  say so in a comment and in your note.
- **N4 (should-fix):** the `nuclides` group note still says "Radioactive nuclides"; it does not change your numbers
  (the editor widens the note).
- **WebBook flags (registry note):** the ground-state rows of HF, N<sub>2</sub>, O<sub>2</sub> and I<sub>2</sub> carry an unexplained "Z"
  flag after the harmonic wavenumber, and N<sub>2</sub> and O<sub>2</sub> have bracketed values; HCl, CO, H<sub>2</sub> and D<sub>2</sub> carry
  none. Use HCl, CO, H<sub>2</sub> and D<sub>2</sub> for every calculation in the text and the Worked example; keep the flagged
  four for Table 1 (comparison), as the registry agent advises.

Your keys:

- **Diatomic constants:** `species.{H2, D2, HF, HCl, CO, N2, O2, I2}.diatomic_constants_X_huber_herzberg`, value a dict
  of the ground-state row: `omega_e` (the harmonic wavenumber, cm⁻¹: HCl 2990.9463, CO 2169.81358), `omega_e_x_e` and
  where stored `omega_e_y_e` (anharmonicity: Chapter 22's), `B_e`, `alpha_e`, `D_e_centrifugal` (Chapter 16 and 22),
  `r_e` (Å: HCl 1.274552, CO 1.128323). The eight molecules are ¹H<sub>2</sub>, ²H<sub>2</sub>, H¹⁹F, H³⁵Cl, ¹²C¹⁶O, ¹⁴N<sub>2</sub>,
  ¹⁶O<sub>2</sub>, ¹²⁷I<sub>2</sub>.
- **Masses:** `nuclides.{H-1, H-2, C-12, N-14, O-16, F-19, Cl-35, I-127}.relative_atomic_mass` times `constants.m_u`
  (¹²C exact). Do not use `Cl-37` or the chlorine isotopic composition: the HCl isotope splitting is 22.4's.
- **Constants:** `constants.h`, `constants.c`, `constants.k_B`, `constants.N_A`, `constants.m_u`.
- **Registry derive (orientation; your script recomputes; harmonic values are yours, the anharmonic *G*(0) column is
  the registry agent's check):**

  | Molecule | *μ*/u | *G*(0)/cm⁻¹ (anharmonic) | *k*<sub>f</sub>/(N m⁻¹) |
  | --- | --- | --- | --- |
  | H<sub>2</sub> | 0.503913 | 2170.27 | 575.1 |
  | D<sub>2</sub> | 1.007051 | 1542.37 | 575.9 |
  | HF | 0.957055 | 2046.69 | 965.7 |
  | HCl | 0.979593 | 1482.30 | 516.3 |
  | CO | 6.856209 | 1081.58 | 1901.9 |
  | N<sub>2</sub> | 7.001537 | 1175.70 | 2294.8 |
  | O<sub>2</sub> | 7.997457 | 787.11 | 1176.6 |
  | I<sub>2</sub> | 63.452236 | 107.10 | 172.0 |

  H<sub>2</sub> and D<sub>2</sub> have the same force constant within 0.15 percent: one potential curve, two zero-point
  energies. *k*<sub>B</sub>*T* at 298.15 K corresponds to 207.2 cm⁻¹, far below every vibrational quantum except that of
  I<sub>2</sub> (fundamental 213.27 cm⁻¹). My rough checks for HCl, harmonic: *ν* = 8.97 × 10¹³ Hz, one period about
  11 fs, *k*<sub>f</sub> = 516 N m⁻¹, (1/2)*hν* = 17.9 kJ mol⁻¹ per mole of molecules, and a ground-state turning point
  (*ħ*/*μω*)<sup>1/2</sup> of about 10.7 pm, about 8 percent of *r*<sub>e</sub> = 127.5 pm.
- **Harmonic against anharmonic.** Your model is harmonic: compute *ν* from the stored harmonic wavenumber and
  the zero-point energy as (1/2)*hν*. The stored *G*(0) includes the anharmonic terms and is about 1 percent lower for
  HCl (script); you may say in one clause that the real well is not exactly a parabola and give that difference as a
  number, but do not develop anharmonicity, overtones or the measured fundamental (Chapter 22). Never call the
  harmonic wavenumber "the observed vibrational frequency".

**Missing.** No dissociation energies *D*<sub>0</sub> or *D*<sub>e</sub> (the registry agent found none it could store; Chapter 19
chooses one source): make no claim about how much more strongly D<sub>2</sub> is bound than H<sub>2</sub>. No polyatomic
vibrations (22.5). No populations at temperature (Part V): compare *hν* with *k*<sub>B</sub>*T*, do not compute Boltzmann
populations or heat capacities (25.4 closes 2.3's promise). A value you need that is not there is proposed in your
note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s153-…}` from
`compute/ch15/ch15_03.py`. Values that earlier chapters printed are recomputed from the registry in your own script,
never read from their `\val` keys.

## 6. Math to explain at first use

1. **Frequency and angular frequency, *ω* = 2π*ν*** (recalled briefly from 13.1, cite), where the classical
   oscillator's motion is written as cos *ωt*: *ν* counts cycles per second, *ω* counts radians per second, and one
   cycle is 2π radians, so *ω* = 2π*ν*; *ħω* = *hν*, which is why the energies can be written either way. One to three
   sentences.
2. **Even and odd functions and their integrals**, at the wavefunctions: *f*(−*y*) = *f*(*y*) is even (*ψ*<sub>0</sub>,
   *ψ*<sub>2</sub>), *f*(−*y*) = −*f*(*y*) is odd (*ψ*<sub>1</sub>); over a range symmetric about zero the integral of an odd function
   vanishes, because its two halves cancel, so ⟨*x*⟩ = 0 in every state and *ψ*<sub>0</sub> and *ψ*<sub>1</sub> are orthogonal (14.3's
   word) without any calculation. One to four sentences.
3. **The Gaussian function**, at *ψ*<sub>0</sub>: e<sup>−*y*²</sup> is a bell centered at zero (12.2's Math note described the
   shape, cite in a clause, `sec-ch12-liquids`); what is new here is its area, ∫ e<sup>−*y*²</sup> d*y* = π<sup>1/2</sup> over
   all *y*, which normalizes *ψ*<sub>0</sub>. One to three sentences; no derivation of the integral (Part V uses it again
   and explains it there).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text.

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (Math notes in the flow, a Worked example with Your turn, the Gaussian Math note you cite),
`book/src/ch04_03.tex` and `book/src/ch02_04.tex` (Derivation boxes with assumptions first and units checked),
`book/src/ch11_01.tex` (the reduced mass of a pair, and a misconception opened with "Some students"),
`book/src/ch00_03.tex` (the Taylor series and the pendulum's "as for a mass on a spring"), their practice and
solution files, and `book/compute/ch12/ch12_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6
what sounds wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch15_03.tex` | replace the placeholder; starts `\section{Quantized vibration}\label{sec-ch15-oscillator}` (numbers as 15.3) |
| `SB/src/ch15_03_practice.tex` | `\practicegroup{sec-ch15-oscillator}`, then `\practiceitem{prc-ch15-osc-…}{…}` and `\challengeitem{chl-ch15-osc-…}{…}` |
| `SB/src/ch15_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch15/ch15_03.py` | every number; writes `SB/compute/out/ch15_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch15_03_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch15/15-03/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P15.n and C15.n; your numbers follow
15.2's); the record of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read
it; it is authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `osc-`: `eq-ch15-osc-…`, `fig-ch15-osc-…`, `tab-ch15-osc-…`,
`ex-ch15-osc-…`, `der-ch15-osc-…`, `prc-ch15-osc-…`, `chl-ch15-osc-…`. `\val` keys start with `s153-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch15.tex`, the placeholders for 15.1 and 15.2, the opener, Chapters 0–14, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive
elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would go (candidate: a
slider for *v* that redraws \|*ψ*<sub>*v*</sub>\|² against the classical density and marks the turning points; its static
equivalent is Figure 2).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s153/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch15\.S3|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s153/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s153/src/ch15_03.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the oscillator's Schrödinger equation, the ground-state wavefunction with its normalization
constant, each line of the Derivation, *ω* = (*k*<sub>f</sub>/*μ*)<sup>1/2</sup> with the reduced mass, the chain from the stored
wavenumber to *ν*, *ω* and *k*<sub>f</sub> in the Worked example, and any line with numbers and units; set them as `align`
lines and check the 320 px reflow. Table 1 (molecule, *μ*/u, *ν*/(10¹³ Hz) or the harmonic wavenumber in cm⁻¹,
*k*<sub>f</sub>/(N m⁻¹), (1/2)*hν* in kJ mol⁻¹) needs a marked header row, at most five or six columns, quantity-calculus
headings and right-aligned numeric cells in HTML. Check that MathML reads *k*<sub>f</sub>, *μ*, (*v* + ½), *ħω*, e<sup>−*y*²/2</sup>
and *x*<sub>tp</sub> sensibly.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **A spring recalled: the classical oscillator, as text with Math note 1.** Hooke's law (term), the force constant
  *k*<sub>f</sub> (term) in N m⁻¹, the potential *V* = ½*k*<sub>f</sub>*x*² (`eq-ch15-osc-potential`), the motion *x* = *x*<sub>tp</sub>
  cos *ωt* with *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup> (Math note 1), the energy ½*k*<sub>f</sub>*x*<sub>tp</sub>², which can take any value,
  and the turning points (term) where all the energy is potential. Why it matters for molecules, in one or two
  sentences: near its minimum any smooth potential curve is a parabola, because the Taylor series (0.3, Eq. 0.11,
  cite) has no linear term there and the quadratic term dominates; the force constant is the curvature at the
  minimum. Cite 1.3's well (Figure 1.6) for the shape of a potential curve.
- **Two atoms move as one mass: the reduced mass, as text.** Two atoms joined by a spring vibrate about their center
  of mass; only their separation matters, and it moves like a single particle of mass *μ* = *m*<sub>1</sub>*m*<sub>2</sub>/(*m*<sub>1</sub> +
  *m*<sub>2</sub>) (`eq-ch15-osc-omega` with *μ*; cite 11.1 for the same quantity in collisions). Limiting case: a light atom
  on a heavy one, *μ* ≈ the light mass (HCl's *μ* is 0.98 u, close to one hydrogen atom), which is why hydrogen
  dominates the vibration.
- **A ladder of equal steps, as text with a Derivation.** The quantum oscillator's energies, `eq-ch15-osc-energy`,
  *E*<sub>*v*</sub> = (*v* + ½)*ħω* = (*v* + ½)*hν*, *v* = 0, 1, 2, …: equally spaced by *hν* (13.3's Einstein steps, cite;
  §2 "Delivering"), starting at the zero-point energy ½*hν* (15.1's term). State the result; then the **Derivation**
  (`der-ch15-osc-ground`, "Checking the lowest state"; may be skipped on a first reading): assumptions first (a
  parabolic potential, the trial *ψ* = e<sup>−*ax*²</sup> with a positive constant *a* defined in the box only); the first and
  second derivatives (chain rule and product rule, named); insert into the Schrödinger equation; the terms in *x*²
  cancel only if *a* = *μω*/2*ħ*, which fixes the width; the constant terms give *E* = ½*ħω*. Units check at the end. The
  higher levels are stated, not derived (one Challenge checks *v* = 1).
- **A bell and its relatives: the wavefunctions, as text with Math notes 2 and 3 and Figure 1.** *ψ*<sub>0</sub> normalized
  (`eq-ch15-osc-psi0`, Math note 3), *ψ*<sub>1</sub> and *ψ*<sub>2</sub> written out, Hermite polynomials named; *ψ*<sub>*v*</sub> has *v*
  nodes (15.1's term), and the functions alternate between even and odd (Math note 2), so ⟨*x*⟩ = 0 in every level: the
  bond's average length does not change with *v* in a parabolic well (in a real, lopsided well it grows; one clause,
  no number).
- **Beyond the turning points, as text with Figure 2.** In the ground state the particle has probability of about 16
  percent (script, from the complementary error function, named in words or not at all) of being found beyond the
  classical turning points, in the classically forbidden region of 15.2 (cite). The classical density is largest at
  the turning points, where the motion is slowest; the quantum ground state is largest at the center; at large *v*
  the quantum density approaches the classical one when averaged (15.1's correspondence principle, cite).
- a **Worked example** (`ex-ch15-osc-hcl`): "How stiff is the bond in HCl, and how far does it stretch at absolute
  zero?" Method: *μ* from the nuclide masses; *ν* = *cν̃* from the stored harmonic wavenumber; *ω* = 2π*ν*; *k*<sub>f</sub> =
  *μω*²; the zero-point energy ½*hν* per molecule and times *N*<sub>A</sub> per mole; the ground-state turning point
  (*ħ*/*μω*)<sup>1/2</sup> against *r*<sub>e</sub>. Answer (script): *k*<sub>f</sub> about 516 N m⁻¹, ½*hν* about 17.9 kJ mol⁻¹, a turning
  point about 8 percent of the bond length. One period is about 11 fs, inside the range that 0.1 gave for a molecular
  vibration (`sec-ch00-units`, cite). What the student would ask: why the harmonic wavenumber and not the measured
  line? (It is the value that describes the parabola at the bottom of the real well; the measured line includes the
  well's departure from a parabola, a clause.) Your turn: CO (answer in brackets: *k*<sub>f</sub> about 1,900 N m⁻¹, from the
  script).
- **Molecules that never stop vibrating, as text with Table 1** (`tab-ch15-osc-molecules`): the eight molecules
  (flagged four marked as comparison only, or simply all with the note that the values are WebBook ground-state
  constants). Message: stiff bonds and light atoms give high frequencies and large zero-point energies (H<sub>2</sub> the
  largest, I<sub>2</sub> the smallest). Compare *hν* with *k*<sub>B</sub>*T* at 298 K: for every molecule but I<sub>2</sub> the step is
  several to twenty times larger (script), so at room temperature nearly all molecules sit in *v* = 0 (13.3's
  exponential suppression, cite), which is why Section 2.3 found that the stiff vibration of N<sub>2</sub> hardly takes up
  energy (cite `sec-ch02-heatcap` in a clause; compute no heat capacity).
- **Same spring, different masses, as text with a Common misconception.** H<sub>2</sub> and D<sub>2</sub>: the same electrons, the
  same potential curve, force constants equal within 0.15 percent (script), frequencies in the ratio of
  (*μ*<sub>D<sub>2</sub></sub>/*μ*<sub>H<sub>2</sub></sub>)<sup>1/2</sup>, close to 2<sup>1/2</sup>, and zero-point energies that differ by about
  7.7 kJ mol⁻¹ (harmonic; script). The **misconception**, worded as the wrong idea and opened differently from 15.1
  ("Some students") and 15.2 ("It is tempting"): "A common reading of D<sub>2</sub>'s lower vibrational frequency is that its
  bond is weaker than that of H<sub>2</sub>." Reply: the force constants are equal; the frequency is lower only because the
  mass is larger; the potential depends on the charges of the nuclei and the electrons, not on the nuclear masses
  (hedged as the standard approximation, without naming Born–Oppenheimer, which is 19.1's). No claim about bond
  strengths beyond this (no *D*<sub>0</sub> stored).

Box count: Derivation, Worked example, Common misconception, plus three Math notes; no two of a type adjacent. No In
practice box is needed; if you find a sourced application with a number and room (heavy water, isotope labeling in
infrared spectroscopy), add one with its registry entry, but none is stored.

**History.** None needed, and no historical image (nothing stored fits). Hooke and Einstein appear only as the names
of a law and a model; any statement about what they did needs a checked `history` entry.

Figures (two, plus the table):

1. **A ladder of equal steps** (`fig-ch15-osc-levels`): the parabola *V* = ½*k*<sub>f</sub>*x*² in units of *ħω* against the
   scaled displacement *y*, the levels *v* = 0–4 as horizontal lines ending at the parabola (the turning points),
   and each *ψ*<sub>*v*</sub> drawn on its own level as a baseline, extending visibly beyond the parabola. Message: the levels
   are equally spaced, each adds a node, and every wavefunction reaches past the classical turning points. Brand
   colors with distinct dash patterns; labels on the plot.
2. **Quantum against classical** (`fig-ch15-osc-classical`): two panels with one message each: (a) \|*ψ*<sub>0</sub>\|² against
   the classical density of an oscillator of the same energy, 1/[π(*x*<sub>tp</sub>² − *x*²)<sup>1/2</sup>], which rises toward the
   turning points ("the quantum ground state is most likely at the center, a classical spring at its turning
   points"); (b) \|*ψ*<sub>*v*</sub>\|² for a chosen large *v* (for example 15) against the classical density ("at large *v* the
   two agree on average"). Shade the forbidden region in (a).

Each figure with caption (finding first; "computed for a harmonic oscillator"), alt text and long description
through `\val` (literal Unicode), and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the frequency ratio of H<sub>2</sub> and D<sub>2</sub> from the masses alone, against the ratio of the
stored harmonic wavenumbers (Math skill: square-root scaling); the zero-point energy of N<sub>2</sub> per mole against *RT*
at 298 K (0.1's habit, cite); hydrogen fluoride's force constant and its ground-state turning point as a fraction of its
bond length; *hν* of I<sub>2</sub> against *k*<sub>B</sub>*T* at 298 K and what it says about iodine at room temperature; the
classical turning points of CO in *v* = 0 and *v* = 1; show from parity alone that ⟨*x*⟩ = 0 in *v* = 2 and that *ψ*<sub>0</sub> and
*ψ*<sub>1</sub> are orthogonal (Math skill: even and odd functions); the probability beyond the turning points in *v* = 1
(numerical, script). Challenges 1–3, for example: show by substitution that *ψ*<sub>1</sub> ∝ *y* e<sup>−*y*²/2</sup> has *E* = (3/2)*ħω*
(Math skill: the product rule twice); show that in the ground state the mean potential energy is half the total
(Math skill: the Gaussian integrals ∫*y*²e<sup>−*y*²</sup>d*y* = π<sup>1/2</sup>/2, given), and say what that means for the zero-point
motion; derive the classical density 1/[π(*x*<sub>tp</sub>² − *x*²)<sup>1/2</sup>] from the time the oscillator spends in each
interval d*x*. Each with a full worked solution whose numbers come from the compute script. Vary contexts (isotopes,
atmospheric gases, iodine). Avoid wavenumber spectroscopy, selection rules, anharmonicity and the chlorine isotope
splitting (Chapter 22), heat capacities and populations (Part V), and rotation (Chapter 16).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification after
it rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** How does a quantum spring vibrate, and why does a molecule keep vibrating even at absolute zero?
- **Answer:** A parabolic well allows only the energies (*v* + ½)*hν*: equal steps that start above the bottom of the
  well, with bell-shaped wavefunctions that reach beyond the classical turning points; for a diatomic molecule the
  frequency follows from the bond's force constant and the reduced mass, so a bond keeps a zero-point energy and a
  zero-point stretch, and H<sub>2</sub> and D<sub>2</sub>, held by the same bond, keep different amounts of it.
- **Steps** (one per planned subsection):
  1. A spring recalled (Hooke's law, *ω*, turning points, the parabola at the bottom of any well).
  2. Two atoms move as one mass (reduced mass).
  3. A ladder of equal steps (energies, zero-point energy, the Derivation).
  4. A bell and its relatives, and beyond the turning points (wavefunctions, parity, the forbidden region,
     Figures 1 and 2).
  5. Molecules that never stop vibrating (the HCl Worked example, Table 1, *hν* against *k*<sub>B</sub>*T*).
  6. Same spring, different masses (H<sub>2</sub> and D<sub>2</sub>, the misconception).
- **Entry (suggested): a puzzle.** Hydrogen and deuterium molecules have the same electrons and, by their vibrational
  constants, bonds of the same stiffness to within 0.15 percent, yet D<sub>2</sub> vibrates at a frequency lower by a factor
  close to 2<sup>1/2</sup>, and even at absolute zero it keeps about 7.7 kJ mol⁻¹ less vibrational energy (script). The lead
  then says that the quantum oscillator resolves the puzzle and gives every molecule an energy that no cooling removes,
  and the text returns to the pair in the last subsection. 15.1 opens with an observation (dye colors) and 15.2 with a
  historical episode; keep yours a puzzle, or the result itself stated plainly, so that the three entries differ. By
  the end of the first printed page the reader knows that the section goes from the classical spring to a quantum ladder
  and back to real molecules.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **0.1** `sec-ch00-units`: "a molecule completes one vibration in" a stated range of femtoseconds, and "a slow
  molecular vibration lasts" a stated time (`book/src/ch00_01.tex`, lines 6–7 and 53–54, through `\val{s01-…}`); the
  habit of comparing an energy with *RT* ("Energy on the scale of *RT*"). Cite it when your HCl period lands in that
  range; recompute nothing of 0.1's.
- **0.3** `sec-ch00-estimates`: the Taylor series, Eq. 0.11 `eq-ch00-est-taylor`, and the pendulum whose restoring force
  is "proportional to the displacement, as for a mass on a spring" (lines 183–190). Cite both; do not re-teach the
  series.
- **1.3** `sec-ch01-real`: Figure 1.6 `fig-ch01-rea-potential`, "Molecules attract each other at moderate distances and
  repel each other at short ones" (a potential curve with a well between molecules, not a bond). Cite it for the shape
  of a well; a bond's potential-energy curve is 19.1's.
- **2.3** `sec-ch02-heatcap` and **2.4** `sec-ch02-adiabatic`: vibrations take up energy only once the temperature is
  high enough; "the bending vibration of carbon dioxide needs much less energy than the stretching of the stiff bond in
  nitrogen" (Figure 2.7 `fig-ch02-cap-gases`). Your *hν* against *k*<sub>B</sub>*T* for N<sub>2</sub> gives the reason in one
  sentence; the heat capacity itself is 25.4's (it "closes the promise of Section 2.3").
- **4.4** `sec-ch04-thirdlaw`: the atoms of a crystal "keep vibrating about their places even in the lowest state"
  (lines 33–36); 15.1 delivers the first reason, you the oscillator's. Cite once at most.
- **11.1** `sec-ch11-collisions`: the reduced mass of a colliding pair, *μ* = *m*<sub>A</sub>*m*<sub>B</sub>/(*m*<sub>A</sub> + *m*<sub>B</sub>), in the
  mean relative speed, Eq. 11.1 `eq-ch11-cls-vrel` (not termed there). Cite it; the meaning for a vibrating pair is yours.
- **12.2** `sec-ch12-liquids`: the Math note on the Gaussian exp(−*x*²/2*w*²), its width and its values at ±*w* and ±2*w*.
  Cite it in Math note 3; add only the area.
- **Taken examples and data:** HCl and CO appear in Part I only as formation enthalpies (3.2) and, for CO, residual
  entropy (4.4); no earlier section uses a vibrational constant, a force constant, D<sub>2</sub> or a nuclide mass of a stable
  isotope. Example 0.1 (visible light and the H<sub>2</sub> bond) is taken. Do not reuse an earlier worked example.
