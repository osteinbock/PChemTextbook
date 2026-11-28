# Section packet: 22.4 Vibration–rotation bands and Raman spectra

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s224/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 22.4 *Vibration–rotation bands and Raman spectra*, Chapter 22 *Rotational and vibrational spectra*, the
  fourth of five sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840) including boxes,
  not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself; a writer
  who ends below it says why in the writer note. A fair split: 250 words on the lead and the entry; 500 on the P and R
  branches with Figure 1; 650 on reading the HCl band (gap, spacing, isotopes, *B̃*<sub>1</sub> against *B̃*<sub>0</sub>)
  with the Math note; 400 on the Worked example; 550 on Raman scattering (polarizability, Stokes and anti-Stokes); 450 on
  the Raman rules with Figure 2; 250 on nuclear spin statistics; 150 on the misconception; 150 on the In practice box. The
  section is full: keep the spin statistics brief, as the outline says.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 22.4 | Vibration–rotation bands and Raman spectra | 4 | P and R branches and the missing Q branch of a diatomic; the HCl spectrum and its isotope splitting; rotational constants of two vibrational states; Raman spectroscopy: polarizability, Stokes and anti-Stokes lines, rotational (Δ*J* = ±2) and vibrational Raman spectra; nuclear spin statistics and intensity alternation, briefly | Combination differences: subtracting two lines to isolate one constant |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "The rotation that rides on a vibration splits a
  band into P and R branches; Raman scattering, governed by the polarizability, shows rotations and vibrations that absorption
  cannot." Entry: the result first (the HCl band at high resolution is two combs with a gap in the middle, and every tooth is
  doubled). Subsections in order: rotation on top of vibration; reading the HCl band; light that comes back with a different
  color; Raman rules; lines that alternate in strength. Nothing changed. Note that HCl is also 22.3's Worked example (its
  fundamental and overtone give *ν̃*<sub>e</sub> and *x*<sub>e</sub>): the center of your band is 22.3's fundamental, which you cite
  by section; your calculation (two rotational constants) is different and must stay so.
- **Title** (rule 4, revised 2026-11-15): standard names, kept. Avoid borrowed subsection headings such as "Vibration–rotation
  spectra", "Spectral branches", "Combination differences" alone, "Vibrational Raman spectra", "Rotational Raman spectra", "Nuclear
  statistics and rotational states" (Atkins 11B and 11C, from memory, not a checked contents page) and Engel & Reid's "The
  Vibrational–Rotational Spectrum of HCl" style. Headings that state the physics are better ("Rotation on top of vibration", "Reading
  the HCl band", "Light that comes back with a different color", "Rules for scattering", "Lines that alternate in strength").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the bond length of a molecule in an interstellar cloud, the
  greenhouse effect of CO<sub>2</sub> and the identity of an unknown organic compound are all read from where and how strongly molecules
  absorb infrared and microwave light." 22.2 and 22.5 deliver it; you supply the bond lengths of two vibrational states from one band, and
  the Raman technique that 22.5 uses.

## 2. Neighbors

