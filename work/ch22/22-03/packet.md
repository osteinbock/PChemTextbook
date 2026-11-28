# Section packet: 22.3 Vibrations of diatomic molecules

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s223/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 22.3 *Vibrations of diatomic molecules*, Chapter 22 *Rotational and vibrational spectra*, the
  third of five sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840) including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target
  itself; a writer who ends below it says why in the writer note. A fair split: 250 words on the lead and the
  N<sub>2</sub>/O<sub>2</sub> puzzle; 350 on levels in wavenumbers; 550 on the selection rules; 650 on anharmonicity
  with Figure 1, the Morse potential and the first Math note; 300 on overtones and hot bands; 450 on the Worked
  example; 550 on the Birge–Sponer extrapolation with Figure 2, the second Math note and the Derivation; 200 on the
  misconception.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 22.3 | Vibrations of diatomic molecules | 4 | Harmonic levels in wavenumbers and force constants (Section 15.3); the gross selection rule (a changing dipole) and Δ*v* = ±1; anharmonicity and *x*<sub>e</sub> on the Morse curve of Section 19.1; overtones; *D*<sub>0</sub> and *D*<sub>e</sub> from the vibrational levels (Birge–Sponer), checked against Section 19.1's values | A quadratic in the quantum number; extrapolating a line to its zero |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "A molecule absorbs infrared light when
  its vibration changes its dipole; the main band gives the force constant, and the anharmonic overtones give the depth
  of the well." Entry: a puzzle (N<sub>2</sub> and O<sub>2</sub> absorb no infrared light, while a trace of CO<sub>2</sub>
  warms the planet). Subsections in order: vibrational levels in wavenumbers; a changing dipole, one step at a time; real
  bonds are anharmonic; overtones; dissociation energy from the levels. **Changed here** (say so in your note if you keep
  the changes): (1) the Worked example becomes "How anharmonic is the bond of HCl?" (the harmonic wavenumber and
  *x*<sub>e</sub> from the fundamental and the first overtone) instead of "force constant of HCl from its band", which is
  15.3's Example (`ex-ch15-osc-hcl`, the force constant and zero-point energy of HCl from its harmonic wavenumber); (2)
  Table 1 lists harmonic wavenumbers, anharmonicity constants and band positions, **not force constants**, which are 15.3's
  Table 15.3 (`tab-ch15-osc-molecules`) for eight diatomics: cite it; (3) Figure 1 shows HCl's (or another polar molecule's)
  levels, not H<sub>2</sub>'s, because 19.1's Figure 19.1 (`fig-ch19-pai-curve`) already draws H<sub>2</sub>'s Morse-form curve
  with its harmonic parabola and zero-point level; (4) 19.1 draws "a curve of the Morse form" in a caption but never writes the
  Morse potential: you write it and `\term` it.
- **Title** (rule 4, revised 2026-11-15): standard names, kept (Atkins 11C reads "Vibrational spectroscopy of diatomic
  molecules": the shared words are standard). Avoid borrowed subsection headings such as "Vibrational motion", "Infrared
  spectroscopy", "Anharmonicity", "The convergence of energy levels", "Birge–Sponer plots" alone (Atkins 11C, from memory, not a
  checked contents page) and Engel & Reid's "Anharmonic Potentials". Headings that state the physics are better ("Vibrational
  levels in wavenumbers", "A changing dipole, one step at a time", "Real bonds are anharmonic", "Overtones", "Dissociation energy
  from the levels").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the bond length of a molecule in an interstellar
  cloud, the greenhouse effect of CO<sub>2</sub> and the identity of an unknown organic compound are all read from where and how
  strongly molecules absorb infrared and microwave light." 22.2 delivers the first, 22.5 the second and third. Your entry sets up
  the second (why the main gases of air do not absorb), and 22.5 closes it.

## 2. Neighbors

**Before and after this section (Chapter 22):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.2 | Rotational spectra | 4 | Rigid-rotor levels in wavenumbers and the rotational constant *B̃* (levels from Section 16.3); linear, symmetric and spherical rotors in brief; the gross selection rule (a permanent dipole) and Δ*J* = ±1; line spacing 2*B̃* and bond lengths from spectra; centrifugal distortion; line intensities from degeneracy and the Boltzmann factor; the CO line of Section 16.3 extended to the molecules found in space since | Moments of inertia of polyatomic molecules (the diatomic case cited from Section 16.3) |
| 22.4 | Vibration–rotation bands and Raman spectra | 4 | P and R branches and the missing Q branch of a diatomic; the HCl spectrum and its isotope splitting; rotational constants of two vibrational states; Raman spectroscopy: polarizability, Stokes and anti-Stokes lines, rotational (Δ*J* = ±2) and vibrational Raman spectra; nuclear spin statistics and intensity alternation, briefly | Combination differences: subtracting two lines to isolate one constant |

22.1 (`sec-ch22-light`), 22.2 (`sec-ch22-rotation`) and 22.4 (`sec-ch22-bands`) are written at the same time and are placeholders in
SB. Cite 22.1 for the transition dipole moment, the gross and specific selection rules (terms), the odd-function Math note of Chapter
22, the population ratio and line widths; cite 22.2 only as the rotational counterpart. Planned Key ideas (not final): 22.1, a molecule
absorbs or emits light only between two levels whose energy gap matches the photon and whose transition dipole is not zero, and how many
molecules can absorb is set by the Boltzmann population of the lower level; 22.2, a polar molecule absorbs microwaves in lines spaced by
twice its rotational constant, and the spacing gives its bond length to better than a thousandth of a nanometer; 22.4, the rotation that
rides on a vibration splits a band into P and R branches, and Raman scattering, governed by the polarizability, shows rotations and
vibrations that absorption cannot.

