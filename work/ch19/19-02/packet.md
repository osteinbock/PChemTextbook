# Section packet: 19.2 One electron, two nuclei: the LCAO method

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s192/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2.

## 1. Assignment

- **Section:** 19.2 *One electron, two nuclei: the LCAO method*, Chapter 19 *Chemical bonding:
  valence-bond and molecular-orbital theory*, the second of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 350 words on the lead and H<sub>2</sub><sup>+</sup> as the test case; 450 on the
  trial function and its picture; 600 on the three integrals, their meaning and limits (with the
  overlap formula and a figure or a few numbers); 450 on the Derivation of the secular equations with
  the Math note; 450 on the two energies and why the antibonding one rises more; 450 on the Worked
  example; 450 on the variation ladder (the table); 400 on the orbitals and their node (Figure 2); 300
  on the misconception; 100 to close the loop with the entry.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 19.2 | One electron, two nuclei: the LCAO method | 5 | Linear combination of atomic orbitals; overlap, Coulomb and resonance integrals; the secular equations and the bonding and antibonding energies; why the antibonding orbital is raised more than the bonding one is lowered; the variation principle as the justification | Two linear equations and the condition that their determinant vanishes |

  The title was renamed by the title check (draft 0.1 was "Molecular orbitals of the hydrogen
  molecule-ion", close to Atkins 9B "Molecular orbital theory: the hydrogen molecule-ion"). Avoid these
  subsection headings (from memory, not from a checked contents page; the style checker checks): "The
  hydrogen molecule-ion", "Linear combinations of atomic orbitals", "Orbital notation" (Atkins 9B);
  "H2+ Is the Prototypical Species of Molecular-Orbital Theory", "The Overlap Integral Is a Quantitative
  Measure of the Overlap …", "The Stability of a Chemical Bond Is a Quantum-Mechanical Effect", "The
  Simplest Molecular-Orbital Treatment of H2+ Yields a Bonding Orbital and an Antibonding Orbital"
  (McQuarrie & Simon 9); "Molecular Orbital Theory of H2+", "Bonding and Antibonding Orbitals" (Engel &
  Reid). Standard names ("The secular equations") are acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("A trial orbital built
  from two atoms", "Three integrals that decide the bond", "Two equations, two energies", "Why the
  antibonding orbital climbs further", "Better trial functions, lower energies", "Where the electron
  goes").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit
  it): "liquid oxygen hangs between the poles of a magnet and liquid nitrogen pours straight through;
  the simple Lewis structures of the two molecules cannot explain the difference, and molecular
  orbitals explain it in one diagram." 19.3 delivers it; you build the tool, the molecular orbital, on
  the one molecule where it is the whole story.

## 2. Neighbors

**Before and after this section (Chapter 19):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 19.1 | Potential-energy curves and the electron-pair bond | 4 | The Born–Oppenheimer approximation; the molecular potential-energy curve, bond length, *D*<sub>e</sub> and *D*<sub>0</sub>; valence-bond theory of H<sub>2</sub>: spin pairing and resonance in brief; σ and π bonds; hybridization and bond angles (sp, sp<sup>2</sup>, sp<sup>3</sup>) | Reading the minimum and curvature of a curve |
| 19.3 | Bond order and magnetism in diatomic molecules | 5 | σ and π molecular orbitals; g and u labels from inversion symmetry (named, not yet group theory); s–p mixing and the change in orbital order between N<sub>2</sub> and O<sub>2</sub>; bond order compared with bond lengths and dissociation energies; the paramagnetism of O<sub>2</sub>; photoelectron spectra as evidence for orbital energies | — |

19.1 is written at the same time and is a placeholder in SB: cite it as `Section~\ref{sec-ch19-pairbond}`
for the Born–Oppenheimer approximation, the potential-energy curve, *R*, *R*<sub>e</sub>, *D*<sub>e</sub> and *D*<sub>0</sub>
(its definitions, which you use without re-teaching), and the electron-pair picture of H<sub>2</sub>. Its
planned Key idea (not final): two electrons with paired spins shared between two nuclei lower the energy
along a potential-energy curve; the bond breaks for less than the depth of the well because of the
zero-point energy; hybrids of s and p account for the angles of simple molecules.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its
own sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or
`\val` keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation (term); the potential-energy curve as the one-dimensional case of 11.1's potential-energy surface; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>, *D*<sub>e</sub> = *D*<sub>0</sub> + zero-point energy; *D*<sub>0</sub> at 0 K against 3.2's bond dissociation enthalpy at 298.15 K (explained once); curvature as 15.3's force constant; H<sub>2</sub>'s curve; the electron-pair picture of H<sub>2</sub> (spin pairing, the 1927 product function, ionic structures and resonance in brief); σ and π bonds; sp, sp², sp³ hybrids and ideal angles; CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub>, H<sub>2</sub>O geometries | 19.1 |
| **LCAO (term); overlap, Coulomb and resonance integrals *S*, *α*, *β*; the 2 × 2 secular equations and the vanishing determinant; *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*); why the antibonding orbital rises more than the bonding one falls; H<sub>2</sub><sup>+</sup> computed, against the large-basis result and thermochemistry; the variation ladder; bonding and antibonding orbitals and the node; the hartree *E*<sub>h</sub> defined for Chapter 19** | **19.2** |
| σ and π molecular orbitals from 2s and 2p; g and u from inversion (named); s–p mixing and the two orderings; configurations and bond order (term) of B<sub>2</sub>–F<sub>2</sub> (H<sub>2</sub> and He<sub>2</sub> in a clause) against *R*<sub>e</sub> and *D*<sub>0</sub>; paramagnetism of O<sub>2</sub> and B<sub>2</sub>; N<sub>2</sub><sup>+</sup> and O<sub>2</sub><sup>+</sup>; photoelectron spectroscopy (term); HOMO (term) | 19.3 |
| Heteronuclear diatomics: unequal Coulomb integrals and coefficients, normalization; electronegativity (term), Pauling and Mulliken; dipole moment (term), the debye, the ionic limit, percent ionic character; HF, HCl, HBr, HI, CO, LiF, NaCl, KCl | 19.4 |
| Localized and delocalized orbitals as one wavefunction (change of basis); water's valence ionization energies; hybrid s character from a bond angle; a qualitative Walsh diagram | 20.1 |
| Hückel approximations; matrices, eigenvalues, eigenvectors (taught); ethene, butadiene, benzene, cyclobutadiene; delocalization energy, *β* from 3.2's benzene number; aromaticity, 4*n* + 2; LUMO, HOMO–LUMO gap; polyene colors | 20.2 |
| Hartree–Fock method, self-consistent field; orbital energies *ε*<sub>*i*</sub>; iteration (helium); Slater and Gaussian basis functions; basis-set types and names (STO-3G named and explained there); water across seven bases; Koopmans' theorem; what Hartree–Fock misses | 20.3 |
| Correlation energy; MP2, CCSD, CCSD(T); density functional theory; geometries, frequencies, reaction energies; cost against accuracy; the worked calculation; the optional AI chat assistant | 20.4 |

