# Section packet: 19.1 Potential-energy curves and the electron-pair bond

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s191/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src` (also present in SB/src). Every other Part III section is a heading-only
placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the
common block `work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule
files win. Part III belongs to semester 2.

## 1. Assignment

- **Section:** 19.1 *Potential-energy curves and the electron-pair bond*, Chapter 19 *Chemical
  bonding: valence-bond and molecular-orbital theory*, the first of four sections. It opens the two
  chapters on molecules that close Part III.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 350 words on the lead and the Born–Oppenheimer approximation; 550 on the
  potential-energy curve of H<sub>2</sub> with Figure 1 and the Math note; 350 on the Worked example; 650
  on the electron-pair picture of H<sub>2</sub> (spin pairing, the 1927 product function and what it
  gives, ionic structures and resonance in brief); 350 on σ and π bonds; 650 on hybrids and bond angles
  with the table; 300 on the misconception.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 19.1 | Potential-energy curves and the electron-pair bond | 4 | The Born–Oppenheimer approximation; the molecular potential-energy curve, bond length, *D*<sub>e</sub> and *D*<sub>0</sub>; valence-bond theory of H<sub>2</sub>: spin pairing and resonance in brief; σ and π bonds; hybridization and bond angles (sp, sp<sup>2</sup>, sp<sup>3</sup>) | Reading the minimum and curvature of a curve |

  The title was renamed by the title check (draft 0.1 was "Potential-energy curves and valence-bond
  theory", close to Atkins Topic 9A "Valence-bond theory"). Avoid these subsection headings (from
  memory, not from a checked contents page; the style checker checks): "Valence-bond theory" alone,
  "Diatomic molecules", "Polyatomic molecules", "Promotion", "Resonance" alone (Atkins 9A); "The
  Born-Oppenheimer Approximation Simplifies the Schrödinger Equation for Molecules", "Hybrid Orbitals
  Account for Molecular Shape" (McQuarrie & Simon 9–10); "Describing Localized Bonds Using
  Hybridization for Methane, Ethene, and Ethyne", "Using Hybridization to Describe Chemical Bonding"
  (Engel & Reid). Standard names ("The Born–Oppenheimer approximation") are acceptable under the title
  principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("Electrons
  follow the nuclei", "A well with a floor above its bottom", "Two spins and one bond", "Bonds along
  the axis and beside it", "Mixing s and p to match the angles").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit
  it): "liquid oxygen hangs between the poles of a magnet and liquid nitrogen pours straight through;
  the simple Lewis structures of the two molecules cannot explain the difference, and molecular
  orbitals explain it in one diagram." Section 19.3 delivers it. Your section is the electron-pair
  (Lewis and valence-bond) picture that the opener says falls short for O<sub>2</sub>, so present it as
  what it is, the picture that explains bond angles and localized bonds well, without arguing against
  it; no susceptibility of O<sub>2</sub> is stored, and you need none.

## 2. Neighbors

**After this section (Chapter 19):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 19.2 | One electron, two nuclei: the LCAO method | 5 | Linear combination of atomic orbitals; overlap, Coulomb and resonance integrals; the secular equations and the bonding and antibonding energies; why the antibonding orbital is raised more than the bonding one is lowered; the variation principle as the justification | Two linear equations and the condition that their determinant vanishes |
| 19.3 | Bond order and magnetism in diatomic molecules | 5 | σ and π molecular orbitals; g and u labels from inversion symmetry (named, not yet group theory); s–p mixing and the change in orbital order between N<sub>2</sub> and O<sub>2</sub>; bond order compared with bond lengths and dissociation energies; the paramagnetism of O<sub>2</sub>; photoelectron spectra as evidence for orbital energies | — |
| 19.4 | Unequal sharing: bonds between different atoms | 4 | Heteronuclear diatomic molecules: unequal atomic-orbital energies and coefficients; electronegativity (Pauling and Mulliken scales); dipole moments from the orbital picture, compared with measured values (HF, CO); the ionic limit | Weighted averages and normalization with two unequal coefficients |