**Who owns what in Chapter 22.** All five sections are written at the same time, each in its own sandbox. Cite the others only by
section label, never their equations, figures, tables, boxes or `\val` keys. The owners are the same in all five packets; the detail in
each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| Absorption, spontaneous emission, stimulated emission (terms; rates in words); Rayleigh and Raman scattering (terms, one paragraph); Table 1 of spectral regions and the motions they probe; the Beer–Lambert law (term), absorbance, molar absorption coefficient, path length; Math note on log<sub>10</sub> of a ratio; transition dipole moment (term), gross and specific selection rules (terms), Math note on odd functions; the atomic Δ*l* = ±1 recalled; population ratio from the Boltzmann factor; line width, Doppler broadening, lifetime broadening (terms); CO's three ladders | 22.1 |
| Rotational terms in wavenumbers, rotational constant *B̃* (term); linear, symmetric and spherical rotors (terms); moments of inertia of polyatomic molecules (Math note); permanent dipole, Δ*J* = ±1, lines at 2*B̃*(*J* + 1); *r*<sub>0</sub> from *B̃*<sub>0</sub> against 16.3's *r*<sub>e</sub>; centrifugal distortion *D̃* (term); intensities from (2*J* + 1) and the Boltzmann factor, the most intense line; CO's spectrum; molecules in space | 22.2 |
| **Vibrational terms in wavenumbers; harmonic wavenumber (15.3's); a changing dipole and Δ*v* = ±1 from the oscillator's parity; fundamental, anharmonicity, Morse potential, overtone, hot band (terms); *x*<sub>e</sub>; Birge–Sponer extrapolation (term); *D*<sub>0</sub>, *D*<sub>e</sub> checked against 19.1; N<sub>2</sub> and O<sub>2</sub> silent in the infrared; HCl's anharmonicity** | **22.3** |
| P, R and Q branches (terms), band origin; the HCl band with its chlorine isotopes; *B̃*<sub>0</sub>, *B̃*<sub>1</sub> by combination differences (Math note); polarizability (term), Stokes and anti-Stokes lines (terms), Raman shift; rotational Raman (Δ*J* = ±2) and vibrational Raman; N<sub>2</sub> and O<sub>2</sub> in Raman spectra; nuclear spin statistics (intensity alternation) | 22.4 |
| Normal modes in full (21.3 terms them), 3*N* − 6 and 3*N* − 5 (Math note: counting degrees of freedom); the modes of CO<sub>2</sub> and H<sub>2</sub>O drawn; infrared and Raman activity applied from 21.3; exclusion rule (term); group frequencies (term) and Table; an organic infrared spectrum assigned; the CO<sub>2</sub> bend and Earth's outgoing infrared | 22.5 |

So in this section:

- **Levels.** *G̃*(*v*) = (*v* + ½)*ν̃*<sub>e</sub> (`eq-ch22-vib-harm`), 15.3's `eq-ch15-osc-energy` divided by *hc*; the force constant
  from a band position is 15.3's method (cite its Example and Table; do not compute a force constant as an example). One sentence that
  a diatomic's band is a vibration with rotation riding on it, which 22.4 resolves (your forward pointer, see below, or a plain statement).
- **Selection rules.** The gross rule: the dipole must change as the bond stretches (d**μ**/d*x* ≠ 0 at *r*<sub>e</sub>; homonuclear
  diatomics have no dipole at any length, so N<sub>2</sub> and O<sub>2</sub> are silent), from expanding the dipole about
  *r*<sub>e</sub> in the transition dipole of 22.1 (cite) and using orthogonality (14.3) for the constant term. The specific rule
  Δ*v* = ±1 from the oscillator's wavefunctions: *x* times *ψ*<sub>0</sub> is proportional to *ψ*<sub>1</sub> (15.3's
  `eq-ch15-osc-psi0` and the first Hermite polynomial, cite), so the integral with *ψ*<sub>0</sub> is nonzero only for *v* = 1 by
  orthogonality; state the general case (*x ψ*<sub>*v*</sub> contains only *ψ*<sub>*v*+1</sub> and *ψ*<sub>*v*−1</sub>) as a property of
  the Hermite functions, and note that parity alone (15.3's Math note; 22.1's) already removes every even Δ*v*. Fundamental (`\term`).
- **Anharmonicity.** The Morse potential (`\term`, `eq-ch22-vib-morse`): *V*(*r*) = *D*<sub>e</sub>[1 − e<sup>−*a*(*r* −
  *r*<sub>e</sub>)</sup>]<sup>2</sup>, with *a* = (*k*<sub>f</sub>/2*D*<sub>e</sub>)<sup>1/2</sup> from matching 19.1's parabola
  (`eq-ch19-pai-harm`) at the bottom; its levels *G̃*(*v*) = (*v* + ½)*ν̃*<sub>e</sub> − (*v* + ½)<sup>2</sup>*x*<sub>e</sub>*ν̃*<sub>e</sub>
  (`eq-ch22-vib-anh`; stated, not derived: "the Schrödinger equation for this potential can be solved exactly, and its levels are …",
  hedged as the standard result), *x*<sub>e</sub> (notation.md §6) with *x*<sub>e</sub> = *hcν̃*<sub>e</sub>/4*D*<sub>e</sub> for a Morse
  well (*D*<sub>e</sub> per molecule); the spacing ΔG̃(*v* + ½) = *ν̃*<sub>e</sub> − 2*x*<sub>e</sub>*ν̃*<sub>e</sub>(*v* + 1)
  (`eq-ch22-vib-dg`) shrinks linearly (first Math note). Anharmonicity (`\term`) as the general word; the Morse well as one model of it.
  Chapter 19's *R* is your *r* (one clause).