**Before and after this section (Chapter 22):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 22.3 | Vibrations of diatomic molecules | 4 | Harmonic levels in wavenumbers and force constants (Section 15.3); the gross selection rule (a changing dipole) and Δ*v* = ±1; anharmonicity and *x*<sub>e</sub> on the Morse curve of Section 19.1; overtones; *D*<sub>0</sub> and *D*<sub>e</sub> from the vibrational levels (Birge–Sponer), checked against Section 19.1's values | A quadratic in the quantum number; extrapolating a line to its zero |
| 22.5 | Normal modes of polyatomic molecules | 4 | Normal modes, 3*N* − 6 and 3*N* − 5; the modes of CO<sub>2</sub> and H<sub>2</sub>O (water's three bands, which Section 20.4 computed with Psi4, now assigned and drawn); infrared and Raman activity from symmetry (Section 21.3); the exclusion rule for centrosymmetric molecules; group frequencies in organic infrared spectra; greenhouse gases and the bending mode of CO<sub>2</sub> | Counting degrees of freedom |

22.1 (`sec-ch22-light`), 22.2 (`sec-ch22-rotation`), 22.3 (`sec-ch22-vibration`) and 22.5 (`sec-ch22-normalmodes`) are written at the same
time and are placeholders in SB. Cite 22.1 for Raman scattering (term, one paragraph), the transition dipole, the population ratio and line
widths; 22.2 for *B̃*, *F̃*(*J*), Δ*J* = ±1, *B̃*<sub>0</sub> and *r*<sub>0</sub>; 22.3 for *G̃*(*v*), the gross rule (a changing dipole),
Δ*v* = ±1, the fundamental and HCl's *ν̃*<sub>e</sub>; 21.3 (`sec-ch21-selection`) for the rule that a vibration is Raman active when its
species is that of a quadratic function. Planned Key ideas (not final): 22.2, a polar molecule absorbs microwaves in lines spaced by twice its
rotational constant, and the spacing gives its bond length to better than a thousandth of a nanometer; 22.3, a molecule absorbs infrared light
when its vibration changes its dipole, the main band gives the force constant, and the anharmonic overtones give the depth of the well; 22.5, a
molecule of *N* atoms vibrates in 3*N* − 6 normal modes (3*N* − 5 if linear), and their symmetry decides which absorb infrared light, which
scatter Raman light, and why CO<sub>2</sub> warms the planet. **22.2 points to you once** ("the rotation also rides on every vibrational band"):
deliver that.

**Who owns what in Chapter 22.** All five sections are written at the same time, each in its own sandbox. Cite the others only by section label,
never their equations, figures, tables, boxes or `\val` keys. The owners are the same in all five packets; the detail in each row varies with
what your section needs.

| Topic | Owner |
| --- | --- |
| Absorption, spontaneous emission, stimulated emission (terms; rates in words); Rayleigh and Raman scattering (terms, one paragraph); Table 1 of spectral regions and the motions they probe; the Beer–Lambert law (term), absorbance, molar absorption coefficient, path length; Math note on log<sub>10</sub> of a ratio; transition dipole moment (term), gross and specific selection rules (terms), Math note on odd functions; the atomic Δ*l* = ±1 recalled; population ratio from the Boltzmann factor; line width, Doppler broadening, lifetime broadening (terms); CO's three ladders | 22.1 |
| Rotational terms in wavenumbers, rotational constant *B̃* (term); linear, symmetric and spherical rotors (terms); moments of inertia of polyatomic molecules (Math note); permanent dipole, Δ*J* = ±1, lines at 2*B̃*(*J* + 1); *r*<sub>0</sub> from *B̃*<sub>0</sub> against 16.3's *r*<sub>e</sub>; centrifugal distortion *D̃* (term); intensities from (2*J* + 1) and the Boltzmann factor, the most intense line; CO's spectrum; molecules in space | 22.2 |
| Vibrational terms in wavenumbers; harmonic wavenumber (15.3's); a changing dipole and Δ*v* = ±1 from the oscillator's parity; fundamental, anharmonicity, Morse potential, overtone, hot band (terms); *x*<sub>e</sub>; Birge–Sponer extrapolation (term); *D*<sub>0</sub>, *D*<sub>e</sub> checked against 19.1; N<sub>2</sub> and O<sub>2</sub> silent in the infrared; HCl's anharmonicity | 22.3 |
| **P, R and Q branches (terms), band origin (term); the HCl band with its chlorine isotopes; *B̃*<sub>0</sub>, *B̃*<sub>1</sub> by combination differences (Math note); polarizability (term), Stokes and anti-Stokes lines (terms), Raman shift; rotational Raman (Δ*J* = 0, ±2) and vibrational Raman; N<sub>2</sub> and O<sub>2</sub> in Raman spectra; nuclear spin statistics (intensity alternation)** | **22.4** |
| Normal modes in full (21.3 terms them), 3*N* − 6 and 3*N* − 5 (Math note: counting degrees of freedom); the modes of CO<sub>2</sub> and H<sub>2</sub>O drawn; infrared and Raman activity applied from 21.3; exclusion rule (term); group frequencies (term) and Table; an organic infrared spectrum assigned; the CO<sub>2</sub> bend and Earth's outgoing infrared | 22.5 |

So in this section:

- **Branches.** In absorption a diatomic changes *v* by one and *J* by one at the same time (22.2's and 22.3's rules together, cite),
  so the band has an R branch (Δ*J* = +1) above the band origin and a P branch (Δ*J* = −1) below it (terms), with lines R(*J*) and P(*J*)
  labeled by the lower level's *J*; Δ*J* = 0, the Q branch (term), is absent for HCl and most diatomics in their ground state (the photon
  must change the rotation; NO, with angular momentum from its unpaired electron, is the exception, a clause hedged and only if the registry
  note names it). The gap at the band origin (no line at ν̃<sub>0</sub>, about 4*B̃* wide, script).
- **Two rotational constants.** `eq-ch22-ban-branches`: R(*J*) = *ν̃*<sub>0</sub> + *B̃*<sub>1</sub>(*J* + 1)(*J* + 2) − *B̃*<sub>0</sub>*J*(*J* + 1),
  P(*J*) = *ν̃*<sub>0</sub> + *B̃*<sub>1</sub>(*J* − 1)*J* − *B̃*<sub>0</sub>*J*(*J* + 1), from 22.2's *F̃*(*J*) with one constant for each vibrational
  level (distortion neglected, said so); *B̃*<sub>1</sub> < *B̃*<sub>0</sub> because the molecule in *v* = 1 samples a longer average bond (the
  reason 16.3's In practice gave for *v* = 0, cite), which is why the R lines close up and the P lines spread apart. Combination differences (Math
  note): R(*J* − 1) − P(*J* + 1) = 4*B̃*<sub>0</sub>(*J* + ½) and R(*J*) − P(*J*) = 4*B̃*<sub>1</sub>(*J* + ½) (`eq-ch22-ban-comb`), each holding one
  constant only because the two lines share an upper or a lower level. The bond lengths *r*<sub>0</sub> and *r*<sub>1</sub> follow by 22.2's method
  (cite; one line, no repeat of its Worked example). Do not introduce the vibration–rotation constant *α*<sub>e</sub> (*α* is the polarizability
  here); if you want *B̃*<sub>e</sub>, write it as *B̃*<sub>0</sub> + ½(*B̃*<sub>0</sub> − *B̃*<sub>1</sub>) in a Challenge.
- **Isotopes.** Each line is doubled because chlorine has two common isotopes (abundances from the registry's nuclides, the intensity ratio of
  the pair); the splitting comes from the reduced mass (15.3's `eq-ch15-osc-mu` and `eq-ch15-osc-omega`: the band origin scales roughly as
  *μ*<sup>−1/2</sup>, cite 15.3's H<sub>2</sub>/D<sub>2</sub> argument), grows away from the band center because *B̃* also depends on *μ*, and is a
  couple of cm⁻¹ (script).
- **Raman scattering.** Polarizability (`\term`): the light's oscillating field induces a dipole proportional to the field,
  **μ**<sub>ind</sub> = *α***E** (`eq-ch22-ban-induced`); if *α* changes as the molecule turns or vibrates, the induced dipole oscillates at the sum
  and difference of the light's frequency and the molecule's, so some scattered light is shifted by a molecular step (22.1's Raman scattering, cite).
  Stokes and anti-Stokes lines (terms), the Raman shift (proposal: *Δν̃*), the anti-Stokes lines weaker by the population ratio of 22.1 (one
  number at 298 K, script); the shift does not depend on the laser's color (the misconception).
- **Raman rules.** The gross rule (the polarizability must change; it depends on the orientation of a linear molecule, so every linear molecule,
  N<sub>2</sub> and O<sub>2</sub> included, shows a rotational Raman spectrum, while spherical rotors such as CH<sub>4</sub> do not); rotational
  Raman Δ*J* = 0, ±2 (the polarizability returns to itself after a half turn, so two units of rotation per scattering, one sentence of picture, no
  derivation); lines at ±*B̃*(4*J* + 6) from the exciting line (`eq-ch22-ban-rotraman`), the first at 6*B̃*, spaced by 4*B̃*. Vibrational Raman: the
  polarizability must change as the bond stretches, true for every diatomic, so N<sub>2</sub> and O<sub>2</sub>, silent in 22.3's infrared, show
  their vibrations here (shift = 22.3's fundamental, script). 21.3's rule that Raman-active modes have the species of quadratic functions is the
  symmetry form of this (cite in a clause, because the polarizability links two field components); leave the exclusion rule to 22.5.
- **Nuclear spin statistics** (`\term{nuclear spin statistics}`, briefly): nuclei carry spin as electrons do (17.3, cite); exchanging the two
  identical nuclei of a homonuclear molecule is a rotation by half a turn, and the Pauli principle for nuclei (18.3's principle extended, said as
  a statement, cite) then gives even and odd *J* different weights: for <sup>14</sup>N<sub>2</sub> (each nucleus with spin quantum number 1,
  written in words) the even-*J* lines are twice as strong as the odd (2:1, from the counting, script), and for <sup>16</sup>O<sub>2</sub> (spin 0)
  every other level is missing altogether (one clause, hedged: O<sub>2</sub>'s electron spin complicates its levels, so name only the missing
  levels). No nuclear magnetic moments, no magnetogyric ratio (Chapter 24's, `sec-ch24-nuclear`); no ortho and para hydrogen unless one sentence
  fits and is sourced.

**Chapter 22's shared examples, so that no calculation is done twice.** 22.1: CO's three ladders (entry and Table 1), CO's rotational and
vibrational populations at 298 K, one chromophore in solution (Worked example), one Doppler-broadened line, a lifetime-broadened line. 22.2: CO's
rotational spectrum and its bond length *r*<sub>0</sub> (Worked example, Figure 1), a table of diatomic rotational constants (with HCl's
*B̃*<sub>0</sub>), CO's most intense line. 22.3: HCl's harmonic wavenumber and *x*<sub>e</sub> from its fundamental and overtone (Worked example),
CO's (Your turn), N<sub>2</sub> and O<sub>2</sub> silent in the infrared (entry), HCl's levels in the Morse well, a Birge–Sponer molecule, a table of
vibrational constants with N<sub>2</sub>'s and O<sub>2</sub>'s fundamentals. **22.4: the HCl band with both isotopes (entry, Figure 1),
*B̃*<sub>0</sub> and *B̃*<sub>1</sub> of H<sup>35</sup>Cl by combination differences (Worked example), H<sup>37</sup>Cl or DCl (Your turn),
N<sub>2</sub>'s rotational Raman spectrum with Stokes and anti-Stokes sides and its 2:1 alternation (Figure 2), N<sub>2</sub>'s and O<sub>2</sub>'s
vibrational Raman shifts (text), the Raman application (In practice).** 22.5: H<sub>2</sub>O, CO<sub>2</sub> (its Raman-only symmetric stretch),
an organic molecule, group frequencies, Earth's outgoing infrared. Your *B̃*<sub>0</sub> of HCl should agree with 22.2's table (same registry
source): check it in your script and say so in a clause, citing 22.2 by section.

**Chapter-wide rules for Chapter 22** (all five packets carry them):

- **Units.** Wavenumbers in cm⁻¹; microwave line frequencies in GHz (with *ν* = *cν̃*, 13.1's relations, cite); bond lengths in pm (the registry
  stores Å: multiply by 100 in the script); level energies against *k*<sub>B</sub>*T* as a ratio or with *k*<sub>B</sub>*T*/*hc* in cm⁻¹ (script);
  dissociation energies in kJ mol⁻¹ to 0.1 and in eV to three decimals, as Chapter 19 prints them; dipole moments in D (19.4); molar absorption
  coefficients in L mol⁻¹ cm⁻¹; concentrations in mol L⁻¹. Laser wavelengths in nm.
- **Room temperature is 298 K** (as 15.3 and 16.3 print it; `s153-T`, `s163-T`), 298.15 K only where the standard temperature is meant
  (`spec/formatting.md` §7).
- **Constants** in the text at four figures; more digits only inside a chain that needs them (a bond length from *B̃*, an isotope splitting), and
  the text says so where it happens, as 16.3's Example did. Nuclide masses from the registry's `nuclides` entries (H-1, H-2, C-12, N-14, O-16,
  Cl-35, Cl-37), as 15.3 and 16.3 used them.
- **Four-digit numbers ungrouped** (2886, 2331); five-digit numbers in prose with a comma (18,797); **never a `\val` key whose value carries a
  thousands comma inside `\SI` or `\num`** (siunitx reads it as a decimal point): for such keys write `\val{key}~\si{unit}`, and run
  `tools/si_comma_check.py`. A laser's wavenumber (five digits) is the case to watch.
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which. A computed stick spectrum is "computed
  from the measured constants", never shown as a measured spectrum; no band shapes are invented.
- **Equilibrium bond length *r*<sub>e</sub>** (lowercase, as 15.3, 16.3 and the registry write it); Chapter 19's *R*<sub>e</sub> is the same quantity
  (say so once where 19.1 is cited). *R* never means the gas constant in Chapter 22.
- **Degeneracy is never *g*** (notation.md §6: *g* is the *g*-factor in Part IV; degeneracy *g* is Part V's): write (2*J* + 1) or "the number of
  states in the level"; the nuclear-spin weights are "weights" in words or a ratio.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4 below.
- **Measured ionization energies**, if any appear, at 0.001 eV; *a*<sub>0</sub> = 52.92 pm in arithmetic (Part III conventions; unlikely here).

**Overlap with Part III and Chapters 23–24 (cite by label only).**

- **16.3** (`sec-ch16-rotor`): the rigid rotor, (2*J* + 1) degeneracy, the In practice's reason why the vibrating molecule samples a longer bond.
- **15.3** (`sec-ch15-oscillator`): reduced mass (`eq-ch15-osc-mu`), `eq-ch15-osc-omega`, the H<sub>2</sub>/D<sub>2</sub> frequency ratio and the
  misconception; **16.3**'s DCl Your turn (rotation with the heavier isotope): your isotope splitting builds on both; cite, do not repeat.
- **17.3** (`sec-ch17-spin`): electron spin (term), spin quantum number; **18.3** (`sec-ch18-pauli`): indistinguishable particles, antisymmetric
  wavefunction, Pauli exclusion principle (terms), `eq-ch18-pau-anti`. Your nuclear spin statistics apply the exchange idea to nuclei; cite both,
  state the nuclear rule as a statement (bosons and fermions need not be named; if you name them, define them in a clause).
- **13.1** (`sec-ch13-waves`), **13.2** (`sec-ch13-photons`): wavelength, wavenumber, photon energy; laser wavelengths converted with them.
- **2.5** (`sec-ch02-dependence`): *α* is the expansion coefficient there; **19.2** (`sec-ch19-lcao`), **20.2** (`sec-ch20-huckel`): *α* is the
  Coulomb integral; **18.3**: *α* and *β* are spin functions. All other chapters: your *α* is the polarizability.
- **23.2** (`sec-ch23-fluorescence`): fluorescence (term) and its Stokes shift (23.2 uses "Stokes shift" for emission): your misconception may
  contrast Raman scattering with emission after absorption in words, without `\term`ing fluorescence or pointing to 23.2; say "Stokes line" and
  "Raman shift", never "Stokes shift", so that 23.2's term stays distinct.
- **23.3** (`sec-ch23-lasers`): lasers; a Raman spectrometer's laser is named as a light source only.
- **24.1** (`sec-ch24-nuclear`): nuclear spin and its magnetic moment; you need only the spin quantum numbers of <sup>14</sup>N and
  <sup>16</sup>O, in words.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its target; the natural one is to 22.5
("in a molecule with a center of inversion the two kinds of spectrum see different vibrations, Section 22.5"), which 22.5 delivers with the
exclusion rule.

## 3. Prerequisites the reader brings

From 22.1–22.3 (parallel): Raman scattering named, the transition dipole, populations; *B̃*, *F̃*(*J*), Δ*J* = ±1, *r*<sub>0</sub>; *G̃*(*v*), the
fundamental, Δ*v* = ±1, HCl's constants. From 21.3 (parallel): Raman activity and the quadratic functions. Part III: reduced mass and isotopes
(15.3, 16.3), spin and the Pauli principle (17.3, 18.3), photons (13.2). General chemistry: isotopes and their abundances; organic chemists may
have seen a Raman spectrometer.

## 4. Notation (`spec/notation.md`)

**Listed:** *B̃* (§6), *J*, *v* (§6), *ν̃* (§6), **μ** bold dipole (§6), *μ* reduced mass plain (§5), *k*<sub>B</sub>, *h*, *c* (§2). Vectors through
`\vect`.

**Not in notation.md; use these forms and list them in your note:**

- **R(*J*), P(*J*), Q** for the lines and branches, the letters upright (`\mathrm{R}(J)`, `\mathrm{P}(J)`; *R* italic is the gas constant and *P*
  the steric factor of 11.1, other chapters), `eq-ch22-ban-branches`.
- ***ν̃*<sub>0</sub>** for the band origin (`\tilde{\nu}_0`; 22.5 uses *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> as mode numbers, another
  section).
- ***B̃*<sub>0</sub>, *B̃*<sub>1</sub>** for the rotational constants of *v* = 0 and *v* = 1 (22.2 defines *B̃*<sub>0</sub>), *r*<sub>1</sub> for the
  bond length from *B̃*<sub>1</sub>.
- ***F̃*(*J*)** and ***G̃*(*v*)** as 22.2 and 22.3 define them (cite the sections).
- ***α*** for the polarizability (outline decision 7; the expansion coefficient, Coulomb integral and spin function *α* are other chapters), with
  `eq-ch22-ban-induced`: **μ**<sub>ind</sub> = *α***E**, where **E** (`\vect{E}`) is the electric field of the light; **energy is not written *E* in
  this section** (use terms in cm⁻¹), so the bold field cannot be misread.
- ***Δν̃*** for the Raman shift, ***ν̃*<sub>in</sub>** for the wavenumber of the incident (laser) light, `eq-ch22-ban-rotraman`.
- Nuclear spin quantum numbers **in words** ("spin quantum number 1"): *I* is the moment of inertia in 22.2 and the nuclear spin quantum number in
  Chapter 24; this section needs neither symbol.

**Collisions:** *α* (above); R and P upright (above); *ν̃*<sub>0</sub> against 22.5's mode numbers; **E** bold field against energy (above);
*μ* plain reduced mass against **μ** bold dipole and **μ**<sub>ind</sub>; *J* rotational quantum number (18.4's *J* and Chapter 24's coupling constant
are other chapters).

**Terms** (`\term` once each): P branch, R branch, Q branch, band origin, combination differences (optional, if named as a method), polarizability,
Stokes line(s), anti-Stokes line(s), Raman shift, rotational Raman spectrum (optional), vibrational Raman spectrum (optional), nuclear spin statistics,
intensity alternation (optional). Do not `\term` Raman scattering, Rayleigh scattering (22.1), rotational constant (22.2), fundamental (22.3), reduced
mass (15.3), Pauli exclusion principle (18.3), electron spin (17.3), Stokes shift or fluorescence (23.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it covers Chapters 21 and 22) and
its numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in your script how to handle any finding that touches you and
say so in your note. Earlier registries: `work/ch13`, `work/ch15`, `work/ch17`, `work/ch19` (each with `registry_values.md` and `flags_registry.json`).

**What this section needs** (the note gives the keys and values; do not copy values from anywhere else):

- **Measured line positions of HCl's fundamental band** (both isotopologues, several R and P lines, with source: a published line list such as the
  HITRAN database or a laboratory paper, as the note records). If only the constants are stored (`species.HCl.diatomic_constants_X_huber_herzberg`:
  *ω*<sub>e</sub>, *ω*<sub>e</sub>*x*<sub>e</sub>, *B*<sub>e</sub>, *α*<sub>e</sub>), compute the lines from them for Figure 1 (say "computed from the
  measured constants") and use the computed lines in the Worked example only if you say plainly that they are computed, which weakens the example:
  then ask the registry agent for measured lines in your note.
- **Chlorine's isotopic abundances** (`nuclides.Cl-35`, `nuclides.Cl-37`, with masses) for the doubling and its intensity ratio; H-1, H-2 for DCl.
- **N<sub>2</sub>'s rotational constant and vibrational fundamental** (`species.N2.diatomic_constants_X_huber_herzberg`) for Figure 2 and the text;
  O<sub>2</sub>'s fundamental (`species.O2.diatomic_constants_X_huber_herzberg`); a measured N<sub>2</sub> Raman shift if stored.
- **Nuclear spins** of <sup>14</sup>N and <sup>16</sup>O (registry nuclides, if stored; else the note supplies them with a source).
- **A laser wavelength** for the Raman examples (a common one, for example 532 nm, as a chosen value said so, or from the In practice's source).
- **The In practice application** (Raman identification in a museum or a pharmacy, with one or two numbers and a source).
- Constants `constants.h`, `c`, `k_B`, `u`.

**Missing.** A value you need that is not there is proposed in your note with its source and added to SB's registry with full source, never typed into
the text. Every number reaches the text through `\val{s224-…}` from `compute/ch22/ch22_04.py`. Values earlier sections printed are recomputed from the
registry in your own script. In matplotlib labels write ν̃, B̃, R(0), P(1) as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline: **combination differences: subtracting two lines to isolate one constant** (`mathnote`, one to four sentences, at
`eq-ch22-ban-comb`): R(*J* − 1) and P(*J* + 1) start from different lower levels but end on the same upper level, so their difference contains only the
lower levels' terms, *F̃*<sub>0</sub>(*J* + 1) − *F̃*<sub>0</sub>(*J* − 1) = *B̃*<sub>0</sub>(4*J* + 2); likewise R(*J*) − P(*J*) shares the lower level and
gives *B̃*<sub>1</sub>(4*J* + 2). Subtracting removes everything the two lines share, here the band origin and the other state's constant. Show one
algebra line; no other Math note is needed (the reduced-mass scaling is 15.3's).

## 7. References to imitate for form, not content

`book/src/ch13_03.tex` (lines that are differences of terms: Eq. 13.16, Table 13.2, the Math note on a difference of two terms), `book/src/ch16_03.tex`
(the rotor and its isotope Your turn), `book/src/ch15_03.tex` (the H<sub>2</sub>/D<sub>2</sub> comparison), `book/src/ch18_03.tex` (exchanging two
identical particles), their practice and solution files, and `book/compute/ch16/ch16_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples,
§6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch22_04.tex` | replace the placeholder; starts `\section{Vibration--rotation bands and Raman spectra}\label{sec-ch22-bands}` (numbers as 22.4) |
| `SB/src/ch22_04_practice.tex` | `\practicegroup{sec-ch22-bands}`, then `\practiceitem{prc-ch22-ban-…}{…}` and `\challengeitem{chl-ch22-ban-…}{…}` |
| `SB/src/ch22_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch22/ch22_04.py` | every number; writes `SB/compute/out/ch22_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch22_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch22/22-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P22.n and C22.n); the record of the macros, file names and label prefixes is
`work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line `\answer{…}` (`spec/formatting.md` §10, 2026-11-15); the
macro is not yet defined in the style files, so write that line as "Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `ban-`: `eq-ch22-ban-…`, `fig-ch22-ban-…`, `tab-ch22-ban-…`, `ex-ch22-ban-…`, `der-ch22-ban-…`,
`prc-ch22-ban-…`, `chl-ch22-ban-…`. `\val` keys start with `s224-`. Number the branch formulas (`eq-ch22-ban-branches`), the combination differences
(`eq-ch22-ban-comb`), the induced dipole (`eq-ch22-ban-induced`) and the rotational Raman lines (`eq-ch22-ban-rotraman`). Label the figures
`fig-ch22-ban-hcl` and `fig-ch22-ban-raman`, the Worked example `ex-ch22-ban-hcl`. Do not edit the chapter file `SB/src/ch22.tex`, the opener stub, the
placeholders, Chapters 0–20, the style files or the build scripts; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`,
no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless: copy `tools/axe/axe.min.js`
into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there (never edit the shared file; other writers audit at
the same time) to `/^(Ch22\.S4|Ch22|Ch22\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s224/html/index.html sandboxes/s224/axe_audit.js sandboxes/s224/axe_result.json` and read
the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT;
if nothing answers, start it, and never stop a server you did not start. Run `python -I tools/column_gaps.py sandboxes/s224/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -I tools/si_comma_check.py sandboxes/s224` and `python -X utf8 -I tools/prose_stats.py sandboxes/s224/src/ch22_04.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary`
with "perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read R(*J*), P(*J*), *B̃*<sub>1</sub>(*J* + 1)(*J* + 2) and
**μ**<sub>ind</sub> = *α***E** sensibly; the two branch formulas must be set as `align*` lines that reflow at 320 px. The en dash in the section title is
`--` in LaTeX. Figures 1 and 2 are data plots from the script (sticks, no invented line shapes), with CSV. If you add a table of lines for the Worked
example, it needs a marked header row and quantity-calculus headings (*ν̃*/cm⁻¹). Wait for every build to finish before reporting. Render every figure and
look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Lead, as text.** After the entry (§11): every vibrational transition of a gas-phase molecule changes its rotation too, so the band splits into
  two combs whose spacings give the rotational constants of both vibrational levels; Raman scattering, which depends on how easily the light distorts
  the electron cloud, sees rotations and vibrations that absorption misses, including those of N<sub>2</sub> and O<sub>2</sub>.
- **Rotation on top of vibration, as text with Figure 1.** P, R and Q branches, band origin (terms), the missing Q branch (§2); the gap.
- **Reading the HCl band, as text with the Math note.** `eq-ch22-ban-branches`, *B̃*<sub>1</sub> < *B̃*<sub>0</sub> and its reason, combination differences
  (Math note, `eq-ch22-ban-comb`), the chlorine doubling and its intensity ratio (script).
- a **Worked example** (`ex-ch22-ban-hcl`): "What rotational constants do the lines of HCl's band give for its two vibrational levels?" Data: four to six
  measured lines of H<sup>35</sup>Cl (registry; for example R(0), R(1), P(1), P(2), P(3)). Method: R(*J* − 1) − P(*J* + 1) for *B̃*<sub>0</sub> and
  R(*J*) − P(*J*) for *B̃*<sub>1</sub>, averaged over the available *J*; then *r*<sub>0</sub> and *r*<sub>1</sub> by 22.2's method (cite; constants with
  the extra digits that a bond length needs, said so). Answer: *B̃*<sub>0</sub>, *B̃*<sub>1</sub> and the two lengths (script), *r*<sub>1</sub> longer by
  a little; *B̃*<sub>0</sub> agrees with 22.2's table (clause). What the student would ask: why the band origin drops out (both lines contain it once).
  Your turn: the same for H<sup>37</sup>Cl, or the band origin from R(0) and P(1) (answer in brackets).
- **Light that comes back with a different color, as text.** Polarizability (term), `eq-ch22-ban-induced`, Stokes and anti-Stokes lines (terms), the
  Raman shift; the anti-Stokes to Stokes intensity ratio for N<sub>2</sub>'s vibrational line at 298 K from 22.1's populations (script; the frequency
  factor that also enters the ratio in a clause, hedged).
- a **Common misconception** worded as the wrong idea: "Some students picture Raman lines as light emitted by molecules that first absorbed the laser
  light." Reply: no level at the laser's photon energy is needed or reached; the shift follows the laser (the same Raman shift for a blue and a green
  laser, numbers from the script), the scattered light appears at once, and light emitted after absorption would sit at fixed wavelengths set by the
  molecule's levels whatever the laser. "Not X but rather Y" if it reads naturally. The chapter varies its openers: 22.1 "It is tempting to think …",
  22.2 "Some students expect …", 22.3 "A common reading of a weak overtone is …", 22.5 "A common reading of a group frequency is …". (22.2 and you both
  open with "Some students": change one to "It is easy to suppose …" or another opener if the chapter reader asks; write yours as given unless you find
  a better one.)
- **Rules for scattering, as text with Figure 2.** The gross rule for Raman, rotational Δ*J* = 0, ±2 and `eq-ch22-ban-rotraman`, the first line at
  6*B̃* and the spacing 4*B̃*; N<sub>2</sub>'s *B̃* read from Figure 2's spacing (script; it agrees with the constant from the registry); vibrational Raman
  of N<sub>2</sub> and O<sub>2</sub> (shifts from the script), the two gases 22.3 found silent in the infrared. 21.3's symmetry rule in a clause.
- **Lines that alternate in strength, as text.** Nuclear spin statistics (term), N<sub>2</sub>'s 2:1 alternation visible in Figure 2, O<sub>2</sub>'s
  missing lines in a hedged clause (§2).
- an **In practice** (`\begin{practice}{…}`): Raman spectra identify a pigment in a painting or a drug through its packaging without touching the
  sample, with one or two numbers (laser wavelength, a characteristic Raman shift, measurement time or distance; registry source). Under 150 words.

Box count: Worked example, Common misconception, In practice (three; never two of a type adjacent).

Figures:

1. **HCl's fundamental band at high resolution** (`fig-ch22-ban-hcl`, matplotlib): sticks for H<sup>35</sup>Cl and H<sup>37</sup>Cl (measured lines where
   stored, else computed from the constants, said so), heights proportional to the lower level's population at 298 K times the isotope abundance (the
   rotational line strength factors other than the population left out and said so in the caption), the P and R branches labeled, the gap at
   *ν̃*<sub>0</sub> marked, the two isotopes distinguished by line style or marker as well as by shade (never by color alone). Wavenumber axis in cm⁻¹,
   decreasing to the right or increasing (state it; chemists' infrared spectra often run right to left, but the book's other figures increase to the
   right: keep it increasing). Message: two combs with a gap at the band origin, every tooth doubled by chlorine's two isotopes. An inset or a
   second panel of four lines near the center if the doubling is too small to see at full width (one job per panel). CSV.