No earlier section of Chapter 19 exists. Chapter 18 ends the atoms: 18.1 (variation and perturbation,
`sec-ch18-approx`), 18.2 (helium, `sec-ch18-helium`), 18.3 (Pauli principle, Slater determinant,
building-up, periodic trends, exchange qualitatively, `sec-ch18-pauli`), 18.4 (term symbols, Hund's
rules, singlet and triplet, `sec-ch18-terms`); all are written in parallel and are placeholders in SB.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its
own sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or
`\val` keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| **The Born–Oppenheimer approximation (term); the potential-energy curve as the one-dimensional case of 11.1's potential-energy surface; equilibrium bond length *R*<sub>e</sub>, well depth *D*<sub>e</sub>, dissociation energy *D*<sub>0</sub>, *D*<sub>e</sub> = *D*<sub>0</sub> + zero-point energy; *D*<sub>0</sub> at 0 K against 3.2's bond dissociation enthalpy at 298.15 K (explained once, for the whole chapter); curvature at the minimum as 15.3's force constant; H<sub>2</sub>'s curve; the electron-pair (valence-bond) picture of H<sub>2</sub>: spin pairing, the 1927 product function and what it gives (computed), ionic structures and resonance in brief; σ and π bonds; sp, sp², sp³ hybrids and their ideal angles against CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub>, H<sub>2</sub>O; C–C, C=C, C≡C and C–H lengths** | **19.1** |
| LCAO (term); overlap, Coulomb and resonance integrals *S*, *α*, *β*; the 2 × 2 secular equations and the vanishing determinant; *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*); why the antibonding orbital rises more than the bonding one falls; H<sub>2</sub><sup>+</sup> computed, against the large-basis result and thermochemistry; the variation ladder; bonding and antibonding orbitals and the node; the hartree *E*<sub>h</sub> defined for Chapter 19 | 19.2 |
| σ and π molecular orbitals from 2s and 2p; g and u from inversion (named); s–p mixing and the two orderings; configurations and bond order (term) of B<sub>2</sub>–F<sub>2</sub> (H<sub>2</sub> and He<sub>2</sub> in a clause) against *R*<sub>e</sub> and *D*<sub>0</sub>; paramagnetism of O<sub>2</sub> and B<sub>2</sub> (the opener, delivered); N<sub>2</sub><sup>+</sup> and O<sub>2</sub><sup>+</sup>; photoelectron spectroscopy (term), N<sub>2</sub> and O<sub>2</sub> ionization energies; HOMO (term) | 19.3 |
| Heteronuclear diatomics: unequal Coulomb integrals and coefficients, normalization; electronegativity (term), Pauling differences from *D*<sub>0</sub>, Mulliken values from ionization energy and electron affinity; dipole moment (term), the debye, the ionic limit *eR* and percent ionic character; HF, HCl, HBr, HI; CO's small reversed dipole; LiF, NaCl, KCl and the ion-pair energetics | 19.4 |
| Localized and delocalized orbitals as two descriptions of one wavefunction (change of basis); water's four valence ionization energies and their orbitals; **hybrid s character from a measured bond angle, for non-integer hybrids** (H<sub>2</sub>O, H<sub>2</sub>S, NH<sub>3</sub>); a qualitative Walsh diagram (term) for AH<sub>2</sub> | 20.1 |
| Hückel approximations; matrices, eigenvalues, eigenvectors (taught); ethene, butadiene, benzene, cyclobutadiene; delocalization energy (term), *β* from 3.2's benzene number; aromaticity, 4*n* + 2; LUMO, HOMO–LUMO gap (terms) against 15.1's box and 16.1's ring; polyene colors and the model's limits | 20.2 |
| Hartree–Fock method, self-consistent field (terms); mean field and orbital energies *ε*<sub>*i*</sub>; iteration (helium, in the script); Slater and Gaussian basis functions; basis-set types and names; water's Hartree–Fock energy across seven bases; Koopmans' theorem (helium, water); what Hartree–Fock misses | 20.3 |
| Correlation energy (term); MP2, CCSD, CCSD(T); density functional theory in words, B3LYP; geometry optimization, harmonic frequencies, scale factors, reaction energies; cost against accuracy (methanol timings); the worked calculation; the optional free AI chat assistant; the Practice item that runs a calculation | 20.4 |

So in this section: you define *R*<sub>e</sub>, *D*<sub>e</sub> and *D*<sub>0</sub> for both chapters, and you
explain once why *D*<sub>0</sub> at 0 K differs by a few kJ mol⁻¹ from Section 3.2's bond dissociation
enthalpy of H<sub>2</sub> at 298.15 K (the later sections cite you). You do hybrids only as sp, sp² and
sp³ with their ideal angles; the general relation between a bond angle and the s character of
non-integer hybrids, and water's lone pairs, are 20.1's (say for NH<sub>3</sub> and H<sub>2</sub>O only that their
angles fall below the tetrahedral one, with the lone pairs as the usual qualitative reason, hedged).
Molecular orbitals are 19.2's: describe H<sub>2</sub> only in the electron-pair picture.

**Chapter 19's shared examples, so that no calculation is done twice.** 19.1: H<sub>2</sub> (curve, *D*<sub>e</sub>,
*D*<sub>0</sub>, the 1927 calculation), HF and N<sub>2</sub> (*D*<sub>e</sub> from *D*<sub>0</sub> and the stored zero-point
energies, Worked example), CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, C<sub>2</sub>H<sub>6</sub>, NH<sub>3</sub>, H<sub>2</sub>O (geometry
only). 19.2: H<sub>2</sub><sup>+</sup>. 19.3: B<sub>2</sub>, C<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, F<sub>2</sub> and the ions (19.3 cites your
*D*<sub>0</sub>(N<sub>2</sub>) where it prints it). 19.4: HF, HCl, HBr, HI, CO, LiF, NaCl, KCl (19.4 uses
*D*<sub>0</sub>(HF) in the Pauling route and cites your Example for it). Printed values of the same
quantity must agree across sections: use the chapter's rounding rule (§5).

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (Chapter 0 prints the ethane bond in pm; the registry stores Å, so
  multiply by 100 in the script). Energies of bonds, orbitals, ionization and electron attachment in
  eV, with kJ mol⁻¹ beside them where a Part I quantity is compared (1 eV per molecule corresponds to
  *eN*<sub>A</sub>, about 96.485 kJ mol⁻¹, computed from `constants.e` and `constants.N_A`). Computed total
  energies in *E*<sub>h</sub> (`constants.E_h`). Zero-point energies and vibrational wavenumbers in cm⁻¹
  (*hcN*<sub>A</sub> converts to J mol⁻¹). Dipole moments in D. Angles in degrees (`\si{\degree}`, the unit,
  not the standard-state mark).
- ***D*<sub>0</sub> is never stored.** It is computed from the CCCBDB 0 K formation enthalpies,
  *D*<sub>0</sub> = Σ Δ<sub>f</sub>*H*(0 K, atoms) − Δ<sub>f</sub>*H*(0 K, molecule), with elements in their reference
  states at zero (for H<sub>2</sub>, *D*<sub>0</sub> = 2Δ<sub>f</sub>*H*(0 K, H)). Print it in kJ mol⁻¹ to 0.1
  (`spec/formatting.md` §7, a reaction enthalpy) and in eV to three decimals, except where the stated
  uncertainty is larger (B<sub>2</sub> ±16, C<sub>2</sub> ±10 kJ mol⁻¹: print what the uncertainty justifies).