So in this section: H<sub>2</sub><sup>+</sup> only. The two-electron molecule H<sub>2</sub> in the orbital picture (both
electrons in the bonding orbital) and He<sub>2</sub> belong to 19.3, which fills orbitals; you may end with one
sentence that a second electron can join the first in the bonding orbital, with opposite spin (18.3,
cite), as the step 19.3 takes. The labels σ<sub>g</sub> and σ<sub>u</sub> are 19.3's: call your two orbitals the
bonding and the antibonding orbital (*ψ*<sub>+</sub> and *ψ*<sub>−</sub>). The secular determinant and its 2 × 2
solution are yours; 20.2 extends them to larger matrices and cites you for the 2 × 2 case and for *α*,
*β* and *S*. You mention a "basis" only in the sense of the two atomic orbitals you combine; the word
basis set and the names of basis sets (STO-3G, cc-pVTZ) are 20.3's terms: in your ladder, call the
database rows "a minimal set of Gaussian functions" and "large sets of functions", and give the
database's names only in the table's note if at all (20.3 explains them).

**Chapter 19's shared examples, so that no calculation is done twice.** 19.1: H<sub>2</sub>, HF, N<sub>2</sub>,
CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub>, H<sub>2</sub>O. 19.2: H<sub>2</sub><sup>+</sup> (all of it, including its
*D*<sub>0</sub> from thermochemistry). 19.3: B<sub>2</sub>–F<sub>2</sub>, N<sub>2</sub><sup>+</sup>, O<sub>2</sub><sup>+</sup>. 19.4: hydrogen halides, CO,
alkali halides.

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (Chapter 0 prints the ethane bond in pm; the registry stores Å, so
  multiply by 100 in the script). Energies of bonds, orbitals, ionization and electron attachment in
  eV, with kJ mol⁻¹ beside them where a Part I quantity is compared (1 eV per molecule corresponds to
  *eN*<sub>A</sub>, about 96.485 kJ mol⁻¹, computed from `constants.e` and `constants.N_A`). Computed total
  energies in *E*<sub>h</sub> (`constants.E_h`). Zero-point energies and vibrational wavenumbers in cm⁻¹.
  Dipole moments in D. Angles in degrees.
- ***D*<sub>0</sub> is never stored.** It is computed from 0 K formation enthalpies or, for an ion, by a
  thermochemical cycle with ionization energies. Print it in kJ mol⁻¹ to 0.1 (`spec/formatting.md` §7)
  and in eV to three decimals, unless the stated uncertainty is larger.