2. **N<sub>2</sub>'s rotational Raman spectrum** (`fig-ch22-ban-raman`, matplotlib, computed): Stokes and anti-Stokes lines on either side of the
   exciting line (shown as a tall stick cut off, or marked), Raman shift in cm⁻¹ on the axis, heights from (2*J* + 1) × the Boltzmann factor × the
   nuclear-spin weight (2 for even *J*, 1 for odd; script), the first line at 6*B̃* marked. Message: lines spaced by 4*B̃*, alternating in strength 2:1,
   slightly weaker on the anti-Stokes side. Say "computed from the measured rotational constant; line strength factors other than the populations and
   the spin weights are left out". CSV.

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: the positions of R(0), R(1), P(1) and P(2) of DCl from its
constants (registry, if stored; else of H<sup>37</sup>Cl) and the width of the gap; the separation of the H<sup>35</sup>Cl and H<sup>37</sup>Cl band origins
from the reduced-mass ratio (15.3's scaling; a (Math skill) item on a square root of a ratio); the wavelengths of N<sub>2</sub>'s vibrational Stokes and
anti-Stokes lines with a 532 nm laser, and the same shift with a 785 nm laser; the anti-Stokes to Stokes population ratio for O<sub>2</sub>'s vibrational
line at 298 K and in a flame (combustion diagnostics); which of H<sub>2</sub>, HCl, CH<sub>4</sub>, CO<sub>2</sub>, SF<sub>6</sub> and N<sub>2</sub> show a
rotational Raman spectrum; why <sup>16</sup>O<sub>2</sub>'s rotational Raman spectrum shows only half the lines that <sup>16</sup>O<sup>18</sup>O's
shows. Challenges 1–3, for example: *B̃*<sub>e</sub> and *r*<sub>e</sub> from *B̃*<sub>0</sub> and *B̃*<sub>1</sub> (with *B̃*<sub>e</sub> = *B̃*<sub>0</sub> +
½(*B̃*<sub>0</sub> − *B̃*<sub>1</sub>), stated), compared with 16.3's *r*<sub>e</sub>; the temperature of a gas from the ratio of its anti-Stokes and Stokes
vibrational lines (a Raman thermometer; combustion or atmospheric lidar context, sourced if a number is printed); the 2:1 weight of N<sub>2</sub> from
counting nuclear-spin states (nine states, six symmetric and three antisymmetric, script). Each with a full worked solution whose numbers come from the
compute script. Vary contexts (the atmosphere, combustion, art and medicine, the laboratory). Avoid polyatomic normal modes and the exclusion rule (22.5),
NMR (Chapter 24), fluorescence (23.2).

**Interactives.** None in the text. In your note, name where one would go: the HCl band with a resolution slider, the two isotopes merging into single lines
at low resolution and the branches into two humps at lower still (Figure 1 is its static equivalent; the outline's interactive candidate).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after it rather than
between subject and verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does the infrared band of HCl, seen at high resolution, split into two combs with a gap in the middle and every tooth doubled, and how
  do N<sub>2</sub> and O<sub>2</sub>, silent in the infrared, show their rotations and vibrations at all?
- **Answer:** Each vibrational step changes the rotation by one unit up or down, so lines fall on either side of an empty band origin, spaced by the
  rotational constants of the two levels, which combination differences separate; chlorine's two isotopes give two slightly shifted copies; Raman
  scattering, through a polarizability that changes with orientation and bond length, shows rotation in steps of two and the vibrations of every diatomic,
  with line strengths that nuclear spins make alternate.
- **Steps** (one per subsection):
  1. Rotation on top of vibration (branches; the gap; Figure 1).
  2. Reading the HCl band (two constants; the Math note; isotopes; the Worked example).
  3. Light that comes back with a different color (polarizability; Stokes and anti-Stokes; the misconception).
  4. Rules for scattering (Δ*J* = ±2; vibrational Raman of N<sub>2</sub> and O<sub>2</sub>; Figure 2).
  5. Lines that alternate in strength (spin statistics; In practice).
- **Entry: the result itself, as a picture.** The HCl band at high resolution described in two sentences (two combs, a gap, doubled teeth), with Figure 1
  placed near the start; by the end of the first page the reader knows that the section reads both features and then turns to scattering. The other
  Chapter 22 entries differ: 22.1 opens with a result in a table (CO's three ladders), 22.2 with a historical episode read backward (16.3's CO line), 22.3
  with a puzzle (N<sub>2</sub> and O<sub>2</sub> silent in the infrared), 22.5 with 22.3's puzzle closed (CO<sub>2</sub>).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **15.3** (`sec-ch15-oscillator`): reduced mass (term), `eq-ch15-osc-mu`, `eq-ch15-osc-omega`, the H<sub>2</sub>/D<sub>2</sub> comparison ("Same spring,
  different masses") and the misconception; Example 15.3 (HCl's force constant); Practice item `prc-ch15-osc-isotope` (DCl's reduced mass).
- **16.3** (`sec-ch16-rotor`): `eq-ch16-rot-inertia`, `eq-ch16-rot-rotor`, Example 16.3 (HCl's first rotational step; Your turn DCl), In practice (CO; the
  longer bond sampled in the lowest vibrational level).
- **17.3** (`sec-ch17-spin`): electron spin, spin quantum number (terms), the Stern–Gerlach experiment; **18.3** (`sec-ch18-pauli`): indistinguishable
  particles, antisymmetric wavefunction, Pauli exclusion principle, exchange (terms), `eq-ch18-pau-anti`, Example 18.3 (helium's two electrons).
- **13.3** (`sec-ch13-discrete`): lines as differences of terms, `eq-ch13-dis-terms`, the Math note on a difference of two terms, Challenge
  `chl-ch13-dis-infrared` (differences of observed wavenumbers give new lines: the idea behind combination differences; cite it in a clause).
- **13.1** (`sec-ch13-waves`), **13.2** (`sec-ch13-photons`): wavenumber and photon energy; **18.4** (`sec-ch18-terms`): singlet and triplet (O<sub>2</sub>'s
  triplet ground state, 19.3).
- **19.3** (`sec-ch19-diatomics`): O<sub>2</sub>'s two unpaired electrons and triplet ground state; one clause at most, for why O<sub>2</sub>'s rotational
  levels are complicated.

Molecules and data already used elsewhere: HCl's force constant and zero-point energy (15.3), HCl's and DCl's first rotational steps (16.3), N<sub>2</sub>'s
and O<sub>2</sub>'s force constants (15.3), their bond orders and magnetism (19.3). Nothing on P and R branches, combination differences, polarizability,
Raman lines or nuclear spin statistics exists before Chapter 22.