- **Measured, computed by our script, or computed in a benchmark database** (CCCBDB, with method and
  basis named): text and captions say which. Never call a calculation "exact".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small numbers in scientific notation in math mode, mantissa and exponent as two keys.
- **Symbols that are not yet in `spec/notation.md`** are proposed in your note in the format of §9
  (the chapter reader collects one batch per chapter); use the forms in §4 below so that all four
  Chapter 19 writers agree.

**Overlap with Part III (written in parallel; cite by label only, never their content in detail).**

- 15.3 (`sec-ch15-oscillator`): the harmonic oscillator, the force constant *k*<sub>f</sub>, reduced mass,
  the zero-point energy; its registry note records that H<sub>2</sub> and D<sub>2</sub> have the same force constant
  within 0.15 percent, "one potential curve, two zero-point energies", which is the Born–Oppenheimer
  approximation at work. You may use that in one sentence, citing 15.3; do not recompute 15.3's table
  of force constants in the text (your script may compute H<sub>2</sub>'s *k*<sub>f</sub> from *ω*<sub>e</sub> for the
  Math note's number and the figure).
- 16.3 (`sec-ch16-rotor`): the rigid rotor and the bond length as the distance fixed in it; you need
  nothing from it.
- 17.2 (`sec-ch17-orbitals`): s and p orbital shapes, real p<sub>x</sub>, p<sub>y</sub>, p<sub>z</sub>; cite for the
  shapes you combine into hybrids.
- 17.3 (`sec-ch17-spin`): spin quantum numbers; 18.3 (`sec-ch18-pauli`): antisymmetry, the Pauli
  principle and exchange (qualitatively); 18.4 (`sec-ch18-terms`): singlet and triplet. Your spin
  pairing cites 18.3 for why the paired (singlet) spin function goes with the symmetric spatial
  function, in one clause; do not re-teach antisymmetry.
- 18.1 (`sec-ch18-approx`): the variation principle (cite if you say why the 1927 result lies above
  the measured well, which it must).
- 22.3 (Part IV, not yet planned in detail): the Morse potential, anharmonicity and *D*<sub>0</sub> from
  vibrational levels. You may compute your H<sub>2</sub> curve from a Morse function fixed by measured
  constants and name it in the caption as "a curve of the Morse form", but do not teach it or its
  parameter, and do not point to Part IV.

**After this section (forward links).** At most one pointer, and only to the next few sections; the
natural one is to 19.2 ("Section 19.2 builds the second picture, in which electrons occupy orbitals of
the whole molecule"), which 19.2 delivers. No pointer to 20.1 for water's lone pairs is needed; 20.1
cites you.

## 3. Prerequisites the reader brings

General chemistry: Lewis structures, single, double and triple bonds, VSEPR shapes and the names sp,
sp², sp³ (many students have met hybrids as a recipe), bond enthalpies. Part I: bond dissociation
enthalpy, mean bond enthalpy and atomization enthalpy (3.2, `sec-ch03-formation`); the comparison of
bond energies with *RT* (0.1, `sec-ch00-units`); the second derivative's sign at a minimum (1.4,
`sec-ch01-vdw`) and the Taylor series (0.3, `sec-ch00-estimates`); the potential-energy surface and
the reaction coordinate (11.1, `sec-ch11-collisions`). Part III (parallel): the Schrödinger equation
(14.1), the Born interpretation (14.2), the oscillator and zero-point energy (15.3), orbital shapes
(17.2), spin (17.3), the variation principle (18.1), antisymmetry and the Slater determinant (18.3),
singlet and triplet (18.4).

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ* and *Ψ*, *Ĥ*, *E* (§5); *n*, *l*, *m*<sub>*l*</sub>, *s*, *m*<sub>*s*</sub> (§5); *μ* reduced mass, plain
(§5, §8); *h*, *ħ*, *c*, *e*, *ε*<sub>0</sub>, *m*<sub>e</sub>, *a*<sub>0</sub>, *N*<sub>A</sub>, *k*<sub>B</sub> (§2); *ν̃* in cm⁻¹ (§6;
13.1 introduces it in Part III).

**Not in notation.md; use these forms and list them in your note** (the four Chapter 19 writers use the
same forms):

- ***R*** (italic), the distance between the two nuclei, and ***R*<sub>e</sub>** (`R_\mathrm{e}`), its value at
  the minimum, the equilibrium bond length (the spectroscopists' *r*<sub>e</sub> of the registry entries;
  say once that it is the bond length). **Collision:** *R* is the gas constant (§2). This section must
  not use the gas constant: write energies per mole with *N*<sub>A</sub>, or compare with *k*<sub>B</sub>*T* per
  molecule if you need a thermal energy at all.
- ***V*(*R*)**, the potential energy of the molecule as a function of *R* (the curve). Volume does not
  appear in Part III. If Chapters 15–16 write the potential energy as *V*(*x*), you match them.
- ***D*<sub>e</sub>** (`D_\mathrm{e}`), the depth of the well below the separated atoms, and ***D*<sub>0</sub>**
  (`D_0`), the dissociation energy from the lowest vibrational level. Collisions: *D* is the diffusion
  coefficient (Part II, a different part) and *D̃* the centrifugal distortion constant (Part IV); the
  debye D (19.4) is an upright unit. The registry's `D_e_centrifugal` is not your *D*<sub>e</sub>.
- **Zero-point energy** in words, or *E*<sub>0</sub> if a symbol helps (15.3's form wins if it differs; say
  so in your note). Not *G*(0) (*G* is the Gibbs energy of Part I).
- ***k*<sub>f</sub>**, the force constant (outline decision 9; 15.3's symbol), never *k*.
- **Atomic orbitals in a product function:** *φ*<sub>A</sub>(1)*φ*<sub>B</sub>(2), with electrons labeled 1, 2
  and nuclei A, B (upright). *φ* is the azimuthal angle in Chapters 16–17 and the fugacity
  coefficient in Part I; neither appears here. Chapter-wide rule: *φ* for atom-centered or localized
  orbitals (atomic orbitals, hybrids), *ψ* for orbitals of the whole molecule and for the full
  wavefunction, *χ* only for basis functions (20.3) and electronegativity (19.4), which never meet.
- **Hybrids:** write them as combinations of named orbitals, for example ½(s + p<sub>x</sub> + p<sub>y</sub> + p<sub>z</sub>),
  and label the four as *φ*<sub>1</sub> … *φ*<sub>4</sub> if a symbol is needed. Never *h*<sub>1</sub> (*h* is Planck's
  constant).
- **Bond angle *θ*** (θ_HCH and so on in words: "the HCH angle"); *θ* is the polar angle in Chapters
  16–17 and Celsius temperature (provisional) in Part I, neither of which appears here.
- **Spin functions:** arrows ↑↓ or the words "paired spins"; **not *α* and *β*** in this chapter,
  because 19.2 uses *α* and *β* for the Coulomb and resonance integrals.
- ***m*<sub>p</sub>** for the proton mass (`constants.m_p`) if you give the mass ratio.

**Collisions to watch in this section:** *R* (above); *μ* is the reduced mass only (no dipole moment
here); "resonance" means the superposition of valence-bond structures here, while 19.2's "resonance
integral" is a different thing: if you use the word, say in a clause what it means here.

**Terms** (`\term` once each): Born–Oppenheimer approximation, potential-energy curve, equilibrium bond
length (or bond length), well depth or "dissociation energy" (decide one wording for *D*<sub>e</sub> and
one for *D*<sub>0</sub> and keep them), valence-bond theory, spin pairing (if it reads as a term), σ bond, π
bond, hybridization, hybrid orbital, resonance (valence-bond sense), ionic structure if it reads well.
Do not `\term` potential-energy surface, reaction coordinate (11.1), bond dissociation enthalpy, mean
bond enthalpy, enthalpy of atomization (3.2), zero-point energy, force constant, reduced mass (15.x),
variation principle (18.1), singlet, triplet (18.4).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters, with the derivations the registry agent
checked) and its numbers check `work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new
value agrees with its source; 3 should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every
section; decide in your script how to handle any that touch you, and say so in your note). **Yours:**
N4 (use `nuclides.H-1` for H<sub>2</sub>'s reduced mass, which gives *k*<sub>f</sub> = 575.1 N m⁻¹, as below) and
**N6 (should-fix)**: the history entries `heitler-london-1927` and `born-oppenheimer-1927` rest on Crossref
metadata only, so their statements "first … origin of valence-bond theory" and "separating the motion of
the electrons from that of the nuclei" are not supported by their locators. Until the registry is fixed,
attribute to the authors only what the paper titles say (names, year, journal; "a quantum-mechanical
treatment of the interaction of neutral atoms and the homopolar bond", "the quantum theory of molecules"),
and state the physics as physics, not as their claim; say in your note how you handled it. If you need Part III values from other chapters, their notes are
`work/ch13/`, `work/ch15/`, `work/ch17/registry_values.md` (with their own `flags_registry.json`).

**Your keys:**

- **H<sub>2</sub>:** `species.H2.diatomic_constants_X_huber_herzberg` (*ω*<sub>e</sub> 4401.213 cm⁻¹,
  *ω*<sub>e</sub>*x*<sub>e</sub> 121.336 cm⁻¹, *r*<sub>e</sub> 0.74144 Å), `species.H2.zpe_irikura_cccbdb` (2179.307 cm⁻¹, from
  all vibrational constants; **use it, not *ω*<sub>e</sub>/2 − *ω*<sub>e</sub>*x*<sub>e</sub>/4**, which is 9 cm⁻¹ lower),
  `species.H.dHf_0_g_cccbdb` (216.04 kJ mol⁻¹ at 0 K). Registry derive: *D*<sub>0</sub>(H<sub>2</sub>) = 432.08
  kJ mol⁻¹ = 4.478 eV; *D*<sub>e</sub> = 4.7484 eV (38298.4 cm⁻¹); Morse range parameter 1.944 Å⁻¹ from
  *D*<sub>e</sub>, *ω*<sub>e</sub> and *μ* (with the atomic mass of H); harmonic *k*<sub>f</sub> = 575.2 N m⁻¹ (15.3 has 575.1
  with nuclide masses: use the nuclide mass of ¹H, `nuclides.H-1`, as 15.3 does, and the figure of 15.3
  will match). The old `species.H2.bond_length_HH_cccbdb` (0.741 Å) was **not source-checked** in the
  Chapter 0 numbers check (CCCBDB was down); use the Huber–Herzberg *r*<sub>e</sub>.
- **For Section 3.2's comparison:** `species.H.dHf_298_g` or the key 3.2's script reads (open
  `book/compute/ch03/ch03_02.py` and use the same key), so that your 298.15 K bond enthalpy equals
  3.2's printed `s32-b-HH`; the difference from *D*<sub>0</sub> is a few kJ mol⁻¹ (thermal energy of the
  atoms and molecule between 0 and 298 K and the *pV* term; hedge the explanation in one sentence).
- **Worked example molecules:** `species.F.dHf_0_g_cccbdb` (77.27 ± 0.30), `species.HF.dHf_0_g_cccbdb`
  (−273.25), `species.HF.zpe_irikura_cccbdb` (2050.77 cm⁻¹); `species.N.dHf_0_g_cccbdb` (470.82 ± 0.40),
  `species.N2.zpe_irikura_cccbdb` (1175.778 cm⁻¹). Derived: *D*<sub>0</sub>(HF) = 566.56 kJ mol⁻¹ (5.872 eV),
  *D*<sub>0</sub>(N<sub>2</sub>) = 941.64 kJ mol⁻¹ (9.759 eV); add the zero-point energies for *D*<sub>e</sub> (script).
- **Geometries** (CCCBDB experimental): `species.CH4.bond_length_CH_cccbdb` (1.087 Å),
  `bond_angle_HCH_cccbdb` (109.471°); `species.NH3.bond_length_NH_cccbdb` (1.012 Å),
  `bond_angle_HNH_cccbdb` (106.67°); `species.H2O.bond_length_OH_cccbdb` (0.958 Å),
  `bond_angle_HOH_cccbdb` (104.4776°); `species.C2H6.bond_length_CC_cccbdb` (1.536 Å; also
  `bond_length_CH_cccbdb`, 1.091 Å); `species.C2H4.bond_length_CC_cccbdb` (1.339 Å),
  `bond_length_CH_cccbdb` (1.086 Å), `bond_angle_HCH_cccbdb` (117.6°), `bond_angle_HCC_cccbdb` (121.2°);
  `species.C2H2.bond_length_CC_cccbdb` (1.203 Å), `bond_length_CH_cccbdb` (1.063 Å; an *r*<sub>m</sub>
  structure, said in the entry). Registry derive: arccos(−1/3) = 109.4712°, matching CH<sub>4</sub>; ethene's
  angles sum to 360.0° (planar). The H<sub>2</sub>O bond length and angle, not source-checked in the Chapter 0
  check (CCCBDB was down), **are now confirmed** by the Chapter 19 numbers check (its `verified` field lists
  the geometries of CH<sub>4</sub>, NH<sub>3</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, H<sub>2</sub>S and H<sub>2</sub>O). Acetylene's angle is not stored: it is linear by its symmetry; say "linear" in words.
- **Constants:** `constants.h`, `c`, `e`, `N_A`, `m_e`, `m_p`, `m_u`, `a_0`; `nuclides.H-1` (for *μ*).
- **History:** `history.heitler-london-1927`, `history.born-oppenheimer-1927` (bibliographic entries:
  the papers were not read by the registry agent; flag N6 above). Attribute to Heitler and London only
  what their title supports (a 1927 quantum-mechanical treatment of the interaction of two neutral atoms
  and the homopolar bond); describe the model itself (spin-paired electrons in a product of hydrogen
  orbitals) as physics, and give any number as **your script's result for that model**, not as theirs.

**Missing.** No result of the 1927 calculation is stored (compute it, see §10); no Morse parameters (the
script computes them); no rotational barrier of ethene and no π-bond energy except through 3.2's mean
bond enthalpies (cite `s32-pi`'s statement, recompute it in your script from the same registry keys if
you print it); no acetylene angle (linear, in words); zero-point energies only for H<sub>2</sub>, N<sub>2</sub> and HF;
no lone-pair or VSEPR data (qualitative only). A value you need that is not there is proposed in your
note with its source and added to SB's registry with full source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s191-…}`
from `compute/ch19/ch19_01.py`. Values earlier chapters printed are recomputed from the registry in
your own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

1. **Reading the minimum and the curvature of a curve**, at the potential-energy curve: at the bottom of
   the well the slope d*V*/d*R* is zero, which fixes *R*<sub>e</sub>; the second derivative there is positive
   (1.4 used its sign at a minimum, cite in a clause) and measures how sharply the walls rise; near the
   minimum the curve is a parabola, *V* ≈ *V*(*R*<sub>e</sub>) + ½*k*<sub>f</sub>(*R* − *R*<sub>e</sub>)², so the curvature is
   the force constant of 15.3's oscillator (cite 0.3's Taylor series, `eq-ch00-est-taylor`, for the
   quadratic term). One to four sentences; a number from the script (H<sub>2</sub>'s *k*<sub>f</sub>, or the
   curvature read off your curve by a finite difference, which a Practice item can use).
