# Section packet: 19.4 Unequal sharing: bonds between different atoms

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s194/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section closes Chapter 19.

## 1. Assignment

- **Section:** 19.4 *Unequal sharing: bonds between different atoms*, Chapter 19 *Chemical bonding:
  valence-bond and molecular-orbital theory*, the last of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead (the result itself); 600 on unequal Coulomb integrals,
  the 2 × 2 problem and the Math note; 600 on electronegativity (Mulliken values and Pauling differences,
  Table 1); 550 on dipole moments, the debye, the ionic limit and Figure 1; 400 on the Worked example (HF's
  partial charge); 300 on the orbital model's test on HCl; 300 on the misconception (CO); 350 on the ionic
  limit for the alkali halides.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 19.4 | Unequal sharing: bonds between different atoms | 4 | Heteronuclear diatomic molecules: unequal atomic-orbital energies and coefficients; electronegativity (Pauling and Mulliken scales); dipole moments from the orbital picture, compared with measured values (HF, CO); the ionic limit | Weighted averages and normalization with two unequal coefficients |

  The title was renamed by the title check (draft 0.1 was "Polar bonds", close to Atkins 9D.1 "Polar bonds
  and electronegativity"). Avoid these subsection headings (from memory, not from a checked contents page;
  the style checker checks): "Polar bonds and electronegativity", "Polar bonds", "The variation principle"
  (Atkins 9D); "Heteronuclear Diatomic Molecules", "The Molecular Electrostatic Potential" (Engel & Reid);
  "Molecular-Orbital Theory Also Applies to Heteronuclear Diatomic Molecules" (McQuarrie & Simon 9).
  Standard names ("The Mulliken scale", "Dipole moments") are acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("Two orbitals at
  different heights", "A number for an atom's pull", "How far the charge moves", "From shared to
  transferred").
- **Chapter idea** (the outline's "Why it matters"): oxygen's magnetism, delivered by 19.3. Your section
  closes the chapter by carrying 19.2's orbital pair to unlike atoms; no reference back to the opener is
  needed.

## 2. Neighbors

**Before this section (Chapter 19):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 19.3 | Bond order and magnetism in diatomic molecules | 5 | σ and π molecular orbitals; g and u labels from inversion symmetry (named, not yet group theory); s–p mixing and the change in orbital order between N<sub>2</sub> and O<sub>2</sub>; bond order compared with bond lengths and dissociation energies; the paramagnetism of O<sub>2</sub>; photoelectron spectra as evidence for orbital energies | — |

**After:** Chapter 20 opens with 20.1 *Two views of the same bonds: hybrids and delocalized orbitals*
(hybrid and delocalized molecular orbitals as two views of one wavefunction; the molecular orbitals of
H<sub>2</sub>O and its photoelectron spectrum; a Walsh diagram for AH<sub>2</sub>).

19.1–19.3 are written at the same time and are placeholders in SB. Cite 19.1 (`sec-ch19-pairbond`) for
*R*<sub>e</sub>, *D*<sub>0</sub> and its Worked example's *D*<sub>0</sub>(HF); 19.2 (`sec-ch19-lcao`) for the LCAO, *α*, *β*,
*S*, the secular equations and determinant, and *E*<sub>±</sub>; 19.3 (`sec-ch19-diatomics`) for σ and π
orbitals, the filling rule, bond order, photoelectron spectroscopy and the HOMO (terms). Their planned
Key ideas (not final): 19.1, two electrons with paired spins shared between two nuclei lower the energy
along a potential-energy curve; 19.2, a sum of two atomic orbitals gives a bonding and an antibonding
orbital, the second raised more than the first is lowered; 19.3, the valence electrons of the
second-period diatomics fill one set of σ and π orbitals, whose filling sets bond order and magnetism.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its
own sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or
`\val` keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation; the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub> (and *D*<sub>0</sub>(HF) in its Worked example); *D*<sub>0</sub> at 0 K against 3.2's 298.15 K bond enthalpies; the electron-pair picture of H<sub>2</sub> (ionic structures in brief); σ and π bonds; sp, sp², sp³ hybrids | 19.1 |
| LCAO; *S*, *α*, *β*; the 2 × 2 secular equations and determinant for **equal** atoms; *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*); H<sub>2</sub><sup>+</sup>; the variation ladder; *E*<sub>h</sub> for Chapter 19 | 19.2 |
| σ and π orbitals of homonuclear diatomics; g and u; s–p mixing; bond order; paramagnetism; N<sub>2</sub><sup>+</sup>, O<sub>2</sub><sup>+</sup>; photoelectron spectroscopy (term); HOMO (term) | 19.3 |
| **Heteronuclear diatomics: unequal Coulomb integrals and coefficients, normalization with *S*; electronegativity (term), Pauling differences from *D*<sub>0</sub>, Mulliken values from ionization energy and electron affinity; dipole moment (term), the debye, the ionic limit *eR* and percent ionic character; HF, HCl, HBr, HI; CO's small reversed dipole and its carbon lone pair (5σ, HOMO); LiF, NaCl, KCl and the ion-pair energetics** | **19.4** |
| Localized and delocalized orbitals; water's valence ionization energies; hybrid s character from a bond angle; a qualitative Walsh diagram | 20.1 |
| Hückel approximations; matrices, eigenvalues, eigenvectors; delocalization energy; aromaticity; HOMO–LUMO gap | 20.2 |
| Hartree–Fock; orbital energies; basis sets; Koopmans' theorem (term) | 20.3 |
| Correlation energy; density functional theory; computed geometries and frequencies; cost against accuracy | 20.4 |

So in this section: you generalize 19.2's 2 × 2 problem to unequal *α*<sub>A</sub> ≠ *α*<sub>B</sub> and solve it for
the coefficients; you do not repeat the Derivation (cite 19.2's equations by section, since its equation
numbers are not visible in SB, and write the unequal case in one display). You do not name Koopmans'
theorem (20.3's); where you set a Coulomb integral equal to minus an atomic quantity (an ionization energy
or a Mulliken electronegativity), call it a model choice, in words. The dipole moment's role in
spectroscopy (selection rules, microwave spectra) is Part IV's: say nothing about it. The polarity of
water and ammonia (stored dipoles) belongs nowhere in Chapter 19 unless a Practice item uses it; 20.1 does
not need it either: leave it out of the text.

**Chapter 19's shared examples, so that no calculation is done twice.** 19.1: H<sub>2</sub>, HF and N<sub>2</sub>
(*D*<sub>0</sub>(HF) = 566.6 kJ mol⁻¹ in its Worked example: recompute it in your script from the same keys,
print it with the same rounding and cite 19.1), the hydrocarbons, NH<sub>3</sub>, H<sub>2</sub>O. 19.2: H<sub>2</sub><sup>+</sup>.
19.3: B<sub>2</sub>–F<sub>2</sub> and the ions (its F<sub>2</sub> *D*<sub>0</sub>, 154.5 kJ mol⁻¹, is in your Pauling route: cite 19.3).
**19.4: HF, HCl, HBr, HI, CO, LiF, NaCl, KCl, the atoms' electron affinities.**

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (Chapter 0 prints the ethane bond in pm; the registry stores Å, so
  multiply by 100 in the script). Energies of bonds, orbitals, ionization and electron attachment in
  eV, with kJ mol⁻¹ beside them where a Part I quantity is compared (1 eV per molecule corresponds to
  *eN*<sub>A</sub>, about 96.485 kJ mol⁻¹, computed from `constants.e` and `constants.N_A`). **Dipole moments in
  D**, with 1 D = 3.335641 × 10⁻³⁰ C m given once (`standards.debye`, exact as 10⁻²¹/*c* C m) and *eR*
  converted with it. Angles in degrees.
- ***D*<sub>0</sub> is never stored.** It is computed from the CCCBDB 0 K formation enthalpies,
  *D*<sub>0</sub> = Σ Δ<sub>f</sub>*H*(0 K, atoms) − Δ<sub>f</sub>*H*(0 K, molecule), elements in their reference states at
  zero. Print it in kJ mol⁻¹ to 0.1 (`spec/formatting.md` §7) and in eV to three decimals, unless the stated
  uncertainty is larger (LiF ±8.4 kJ mol⁻¹: print what that justifies).
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; scientific notation in math mode, mantissa and exponent as two keys.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the
  forms of §4 below.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.3** (`sec-ch18-pauli`): periodic trends in ionization energy and atomic radius, with numbers (its
  registry has the first ionization energies of H–Kr, Rb, Ag, Cd, Cs, Au, Hg from the NIST ASD, the same
  `atomic_data.ionization_energies_asd` you use). You use the ionization energies of H, Li, B, C, O, F, Na,
  Cl, K as inputs; do not re-teach the trend, cite 18.3 in a clause.
- **17.1** (`sec-ch17-hydrogen`): hydrogen's ionization energy and *Z*² scaling; cite for *I*(H) if you
  call it the 1s orbital's binding.
- **13.2** (`sec-ch13-photons`): nothing needed. **14.3** (`sec-ch14-operators`): expectation values; the
  dipole moment as an expectation value of charge times position is beyond this section's need; say it in
  words if at all.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by
its target. None is needed; Chapter 20 opens without a pointer from you.

## 3. Prerequisites the reader brings

General chemistry: electronegativity as a table of numbers (Pauling's scale, with F the highest), polar
and nonpolar bonds, partial charges δ+ and δ−, ionic and covalent bonding as two extremes, electron
affinity, lattice energy (not used here). Part I: Coulomb's law and *ε*<sub>0</sub> at the level of general
physics; bond enthalpies (3.2). Part III (parallel): ionization energies and their trends (17.1, 18.3);
the LCAO, *α*, *β*, *S* and the secular determinant (19.2); σ and π orbitals and photoelectron spectra
(19.3); *D*<sub>0</sub> (19.1).

## 4. Notation (`spec/notation.md`)

**Listed:** **μ** (bold) the electric dipole moment (§6, §8; reduced mass is plain *μ*, absent here);
*S* overlap (§5); *e*, *ε*<sub>0</sub>, *c*, *N*<sub>A</sub>, *h* (§2); *ψ*, *E* (§5).

**Not in notation.md; use these forms and list them in your note:**

- **Dipole magnitude *μ*** (italic) after the vector **μ** is introduced: the magnitude of a vector is
  its italic letter (§1, vectors bold italic). No reduced mass, chemical potential or Joule–Thomson
  coefficient appears in this section, so the italic *μ* is unambiguous; say once that *μ* here is the
  size of **μ**. If a checker objects, write |**μ**|.
- ***R*** and ***R*<sub>e</sub>** as 19.1 defines them; in the ionic limit, *μ*<sub>ion</sub> = *eR*<sub>e</sub> (`\mu_\mathrm{ion}`,
  propose). Never the gas constant *R* in this section.
- ***δ*** (italic), the partial charge as a fraction of *e*, so that the charges are ±*δe*. *δ* is the
  chemical shift in Part IV (different part).
- ***α*<sub>A</sub>**, ***α*<sub>B</sub>** (or *α*<sub>H</sub>, *α*<sub>F</sub>), the unequal Coulomb integrals; ***β***, the resonance
  integral; ***c*<sub>A</sub>**, ***c*<sub>B</sub>**, the coefficients; ***φ*<sub>A</sub>**, ***φ*<sub>B</sub>**, the atomic orbitals (19.2's
  forms, with atom labels upright).
- ***χ*** for electronegativity, with ***χ*<sub>M</sub>** (`\chi_\mathrm{M}`) for Mulliken's and a difference
  |*χ*<sub>A</sub> − *χ*<sub>B</sub>| for Pauling's (no anchor value: see §5). *χ* names basis functions in 20.3, a
  different section.
- **Ionization energy *I*** and **electron affinity *E*<sub>ea</sub>** (IUPAC; `E_\mathrm{ea}`), with the atom in
  parentheses, *I*(F), *E*<sub>ea</sub>(F). **19.3 uses *I* for ionization energy;** if Chapters 17–18 chose
  another symbol (they are placeholders in SB), the chapter reader harmonizes: list yours in your note.
- **The bond-energy excess** of Pauling's route as Δ (written in words the first time: "the excess of the
  A–B bond energy over the mean of the A–A and B–B bond energies"); *D*<sub>0</sub> for each bond (19.1).
- **The debye** as an upright unit: `\mathrm{D}` in math mode (siunitx has no debye in the book's
  bindings; do not declare one: ask in your note if you want `\debye`). Keep it apart from *D*<sub>0</sub>, which
  is italic with a subscript.

**Collisions:** *μ* (above); *R* (gas constant); *δ*; D (unit) against *D*<sub>0</sub>; *χ* (20.3, different
section); *α*, *β* as integrals, never spin functions. **Orbital numbering for heteronuclear molecules:**
without a center of inversion there are no g and u labels; the σ orbitals are counted from the lowest,
including core orbitals (CO's 5σ is its HOMO, a carbon lone pair; HF's 1π is a pair of fluorine lone
pairs). Say this in one sentence where you first use such a label.

**Terms** (`\term` once each): heteronuclear diatomic molecule, polar bond (if used), electronegativity,
Mulliken electronegativity, Pauling electronegativity, electron affinity (if no earlier section terms it;
18.3 may: check the outline, which does not list it there, so it is probably yours), dipole moment, debye,
partial charge, ionic character (percent ionic character), ionic limit if it reads as a term. Do not `\term`
LCAO, Coulomb integral, resonance integral, overlap integral (19.2), HOMO, photoelectron spectroscopy (19.3),
ionization energy (17.1 or 18.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source; 3
should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every section; decide in your script how
to handle any that touch you, and say so in your note). **Yours: N5** (the dipole table mixes *μ*<sub>0</sub> and
*μ*<sub>e</sub>: HF, HBr, HI are *μ*<sub>0</sub>, the dipole of the lowest vibrational level; HCl, LiF, NaCl are *μ*<sub>e</sub>, at the
equilibrium length; KCl and CO carry no label. The differences are a few hundredths of a debye and do not
change the percent values at the printed precision; **say in the table or caption note that the values are
*μ*<sub>0</sub> or *μ*<sub>e</sub> as the database lists them**) and **N7** (an open Pauling table exists after all, below).
N6 concerns the history entries of 19.1 and 20.3; your Pauling and Mulliken entries are supported by their
titles, and the open Tantardini–Oganov paper states Pauling's arithmetic-mean method.

**Your keys:**

- **Dipole moments** (CCCBDB list, from the NIST Diatomic Spectral Database):
  `species.{HF,HCl,HBr,HI}.dipole_moment_cccbdb` (1.827, 1.093, 0.827, 0.448 D),
  `species.CO.dipole_moment_cccbdb` (0.112 D, magnitude; **its `sign` field gives C⁻O⁺**, from an open
  2015 paper that cites the measurements; the first measurement was identified only by title: hedge
  nothing about the sign itself, which is established, but attribute no history to it),
  `species.{LiF,NaCl,KCl}.dipole_moment_cccbdb` (6.284, 8.971, 10.239 D). `standards.debye`.
- **Bond lengths from the same source as the dipoles**, `species.{HF,HCl,HBr,HI,CO,LiF,NaCl,KCl}.bond_length_*_cccbdb`
  (0.917, 1.275, 1.414, 1.609, 1.128, 1.564, 2.361, 2.667 Å). **Use these for *eR*** (the registry's
  percent ionic characters use them); the Huber–Herzberg *r*<sub>e</sub> of HF, HCl and CO (0.916808, 1.274552,
  1.128323 Å) agree to the printed figures; do not mix sources within one table. Registry derive (ionic
  limit *μ*<sub>ion</sub> = *eR*, percent = 100 *μ*/*μ*<sub>ion</sub>): HF 4.40 D, 41.5 %; HCl 17.8 %; HBr 12.2 %; HI 5.8 %;
  CO 2.1 %; LiF 83.7 %; NaCl 11.34 D, 79.1 %; KCl 79.9 %. 1 D = 0.2081943 *e* Å.
- **Electron affinities** (CCCBDB): `species.{H,Li,B,C,O,F,Na,Cl}.electron_affinity_cccbdb` (0.754, 0.618,
  0.280, 1.262, 1.462, 3.401, 0.548, 3.613 eV). **No nitrogen** (N⁻ is not bound; the CCCBDB lists none):
  leave N out of the Mulliken table, or say why in one clause. No Br, I or K electron affinities: no
  Mulliken values for HBr, HI or KCl.
- **Ionization energies of the atoms:** `atomic_data.ionization_energies_asd` (NIST ASD; H 13.598434599702,
  Li, B, C, O, F, Na, Cl, K as stored). Registry derive, Mulliken *χ*<sub>M</sub> = (*I* + *E*<sub>ea</sub>)/2 in eV: H
  7.176, Li 3.005, B 4.289, C 6.261, O 7.540, F 10.412, Na 2.844, Cl 8.290.
- **Formation enthalpies at 0 K** for Pauling's route and the ionic limit:
  `species.{HF,HCl,CO,NaCl,LiF,Cl,Li,Na}.dHf_0_g_cccbdb` (−273.25; −92.13; −113.81; −179.99; −340.57;
  119.63; 157.74; 107.76 kJ mol⁻¹), with `species.{H,F,C,O}.dHf_0_g_cccbdb` (19.1, 19.3). Registry derive:
  *D*<sub>0</sub> HF 566.56 kJ mol⁻¹ (5.872 eV), HCl 427.80, CO 1071.84 (11.109 eV, larger than N<sub>2</sub>'s), NaCl
  407.38, LiF 575.58 (±8.4). **Pauling's route** (arithmetic mean, Δ in eV, *D*<sub>0</sub> at 0 K): Δ(HF) =
  566.56 − (432.08 + 154.54)/2 = 273.25 kJ mol⁻¹, |*χ*<sub>F</sub> − *χ*<sub>H</sub>| = (Δ/eV)<sup>1/2</sup> = 1.683; Δ(HCl) =
  92.13 kJ mol⁻¹, |*χ*<sub>Cl</sub> − *χ*<sub>H</sub>| = 0.977. For Cl<sub>2</sub> you need *D*<sub>0</sub>(Cl<sub>2</sub>) = 2Δ<sub>f</sub>*H*(0 K, Cl) =
  239.26 kJ mol⁻¹ (script). The familiar factor 0.102 is 1/√96.485 for Δ in kJ mol⁻¹: if you write the
  formula with Δ in kJ mol⁻¹, derive the factor in the script, never type it.
- **Molecular ionization energies (photoelectron data):** `species.CO.ionization_energy_cccbdb` (14.014 eV,
  the 5σ carbon lone pair), `species.HF.ionization_energy_cccbdb` (16.030 ± 0.04 eV, 1π, fluorine lone
  pairs), `species.HCl.ionization_energy_cccbdb` (12.744 ± 0.009 eV). With *I*(F) 17.42 eV from the ASD
  (stored), HF's 1π lies close to the fluorine 2p level, as a nonbonding pair should (hedged).
- **Constants:** `constants.e`, `epsilon_0`, `c`, `N_A`, `h`.

**Missing, and one find of the check.** **No Pauling electronegativity table is stored** (Allred's 1961
revision is not open). **Flag N7:** Supplementary Table 3 of Tantardini and Oganov, Nat. Commun. 12, 2087
(2021), CC BY 4.0, lists Pauling and Mulliken values (and two other scales) for about 100 elements; its
Mulliken column matches the registry agent's *χ*<sub>M</sub> to 0.01 eV, an independent check. It is a secondary
table that does not name its Pauling source, and its header misprints the unit (eV<sup>−1/2</sup> for eV<sup>1/2</sup>).
**Recommended:** keep the section's teaching on the differences you compute from stored *D*<sub>0</sub> values
(Pauling's own route), and say that the scale is fixed by choosing one atom's value by convention. If you want
printed Pauling values beside them (for example to show that your computed differences come close to the
tabulated ones), add the needed rows to SB's registry from that table with full source, marked secondary, with
the unit misprint noted, and say so in your note; never type them. **No conversion formula between the Mulliken and Pauling
scales** is stored: compare them by ranking and by ratios you compute, never with a typed conversion. **The
water and ammonia dipoles** (`species.{H2O,NH3}.dipole_moment_cccbdb`, 1.857 and 1.476 D) are not needed; if a
Practice item uses water's, N5 suggests its printed *μ*<sub>0</sub> of 1.855 D for consistency with HF and NH<sub>3</sub>
(not stored: add it with the source if you use it). No
Br, I or K electron affinities (no Mulliken values for those). No dipole of LiCl, KF or other halides; no
polarizabilities of the ions (the shortfall of the alkali halides below the ionic limit is explained in
words, hedged). A value you need that is not there is proposed in your note with its source and added to
SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s194-…}` from `compute/ch19/ch19_04.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write ° and * as
plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Weighted averages and normalization with two unequal coefficients**, at the bonding orbital *ψ* =
   *c*<sub>A</sub>*φ*<sub>A</sub> + *c*<sub>B</sub>*φ*<sub>B</sub> with *c*<sub>A</sub> ≠ *c*<sub>B</sub>: normalization requires *c*<sub>A</sub>² + *c*<sub>B</sub>² +
   2*c*<sub>A</sub>*c*<sub>B</sub>*S* = 1 (each term from squaring the sum and integrating; 19.2 had the equal case,
   cite); when *S* is neglected the squares *c*<sub>A</sub>² and *c*<sub>B</sub>² are the fractions of the electron found
   on each atom and add to 1; the charge on an atom is then a weighted average, the electron's charge
   times its fraction there, and with the overlap kept the cross term 2*c*<sub>A</sub>*c*<sub>B</sub>*S* is shared between
   the atoms (split equally in the usual bookkeeping, a convention: say so). One to four sentences; numbers
   from the Worked example.

The unequal 2 × 2 problem itself uses 19.2's Math note on the determinant (cite, do not repeat). Its
solution for the coefficient ratio, with *S* neglected, can be written through the angle-free form
*c*<sub>B</sub>²/(*c*<sub>A</sub>² + *c*<sub>B</sub>²) = ½[1 + Δ*α*/(Δ*α*² + 4*β*²)<sup>1/2</sup>] (with Δ*α* = *α*<sub>A</sub> − *α*<sub>B</sub> for
B the lower atom; check the sign convention in your script); derive it in two or three lines from the
determinant if you print it, or put it in a Challenge. Each Math note is one to four sentences; a step
explained in a Math note is not explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch03_02.tex` (a model estimate tested against tabulated data, with its failures stated),
`book/src/ch07_05.tex` (an ideal limit against real behavior, with ions), `book/src/ch04_02.tex` (Figure 4.4:
many substances against one rule, exceptions explained), `book/src/ch02_05.tex` (Table 2.4: a sign that
surprises), their practice and solution files, and `book/compute/ch03/ch03_02.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch19_04.tex` | replace the placeholder; starts `\section{Unequal sharing: bonds between different atoms}\label{sec-ch19-polar}` (numbers as 19.4) |
| `SB/src/ch19_04_practice.tex` | `\practicegroup{sec-ch19-polar}`, then `\practiceitem{prc-ch19-pol-…}{…}` and `\challengeitem{chl-ch19-pol-…}{…}` |
| `SB/src/ch19_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch19/ch19_04.py` | every number; writes `SB/compute/out/ch19_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch19_04_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch19/19-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P19.n and C19.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md`
(authoritative). In your prose call them Practice items and Challenges.

Labels, hyphens only, free part starting with `pol-`: `eq-ch19-pol-…`, `fig-ch19-pol-…`,
`tab-ch19-pol-…`, `ex-ch19-pol-…`, `der-ch19-pol-…`, `prc-ch19-pol-…`, `chl-ch19-pol-…`. `\val` keys
start with `s194-`. Number the normalization (`eq-ch19-pol-norm`), the Mulliken electronegativity
(`eq-ch19-pol-mulliken`), Pauling's excess and difference (`eq-ch19-pol-pauling`), the dipole of two point
charges and the ionic limit (`eq-ch19-pol-dipole`); 20.x may cite them. Do not edit the chapter file
`SB/src/ch19.tex`, the opener stub, the placeholders, Chapters 0–18, the style files or the build scripts;
if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s194/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch19\.S4|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is
done, and remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s194/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s194/src/ch19_04.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Wide displays: the normalization with its
cross term, the coefficient formula, Pauling's excess with its fraction, the ionic-limit conversion
from *e* and pm to D, and any line with numbers and units; set them as `align` lines and check the 320 px
reflow. Tables need a marked header row, at most five or six columns, quantity-calculus headings
(*μ*/D, *R*/pm, *χ*<sub>M</sub>/eV) and right-aligned numeric cells in HTML. Check that MathML reads **μ**, *μ*,
*χ*<sub>M</sub>, *E*<sub>ea</sub>, *δ*, the unit D and the square root in Pauling's difference sensibly. Wait for every build
to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Lead, as text: the result itself (§11).** Between two different atoms the bonding orbital is shared
  unequally, and one measured quantity, the dipole moment, places every diatomic bond on a scale from
  shared (a few percent of the ionic limit in HI and CO) to nearly transferred (about four fifths in the
  alkali halides), with numbers from the script in the first paragraph.
- **Two orbitals at different heights, as text with Math note 1.** 19.2's problem with *α*<sub>A</sub> ≠ *α*<sub>B</sub>:
  one display of the unequal secular equations (cite 19.2's form); the bonding orbital lies below the lower
  atomic level and has the larger coefficient on the lower atom, the antibonding orbital the reverse;
  limiting cases: Δ*α* → 0 recovers 19.2's equal sharing, |Δ*α*| ≫ |*β*| puts the bonding orbital almost
  entirely on one atom (the ionic limit) and leaves the bond weak in covalent terms. The model choice for
  the Coulomb integrals, stated as such: the energy of an electron in an atom's valence orbital is
  approximately minus the energy needed to remove it, or, better for a bond, minus a value between the
  ionization energy and the electron affinity (Mulliken's idea, next subsection). Math note 1 at the
  normalization.
- **A number for an atom's pull: electronegativity, as text with Table 1.** Mulliken's definition (`\term`;
  history entry `mulliken-electronegativity-1934`, bibliographic only), *χ*<sub>M</sub> = (*I* + *E*<sub>ea</sub>)/2
  (`eq-ch19-pol-mulliken`): the average of the energy to remove an electron and the energy released on
  adding one, a measure of how strongly the atom holds a shared electron; Table 1 (`tab-ch19-pol-chi`):
  atom, *I*/eV, *E*<sub>ea</sub>/eV, *χ*<sub>M</sub>/eV for H, Li, B, C, O, F, Na, Cl (nitrogen out, with the reason in a
  note). Pauling's definition (`\term`; `pauling-electronegativity-1932`): a bond between unlike atoms is
  stronger than the mean of the two like bonds, and the excess Δ measures the difference in
  electronegativity, |*χ*<sub>A</sub> − *χ*<sub>B</sub>| = (Δ/eV)<sup>1/2</sup> (`eq-ch19-pol-pauling`, the square root as
  Pauling defined it, said so); HF and HCl from the stored *D*<sub>0</sub> values (cite 19.1 for *D*<sub>0</sub>(HF) and
  *D*<sub>0</sub>(H<sub>2</sub>), 19.3 for *D*<sub>0</sub>(F<sub>2</sub>)); the scale needs one atom's value fixed by convention, which
  we do not need, since only differences enter. Both scales put F above Cl above H (script); their ratios
  differ (script), because they measure related but not identical things (hedged). Use 0 K *D*<sub>0</sub> values
  and say so: Pauling used bond energies of his time, so the differences need not match a printed
  table.
- **How far the charge moves: dipole moments, as text with Figure 1.** The dipole moment (`\term`) of two
  charges ±*δe* a distance *R* apart, *μ* = *δeR* (`eq-ch19-pol-dipole`), pointing (by the chemists' and the
  physicists' conventions, which differ: state the one the book uses and stick to it; IUPAC points **μ**
  from the negative to the positive charge) along the bond; the debye (`\term`) and its value in C m;
  the ionic limit *μ*<sub>ion</sub> = *eR*; percent ionic character as 100 *μ*/*μ*<sub>ion</sub>, a convenient measure
  rather than a physical fraction (hedged: the electron density is not two point charges). Figure 1 and the
  numbers for the eight molecules (script).
- a **Worked example** (`ex-ch19-pol-hf`): "How much charge does the H–F bond move onto fluorine?" From the
  measured dipole and bond length: *δ* = *μ*/*eR* (units carried: D to C m, pm to m); then, neglecting
  overlap and putting both bonding electrons in one orbital, 2*c*<sub>F</sub>² − 1 = *δ*, so *c*<sub>F</sub>² and *c*<sub>H</sub>²
  (Math note 1), and the share of the bonding pair on each atom. What the student would ask: is fluorine
  "−0.4"? (The partial charge depends on how the density is divided; this one is the point-charge
  equivalent of the measured dipole.) Your turn: HCl (answer in brackets: *δ* and *c*<sub>Cl</sub>²).
- **The orbital picture tested, as text (or folded into the Worked example's aftermath).** With the
  Coulomb integrals set to minus the Mulliken values (a model choice, stated), the overlap neglected and
  one resonance integral chosen to reproduce HF's measured dipole (said so), the same *β* predicts HCl's
  dipole within about 15 percent (check value for the script, not to be typed: about 0.95 D against
  1.093 D measured). Setting the Coulomb integrals to minus the ionization energies alone would give the
  wrong sign for HCl (*I*(Cl) < *I*(H)): the electron affinity matters (script; hedge the interpretation).
  This is the outline's "dipole moments from the orbital picture, compared with measured values"; keep the
  model's assumptions in plain view and do not oversell one success.
- a **Common misconception** worded as the wrong idea: "Some students take for granted that the more
  electronegative atom always carries the negative end of a bond dipole." Reply with CO: oxygen is the
  more electronegative atom on both scales (script), yet the measured dipole is small (0.112 D, about 2
  percent of the ionic limit, script) and points with its negative end on carbon (the stored sign). The
  accepted explanation, hedged: the σ bonding electrons lean toward oxygen, but CO's highest occupied
  orbital, 5σ (ionization energy 14.01 eV, script), is a lone pair on carbon that points away from the
  molecule, and its contribution outweighs the bond's polarity. A dipole measures the whole charge
  distribution, not one bond's share. The chapter varies its openers: 19.1 "It is tempting to say …",
  19.2 "Some students expect …", 19.3 "A common reading of …".
- **From shared to transferred: the ionic limit, as text.** For the alkali halides the measured dipoles
  reach 79–84 percent of *eR* (script), the largest shares in Figure 1. The energetics of the ion pair, in
  three numbers from the script: forming Na⁺ and Cl⁻ from the atoms costs *I*(Na) − *E*<sub>ea</sub>(Cl); the
  Coulomb attraction at the bond length, *e*²/(4π*ε*<sub>0</sub>*R*<sub>e</sub>), repays it several times over; the two
  balance at a distance of about 940 pm (check value; script), so the ionic arrangement wins for any
  separation shorter than that. Why the dipole still falls short of *eR*: each ion's electron cloud is
  pulled toward the other ion (hedged, no polarizability is stored). Optional one sentence: CO's *D*<sub>0</sub>
  exceeds N<sub>2</sub>'s (script; cite 19.3 for N<sub>2</sub>), a heteronuclear triple bond that unequal sharing does not
  weaken.

Box count: Worked example, Common misconception, plus one Math note; never two of a type adjacent. An In
practice box only if a real application with a stored number fits (none is planned: dipole moments of
solvents, microwave heating and infrared activity all need data the registry lacks or belong to Part IV).
No A look back, no historical image.

Figures (one, optionally two):

1. **Measured dipoles against the ionic limit** (`fig-ch19-pol-ionic`): for the eight molecules, the
   measured *μ* and the ionic limit *eR* (both in D), as paired horizontal bars or as points of *μ* against
   *eR* with the line *μ* = *eR*, molecules labeled; CO marked as reversed (an annotation, not a negative bar,
   since the stored value is a magnitude). Message: real bonds lie between shared and transferred, from a few
   percent for HI and CO to about four fifths for the alkali halides. Brand colors with distinct markers;
   labels on the plot.
2. **Optional: percent ionic character against the difference in Mulliken electronegativity**
   (`fig-ch19-pol-chi`) for the molecules with both values (HCl, HF, NaCl, LiF; CO marked apart). Message:
   the share rises with the difference in electronegativity, and CO falls off the trend. Only if it carries a
   message Figure 1 and Table 1 do not; otherwise a Practice item.

Each figure with caption (finding first; "measured dipole moments; ionic limit computed from the measured
bond length"), alt text and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: Mulliken electronegativities of Li and Na from the stored *I* and *E*<sub>ea</sub>,
and what they predict for the polarity of LiH or NaH (no stored dipole: a prediction, said so); Pauling's
difference for HCl from *D*<sub>0</sub> values (Math skill: the square root of an energy in eV); the ionic limit and
percent ionic character of KCl; the partial charge on chlorine in HCl from its dipole (the Your turn's
sequel, or HBr); normalization of a given bonding orbital with stated coefficients and overlap (Math skill:
weighted averages with the cross term); the energy balance of Li⁺ + F⁻ against Li + F at the bond length.
Challenges 1–3, for example: derive the coefficient formula of the unequal 2 × 2 problem with *S* neglected
and show its two limits; the orbital model calibrated on HF predicts HCl: repeat with HBr if a Br electron
affinity is added to the registry with its source (otherwise with HCl and a second choice of *β*, and
compare); the crossing distance for NaCl and for KCl (K's *E*<sub>ea</sub> is not stored, so use Cl and Na, Li and F),
and what it means for a sodium atom approaching a chlorine atom (hedged). Each with a full worked solution
whose numbers come from the compute script. Vary contexts (salt vapor in flames, the atmosphere, the
laboratory). Avoid homonuclear molecules (19.3), polyatomic dipoles (no stored analysis), and spectroscopy
(Part IV).

**Interactives.** None in the text. In your note, name where one would go: a slider for Δ*α*/|*β*| that
redraws the two levels, the coefficients and the dipole of a model diatomic (Figure 1 and the Math note's
formula are the static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How is a bond shared when the two atoms differ, and how can we measure the sharing?
- **Answer:** The lower-lying atomic orbital takes the larger share of the bonding orbital; electronegativity
  measures which orbital lies lower, and the dipole moment measures the result, which runs from nearly
  equal sharing (HI, and CO with a twist) to nearly complete transfer (the alkali halides).
- **Steps** (one per subsection):
  1. Two orbitals at different heights (the unequal 2 × 2 problem, Math note).
  2. A number for an atom's pull (Mulliken and Pauling, Table 1).
  3. How far the charge moves (dipole moments, the ionic limit, Figure 1, Worked example, the model's test on
     HCl).
  4. When the dipole points the other way (the misconception on CO).
  5. From shared to transferred (the alkali halides and the ion pair).
- **Entry: the result itself.** Open with the scale: measured dipole moments divided by the dipole two full
  charges would give at the same distance run from about 2 percent (CO) and 6 percent (HI) to about 84 percent
  (LiF) (script), so "covalent" and "ionic" are the ends of one range, and the section explains what sets a
  bond's place on it. By the end of the first page the reader knows the destination. The other Chapter 19
  entries differ: 19.1 a historical episode, 19.2 a striking number, 19.3 a puzzle.

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **3.2** (`sec-ch03-formation`): bond dissociation enthalpy (term), Table 3.2 (`tab-ch03-frm-table`) with
  HF, HCl, H, Cl atoms at 298.15 K, Practice item `prc-ch03-frm-hcl` (H<sub>2</sub> + Cl<sub>2</sub> → 2 HCl from bond
  enthalpies: **taken**, do not repeat it; your Pauling excess uses the same three bonds at 0 K, so say in a
  clause that it is the same bookkeeping, cite 3.2, and keep your numbers at 0 K).
- **7.5** (`sec-ch07-activities`): ions in solution, the Debye–Hückel law; nothing on ion pairs in the gas;
  no citation needed.
- **9.x** (`sec-ch09-cells`): nothing on electronegativity.
- **0.1** (`sec-ch00-units`): the conversion of units by multiplying by one (term "conversion factor"); cite
  in a clause for D to C m if helpful.
- **1.3** (`sec-ch01-real`): "dipole forces" between molecules appear in Figure 1.6's long description, in
  words only; you define the dipole moment. No citation needed.

Molecules and data already used elsewhere: HCl and HF only as formation enthalpies (Chapter 3); NaCl, KCl,
LiF as solids or solutions (Chapters 4, 7, 9). Nothing on dipole moments, electronegativity or electron
affinities exists before Part III. In Part III, 18.3 uses ionization-energy trends (parallel).