- **Measured, computed by our script, or computed in a benchmark database** (CCCBDB, with method and
  basis): text and captions say which. Never call a calculation "exact". For H<sub>2</sub><sup>+</sup>, the honest
  wording is: "for one electron, the database's method is exact within its set of functions, so with
  the largest set it approaches the exact energy of the Born–Oppenheimer curve".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; scientific notation in math mode, mantissa and exponent as two keys.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the
  forms of §4 below, so that the Chapter 19 writers agree.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.1** (`sec-ch18-approx`): the variation principle, and, in its outline row, "linear trial
  functions lead to secular equations (used again in Section 19.2)". 18.1 is a placeholder in SB, so
  you cannot see how far it goes. Cite it for the principle and for the idea that a linear trial
  function leads to secular equations; derive the 2 × 2 equations for H<sub>2</sub><sup>+</sup> yourself in a
  Derivation box (the reader can skip it), so that your section stands on its own. Do not `\term`
  "secular equations" (18.1's term); `\term` "secular determinant". The chapter reader will check the
  overlap.
- **18.3** (`sec-ch18-pauli`): the 2 × 2 determinant and its evaluation (Math note there: "The 2 × 2
  determinant; swapping two rows changes the sign"). Your Math note cites it for how to evaluate a 2 × 2
  determinant and adds only why a vanishing determinant is the condition for a solution other than zero.
- **18.2** (`sec-ch18-helium`): the effective nuclear charge *Z*<sub>eff</sub> as a variational parameter
  in an orbital exponent. If you let the 1s exponent vary (optional row of the ladder), use *Z*<sub>eff</sub>
  in 18.2's sense and cite it.
- **17.1–17.2** (`sec-ch17-hydrogen`, `sec-ch17-orbitals`): the hydrogen 1s orbital and its energy;
  cite for *φ*<sub>1s</sub> and *E*<sub>1s</sub>.
- **14.2–14.3** (`sec-ch14-born`, `sec-ch14-operators`): normalization, operators, expectation values,
  orthogonality; 14.4 (`sec-ch14-uncertainty`) introduced ⟨*φ*|*ψ*⟩ as shorthand, but the book keeps
  writing integrals: write *S* = ∫*φ*<sub>A</sub>*φ*<sub>B</sub> d*τ*.
- **15.1** and **15.2** (`sec-ch15-box`, `sec-ch15-tunneling`): none needed.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by
its target; the natural one is to 19.3 ("Section 19.3 fills orbitals like these with the electrons of
heavier atoms"), which 19.3 delivers.

## 3. Prerequisites the reader brings

General chemistry: the idea of a molecular orbital as a name, bonding and antibonding (many students
have seen an MO diagram as a recipe). Part I: nothing beyond energy units. Part III (parallel): the
Schrödinger equation and operators (14.1, 14.3), normalization (14.2), the hydrogen 1s orbital and its
energy (17.1–17.2), the variation principle and linear trial functions (18.1), the 2 × 2 determinant
(18.3), *Z*<sub>eff</sub> (18.2), the Born–Oppenheimer curve and *D*<sub>e</sub>, *D*<sub>0</sub> (19.1). Mathematics:
two linear equations in two unknowns; partial derivatives (2.5, `sec-ch02-dependence`, for minimizing
the energy in the Derivation).

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ*, *Ĥ*, *E* (§5); ***S*** the overlap integral (§5; entropy does not appear in this part);
*e*, *ε*<sub>0</sub>, *a*<sub>0</sub>, *m*<sub>e</sub>, *h*, *ħ*, *N*<sub>A</sub> (§2); *Z* atomic number (§5).

**Not in notation.md; use these forms and list them in your note** (outline decision 9 names *α* and
*β*; the four Chapter 19 writers use the same forms):

- ***α*** (Coulomb integral) and ***β*** (resonance integral), outline decision 9: *β* is 1/*k*<sub>B</sub>*T*
  in Part V and *α* the expansion coefficient in Part I, both different parts. **Within Part III, *α*
  and *β* also name the spin functions** (18.3 likely writes them) and *α* the fine-structure constant
  (`constants.alpha`, 17.3): none of those appears in Chapter 19. Write spin as arrows or in words.
- **Define *α* and *β* with the electronic Hamiltonian** (kinetic energy and the attraction to both
  nuclei, without the repulsion of the nuclei), and add the nuclear repulsion *e*²/4π*ε*<sub>0</sub>*R* afterward
  to obtain the potential-energy curve of 19.1. Say so in one sentence: books differ in this choice,
  and mixing them is the commonest source of sign errors. With this choice, *α* is the 1s energy lowered
  by the attraction of the electron, spread over atom A, to nucleus B, and *β* contains the overlap.
- ***φ*<sub>A</sub>**, ***φ*<sub>B</sub>**: the 1s orbitals on nuclei A and B (chapter-wide: *φ* for atom-centered
  orbitals, *ψ* for orbitals of the whole molecule). ***ψ*<sub>+</sub>** and ***ψ*<sub>−</sub>**: the bonding and the
  antibonding orbital, ***E*<sub>+</sub>** and ***E*<sub>−</sub>** their energies.
- ***c*<sub>A</sub>**, ***c*<sub>B</sub>**: the coefficients (chapter-wide). Concentration *c*<sub>B</sub> (Part I) does not
  appear in Part III, and the speed of light *c* never carries a subscript; say nothing about it unless a
  checker objects.
- ***R*** and ***R*<sub>e</sub>** as in 19.1 (the internuclear distance and its value at the minimum). **Never
  the gas constant in this section.** Electron–nucleus distances ***r*<sub>A</sub>**, ***r*<sub>B</sub>** (upright
  labels).
- **The normalization factor** written out, 1/(2 ± 2*S*)<sup>1/2</sup>; no symbol (*N* counts things elsewhere).
- ***E*<sub>h</sub>** (`E_\mathrm{h}`), the hartree, `constants.E_h`: define it in a clause at first use as
  *e*²/4π*ε*<sub>0</sub>*a*<sub>0</sub>, twice the ionization energy of a hydrogen atom with an infinitely heavy nucleus
  (if Chapter 17 defines it first, its definition wins; it is a placeholder in SB). The database stores
  its energies in *E*<sub>h</sub>. Distances in units of *a*<sub>0</sub> are convenient in the integrals: write the
  closed forms with *R*/*a*<sub>0</sub> and give *R* in pm beside it in the text.
- ***Z*<sub>eff</sub>** (18.2's symbol, outline decision 9) for a varied 1s exponent, if you use one.
- ***V*(*R*)** for the potential-energy curve, as 19.1 writes it.

**Collisions:** *R* (gas constant, above); *α*, *β* (above); *S* overlap only (no entropy); *E* for
energies of the one-electron molecule (with one electron, the orbital energy is the electronic energy;
say so once).

**Terms** (`\term` once each): linear combination of atomic orbitals (LCAO), molecular orbital, overlap
integral, Coulomb integral, resonance integral, secular determinant, bonding orbital, antibonding orbital,
nodal plane if it reads well. Do not `\term` variation principle, secular equations (18.1), determinant
(18.3), effective nuclear charge (18.2), Born–Oppenheimer approximation, potential-energy curve (19.1).
Say once that "resonance integral" has nothing to do with the resonance of valence-bond structures in
19.1 (one clause).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source; 3
should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every section; decide in your script how
to handle any that touch you, and say so in your note). **Yours: N9** (below, the H<sub>2</sub><sup>+</sup> bond length
and *D*<sub>0</sub>). Part III notes of other chapters: `work/ch13/`, `work/ch15/`, `work/ch17/registry_values.md`.

**Your keys:**

- **H<sub>2</sub><sup>+</sup> calculations:** `species.H2+.hf_calc_cccbdb` (rows for STO-3G, 6-31G\*\*,
  cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ; *E* is the **total** energy, electronic plus nuclear
  repulsion, at each optimized distance, in *E*<sub>h</sub>; *r* in Å). Registry derive, with *E*(H) =
  −0.5 *E*<sub>h</sub>: aug-cc-pVQZ *D*<sub>e</sub> = 0.102536 *E*<sub>h</sub> = 2.790 eV at 1.057 Å (1.997 *a*<sub>0</sub>); cc-pVTZ
  2.782 eV; STO-3G 2.250 eV at 2.005 *a*<sub>0</sub>. (The H atom's −0.5 *E*<sub>h</sub> is the infinite-mass value; in
  the units of *E*<sub>h</sub> it is exact for this purpose; say so if a checker would ask.)
- **H<sub>2</sub><sup>+</sup> measured:** `species.H2+.diatomic_constants_X_huber_herzberg` (*ω*<sub>e</sub> 2321.7 cm⁻¹,
  *ω*<sub>e</sub>*x*<sub>e</sub> 66.2 cm⁻¹, *r*<sub>e</sub> 1.052 Å; per the WebBook page's note 4, *ω*<sub>e</sub> and *r*<sub>e</sub> come from
  Rydberg-series limits of H<sub>2</sub>). The spectroscopic *r*<sub>e</sub> lies 0.005 Å below the calculated
  Born–Oppenheimer minimum (1.057 Å); flag N9: the same page's note 7 gives a theoretical *r*<sub>e</sub> of
  1.0569 Å, agreeing with the database, so the gap is explained on the page. Use the calculated minimum
  (106 pm, script) for the potential-energy curve, and if you print the spectroscopic value too, say which
  is which.
- **Thermochemistry for *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>):** `species.H2.ionization_energy_cccbdb` (15.426 eV;
  evaluated 15.42593 ± 0.00005), `atomic_data.ionization_energies_asd` (H, 13.598434599702 eV),
  `species.H.dHf_0_g_cccbdb` (for *D*<sub>0</sub>(H<sub>2</sub>), 19.1's number, recomputed). Cycle: *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>)
  = *D*<sub>0</sub>(H<sub>2</sub>) + IE(H) − IE(H<sub>2</sub>) = 2.651 eV (registry derive; flag N9 confirms that the WebBook's
  note 9 derives *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>) the same way and gives 2.65073 eV as the latest theoretical value, so the
  cycle is the page's own route). An approximate measured
  *D*<sub>e</sub> follows by adding the zero-point energy, about *ω*<sub>e</sub>/2 − *ω*<sub>e</sub>*x*<sub>e</sub>/4 (state the
  formula as an approximation, cite 15.3 for *ω*<sub>e</sub>/2); it should land near the large-basis 2.790 eV
  (check in the script; print the comparison only if it holds to the printed figures).
- **Constants:** `constants.E_h`, `a_0`, `e`, `epsilon_0`, `N_A`, `h`, `c`.

**Missing.** No stored LCAO integrals or LCAO energies: **your script computes them** (closed forms
below); no measured potential-energy curve of H<sub>2</sub><sup>+</sup> (only its minimum, from the database and the
spectroscopic constants); no STO-3G exponent or contraction (do not describe the database's minimal set
beyond "a minimal set of Gaussian functions fitted to a hydrogen orbital", which 20.3 explains). A value
you need that is not there is proposed in your note with its source and added to SB's registry with full
source, never typed into the text.

**Closed forms for your script** (standard results; verify each yourself, for example against a numerical
integration in elliptic coordinates, and state them in the script's comments; in units of *a*<sub>0</sub> and
*E*<sub>h</sub>, unscaled 1s orbitals, *ρ* = *R*/*a*<sub>0</sub> in the script only):
*S* = e<sup>−ρ</sup>(1 + ρ + ρ²/3); the attraction of the A-centered density to nucleus B, *j* =
(1/ρ)[1 − (1 + ρ)e<sup>−2ρ</sup>]; the mixed attraction *k* = (1 + ρ)e<sup>−ρ</sup>; then *α* = *E*<sub>1s</sub> − *j*,
*β* = *E*<sub>1s</sub>*S* − *k*, *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*), and the curve *V*<sub>±</sub>(*R*) = *E*<sub>±</sub> + 1/ρ
(nuclear repulsion), with *E*<sub>1s</sub> = −½ *E*<sub>h</sub>. Check values your script should reproduce (not to be
typed into the text): the bonding curve has its minimum near 2.49 *a*<sub>0</sub> (about 132 pm) with a depth of
about 1.76 eV; at 2.00 *a*<sub>0</sub>, *S* ≈ 0.586, the bonding curve lies about 1.46 eV below and the
antibonding curve about 9.2 eV above the separated atoms. Whether to print *j* and *k* by name or only *S*,
*α*, *β* is your choice; if you print the closed forms, print *S*'s in the text and leave *α* and *β*'s to a
Challenge.

Every number, including alt text and solutions, reaches the text through `\val{s192-…}` from
`compute/ch19/ch19_02.py`. Values earlier chapters printed are recomputed from the registry in your own
script. In matplotlib labels write ° and * as plain Unicode characters, never mathtext; write
subscripts such as *ψ*<sub>+</sub> with mathtext only if the font rule of `spec/figures_and_accessibility.md`
§3 holds (Arial math), otherwise as plain text ("bonding", "antibonding").

## 6. Math to explain at first use

1. **Two linear equations and the condition that their determinant vanishes**, at the secular
   equations: the equations (*α* − *E*)*c*<sub>A</sub> + (*β* − *ES*)*c*<sub>B</sub> = 0 and (*β* − *ES*)*c*<sub>A</sub> + (*α* −
   *E*)*c*<sub>B</sub> = 0 always have the useless solution *c*<sub>A</sub> = *c*<sub>B</sub> = 0; another solution exists only when
   one equation is a multiple of the other, which is the condition that the 2 × 2 determinant of the
   coefficients vanishes (18.3 showed how to evaluate it, cite); the condition is an equation for *E*
   alone, and each of its roots, put back into either equation, fixes the ratio *c*<sub>A</sub>/*c*<sub>B</sub>, while
   normalization fixes their size. One to four sentences, placed where the determinant first appears.

If the Derivation minimizes the energy with respect to *c*<sub>A</sub> and *c*<sub>B</sub>, it uses partial derivatives
(2.5, `sec-ch02-dependence`): name the rule in the step ("setting the partial derivative with respect to
each coefficient to zero, the other held fixed") rather than adding a second Math note. The quotient rule
(0.2, `sec-ch00-calculus`) may be named in a step the same way. Each Math note is one to four sentences; a
step explained in a Math note is not explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch04_03.tex` and `book/src/ch02_04.tex` (Derivation boxes with assumptions first and the rule
named at each step), `book/src/ch02_05.tex` (a Math note on partial derivatives), `book/src/ch01_04.tex`
(two curves from one model, read for their extremes), `book/src/ch00_01.tex` (a Worked example carrying
units), their practice and solution files, and `book/compute/ch01/ch01_04.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch19_02.tex` | replace the placeholder; starts `\section{One electron, two nuclei: the LCAO method}\label{sec-ch19-lcao}` (numbers as 19.2) |
| `SB/src/ch19_02_practice.tex` | `\practicegroup{sec-ch19-lcao}`, then `\practiceitem{prc-ch19-lca-…}{…}` and `\challengeitem{chl-ch19-lca-…}{…}` |
| `SB/src/ch19_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch19/ch19_02.py` | every number; writes `SB/compute/out/ch19_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch19_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch19/19-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P19.n and C19.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md`
(authoritative). In your prose call them Practice items and Challenges.

Labels, hyphens only, free part starting with `lca-`: `eq-ch19-lca-…`, `fig-ch19-lca-…`,
`tab-ch19-lca-…`, `ex-ch19-lca-…`, `der-ch19-lca-…`, `prc-ch19-lca-…`, `chl-ch19-lca-…`. `\val` keys
start with `s192-`. Number what later sections cite: the trial function (`eq-ch19-lca-trial`), the
three integrals (`eq-ch19-lca-s`, `eq-ch19-lca-alpha`, `eq-ch19-lca-beta`), the secular equations
(`eq-ch19-lca-secular`), the determinant condition (`eq-ch19-lca-det`), the two energies
(`eq-ch19-lca-epm`) and the two orbitals (`eq-ch19-lca-psi`); 19.4 and 20.2 cite them. Do not edit the
chapter file `SB/src/ch19.tex`, the opener stub, the placeholders, Chapters 0–18, the style files or the
build scripts; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s192/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch19\.S2|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is
done, and remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s192/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s192/src/ch19_02.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. **Wide displays are the main risk here:**
the two secular equations, the determinant, *E*<sub>±</sub> with its fraction, the integrals with *R*/*a*<sub>0</sub>,
and every line with numbers; set them as `align` lines, put the determinant in a 2 × 2 `vmatrix` (check
that LaTeXML renders it and MathML reads it as a determinant), and check the 320 px reflow. The ladder
table needs a marked header row, at most five or six columns, quantity-calculus headings
(*D*<sub>e</sub>/eV, *R*<sub>e</sub>/pm) and right-aligned numeric cells in HTML. Check that MathML reads *α*, *β*,
*S*, *E*<sub>±</sub>, *ψ*<sub>±</sub>, *E*<sub>h</sub> and *a*<sub>0</sub> sensibly. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Lead, as text.** After the entry (§11), state what the section establishes: the simplest molecular
  orbital, a sum of the two atoms' 1s orbitals, binds H<sub>2</sub><sup>+</sup>, gives two energies, and is a first
  rung on a ladder of better trial functions, all justified by the variation principle (18.1).
- **A trial orbital built from two atoms, as text.** Picture: far from the other nucleus, the electron
  is in a 1s orbital of one atom; near the molecule, it belongs to both; the trial function *ψ* =
  *c*<sub>A</sub>*φ*<sub>A</sub> + *c*<sub>B</sub>*φ*<sub>B</sub> (`eq-ch19-lca-trial`, the LCAO, `\term`) has the right limits. The
  variation principle (18.1) makes it a test: the best coefficients minimize the energy, and that energy
  lies at or above the true one.
- **Three integrals that decide the bond, as text.** *S* (`eq-ch19-lca-s`), how much the two orbitals
  share the same space, 1 when the nuclei coincide and 0 when far apart (limits from the closed form,
  numbers from the script at two or three distances); *α* (`eq-ch19-lca-alpha`), the energy of the
  electron in *φ*<sub>A</sub> in the field of both nuclei; *β* (`eq-ch19-lca-beta`), the cross term that has no
  classical counterpart and vanishes when the orbitals do not overlap. Say plainly which Hamiltonian you
  use (§4).
- a **Derivation** (`der-ch19-lca-secular`, "From a trial orbital to two equations"; may be skipped on a
  first reading). Assumptions first: real 1s orbitals, normalized; the two nuclei alike, so *α* is the
  same on both; *R* fixed (Born–Oppenheimer, 19.1). Steps: the energy of the trial function as a quotient
  of two integrals; expand both in *c*<sub>A</sub>, *c*<sub>B</sub> with *α*, *β*, *S*; set the partial derivative with
  respect to each coefficient to zero (name the rule); the secular equations (`eq-ch19-lca-secular`);
  Math note 1 here; the determinant condition (`eq-ch19-lca-det`), its two roots *E*<sub>±</sub> = (*α* ±
  *β*)/(1 ± *S*) (`eq-ch19-lca-epm`), and *c*<sub>A</sub> = ±*c*<sub>B</sub> with normalization (`eq-ch19-lca-psi`).
  Units check at the end (each term an energy). Cite 18.1 at the start for the principle.
- **Why the antibonding orbital climbs further, as text with Figure 1.** Measured from *α*, *E*<sub>+</sub> − *α*
  = (*β* − *αS*)/(1 + *S*) and *E*<sub>−</sub> − *α* = −(*β* − *αS*)/(1 − *S*): the same numerator, divided by
  1 + *S* and by 1 − *S*, so the rise exceeds the fall by the factor (1 + *S*)/(1 − *S*), about 3.8 near the
  bond length (script). Limiting cases: *S* → 0 makes them symmetric (the Hückel approximation of 20.2
  starts there; do not point to it). The potential-energy curves: adding the nuclear repulsion to *E*<sub>±</sub>
  gives *V*<sub>±</sub>(*R*) (Figure 1): the bonding curve has a well, the antibonding curve none. Numbers: the
  well's depth and position from the script (about 1.8 eV at about 132 pm), against 19.1's definitions.
- a **Worked example** (`ex-ch19-lca-energies`): "How far apart are the bonding and antibonding levels of
  H<sub>2</sub><sup>+</sup> near its bond length?" At a chosen *R* (2.00 *a*<sub>0</sub>, about 106 pm, close to the database's
  minimum; say it is chosen), evaluate *S*, *α*, *β* from the closed forms (or *S* from its formula and *α*,
  *β* from the script), then *E*<sub>+</sub>, *E*<sub>−</sub>, and the two curves *V*<sub>±</sub> relative to H + H⁺ in eV, and
  the ratio of rise to fall. What the student would ask: is the electron better off in the molecule? (Yes
  in *ψ*<sub>+</sub>, by the depth at this *R*; no in *ψ*<sub>−</sub>.) Your turn: the same at 3.00 *a*<sub>0</sub> (answer in
  brackets), where *S* is smaller and the asymmetry less (script).
- **Better trial functions, lower energies: the variation ladder, as text with Table 1.** One table
  (`tab-ch19-lca-ladder`), rows from crude to refined: the LCAO of two unscaled 1s orbitals (script);
  optionally the same with the exponent varied (*Z*<sub>eff</sub>, 18.2, cite; script; requires the scaled
  integrals, so include it only if you derive and check them); a minimal set of Gaussian functions
  (database STO-3G row); large sets (database cc-pVTZ and aug-cc-pVQZ rows); then the thermochemical
  value: *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>) from the cycle (script) and *D*<sub>e</sub> ≈ *D*<sub>0</sub> + zero-point energy (stated as an
  approximation). Columns: trial function, *R*<sub>e</sub>/pm, *D*<sub>e</sub>/eV, and whether it is computed or
  measured. Message: every rung lies above the next, none passes the exact value, and the large sets of
  functions reach it, as the variation principle promises. One sentence on the remaining gap of the simple
  LCAO (its orbital is too spread out; letting it contract helps, the meaning of *Z*<sub>eff</sub>, hedged).
- **Where the electron goes, as text with Figure 2.** *ψ*<sub>+</sub> and *ψ*<sub>−</sub> and their squares along the
  axis through both nuclei at *R*<sub>e</sub> of the LCAO (or at the chosen *R* of the Example): the bonding
  orbital piles up density between the nuclei compared with the sum of the atomic densities (show the
  difference curve if it reads clearly); the antibonding orbital has a nodal plane halfway between them.
  Hedge any causal story: the accepted explanation of why the shared density lowers the energy involves
  both kinetic and potential energy and is beyond this section; say only what the figure shows.
- a **Common misconception** worded as the wrong idea: "Some students expect the antibonding orbital to
  rise by exactly as much as the bonding orbital falls, so that one electron in each leaves the energy as
  it was." Reply with the factor (1 + *S*)/(1 − *S*) and the script's numbers at the bond length: filling
  both levels costs energy on balance, which is why two atoms whose electrons would fill bonding and
  antibonding orbitals equally do not bond (one sentence; the molecule that shows it, He<sub>2</sub>, is 19.3's,
  so name no molecule or name it in a clause without numbers). The chapter varies its openers: 19.1
  "It is tempting to say …", 19.3 "A common reading of …", 19.4 "Some students take for granted …".

Box count: Derivation, Worked example, Common misconception, plus one Math note; never two of a type
adjacent. No In practice box is planned (if you find a real application of H<sub>2</sub><sup>+</sup> with a stored
number, propose it in your note); no A look back, no historical image.

Figures (two):

1. **Two curves from one pair of orbitals** (`fig-ch19-lca-curves`): *V*<sub>+</sub>(*R*) and *V*<sub>−</sub>(*R*)
   relative to H + H⁺, in eV, against *R* in pm (about 50 to 400 pm), computed from the LCAO of two
   unscaled 1s orbitals; the large-basis minimum of the database marked as a single point with a label
   (the depth the best trial functions reach); a thin zero line. Message: the bonding curve has a shallow
   well, the antibonding curve rises everywhere and more steeply. Brand colors with distinct dash
   patterns; labels on the plot; caption says "computed from the two-orbital model; the point is a
   large-basis calculation from a benchmark database".
2. **The bonding orbital gathers the electron between the nuclei** (`fig-ch19-lca-orbitals`): *ψ*<sub>+</sub>²
   and *ψ*<sub>−</sub>² (and, if it reads, the difference between *ψ*<sub>+</sub>² and the average of the two atomic
   densities) along the internuclear axis, in units of *a*<sub>0</sub>⁻³, against position in pm, nuclei marked.
   Message: density gathers between the nuclei in the bonding orbital and vanishes at the midpoint in
   the antibonding orbital. Two panels (a) and (b) if the two orbitals crowd one panel.

Each figure with caption (finding first), alt text and long description through `\val` (the long
description gives the key numbers in words), and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the overlap integral at the database's bond length and at twice it
(Math skill: evaluating an exponential with a polynomial); the determinant condition for two equations
with given numbers, solved for *E* (Math skill: the 2 × 2 determinant as a quadratic); the coefficients of
*ψ*<sub>+</sub> and *ψ*<sub>−</sub> from normalization with *S* (numbers from the script); the ratio of rise to fall at two
distances, and the limit as *S* → 0; *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>) from the cycle with the stored ionization
energies, compared with *D*<sub>0</sub>(H<sub>2</sub>) (19.1, cite): one electron gives more than half the bond of two;
the database energies converted from *E*<sub>h</sub> to eV and kJ mol⁻¹. Challenges 1–3, for example: show that
*E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*) follows from the determinant, and that *c*<sub>A</sub> = ±*c*<sub>B</sub>; from the closed
forms, show that *S* → 1 and *β* → *α* as *R* → 0, and say why the curve still rises there (nuclear
repulsion); find the minimum of the bonding curve numerically from the script's values and compare the
curvature with the force constant from the stored *ω*<sub>e</sub> of H<sub>2</sub><sup>+</sup> (15.3's relation, cite; reduced
mass of two protons). Each with a full worked solution whose numbers come from the compute script. Vary
contexts (interstellar chemistry, the laboratory, the atmosphere) only where a real context exists;
H<sub>2</sub><sup>+</sup> is mainly a model, and saying so is fine. Avoid filling orbitals with more electrons (19.3),
heteronuclear molecules (19.4) and matrices larger than 2 × 2 (20.2).