2. **Only if you derive the tetrahedral angle:** the angle between two directions from their dot
   product, cos *θ* = **a**·**b**/(|**a**||**b**|) for the directions (1, 1, 1) and (1, −1, −1) toward
   alternate corners of a cube (14.4 used the dot product as the picture behind an overlap, cite). One
   or two sentences. Otherwise state the angle from the registry derive and leave the derivation to a
   Practice item (Math skill).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch03_02.tex` (bond enthalpies, the benzene paragraph and a misconception you must not
repeat), `book/src/ch01_03.tex` (a potential-energy curve between molecules, Figure 1.6, with alt text
and a long description through `\val`), `book/src/ch01_04.tex` (the second derivative at a minimum),
`book/src/ch00_01.tex` (Example 0.1 with units carried through), `book/src/ch11_01.tex` (the
potential-energy surface), their practice and solution files, and `book/compute/ch03/ch03_02.py`. The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.
Do not borrow the voice sample's stories.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch19_01.tex` | replace the placeholder; starts `\section{Potential-energy curves and the electron-pair bond}\label{sec-ch19-pairbond}` (numbers as 19.1) |
| `SB/src/ch19_01_practice.tex` | `\practicegroup{sec-ch19-pairbond}`, then `\practiceitem{prc-ch19-pai-…}{…}` and `\challengeitem{chl-ch19-pai-…}{…}` |
| `SB/src/ch19_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch19/ch19_01.py` | every number; writes `SB/compute/out/ch19_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch19_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch19/19-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P19.n and C19.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative).
In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `pai-`: `eq-ch19-pai-…`, `fig-ch19-pai-…`,
`tab-ch19-pai-…`, `ex-ch19-pai-…`, `der-ch19-pai-…`, `prc-ch19-pai-…`, `chl-ch19-pai-…`. `\val` keys
start with `s191-`. Number the equations later sections may cite: the Born–Oppenheimer curve as the
electronic energy plus nuclear repulsion (if you write it, `eq-ch19-pai-curve`), *D*<sub>e</sub> = *D*<sub>0</sub> +
zero-point energy (`eq-ch19-pai-de`), the harmonic approximation near the minimum (`eq-ch19-pai-harm`),
the spin-paired product function (`eq-ch19-pai-vb`). Do not edit the chapter file `SB/src/ch19.tex`,
the opener stub, the placeholders, Chapters 0–18, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements
(no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s191/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch19\.S1|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done,
and remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s191/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s191/src/ch19_01.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the
Write and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item",
your section lacks its `\keyidea` (short-sandbox notes). Wide displays: the product function with its
two terms, the harmonic expansion, and any line with numbers and units (the *D*<sub>e</sub> sum with
conversions); set them as `align` lines and check the 320 px reflow. The geometry table needs a marked
header row, at most five or six columns and quantity-calculus headings (*R*/pm, *θ*/°); check that its
numeric cells right-align in HTML. Check that MathML reads *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>, *k*<sub>f</sub>, the
superscripts in sp² and sp³ (write them as `sp$^2$` consistently, so screen readers say "s p squared"
or better, test `\mathrm{sp}^{2}` against plain text and pick what reads sensibly), and cm⁻¹ sensibly.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Lead and Born–Oppenheimer, as text.** After the entry (§11), the physical picture: a proton is
  about 1836 times heavier than an electron (script, `m_p`/`m_e`), so the electrons rearrange almost at
  once whenever the nuclei move; we may solve for the electrons with the nuclei held still, at each
  separation *R*, and the electronic energy plus the repulsion of the nuclei is a potential energy in
  which the nuclei then move. Name the approximation (`\term`), say what it neglects in one clause, and
  connect it with 11.1 (the potential-energy surface of a reaction is this energy as a function of
  several nuclear positions; the curve is its one-dimensional case). The isotope test in one sentence:
  H<sub>2</sub> and D<sub>2</sub> share one curve (15.3's force constants, cite).
- **The potential-energy curve, as text with Figure 1 and Math note 1.** Shape (repulsive wall, well,
  plateau at the separated atoms), *R*<sub>e</sub>, *D*<sub>e</sub>, the zero-point level and *D*<sub>0</sub> =
  *D*<sub>e</sub> − zero-point energy (`eq-ch19-pai-de`), the limit *R* → ∞, and the numbers for H<sub>2</sub>
  (*R*<sub>e</sub> in pm; *D*<sub>0</sub> and *D*<sub>e</sub> in kJ mol⁻¹ and eV; the zero-point energy in cm⁻¹ and as a
  percentage of *D*<sub>e</sub>; the force constant). Then the comparison with Section 3.2's bond
  dissociation enthalpy of H<sub>2</sub> at 298.15 K: the two differ by a few kJ mol⁻¹ (script), which is
  thermal energy and not a different bond (one or two sentences, hedged; this sentence serves the whole
  chapter). One clause contrasting with Figure 1.6 (the attraction between two molecules is a well about
  a hundred times shallower; compute the ratio only if 1.3's registry well depth is at hand, otherwise
  keep it qualitative).
- a **Worked example** (`ex-ch19-pai-hf`): "How deep is the well of hydrogen fluoride?" Find *D*<sub>0</sub>
  from the 0 K formation enthalpies (the route through the atoms, as in 3.2, cite), convert the stored
  zero-point energy from cm⁻¹ to kJ mol⁻¹ (*hcN*<sub>A</sub>, units carried), add, and give *D*<sub>e</sub> in kJ mol⁻¹
  and eV. What the student would ask: why is the bond's energy not the depth of the well? (The molecule
  never sits at the bottom.) Your turn: N<sub>2</sub> (answer in brackets, *D*<sub>e</sub> in kJ mol⁻¹), with one
  sentence after the box on the share of zero-point energy: largest for H<sub>2</sub>, the lightest
  molecule (script).
- **Two spins and one bond: the electron-pair picture of H<sub>2</sub>, as text with (optionally) Figure 2.**
  Begin from two hydrogen atoms far apart, each electron in its own 1s orbital: the product *φ*<sub>A</sub>(1)
  *φ*<sub>B</sub>(2) describes them; as the atoms approach, either electron may be found near either
  nucleus, and the function that treats both alike is the sum *φ*<sub>A</sub>(1)*φ*<sub>B</sub>(2) +
  *φ*<sub>A</sub>(2)*φ*<sub>B</sub>(1) (`eq-ch19-pai-vb`), which goes with paired spins (a singlet, cite 18.3 and 18.4
  in a clause). Its energy has a well; the difference combination, which goes with parallel spins, has
  none: two spins must pair to form the bond. The numbers: **compute the 1927 model in your script**
  (the energy of the spin-paired product function of two unscaled 1s orbitals as a function of *R*; the
  overlap, Coulomb and exchange integrals have closed forms, the exchange one with an exponential
  integral, or evaluate them numerically in elliptic coordinates; check values from the literature that
  your script should reproduce, not to be printed by hand: a well of about 3.1 eV at about 1.64 *a*<sub>0</sub>,
  about 87 pm). Compare with the measured *D*<sub>e</sub> and *R*<sub>e</sub>: the model gives about two thirds of
  the depth, and it lies above the measured curve, as the variation principle (18.1) requires. Ionic
  structures (H⁺H⁻, both electrons on one atom) and resonance in brief: adding them with a small weight
  improves the energy (no number needed; if you compute it, say how), and resonance means the
  wavefunction is one superposition, not an alternation. If the 1927 curve gets its own figure, its
  message is "pairing the two spins produces a well, and the simplest product function recovers about two
  thirds of its depth". If the budget is tight, keep the numbers in the text and drop Figure 2.
- **Bonds along the axis and beside it: σ and π, as text.** A σ bond is cylindrically symmetric about
  the axis (overlap of s, or of p pointing along the axis, or of hybrids); a π bond comes from side-on
  p orbitals with a nodal plane containing the axis. The multiple bond: C=C one σ and one π, C≡C one σ
  and two π; lengths C–C, C=C, C≡C (ethane, ethene, acetylene, in pm, script) and 3.2's finding that the
  second carbon–carbon bond adds less than the first (cite 3.2; recompute in the script if you print
  the number). The π bond's side-on overlap holds the two CH<sub>2</sub> planes of ethene in one plane (in
  words; no barrier is stored).
- **Mixing s and p to match the angles: hybrids, as text with Table 1 and possibly Math note 2.** An
  isolated carbon atom has one 2s and three 2p orbitals, but methane's four C–H bonds are equivalent and
  point to the corners of a tetrahedron (CCCBDB angle 109.471°, against arccos(−1/3), script); four
  combinations of the 2s and 2p orbitals, each one quarter s, point in those directions (one example
  written out). sp² (three in a plane at 120°, one p left for the π bond: ethene's measured angles,
  117.6° and 121.2°, close to 120° and summing to 360.0°, planar) and sp (two at 180°, two p left for two
  π bonds: acetylene, linear). C–H bonds shorten as the s share rises (methane, ethene, acetylene, in pm,
  script; hedge the explanation: s orbitals keep electrons closer to the nucleus). NH<sub>3</sub> and
  H<sub>2</sub>O have angles below the tetrahedral one (106.67° and 104.48°, script rounding), the usual
  reason being their lone pairs (one clause, hedged); the quantitative link between an angle and the s
  share is 20.1's: do not derive it. Table 1 (`tab-ch19-pai-angles`): molecule, central atom's hybrids
  (as usually assigned), measured angle/°, ideal angle/°, bond length/pm; five or six rows.
- a **Common misconception** worded as the wrong idea: "It is tempting to say that methane is
  tetrahedral because its carbon atom is sp³ hybridized." Reply: the cause runs the other way. The
  geometry is the arrangement of lowest energy (the bottom of the potential-energy surface, in the sense
  of Born–Oppenheimer), found by measurement or by calculation; hybrids are a choice of orbitals that
  describes the bonds of that geometry, and NH<sub>3</sub> and H<sub>2</sub>O, with angles between the ideal values,
  need hybrids of intermediate character (no number here; 20.1 does it). "Not X but rather Y" if it reads
  naturally. The chapter varies its openers: 19.2 uses "Some students expect …", 19.3 "A common reading
  of …", 19.4 "Some students take for granted …"; keep yours.

Box count: Worked example, Common misconception, plus one or two Math notes; an In practice box only if
you find a real application with a stored number (none is planned); no A look back (the 1927 history is
told in a sentence or two in the text). No historical image: no free image of the 1927 work is known,
and a portrait is not allowed.

Figures (one or two):

1. **The well of the hydrogen molecule** (`fig-ch19-pai-curve`): *V*(*R*) relative to two separated atoms,
   in eV, against *R* in pm (about 30 to 300 pm), computed as a curve of the Morse form fixed by the
   measured *D*<sub>e</sub> (from *D*<sub>0</sub> and the stored zero-point energy), *ω*<sub>e</sub> and the reduced mass;
   *R*<sub>e</sub>, *D*<sub>e</sub>, the zero-point level and *D*<sub>0</sub> marked with labels on the plot; optionally the
   harmonic parabola with 15.3's force constant as a thin dashed line near the minimum (it shows the
   Math note's point; drop it if it crowds the panel). Message: the energy needed to break the bond,
   *D*<sub>0</sub>, is smaller than the depth of the well by the zero-point energy. Caption says "computed from
   measured spectroscopic constants with a curve of the Morse form".
2. **Optional: the 1927 model against the measured well** (`fig-ch19-pai-vb`): the spin-paired product
   function's energy (computed, your script), the parallel-spin combination (repulsive), and the curve of
   Figure 1 for reference; brand colors with distinct dash patterns
   (`spec/figures_and_accessibility.md` §3). Message as above.

Table 1 as above. Each figure with caption (finding first), alt text and long description through
`\val` (the long description gives the key numbers in words), and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: *D*<sub>0</sub> of N<sub>2</sub> or HF in kJ mol⁻¹ and eV, and the wavelength of a
photon carrying that energy (cite 0.1's photon relation; not 0.1's H<sub>2</sub> example); the difference
between *D*<sub>0</sub>(H<sub>2</sub>) at 0 K and 3.2's bond dissociation enthalpy at 298.15 K, as a multiple of
*k*<sub>B</sub>*T* at 298.15 K; the curvature of a tabulated curve near its minimum from three points by a finite
difference, and the force constant it gives (Math skill: the second derivative as a difference of
differences; data from the script's Morse curve); the tetrahedral angle from the dot product (Math skill);
the share of the zero-point energy in *D*<sub>e</sub> for H<sub>2</sub>, HF and N<sub>2</sub>, and why it is largest for H<sub>2</sub>;
which C–H bond is shortest among methane, ethene and acetylene, and what that says about the s share.
Challenges 1–3, for example: D<sub>2</sub> shares H<sub>2</sub>'s curve (15.3, cite): from the D<sub>2</sub> constants of the
registry (`species.D2.diatomic_constants_X_huber_herzberg`), estimate its zero-point energy with the
same formula your script uses for H<sub>2</sub> (state the approximation), and predict how much more energy it
takes to break D<sub>2</sub> than H<sub>2</sub>; from the script's 1927 curve, read *R*<sub>e</sub> and the curvature and
compare the force constant with the measured one; show that the four sp³ combinations are normalized and
mutually orthogonal (14.3's orthogonality, cite). Each with a full worked solution whose numbers come
from the compute script. Vary contexts (the atmosphere, fuels, the laboratory). Avoid formation
enthalpies at 298 K as the main calculation (Chapter 3), molecular orbitals (19.2), and water's lone pairs
(20.1).

**Interactives.** None in the text. In your note, name where one would go: a slider for *R* that moves a
point along Figure 1 and shows the energy, the slope and the parabola; a static equivalent is Figure 1
itself.

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** What holds two hydrogen atoms together, and how deep is the hold?
- **Answer:** Two electrons with paired spins, shared between both nuclei, lower the energy of the
  molecule along a potential-energy curve whose well is 4.7 eV deep (script) but whose bond breaks for
  less, because the molecule keeps its zero-point energy; the same pairing, with s and p orbitals mixed to
  point along the bonds, accounts for the angles of methane, ethene and acetylene.
- **Steps** (one per subsection):
  1. Electrons follow the nuclei: the Born–Oppenheimer approximation turns the energy of a molecule into
     a curve in which the nuclei move.
  2. A well with a floor above its bottom: *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>, the curvature (Math note), the
     Worked example.
  3. Two spins and one bond: the spin-paired product function of 1927 and what it gives.
  4. Bonds along the axis and beside it: σ and π.
  5. Mixing s and p to match the angles: sp, sp², sp³ against measured angles, with the misconception.
- **Entry: a historical episode.** In 1927 Heitler and London published a quantum-mechanical treatment
  of the interaction of two neutral atoms and of the homopolar (shared-pair) bond (what their title
  supports, flag N6); the model it is known for, two hydrogen atoms whose electrons pair their spins, gives
  attraction, and with parallel spins repulsion, so the electron pair of the Lewis structure gains a
  physical reason (the physics stated as physics; the numbers are your script's; no claim of "first"
  unless the registry entry is fixed with a locator). By the end of the first printed page
  the reader knows that the section will show the curve, its depth and how the pairing explains bond
  angles. The other Chapter 19 entries differ: 19.2 opens with a striking number (one electron holds two
  protons together), 19.3 with a puzzle (removing an electron lengthens the N<sub>2</sub> bond but shortens the
  O<sub>2</sub> bond), 19.4 with the result itself (a single scale runs from shared to transferred electrons).

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **0.1** (`sec-ch00-units`): Example 0.1 (`ex-ch00-uni-photon`) asks whether violet light can break the
  H–H bond, with the bond enthalpy at 298.15 K (`s01-DHH`) and the photon relation `eq-ch00-uni-photon`;
  Figure 0.1 (`fig-ch00-uni-energies`) puts the H<sub>2</sub> bond at about two hundred times *RT*. **Taken:**
  do not repeat the photon question for H<sub>2</sub>; a Practice item may use the photon relation for another
  molecule. The section prints bond lengths in pm (ethane's C–C).
- **0.3** (`sec-ch00-estimates`): Taylor series (`eq-ch00-est-taylor`) and linear approximations; cite
  for the parabola near the minimum.
- **1.3** (`sec-ch01-real`): Figure 1.6 (`fig-ch01-rea-potential`), "Molecules attract each other at
  moderate distances and repel each other at short ones": the intermolecular curve has the same shape as
  your bond curve but a far shallower well; cite once.
- **1.4** (`sec-ch01-vdw`): the second derivative at a maximum and a minimum (Math note); cite in your
  Math note.
- **3.2** (`sec-ch03-formation`): bond dissociation enthalpy (term; H–H at 298.15 K, `s32-b-HH`; O=O,
  `s32-b-OO`), enthalpy of atomization, mean bond enthalpy (C–H, C–C, C=C, C=O), "the second bond between
  two carbon atoms adds only `s32-pi` to the first", Eq. 3.7 (`eq-ch03-frm-bonds`), benzene's extra
  stability (20.2's, not yours), and the misconception "breaking chemical bonds releases energy"
  (**taken**: do not repeat it). Your *D*<sub>0</sub> is the 0 K counterpart of its bond dissociation enthalpy.
- **11.1** (`sec-ch11-collisions`): potential-energy surface and reaction coordinate (terms), Figure 11.2
  (`fig-ch11-cls-surface`, a model surface for A + BC); Example 11.1 is F + CH<sub>4</sub>. Your
  Born–Oppenheimer paragraph gives the surface its physical basis; cite it in a clause.
- **11.2** (`sec-ch11-catalysis`): "the triple bond of nitrogen, one of the strongest bonds in
  chemistry" (subsection "Breaking the nitrogen triple bond on iron", no value printed); your Your turn
  gives N<sub>2</sub>'s number; you may cite 11.2 in a clause.
- **2.3** (`sec-ch02-heatcap`) says in words that molecules vibrate; nothing to cite.

Molecules and data already used elsewhere: H<sub>2</sub>'s bond enthalpy at 298.15 K (0.1, 3.2), ethane's bond
lengths (0.1), the mean bond enthalpies (3.2). Yours that are new: *D*<sub>0</sub> and *D*<sub>e</sub> at 0 K, the
zero-point energies, the CCCBDB geometries of CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub> and H<sub>2</sub>O.
