# Outline, Part IV Spectroscopy (Chapters 21–24, 70 pages)

Draft 0.2, 2026-11-15, for the editor-in-chief's review. Draft 0.2 revises draft 0.1
(2026-11-11; renumbered 2026-11-13) in three ways: (1) titles follow the revised `CLAUDE.md`
rule 4 (standard names of the field stay; 2026-11-15), so several standard titles return;
(2) every section now builds on what Part III actually contains, now that it is written
(`work/book_map.md`, regenerated 2026-11-15), and the scope no longer re-teaches it; (3) the
decisions below are updated. Writers draft from this file only after it is approved: the
section titles, scope and math notes are then binding; page counts are targets (± 1 page per
section).

**How pages are counted.** As in Part I: a section is 4–6 printed pages
(`spec/style_guide.md` §13); each chapter adds about 3 pages for its opener, chapter summary and
exercises (4 pages for the 25-page chapter). Section pages plus that overhead equal the chapter
budget in the plan doc.

**Math notes** list the first use, in this chapter, of each technique the text explains
(`spec/style_guide.md` §5a). A later chapter that needs the same technique explains it again
briefly where it is first used there.

**What earlier chapters already teach (cite, do not teach again):**
- the electromagnetic spectrum and conversions among wavelength, frequency and wavenumber
  (Section 13.1); atomic lines as jumps between levels and level populations at room
  temperature (Section 13.3); photon energies (Section 13.2);
- the Beer–Lambert law as a way to follow a reaction (Section 10.1); the Boltzmann factor as a
  fraction of molecules (Section 11.1; the full distribution comes in Chapter 25);
- the harmonic oscillator, reduced mass, zero-point energy and the H<sub>2</sub>/D<sub>2</sub>
  comparison (Section 15.3, "The harmonic oscillator");
- the rigid rotor of a diatomic molecule, its levels and the CO line seen in space
  (Section 16.3);
- electron spin, magnetic moments, the Stern–Gerlach experiment and atomic selection rules
  (Section 17.3); atomic term symbols and Hund's rules (Section 18.4);
- potential-energy curves, the Morse curve, *D*<sub>0</sub> and *D*<sub>e</sub> (Section 19.1);
  g and u labels, O<sub>2</sub> paramagnetism and photoelectron spectra (Section 19.3);
- water's orbitals with their C<sub>2v</sub> labels (1b<sub>1</sub>, 3a<sub>1</sub>) used without
  group theory, and the Walsh diagram (Section 20.1); Hückel π levels and the β-carotene gap
  (Section 20.2); a Psi4 calculation of water's harmonic frequencies, compared with the measured
  bands and scaled (Section 20.4).

Symbols follow `spec/notation.md` §6: rotational and distortion constants carry a tilde
(*B̃*, *D̃*), *g* is the *g*-factor, and *A* and *ε* are absorbance and molar absorption
coefficient.

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 21 | Molecular symmetry | 3 | 12 | 3 | 15 |
| 22 | Rotational and vibrational spectra | 5 | 21 | 4 | 25 |
| 23 | Electronic spectroscopy | 3 | 12 | 3 | 15 |
| 24 | Magnetic resonance | 3 | 12 | 3 | 15 |
| | **Part IV** | **14** | **57** | **13** | **70** |

---

## Chapter 21 Molecular symmetry (15 pages)