**Interactives.** None in the text. In your note, name where one would go: a slider for *R* that redraws
*ψ*<sub>±</sub>, their densities and the two energies (Figures 1 and 2 are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How can a single electron hold two protons together, and what does the simplest orbital
  of a molecule say about bonding in general?
- **Answer:** A sum of the two atoms' 1s orbitals, with coefficients fixed by the variation principle,
  gives two levels: the bonding one lowers the energy and binds the ion, the antibonding one rises
  further than the bonding one falls because of the overlap, and better trial functions climb down a
  ladder to the measured bond.
- **Steps** (one per subsection):
  1. A trial orbital built from two atoms (the LCAO and the variation principle).
  2. Three integrals that decide the bond (*S*, *α*, *β*).
  3. Two equations, two energies (Derivation, Math note, *E*<sub>±</sub>).
  4. Why the antibonding orbital climbs further (asymmetry, Figure 1, Worked example, misconception).
  5. Better trial functions, lower energies (the ladder).
  6. Where the electron goes (Figure 2).
- **Entry: a striking number.** Remove one electron from H<sub>2</sub> and the two protons still hold together:
  *D*<sub>0</sub>(H<sub>2</sub><sup>+</sup>) is more than half of *D*<sub>0</sub>(H<sub>2</sub>) (both from the script, the second as 19.1
  defines it), so one shared electron already makes most of a bond, and no electron pair is needed. The
  first page then says the section builds the orbital that explains this. The other Chapter 19 entries
  differ: 19.1 opens with a historical episode (1927), 19.3 with a puzzle (the two ions), 19.4 with the
  result itself.

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **0.2** (`sec-ch00-calculus`): exponentials, the product and chain rules (terms); cite once if a
  Practice item differentiates *S*(*R*).
- **0.3** (`sec-ch00-estimates`): Taylor series (`eq-ch00-est-taylor`); `eq-ch00-est-exp`,
  e<sup>*x*</sup> ≈ 1 + *x* for |*x*| ≪ 1, useful for the limit *R* → 0 of *S* in a Challenge.
- **1.4** (`sec-ch01-vdw`): roots of an equation found numerically (Math note on the cubic); your
  quadratic for *E* has closed-form roots, so no numerics are needed.
- **2.5** (`sec-ch02-dependence`): the partial derivative (term and Math note): cite at the step of the
  Derivation that sets ∂*E*/∂*c*<sub>A</sub> = 0.
- **4.1** (`sec-ch04-spontaneous`): counting with products; nothing needed.
- **11.1** (`sec-ch11-collisions`): potential-energy surface (term); your curves are cuts through such a
  surface, as 19.1 says; no further citation needed.

Molecules and data already used elsewhere: H<sub>2</sub> and its bond enthalpy (0.1, 3.2, 19.1). Nothing on
H<sub>2</sub><sup>+</sup>, ionization energies of molecules or orbital calculations exists before Part III. In
Part III, 18.2 uses helium's energy by perturbation and by the variation principle (its example; do not
redo helium), and 18.1 uses a particle in a box or an oscillator for its trial-function example.