- **Overtones and hot bands.** Overtone (`\term`): weak bands near 2 and 3 times the fundamental, allowed because the real dipole and
  well are not exactly linear and parabolic (two sentences, hedged); positions from `eq-ch22-vib-anh` (script). Hot band (`\term`,
  optional): the 2 ← 1 band, weak at 298 K because few molecules are in *v* = 1 (22.1's populations, cite).
- **Dissociation energy.** Birge–Sponer extrapolation (`\term`): the spacings add up to *D*<sub>0</sub> (sum from *v* = 0 to the limit),
  approximated by the area under the straight line of ΔG̃ against *v* + ½ (Derivation box), then *D*<sub>e</sub> = *D*<sub>0</sub> + the
  zero-point energy (19.1's `eq-ch19-pai-de`, cite); compared with 19.1's *D*<sub>0</sub> for the same molecule (recomputed in your script
  from the same keys and printed with the same rounding, citing 19.1 in a clause). The real plot curves near the top, where the long-range
  attraction takes over, so the straight-line estimate errs by an amount the comparison shows (script; hedge the reason).

**Your one forward pointer:** the entry's "the rest of the answer comes in Section 22.5" (why CO<sub>2</sub>, also nonpolar, absorbs),
which 22.5 delivers in its entry. Do not point to 22.4 as well; say that rotation splits each band in a plain sentence without a pointer.

**Chapter 22's shared examples, so that no calculation is done twice.** 22.1: CO's three ladders (entry and Table 1), CO's rotational and
vibrational populations at 298 K, one chromophore in solution (Worked example), one Doppler-broadened line, a lifetime-broadened line.
22.2: CO's rotational spectrum and its bond length *r*<sub>0</sub> (Worked example, Figure 1), a table of diatomic rotational constants, CO's
most intense line. **22.3: HCl's harmonic wavenumber and *x*<sub>e</sub> from its fundamental and overtone (Worked example), CO's (Your
turn), N<sub>2</sub> and O<sub>2</sub> (entry), HCl's levels in the Morse well (Figure 1), a Birge–Sponer molecule (Figure 2; H<sub>2</sub>
suggested, see §5), a table of vibrational constants (Table 1).** 22.4: the HCl band with both isotopes and its *B̃*<sub>0</sub>,
*B̃*<sub>1</sub>, N<sub>2</sub>'s rotational Raman spectrum. 22.5: H<sub>2</sub>O, CO<sub>2</sub>, an organic molecule, group frequencies,
Earth's outgoing infrared. **15.3 owns the force constants of H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO, N<sub>2</sub>, O<sub>2</sub> and
I<sub>2</sub>, HCl's zero-point energy and turning point, CO's force constant (its Your turn) and the H<sub>2</sub>/D<sub>2</sub> comparison;
19.1 owns *D*<sub>0</sub> and *D*<sub>e</sub> of H<sub>2</sub>, HF and N<sub>2</sub> (Example 19.1 is HF's well depth).** Do not repeat any of
them as an example; cite them where you compare.

**Chapter-wide rules for Chapter 22** (all five packets carry them):

- **Units.** Wavenumbers in cm⁻¹; microwave line frequencies in GHz (with *ν* = *cν̃*, 13.1's relations, cite); bond lengths in pm (the
  registry stores Å: multiply by 100 in the script); level energies against *k*<sub>B</sub>*T* as a ratio or with *k*<sub>B</sub>*T*/*hc* in
  cm⁻¹ (script); dissociation energies in kJ mol⁻¹ to 0.1 and in eV to three decimals, as Chapter 19 prints them; dipole moments in D
  (19.4); molar absorption coefficients in L mol⁻¹ cm⁻¹; concentrations in mol L⁻¹.
- **Room temperature is 298 K** (as 15.3 and 16.3 print it; `s153-T`, `s163-T`), 298.15 K only where the standard temperature is meant
  (`spec/formatting.md` §7).
- **Constants** in the text at four figures; more digits only inside a chain that needs them (a bond length from *B̃*, an isotope
  splitting), and the text says so where it happens, as 16.3's Example did. Nuclide masses from the registry's `nuclides` entries (H-1, H-2,
  C-12, N-14, O-16, Cl-35, Cl-37), as 15.3 and 16.3 used them.
- **Four-digit numbers ungrouped** (2886, 5668); five-digit numbers in prose with a comma (12,400); **never a `\val` key whose value carries a
  thousands comma inside `\SI` or `\num`** (siunitx reads it as a decimal point): for such keys write `\val{key}~\si{unit}`, and run
  `tools/si_comma_check.py`. Dissociation energies in cm⁻¹ are five-digit (HCl's well is tens of thousands of cm⁻¹): print them in kJ mol⁻¹
  and eV, as Chapter 19 does, or follow the comma rule.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which. A computed stick spectrum is
  "computed from the measured constants", never shown as a measured spectrum; no band shapes are invented.
- **Equilibrium bond length *r*<sub>e</sub>** (lowercase, as 15.3, 16.3 and the registry write it); Chapter 19's *R*<sub>e</sub> is the same
  quantity (say so once where 19.1 is cited). *R* never means the gas constant in Chapter 22.
- **Degeneracy is never *g*** (notation.md §6: *g* is the *g*-factor in Part IV; degeneracy *g* is Part V's): write (2*J* + 1) or "the number of
  states in the level".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4 below.
- **Measured ionization energies**, if any appear, at 0.001 eV; *a*<sub>0</sub> = 52.92 pm in arithmetic (Part III conventions; unlikely here).

**Overlap with Part III and Chapters 23–24 (cite by label only).**

- **15.3** (`sec-ch15-oscillator`): Hooke's law, force constant, turning points, harmonic oscillator, reduced mass, Hermite polynomials (terms);
  `eq-ch15-osc-potential`, `eq-ch15-osc-mu`, `eq-ch15-osc-omega`, `eq-ch15-osc-energy`, `eq-ch15-osc-psi0`; the even/odd Math note; Example
  15.3 (HCl); Table 15.3; the sentence "the real well is slightly lopsided, and its zero-point energy is …% lower than the harmonic value"; the
  misconception (D<sub>2</sub>'s lower frequency, same stiffness). **15.3 writes the harmonic wavenumber as plain *ν̃***: you write it
  *ν̃*<sub>e</sub> (§4) and say once, in a clause, that it is 15.3's *ν̃*.
- **19.1** (`sec-ch19-pairbond`): potential-energy curve, Born–Oppenheimer approximation, equilibrium bond length, well depth, dissociation
  energy (terms); `eq-ch19-pai-curve`, `eq-ch19-pai-harm`, `eq-ch19-pai-de`; Figure 19.1 (H<sub>2</sub>'s Morse-form curve); *D*<sub>0</sub>
  from 0 K formation enthalpies (CCCBDB) and the zero-point energies "from all the measured vibrational levels"
  (`species.{H2,HF,N2}.zpe_irikura_cccbdb`); Example 19.1 (HF). Your check against 19.1 recomputes its numbers from the same keys.
- **19.3** (`sec-ch19-diatomics`) and **19.4** (`sec-ch19-polar`): *D*<sub>0</sub> of B<sub>2</sub>–F<sub>2</sub> (Table 19.3), dipoles of the
  hydrogen halides and CO; the dipole that must change in your gross rule.
- **20.4** (`sec-ch20-correlation`): harmonic frequency and scale factor (terms), measured fundamentals against harmonic values for water, the
  misconception that a perfect harmonic calculation reproduces the bands; your anharmonicity explains that gap for a diatomic: one clause citing
  20.4, no repeat.
- **14.3** (`sec-ch14-operators`): orthogonality, `eq-ch14-ope-orth`; **11.1**: the Boltzmann factor.
- **23.1** (`sec-ch23-transitions`): electronic states, Franck–Condon factors (vibrational structure of electronic bands); a Birge–Sponer data set
  from an electronic spectrum is fine, but do not explain Franck–Condon intensities.

## 3. Prerequisites the reader brings

Part III: the harmonic oscillator's levels, wavefunctions and parity (15.3), orthogonality (14.3), the potential-energy curve, *D*<sub>0</sub>,
*D*<sub>e</sub> and the zero-point energy (19.1), dipole moments (19.4), harmonic against fundamental (20.4). From 22.1 (parallel): the transition
dipole, the gross and specific rules, populations. General chemistry: infrared spectra; N<sub>2</sub>, O<sub>2</sub> and CO<sub>2</sub> in air.

## 4. Notation (`spec/notation.md`)

**Listed:** *ν̃* (§6), *v* vibrational quantum number (§6), *x*<sub>e</sub> anharmonicity constant (§6), **μ** dipole moment (bold), *μ* reduced
mass (plain, §5), *k*<sub>f</sub> force constant (15.3's), *r*<sub>e</sub>, *D*<sub>0</sub>, *D*<sub>e</sub> (19.1's), *h*, *c*, *k*<sub>B</sub>,
*N*<sub>A</sub> (§2).

**Not in notation.md; use these forms and list them in your note:**

- ***ν̃*<sub>e</sub>**, the harmonic wavenumber (15.3's *ν̃*; the *ω*<sub>e</sub> of data tables, which the registry keys call `omega_e`: say so in a
  script comment, not in the text), with the tilde as the task's rule for vibrational constants asks; ***x*<sub>e</sub>*ν̃*<sub>e</sub>** for the
  anharmonic constant in cm⁻¹.
- ***G̃*(*v*)**, the vibrational term in cm⁻¹ (*E*<sub>*v*</sub>/*hc*), `eq-ch22-vib-harm` and `eq-ch22-vib-anh`; **ΔG̃(*v* + ½)** for the spacing
  *G̃*(*v* + 1) − *G̃*(*v*), `eq-ch22-vib-dg`.
- **Band positions** written as differences of terms, *G̃*(1) − *G̃*(0) for the fundamental and *G̃*(2) − *G̃*(0) for the first overtone, or in
  words ("the 1 ← 0 band"); no new symbol.
- ***a*** for the Morse range parameter (the van der Waals *a* is Part I's; propose it), `eq-ch22-vib-morse`.
- ***v*<sub>max</sub>** for the highest bound level of the Birge–Sponer line, if you need it.

**Collisions:** *v* vibrational quantum number here (molecular speed and rate of reaction are other parts; no speed appears in this section);
*x*<sub>e</sub> (upright e) against the displacement *x* of 15.3 (both appear: keep the subscript, and write the displacement as *r* − *r*<sub>e</sub>
in the Morse potential); *D*<sub>0</sub>, *D*<sub>e</sub> (upright subscripts, no tilde) against 22.2's *D̃* (tilde, distortion; the Huber–Herzberg
tables call the distortion constant *D*<sub>e</sub>: never print that); **μ** bold against *μ* plain; *a* (Morse) against the van der Waals *a* and
the acceleration (other parts); *k*<sub>f</sub> against the rate constant *k* (the subscript stays).

**Terms** (`\term` once each): fundamental (or fundamental band), anharmonicity, Morse potential, overtone, hot band (optional), Birge–Sponer
extrapolation (or Birge–Sponer plot), anharmonicity constant (optional, if *x*<sub>e</sub> is named as a quantity). Do not `\term` force constant,
harmonic oscillator, reduced mass (15.3), well depth, dissociation energy, potential-energy curve (19.1), harmonic frequency (20.4), gross selection
rule, transition dipole moment (22.1), selection rule (17.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it covers Chapters 21 and 22) and
its numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any finding that touches you and
say so in your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19` (each with `registry_values.md` and `flags_registry.json`;
15.3's diatomic constants and 19.1's zero-point energies and formation enthalpies are described there).

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **Diatomic constants** (`species.{HCl,CO,HF,H2,N2,O2,I2}.diatomic_constants_X_huber_herzberg`, already in the registry): *ω*<sub>e</sub>,
  *ω*<sub>e</sub>*x*<sub>e</sub>, *r*<sub>e</sub>; for Table 1 and Figure 1, and others the note adds (HBr, NO). Mark in Table 1 which molecules
  absorb in the infrared (polar) and which do not.
- **Measured band positions** of HCl's fundamental and first overtone (band origins, from the note; if only the constants are stored, the
  Worked example runs in reverse, from the constants to the bands, which is weaker: then say so in your note and ask the registry agent for the
  measured origins), and CO's for the Your turn.
- **A set of measured vibrational levels** for the Birge–Sponer plot (Figure 2), with its source: H<sub>2</sub>'s ground-state levels are known
  to the dissociation limit from its ultraviolet and Raman spectra although it absorbs no infrared light, which makes a fine twist and allows the
  check against 19.1's *D*<sub>0</sub>(H<sub>2</sub>); if the note stores another molecule's levels (HCl, N<sub>2</sub>, I<sub>2</sub>'s excited
  state from a visible spectrum), use it and compare with a *D*<sub>0</sub> from 0 K formation enthalpies (CCCBDB keys, 19.1's method).
- **0 K formation enthalpies and zero-point energies** for the check (`species.H.dHf_0_g_cccbdb`, `species.{H2,HF,N2}.zpe_irikura_cccbdb`,
  `species.HCl.dHf_0_g_cccbdb`, and the atoms' keys, as 19.1 and 19.3 used them).
- **Atmosphere** for the entry: the mole fractions of N<sub>2</sub>, O<sub>2</sub> and CO<sub>2</sub> in dry air (`materials.dry_air`, Chapter 1's
  key; CO<sub>2</sub> as a present-day value with its date and source from the note, since 1.1's table may hold an older value: check).
- Constants `constants.h`, `c`, `k_B`, `N_A`, `e`; nuclide masses.

**Missing.** A value you need that is not there is proposed in your note with its source and added to SB's registry with full source, never typed
into the text. Every number reaches the text through `\val{s223-…}` from `compute/ch22/ch22_03.py`. Values earlier chapters printed are recomputed from
the registry in your own script (19.1's *D*<sub>0</sub> with 19.1's rounding). In matplotlib labels write G̃, ν̃ and the like as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

From the outline, two Math notes (`mathnote`, one to four sentences each, at the place of first use):

1. **A quadratic in the quantum number** (at `eq-ch22-vib-anh`): *G̃*(*v*) is a quadratic in *v* + ½ whose second term is small and negative, so
   the levels rise ever more slowly; the difference of two neighboring values of a quadratic is linear in *v* (expand (*v* + 3/2)<sup>2</sup> −
   (*v* + ½)<sup>2</sup> = 2*v* + 2, shown in one line), which is why the spacing falls by the same amount, 2*x*<sub>e</sub>*ν̃*<sub>e</sub>, at every
   step.
2. **Extrapolating a line to its zero** (at the Birge–Sponer plot): a straight line *y* = *b* + *mx* with negative slope crosses zero at
   *x* = −*b*/*m*; the area of the triangle it makes with the axes is ½ × base × height; for measured points that stop short of the axis, the line
   fitted to them is extended (with the risk that the real curve bends, said in a clause). Fit by least squares as 11.2's Math note describes
   (`sec-ch11-catalysis`, cite) or through two points, said which.

## 7. References to imitate for form, not content

`book/src/ch15_03.tex` (read in full: its Example and Table 15.3 are what you build on and must not repeat), `book/src/ch19_01.tex` (Figure 19.1, the
well with the zero-point level; the *D*<sub>0</sub> against *D*<sub>e</sub> bookkeeping; Example 19.1), `book/src/ch10_04.tex` (an Arrhenius
straight line extrapolated and read, Figure 10.7; Derivation 10.1), their practice and solution files, and `book/compute/ch19/ch19_01.py`. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch22_03.tex` | replace the placeholder; starts `\section{Vibrations of diatomic molecules}\label{sec-ch22-vibration}` (numbers as 22.3) |
| `SB/src/ch22_03_practice.tex` | `\practicegroup{sec-ch22-vibration}`, then `\practiceitem{prc-ch22-vib-…}{…}` and `\challengeitem{chl-ch22-vib-…}{…}` |
| `SB/src/ch22_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch22/ch22_03.py` | every number; writes `SB/compute/out/ch22_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch22_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch22/22-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P22.n and C22.n); the record of the macros, file names and label prefixes
is `work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line `\answer{…}` (`spec/formatting.md` §10, 2026-11-15);
the macro is not yet defined in the style files, so write that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `vib-`: `eq-ch22-vib-…`, `fig-ch22-vib-…`, `tab-ch22-vib-…`, `ex-ch22-vib-…`, `der-ch22-vib-…`,
`prc-ch22-vib-…`, `chl-ch22-vib-…`. `\val` keys start with `s223-`. Number the harmonic terms (`eq-ch22-vib-harm`), the Morse potential
(`eq-ch22-vib-morse`), the anharmonic terms (`eq-ch22-vib-anh`), the spacing (`eq-ch22-vib-dg`) and the Birge–Sponer sum (`eq-ch22-vib-birge`); 22.4
and 22.5 cite the section. Label the figures `fig-ch22-vib-morse` and `fig-ch22-vib-birge`, the table `tab-ch22-vib-constants`, the Worked example
`ex-ch22-vib-hcl`, the Derivation `der-ch22-vib-birge`. Do not edit the chapter file `SB/src/ch22.tex`, the opener stub, the placeholders, Chapters
0–20, the style files or the build scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless: copy
`tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there (never edit the shared file;
other writers audit at the same time) to `/^(Ch22\.S3|Ch22|Ch22\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s223/html/index.html sandboxes/s223/axe_audit.js sandboxes/s223/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770)
serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s223/book_print.pdf
--pages a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -I tools/si_comma_check.py sandboxes/s223` and `python -X utf8 -I tools/prose_stats.py sandboxes/s223/src/ch22_03.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If the print build stops at
`\chaptersummary` with "perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read *G̃*(*v*), *x*<sub>e</sub>*ν̃*<sub>e</sub>,
the Morse exponential and the derivative d**μ**/d*x* sensibly; the Morse potential and the anharmonic terms as `align*` if they would exceed 300 px.
Table 1 needs a marked header row, at most six or seven columns, quantity-calculus headings (*ν̃*<sub>e</sub>/cm⁻¹, *x*<sub>e</sub>, band
positions/cm⁻¹) and right-aligned numeric cells in HTML. Figures 1 and 2 are data plots from the script, with CSV. Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Lead, as text.** After the entry (§11): a diatomic molecule absorbs infrared light only if its dipole changes as it vibrates, one step of the
  ladder at a time; the band's position gives the stiffness of the bond, and the weak bands at about twice and three times that position show how
  the ladder closes up toward the dissociation limit, which gives the depth of the well.
- **Vibrational levels in wavenumbers, as text.** *G̃*(*v*) (`eq-ch22-vib-harm`), *ν̃*<sub>e</sub> as 15.3's *ν̃* (clause), the force constant from
  the band as 15.3 did (cite its Example and Table, no new calculation); Table 1 introduced here or after the Worked example.
- **A changing dipole, one step at a time, as text.** Gross rule and Δ*v* = ±1 (§2), with the N<sub>2</sub>/O<sub>2</sub> half of the entry closed
  and CO, HCl, HF as polar examples; fundamental (term).
- **Real bonds are anharmonic, as text with Figure 1 and the first Math note.** The Morse potential and its levels (§2), *x*<sub>e</sub>; Figure 1
  shows HCl's Morse levels against the harmonic ladder.
- **Overtones, as text.** Overtones and the hot band (§2), positions from the script; then the Worked example.
- a **Worked example** (`ex-ch22-vib-hcl`): "How anharmonic is the bond of HCl?" Data: the measured fundamental and first overtone of
  H<sup>35</sup>Cl (registry). Method: write both as differences of `eq-ch22-vib-anh`, *ν̃*<sub>e</sub>(1 − 2*x*<sub>e</sub>) and
  2*ν̃*<sub>e</sub>(1 − 3*x*<sub>e</sub>), and solve the two linear equations for *ν̃*<sub>e</sub> and *x*<sub>e</sub>*ν̃*<sub>e</sub>. Answer:
  *ν̃*<sub>e</sub> and *x*<sub>e</sub> (script), with *ν̃*<sub>e</sub> compared with 15.3's harmonic wavenumber (the same quantity from all the
  bands, so they agree within the rounding the script shows) and the fundamental lying below *ν̃*<sub>e</sub> by 2*x*<sub>e</sub>*ν̃*<sub>e</sub>.
  What the student would ask: why 15.3 used the harmonic wavenumber rather than the band (15.3 said so in its Example: cite; this example shows
  where that number comes from). Your turn: CO's fundamental and first overtone (registry; CO's overtone appears in the infrared spectra of cool
  stars only if a source in the note says so), answer in brackets.
- a **Common misconception** worded as the wrong idea: "A common reading of a weak overtone is that the bond behind it must be weak." Reply: an
  overtone's strength measures how far the well and the dipole depart from a parabola and a straight line, not how strong the bond is; HCl's
  overtone is weak beside its fundamental (intensity ratio from the registry if stored, else in words with no number) although its bond is strong
  (*D*<sub>0</sub> from the script), and the stiffness is read from the position, as 15.3 did. "Not X but rather Y" if it reads naturally. The
  chapter varies its openers: 22.1 "It is tempting to think …", 22.2 "Some students expect …", 22.4 "Some students picture …", 22.5 "A common reading
  of a group frequency is …".
- **Dissociation energy from the levels, as text with Figure 2, the second Math note and the Derivation.**
- a **Derivation** (`der-ch22-vib-birge`, "The spacings add up to the dissociation energy" or similar): the energy from *v* = 0 to the limit is the
  sum of the spacings, `eq-ch22-vib-birge`, *hc* Σ ΔG̃(*v* + ½) = *D*<sub>0</sub>; for a linear ΔG̃ the sum is close to the area under the line
  (state the half-step approximation, one line); with the Morse spacing, the area is *ν̃*<sub>e</sub><sup>2</sup>/4*x*<sub>e</sub>*ν̃*<sub>e</sub>
  minus the zero-point term, which recovers *D*<sub>e</sub> = *D*<sub>0</sub> + *E*<sub>0</sub> (19.1's `eq-ch19-pai-de`). Assumptions before the first
  line, dimensions at the end. Short; it may be skipped on a first reading.

Box count: Worked example, Common misconception, Derivation (three; never two of a type adjacent). No In practice (no application with a stored
number earns its space here; 22.5 has the greenhouse box).

Figures and table:

1. **HCl's levels close up toward the dissociation limit** (`fig-ch22-vib-morse`, matplotlib from the registry constants): the Morse potential of
   HCl (from *ν̃*<sub>e</sub>, *x*<sub>e</sub>, *r*<sub>e</sub> and the reduced mass), its levels drawn as lines across the well up to the limit, and
   the harmonic levels with the same *ν̃*<sub>e</sub> beside them (dashed, or in a narrow second column on the same axis); *D*<sub>e</sub> and
   *D*<sub>0</sub> marked. Distance in pm, energy in cm⁻¹ or eV. Message: the real levels crowd together near the top, while the harmonic ladder
   would climb forever. Say in the caption that the curve is the Morse form computed from measured constants, not the measured curve. CSV.
2. **A Birge–Sponer plot** (`fig-ch22-vib-birge`, matplotlib from the registry's measured levels): ΔG̃(*v* + ½) against *v* + ½, the measured points,
   the fitted straight line extended to zero, the area shaded (pattern or light fill passing the contrast rule), and the measured limit marked if
   known. Message: the spacings shrink nearly in a straight line, and the area under it estimates the dissociation energy within … of the value from
   thermochemistry (script). CSV.
3. **Table 1** (`tab-ch22-vib-constants`): molecule, *ν̃*<sub>e</sub>/cm⁻¹, *x*<sub>e</sub> (or *x*<sub>e</sub>*ν̃*<sub>e</sub>/cm⁻¹),
   fundamental/cm⁻¹, first overtone/cm⁻¹ (computed from the constants, said so; measured where stored), infrared active; HCl, HF, CO, (HBr, NO),
   N<sub>2</sub>, O<sub>2</sub>. Caption finding first: "Light, stiff molecules have the highest wavenumbers, every fundamental lies a little below
   the harmonic value, and the homonuclear molecules absorb no infrared light at all." Force constants are not repeated (cite Table 15.3).

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: which of HCl, N<sub>2</sub>, CO, O<sub>2</sub>, NO and
Cl<sub>2</sub> absorb infrared light (the atmosphere and air-quality sensors as context); the positions of the fundamental, first and second
overtones and the 2 ← 1 hot band of CO from its constants; the fraction of HCl molecules in *v* = 1 at 298 K and at a flame temperature, and so the
relative strength of the hot band (cite 22.1's populations; combustion); the Morse estimate of HCl's well depth, *hcν̃*<sub>e</sub>/4*x*<sub>e</sub>,
against *D*<sub>e</sub> from the 0 K formation enthalpies and the zero-point energy (19.1's method); a (Math skill) item on the spacing of a quadratic;
the number of bound levels of a Morse well from *x*<sub>e</sub> (*v*<sub>max</sub>). Challenges 1–3, for example: a Birge–Sponer extrapolation for a
second molecule from levels the registry stores, and how far it misses; DCl's fundamental from HCl's constants by the reduced-mass ratio, with
*x*<sub>e</sub>*ν̃*<sub>e</sub> scaling as 1/*μ* (state the scaling and check it against the registry if DCl is stored); why the overtone of HCl at
about 1.76 μm is used for gas sensing through optical fibers (only if the note sources it; otherwise a laboratory context). Each with a full worked
solution whose numbers come from the compute script. Vary contexts (the atmosphere, combustion, sensors, space). Avoid force constants as the
target of an item (15.3), branches (22.4) and polyatomic modes (22.5).

**Interactives.** None in the text. In your note, name where one would go: a Morse well whose *x*<sub>e</sub> the student changes while the levels,
the fundamental and the overtones move and the Birge–Sponer line tilts (Figures 1 and 2 are its static equivalent; the outline's interactive
candidate).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after it rather
than between subject and verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Nitrogen and oxygen make up nearly all of the air and absorb no infrared light, while a trace of CO<sub>2</sub> warms the planet;
  what decides whether a vibration absorbs, and what more do the bands tell about the bond?
- **Answer:** A vibration absorbs only if it changes the dipole, so N<sub>2</sub> and O<sub>2</sub> are silent while HCl and CO absorb, one step
  of the ladder at a time; real wells are anharmonic, so the ladder closes up, the fundamental sits below the harmonic value, weak overtones appear
  near twice and three times it, and the shrinking spacings extrapolate to the dissociation energy.
- **Steps** (one per subsection):
  1. Vibrational levels in wavenumbers (*G̃*(*v*); 15.3 cited).
  2. A changing dipole, one step at a time (gross rule; Δ*v* = ±1; N<sub>2</sub> and O<sub>2</sub> answered).
  3. Real bonds are anharmonic (the Morse potential; *x*<sub>e</sub>; Figure 1).
  4. Overtones (positions, hot bands; the Worked example; the misconception).
  5. Dissociation energy from the levels (Birge–Sponer; Figure 2; the Derivation; the check against 19.1).
- **Entry: a puzzle.** The mole fractions of N<sub>2</sub>, O<sub>2</sub> and CO<sub>2</sub> in dry air (registry) and the fact that only the last
  absorbs infrared light. A diatomic molecule's selection rule explains why the first two are silent; why CO<sub>2</sub>, which has no dipole either,
  absorbs is the question that Section 22.5 answers (your one pointer). By the end of the first page the reader knows that the section turns the
  infrared bands of a diatomic into the stiffness and the depth of its well. The other Chapter 22 entries differ: 22.1 opens with a result (CO's
  three ladders in a table), 22.2 with a historical episode read backward (16.3's CO line), 22.4 with a picture (the HCl band at high resolution),
  22.5 with your puzzle closed.

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **15.3** (`sec-ch15-oscillator`): Hooke's law, force constant, turning points, harmonic oscillator, reduced mass, Hermite polynomials (terms);
  `eq-ch15-osc-potential`, `eq-ch15-osc-mu`, `eq-ch15-osc-omega`, `eq-ch15-osc-energy`, `eq-ch15-osc-psi0`; Figure 15.6 (`fig-ch15-osc-levels`),
  Figure 15.7; Derivation 15.1 (`der-ch15-osc-ground`); Example 15.3 (`ex-ch15-osc-hcl`: HCl's force constant, zero-point energy and turning point;
  Your turn: CO's force constant); Table 15.3 (`tab-ch15-osc-molecules`: *μ*, *ν*, *k*<sub>f</sub>, zero-point energy and *hν*/*k*<sub>B</sub>*T* for
  H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO, N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>); the misconception on D<sub>2</sub>; Practice item
  `prc-ch15-osc-iodine` (iodine's vibration excited at room temperature) and `prc-ch15-osc-isotope` (DCl's reduced mass).
- **19.1** (`sec-ch19-pairbond`): potential-energy curve, Born–Oppenheimer approximation, equilibrium bond length, well depth, dissociation energy
  (terms); `eq-ch19-pai-curve`, `eq-ch19-pai-harm`, `eq-ch19-pai-de`; Figure 19.1 (`fig-ch19-pai-curve`, H<sub>2</sub>'s curve of the Morse form,
  harmonic parabola, zero-point level, *D*<sub>e</sub> and *D*<sub>0</sub>); the Math note on the curvature at the minimum; Example 19.1
  (`ex-ch19-pai-hf`, HF's well depth); *D*<sub>0</sub>(H<sub>2</sub>) from 0 K formation enthalpies and its comparison with 3.2's bond enthalpy.
- **19.3** (`sec-ch19-diatomics`): Table 19.3 (`tab-ch19-dia-order`, *R*<sub>e</sub> and *D*<sub>0</sub> of B<sub>2</sub>–F<sub>2</sub>);
  **19.4** (`sec-ch19-polar`): dipoles of HF, HCl, HBr, HI, CO.
- **20.4** (`sec-ch20-correlation`): harmonic frequency, scale factor (terms), Table 20.6 (water's fundamentals against harmonic values), the
  misconception on harmonic calculations.
- **14.3** (`sec-ch14-operators`): orthogonal (term), `eq-ch14-ope-orth`; **10.4** (`sec-ch10-arrhenius`): a straight line read for its slope and
  intercept (Figure 10.7), for the form of Figure 2.
- **1.1** (`sec-ch01-ideal`): Table 1.1 (`tab-ch01-ide-air`, the gases of dry air), `materials.dry_air`; **2.3** (`sec-ch02-heatcap`): nitrogen's
  stiff bond hardly takes up energy at room temperature (15.3 cites it).

Molecules and data already used elsewhere: force constants and zero-point energies of eight diatomics (15.3), *D*<sub>0</sub> and *D*<sub>e</sub> of
H<sub>2</sub>, HF, N<sub>2</sub> (19.1), *D*<sub>0</sub> of B<sub>2</sub>–F<sub>2</sub> (19.3). Nothing on infrared selection rules, anharmonic
levels, *x*<sub>e</sub>, overtones, the Morse potential as an equation or Birge–Sponer extrapolation exists before Chapter 22.