*Why it matters (idea):* whether a molecule has a dipole moment, whether it is chiral, and
which of its vibrations a spectrometer can see are all decided by its symmetry before any
energy is calculated.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 21.1 | Symmetry operations and point groups | 4 | Symmetry elements and operations (identity, rotations, reflections, inversion, improper rotations); assigning a point group with a flow chart; examples from H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene and C<sub>60</sub>; polarity and chirality read from the point group | A group: a set closed under combination, with an identity and inverses |
| 21.2 | Representations and character tables | 4 | Operations represented by matrices acting on a basis; characters; irreducible representations and their labels (A, B, E, T); reading a character table (C<sub>2v</sub>, C<sub>3v</sub>); reducing a representation with the reduction formula; where the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> of Section 20.1 come from | Matrix multiplication; the trace of a matrix |
| 21.3 | Symmetry and selection rules | 4 | Integrals that vanish by symmetry; symmetry-adapted linear combinations (water's orbitals of Section 20.1, now derived rather than quoted); counting normal modes and assigning their symmetry species; which modes are infrared or Raman active (used in Section 22.5); selection rules for electronic transitions (used in Chapter 23) | Direct products of representations |

## Chapter 22 Rotational and vibrational spectra (25 pages)

*Why it matters (idea):* the bond length of a molecule in an interstellar cloud, the greenhouse
effect of CO<sub>2</sub> and the identity of an unknown organic compound are all read from
where and how strongly molecules absorb infrared and microwave light.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.1 | Absorbing and scattering light | 5 | Absorption, spontaneous and stimulated emission; Raman scattering in outline; the Beer–Lambert law as a spectroscopist uses it (building on Section 10.1) and the molar absorption coefficient; the transition dipole moment as the origin of selection rules (atomic rules of Section 17.3 recalled); populations of the lower and upper levels from the Boltzmann factor; line widths from Doppler and lifetime broadening. The electromagnetic spectrum and unit conversions are cited from Section 13.1, not repeated | log<sub>10</sub> of a ratio (absorbance); why the integral of an odd function vanishes |
| 22.2 | Rotational spectra | 4 | Rigid-rotor levels in wavenumbers and the rotational constant *B̃* (levels from Section 16.3); linear, symmetric and spherical rotors in brief; the gross selection rule (a permanent dipole) and Δ*J* = ±1; line spacing 2*B̃* and bond lengths from spectra; centrifugal distortion; line intensities from degeneracy and the Boltzmann factor; the CO line of Section 16.3 extended to the molecules found in space since | Moments of inertia of polyatomic molecules (the diatomic case cited from Section 16.3) |
| 22.3 | Vibrations of diatomic molecules | 4 | Harmonic levels in wavenumbers and force constants (Section 15.3); the gross selection rule (a changing dipole) and Δ*v* = ±1; anharmonicity and *x*<sub>e</sub> on the Morse curve of Section 19.1; overtones; *D*<sub>0</sub> and *D*<sub>e</sub> from the vibrational levels (Birge–Sponer), checked against Section 19.1's values | A quadratic in the quantum number; extrapolating a line to its zero |
| 22.4 | Vibration–rotation bands and Raman spectra | 4 | P and R branches and the missing Q branch of a diatomic; the HCl spectrum and its isotope splitting; rotational constants of two vibrational states; Raman spectroscopy: polarizability, Stokes and anti-Stokes lines, rotational (Δ*J* = ±2) and vibrational Raman spectra; nuclear spin statistics and intensity alternation, briefly | Combination differences: subtracting two lines to isolate one constant |
| 22.5 | Normal modes of polyatomic molecules | 4 | Normal modes, 3*N* − 6 and 3*N* − 5; the modes of CO<sub>2</sub> and H<sub>2</sub>O (water's three bands, which Section 20.4 computed with Psi4, now assigned and drawn); infrared and Raman activity from symmetry (Section 21.3); the exclusion rule for centrosymmetric molecules; group frequencies in organic infrared spectra; greenhouse gases and the bending mode of CO<sub>2</sub> | Counting degrees of freedom |

## Chapter 23 Electronic spectroscopy (15 pages)

*Why it matters (idea):* the colors of dyes and gemstones, the glow of a fluorescent protein in
a living cell, and the laser in a barcode scanner all begin with an electron moving to a
higher orbital and differ in what happens next.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 23.1 | Electronic transitions in molecules | 4 | Term symbols of diatomic molecules in brief (Σ, Π; multiplicity; the g and u of Section 19.3; O<sub>2</sub>'s triplet ground state named); selection rules; the Franck–Condon principle and vibrational structure; chromophores: π → π\*, n → π\*, d–d and charge-transfer transitions (β-carotene's color from Section 20.2 revisited); colors of transition-metal complexes, qualitatively | The square of an overlap integral as a relative intensity |
| 23.2 | Fluorescence and phosphorescence | 4 | The Jablonski diagram; internal conversion, fluorescence, intersystem crossing and phosphorescence; Kasha's rule and the Stokes shift; lifetimes and quantum yields; quenching and the Stern–Volmer plot; Förster resonance energy transfer as a molecular ruler | Competing first-order processes: rate constants add; the steepness of a 1/*r*<sup>6</sup> dependence |
| 23.3 | Lasers and photochemistry | 4 | Stimulated emission and population inversion; three- and four-level lasers; coherence and monochromaticity; pulsed lasers for fast kinetics (Section 10.1); photochemical reactions: quantum yield of a reaction, ozone formation and destruction in the stratosphere, retinal isomerization in vision | Steady-state rate equations for level populations |

## Chapter 24 Magnetic resonance (15 pages)

*Why it matters (idea):* the energy gap NMR detects is less than a millionth of a chemical
bond energy, yet it maps every hydrogen in a molecule and, in an MRI scanner, every organ in a body.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 24.1 | Nuclear spins in a magnetic field | 4 | Nuclear spin and magnetic moment, by analogy with the electron spin of Section 17.3; nuclear *g*-factor and magnetogyric ratio; energy levels in a field and the resonance condition; the Larmor frequency (precession explained here, where it is first needed); population differences and why sensitivity rises with field strength | The small-*x* approximation for a population difference |
| 24.2 | Chemical shifts and spin–spin coupling | 4 | Shielding and the δ scale; typical shifts and what sets them; spin–spin coupling constants; first-order multiplets and their intensities; chemically and magnetically equivalent nuclei; second-order spectra, briefly; chemical exchange and coalescence as a way to measure rate constants (Chapter 10) | Binomial coefficients and Pascal's triangle |
| 24.3 | Pulsed NMR, MRI, and EPR | 4 | The vector model and the rotating frame; 90° and 180° pulses; the free-induction decay and its Fourier transform; longitudinal and transverse relaxation (*T*<sub>1</sub>, *T*<sub>2</sub>); magnetic resonance imaging and its contrast; electron paramagnetic resonance: *g*-values (the electron's *g* from Section 17.3), hyperfine coupling, radicals and spin labels | The Fourier transform as splitting a signal into its frequencies (taught here, beyond a Math note); exponential relaxation |

---

## Title check

Checked on 2026-11-11 against Atkins (12th ed.), Engel & Reid (4th ed.; quantum sections from
the 2nd ed.), McQuarrie & Simon and Levine (6th ed.); sources, method and the limits of the
check are recorded once, in the Title check section of `outline/part2_kinetics.md`. Numbers in the
first column are those of the renumbering of 2026-11-13.

**Draft 0.2 (2026-11-15), under the revised rule 4** (rename only borrowed wording; standard
names of the field stay, alone or combined, even when a commercial heading uses them). Titles
made of standard names return:

| No. | Draft 0.1 title | Draft 0.2 title | Note |
| --- | --- | --- | --- |
| 21 | Symmetry, groups and characters | Molecular symmetry | Standard name; also an Atkins Focus title |
| 21.1 | Finding the symmetry of a molecule | Symmetry operations and point groups | Standard names |
| 21.2 | Matrices and characters of symmetry operations | Representations and character tables | Standard names |
| 21.3 | What symmetry decides: orbitals, integrals and selection rules | Symmetry and selection rules | Shortened |
| 22 | Spectra of rotating and vibrating molecules | Rotational and vibrational spectra | Standard names; Engel & Reid's chapter title is longer ("... of Diatomic Molecules") |
| 22.2 | Bond lengths from rotational lines | Rotational spectra | Standard name |
| 22.3 | Force constants and anharmonicity | Vibrations of diatomic molecules | Standard names; Atkins 11C reads "Vibrational spectroscopy of diatomic molecules" |
| 22.4 | Fine structure of vibrational bands, and Raman scattering | Vibration–rotation bands and Raman spectra | Standard names |
| 22.5 | How larger molecules vibrate | Normal modes of polyatomic molecules | Standard names |
| 23 | Electronic spectra, fluorescence and lasers | Electronic spectroscopy | Standard name; also a chapter title in Engel & Reid and Levine |
| 23.2 | What happens after absorption | Fluorescence and phosphorescence | Standard names |
| 23.3 | Lasers and light-driven reactions | Lasers and photochemistry | Standard names |
| 24 | Spin resonance: NMR and EPR | Magnetic resonance | Standard name; also an Atkins Focus title |
| 24.1 | The resonance condition for nuclear spins | Nuclear spins in a magnetic field | Atkins 12A reads "The energies of nuclei in magnetic fields" |
| 24.2 | Reading an NMR spectrum: shifts and multiplets | Chemical shifts and spin–spin coupling | Standard names |
| 24.3 | Pulses, relaxation, imaging and EPR | Pulsed NMR, MRI, and EPR | Standard names |

Kept: 22.1 "Absorbing and scattering light", 23.1 "Electronic transitions in molecules".

**Draft 0.1 renamings (2026-11-11), kept for the record:**

| No. | Draft title | Closest title found | New title (draft 0.1) |
| --- | --- | --- | --- |
| 21 | Molecular symmetry (plan doc) | "Molecular symmetry" (Atkins Focus 10; Engel & Reid 16 in the 2nd ed.), identical | Symmetry, groups and characters |
| 21.1 | Symmetry operations and point groups | "Symmetry Elements, Symmetry Operations, and Point Groups" (Engel & Reid 16.1); "Assigning Molecules to Point Groups" (16.2); "The symmetry classification of molecules" (Atkins 10A.2) | Finding the symmetry of a molecule |
| 21.2 | Representations and character tables | "Character tables" (Atkins 10B) | Matrices and characters of symmetry operations |
| 22 | Rotational and vibrational spectroscopy (plan doc) | "Vibrational and Rotational Spectroscopy of Diatomic Molecules" (Engel & Reid 8) | Spectra of rotating and vibrating molecules |
| 22.2 | Rotational spectra | "Rotational spectroscopy" (Atkins 11B; Engel & Reid 8.6); "Microwave spectroscopy" (Atkins 11B.2) | Bond lengths from rotational lines |
| 22.3 | Vibrations of diatomic molecules | "Vibrational spectroscopy of diatomic molecules" (Atkins 11C); "Vibration of Polyatomic Molecules" (Levine) | Force constants and anharmonicity |
| 22.4 | Rotation–vibration and Raman spectra | "Rotation and Vibration Spectra of Diatomic Molecules" (Levine); "Vibrational Raman spectra" (Atkins 11C.5) | Fine structure of vibrational bands, and Raman scattering |
| 22.5 | Vibrations of polyatomic molecules | "Vibration of Polyatomic Molecules" (Levine), identical but for the plural | How larger molecules vibrate |
| 23 | Electronic spectroscopy and photophysics (plan doc) | "Electronic Spectroscopy" (Engel & Reid 14; Levine) | Electronic spectra, fluorescence and lasers |
| 24 | Magnetic resonance (plan doc) | "Magnetic resonance" (Atkins Focus 12), identical | Spin resonance: NMR and EPR |
| 24.1 | Nuclear spins in a magnetic field | "The Energy of Nuclei of Nonzero Nuclear Spin in a Magnetic Field" (Engel & Reid 17.2, 2nd ed.); "The energies of nuclei in magnetic fields" (Atkins 12A) | The resonance condition for nuclear spins |
| 24.2 | Chemical shifts and spin–spin coupling | "The chemical shift" (Atkins 12B.1); "The origin of spin-spin coupling" (12B.4) | Reading an NMR spectrum: shifts and multiplets |

## Decisions for the editor-in-chief

1. **Titles** (draft 0.2 table above): approve the standard titles, or keep any of draft 0.1's.
   "Molecular symmetry" and "Magnetic resonance" are word for word Atkins Focus titles, kept
   here because they are the names of the fields.
2. **General features of spectroscopy** (Section 22.1) sit in Chapter 22, not in a chapter of
   their own; Chapters 23 and 24 refer back to them. With Section 13.1 and 10.1 already teaching
   the spectrum, the units and the Beer–Lambert law, 22.1 is lighter than in draft 0.1.
3. **Section 24.3 is full.** Pulsed NMR, relaxation, MRI and EPR in 4 pages. Recommended: keep
   EPR as a short last subsection (the *g*-factor and hyperfine coupling build on Section 17.3);
   the alternative is an In practice box, or one page taken from Section 24.2's second-order
   spectra.
4. **Photochemistry** (quantum yields of reactions, stratospheric ozone, vision) is placed in
   Section 23.3 rather than in kinetics, because it needs excited states.
5. **Populations before Part V.** Spectra need the Boltzmann factor for intensities. It is used
   here as introduced in Section 11.1 (a fraction of molecules), and Chapter 25 derives it. The
   alternative, teaching Part V before Part IV, is a build setting (`spec/formatting.md` §1).
6. **Left out of version 1** (plan doc): advanced laser and nonlinear spectroscopy,
   two-dimensional NMR beyond a mention, photoelectron spectroscopy beyond Section 19.3, X-ray
   spectroscopy, and group theory beyond what spectroscopy needs (no projection operators in
   full; symmetry-adapted combinations are built by inspection).
7. **Symbols to propose in `spec/notation.md`:** magnetogyric ratio *γ* (heat-capacity ratio in
   Chapter 2; different parts), shielding constant *σ* (also cross-section, Lennard-Jones size
   and symmetry number elsewhere; never two in one section), chemical shift *δ*, coupling
   constant *J* (rotational quantum number *J* in Chapter 22; different chapters), relaxation
   times *T*<sub>1</sub> and *T*<sub>2</sub> (not temperatures; always with the subscript),
   moment of inertia *I* (nuclear spin quantum number *I* in Chapter 24; different chapters),
   polarizability *α*, Raman shift, quantum yield *Φ*, character *χ* (χ is also an atomic
   orbital in Sections 20.2–20.3: one of the open Part III questions), symmetry operations
   *E*, *C*<sub>*n*</sub>, *σ*, *i*, *S*<sub>*n*</sub> (upright or italic to be decided; *E*
   is also energy), and the electron *g*-factor *g*<sub>e</sub> (Part III's open question).
8. **When to write it.** Part III took about 28 points of weekly usage for 29 sections; Part IV's
   14 sections would take about 14. Usage is at 54% (06:23) plus today's fixes, against the 60%
   cap, so Part IV fits only after the weekly reset (Friday, November 21, 8 pm ET). The packets and registry entries (about 2 points) could be prepared before.
