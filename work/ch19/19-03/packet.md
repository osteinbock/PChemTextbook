# Section packet: 19.3 Bond order and magnetism in diatomic molecules

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s193/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2.

## 1. Assignment

- **Section:** 19.3 *Bond order and magnetism in diatomic molecules*, Chapter 19 *Chemical bonding:
  valence-bond and molecular-orbital theory*, the third of four sections. **It delivers the chapter's
  "Why it matters"** (oxygen's magnetism).
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the puzzle; 650 on σ and π orbitals from 2s and 2p
  with the g and u labels; 600 on the two orderings and s–p mixing with Figure 1; 700 on filling B<sub>2</sub>
  to F<sub>2</sub>, bond order and Table 1 against *R*<sub>e</sub> and *D*<sub>0</sub>; 450 on paramagnetism (O<sub>2</sub>, B<sub>2</sub>); 300
  on the misconception; 450 on the Worked example (the ions); 550 on photoelectron spectra as evidence,
  with Figure 2.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 19.3 | Bond order and magnetism in diatomic molecules | 5 | σ and π molecular orbitals; g and u labels from inversion symmetry (named, not yet group theory); s–p mixing and the change in orbital order between N<sub>2</sub> and O<sub>2</sub>; bond order compared with bond lengths and dissociation energies; the paramagnetism of O<sub>2</sub>; photoelectron spectra as evidence for orbital energies | — |

  The outline lists no Math note for this section: the mathematics is 19.2's. If you need a technique
  that Chapter 19 has not explained, add a one-sentence Math note and say so in your note.

  The title was renamed by the title check (draft 0.1 was "Second-period diatomic molecules", close to
  Atkins 9C "Period 2 diatomic molecules"). Avoid these subsection headings (from memory, not from a
  checked contents page; the style checker checks): "Homonuclear diatomic molecules", "Electron
  configurations", "Photoelectron spectroscopy" alone (Atkins 9C); "Molecular-Orbital Theory Correctly
  Predicts that Oxygen Molecules Are Paramagnetic", "Photoelectron Spectra Support the Existence of
  Molecular Orbitals", "Molecular Orbitals Can Be Ordered According to Their Energies", "Electrons Are
  Placed into Molecular Orbitals in Accord with the Pauli Exclusion Principle", "Molecular-Orbital
  Theory Predicts that a Stable Diatomic Helium Molecule Does Not Exist" (McQuarrie & Simon 9); "Bond
  Order, Bond Energy, and Bond Length", "Homonuclear Diatomic Molecules" (Engel & Reid). Headings that
  state the physics are better ("Orbitals along the axis and around it", "When 2s and 2p mix", "Counting
  bonds from orbitals", "Two unpaired electrons in oxygen", "Taking one electron away", "Measuring
  orbital energies with light").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit
  it): "liquid oxygen hangs between the poles of a magnet and liquid nitrogen pours straight through;
  the simple Lewis structures of the two molecules cannot explain the difference, and molecular
  orbitals explain it in one diagram." **You deliver it**: the one diagram is your Figure 1, and the
  explanation is two electrons with parallel spins in O<sub>2</sub>'s two antibonding π orbitals. No magnetic
  susceptibility of liquid O<sub>2</sub> is stored: tell the observation in words, without a number, and rest the
  explanation on the stored ground-state labels (a triplet for O<sub>2</sub> and B<sub>2</sub>, a singlet for N<sub>2</sub>). Do not
  repeat the opener's sentence; refer back to it in a clause ("the liquid oxygen of the chapter
  opening").

## 2. Neighbors

**Before and after this section (Chapter 19):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 19.2 | One electron, two nuclei: the LCAO method | 5 | Linear combination of atomic orbitals; overlap, Coulomb and resonance integrals; the secular equations and the bonding and antibonding energies; why the antibonding orbital is raised more than the bonding one is lowered; the variation principle as the justification | Two linear equations and the condition that their determinant vanishes |
| 19.4 | Unequal sharing: bonds between different atoms | 4 | Heteronuclear diatomic molecules: unequal atomic-orbital energies and coefficients; electronegativity (Pauling and Mulliken scales); dipole moments from the orbital picture, compared with measured values (HF, CO); the ionic limit | Weighted averages and normalization with two unequal coefficients |

19.1 and 19.2 are written at the same time and are placeholders in SB. Cite 19.1
(`sec-ch19-pairbond`) for *R*<sub>e</sub>, *D*<sub>0</sub>, σ and π bonds in the electron-pair picture, and the
explanation of why *D*<sub>0</sub> at 0 K differs a little from 3.2's bond enthalpies at 298.15 K; cite 19.2
(`sec-ch19-lcao`) for the LCAO, *α*, *β*, *S*, the bonding and antibonding pair, and the fact that the
antibonding orbital rises more than the bonding one falls. Their planned Key ideas (not final): 19.1, two
electrons with paired spins shared between two nuclei lower the energy along a potential-energy curve;
19.2, a sum of two atomic orbitals gives a bonding and an antibonding orbital, the second raised more than
the first is lowered, and better trial functions approach the measured bond.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its
own sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or
`\val` keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation; the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>; *D*<sub>0</sub> at 0 K against 3.2's bond dissociation enthalpy at 298.15 K (explained once); the electron-pair picture of H<sub>2</sub>; σ and π bonds; sp, sp², sp³ hybrids; small-molecule geometries | 19.1 |
| LCAO; *S*, *α*, *β*; the 2 × 2 secular equations and determinant; *E*<sub>±</sub> = (*α* ± *β*)/(1 ± *S*); the asymmetry; H<sub>2</sub><sup>+</sup>; the variation ladder; bonding and antibonding orbitals and the node; *E*<sub>h</sub> for Chapter 19 | 19.2 |
| **σ and π molecular orbitals from 2s and 2p; g and u from inversion (named); s–p mixing and the two orderings; electron configurations and bond order (term) of B<sub>2</sub>–F<sub>2</sub> (H<sub>2</sub> and He<sub>2</sub> in a clause) against *R*<sub>e</sub> and *D*<sub>0</sub>; paramagnetism (term) of O<sub>2</sub> and B<sub>2</sub> (the opener, delivered); N<sub>2</sub><sup>+</sup> and O<sub>2</sub><sup>+</sup>; photoelectron spectroscopy (term) and the N<sub>2</sub> and O<sub>2</sub> ionization energies; HOMO (term)** | **19.3** |
| Heteronuclear diatomics; electronegativity (Pauling, Mulliken); dipole moment, the debye, the ionic limit, percent ionic character; HF, HCl, HBr, HI; CO (isoelectronic with N<sub>2</sub>; its 5σ HOMO, a carbon lone pair, and its *D*<sub>0</sub> above N<sub>2</sub>'s); LiF, NaCl, KCl | 19.4 |
| Localized and delocalized orbitals as one wavefunction; water's valence ionization energies; hybrid s character from a bond angle; a qualitative Walsh diagram | 20.1 |
| Hückel approximations; matrices and eigenvalues; ethene, butadiene, benzene, cyclobutadiene; delocalization energy; aromaticity; LUMO, HOMO–LUMO gap; polyene colors | 20.2 |
| Hartree–Fock; orbital energies *ε*<sub>*i*</sub>; iteration; basis sets; **Koopmans' theorem (term), the formal link between an ionization energy and an orbital energy, and its test on helium and water** | 20.3 |
| Correlation energy; post-Hartree–Fock methods; density functional theory; computed geometries and frequencies; cost against accuracy; the worked calculation | 20.4 |

So in this section: photoelectron spectra are **evidence for the order and spacing of orbital energies**,
stated as an approximation in words ("the energy needed to remove an electron from an orbital measures how
tightly the orbital holds it"); do not name Koopmans' theorem (20.3's term) and do not point to 20.3. CO
is 19.4's: you may say N<sub>2</sub>'s diagram serves other molecules with ten valence electrons only if you
name none. Molecular term symbols (³Σ<sub>g</sub>⁻, ²Π<sub>g</sub>) are Chapter 23's: say "triplet" and "singlet" in
words (18.4's terms, cite) and never print a term symbol; if you name an ion's state, name it by the
orbital that lost the electron. The orbital labels themselves (σ<sub>g</sub>, π<sub>u</sub>, with numbers) are yours.

**Chapter 19's shared examples, so that no calculation is done twice.** 19.1: H<sub>2</sub>, HF and N<sub>2</sub>
(*D*<sub>e</sub> from *D*<sub>0</sub>; 19.1's Your turn prints *D*<sub>0</sub>(N<sub>2</sub>); recompute it in your script from the same
keys and print it with the same rounding, citing 19.1 in a clause), CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>,
NH<sub>3</sub>, H<sub>2</sub>O. 19.2: H<sub>2</sub><sup>+</sup>. **19.3: B<sub>2</sub>, C<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub>, F<sub>2</sub>, N<sub>2</sub><sup>+</sup>, O<sub>2</sub><sup>+</sup> and the
ionization energies of N<sub>2</sub> and O<sub>2</sub>.** 19.4: hydrogen halides, CO, alkali halides.

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (Chapter 0 prints the ethane bond in pm; the registry stores Å, so
  multiply by 100 in the script). Energies of bonds, orbitals and ionization in eV, with kJ mol⁻¹ beside
  them where a Part I quantity is compared (1 eV per molecule corresponds to *eN*<sub>A</sub>, about
  96.485 kJ mol⁻¹, computed from `constants.e` and `constants.N_A`). Computed total energies in *E*<sub>h</sub>.
  Term energies and vibrational wavenumbers in cm⁻¹ (convert *T*<sub>e</sub> to eV with *hc*/*e*). Dipole
  moments in D. Angles in degrees.
- ***D*<sub>0</sub> is never stored.** It is computed from the CCCBDB 0 K formation enthalpies,
  *D*<sub>0</sub> = Σ Δ<sub>f</sub>*H*(0 K, atoms) − Δ<sub>f</sub>*H*(0 K, molecule), elements in their reference states at
  zero, or for an ion through a cycle with ionization energies. Print it in kJ mol⁻¹ to 0.1
  (`spec/formatting.md` §7) and in eV to three decimals, **except B<sub>2</sub> (±16 kJ mol⁻¹) and C<sub>2</sub> (±10):
  print what the uncertainty justifies** (for example 290 kJ mol⁻¹ and 3.0 eV for B<sub>2</sub>; decide in the
  script with a stated rule and apply it to both).
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the
  forms of §4 below.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.3** (`sec-ch18-pauli`): the Pauli principle (at most two electrons per orbital, paired) and the
  building-up principle for atoms; your filling of molecular orbitals is the same rule, cite in a clause.
  18.3 also uses the bond lengths of F<sub>2</sub>, Cl<sub>2</sub>, Br<sub>2</sub>, I<sub>2</sub> and the alkali dimers for the trend
  of atomic size down a group (its registry note); your F<sub>2</sub> bond length comes from the
  Huber–Herzberg constants and must agree with 18.3's within rounding (141.2 pm either way).
- **18.4** (`sec-ch18-terms`): Hund's rules, singlet and triplet; your O<sub>2</sub> explanation uses
  "parallel spins in two orbitals of equal energy" as Hund's first rule applied to a molecule (cite).
- **17.2** (`sec-ch17-orbitals`): s and p orbital shapes; **17.3** (`sec-ch17-spin`): the spin magnetic
  moment (an unpaired electron is a small magnet); cite for why unpaired electrons make a substance
  paramagnetic.
- **13.2** (`sec-ch13-photons`): the photoelectric effect and *E* = *hν*; photoelectron spectroscopy is
  the photoelectric effect applied to molecules in a gas: cite it in a clause.
- **15.3** (`sec-ch15-oscillator`): vibrational wavenumbers *ω*<sub>e</sub>; 15.3 already uses N<sub>2</sub> and O<sub>2</sub> in
  its table of force constants (its registry note). If you print *ω*<sub>e</sub> or *k*<sub>f</sub> as a second measure
  of bond strength, cite 15.3 and keep it to one column or one sentence.
- **22.x, 23.1 (Part IV)**: molecular term symbols and electronic spectra of diatomics; do not teach or
  point to them.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by
its target; the natural one is to 19.4 ("bonds between unlike atoms, where the two orbitals start at
different energies, Section 19.4"), which 19.4 delivers.

## 3. Prerequisites the reader brings

General chemistry: the MO diagram of O<sub>2</sub> as a picture many have seen, bond order as a number to
compute, paramagnetic and diamagnetic as words, Lewis structures of N<sub>2</sub> and O<sub>2</sub>. Part I: bond
dissociation enthalpies (3.2, `sec-ch03-formation`; O=O, `s32-b-OO`). Part III (parallel): orbital shapes
(17.2), spin and its magnetic moment (17.3), the Pauli and building-up principles (18.3), Hund's rules,
singlet and triplet (18.4), the photoelectric effect (13.2), *R*<sub>e</sub> and *D*<sub>0</sub> (19.1), the LCAO and its
two orbitals (19.2).

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ*, *E* (§5); *S* overlap (§5); *h*, *c*, *e*, *N*<sub>A</sub> (§2); *ν̃* in cm⁻¹ (§6).

**Not in notation.md; use these forms and list them in your note:**

- **Orbital labels.** Write the familiar general-chemistry names once beside the symmetry names, then
  use one scheme throughout. Recommended: the g/u names with a count, σ<sub>g</sub>, σ<sub>u</sub>, π<sub>u</sub>, π<sub>g</sub>,
  numbered as the photoelectron literature and the registry entries number them (the 1s core orbitals
  are 1σ<sub>g</sub> and 1σ<sub>u</sub>, so the valence orbitals of N<sub>2</sub> are 2σ<sub>g</sub>, 2σ<sub>u</sub>, 1π<sub>u</sub>, 3σ<sub>g</sub>, 1π<sub>g</sub>,
  3σ<sub>u</sub>), and an asterisk on antibonding ones only in the general-chemistry names (σ*2p, π*2p). Give a
  small mapping once (in the text or in the caption of Figure 1). Say in a clause that g and u come from
  the German *gerade* and *ungerade* (even and odd under inversion through the center), and that the
  bonding π orbital is u while the bonding σ orbital is g. 19.4 uses heteronuclear numbering (CO's 5σ,
  HF's 1π) without g and u: one sentence there explains it.
- **Configurations:** (2σ<sub>g</sub>)²(2σ<sub>u</sub>)²(1π<sub>u</sub>)⁴(3σ<sub>g</sub>)² and so on, as 18.3 writes atomic
  configurations (with parentheses for molecular orbitals).
- **Bond order** in words, defined as one half of (electrons in bonding orbitals − electrons in
  antibonding orbitals); no symbol (*b* is a van der Waals constant in Part I).
- **Ionization energy:** not in notation.md. Write ***I*** (italic; IUPAC also allows *E*<sub>i</sub>), with the
  molecule in parentheses, *I*(N<sub>2</sub>); **if Chapters 17–18 use another symbol** (they are placeholders in
  SB), the chapter reader harmonizes: list yours in your note. *I* is the moment of inertia in Chapter 16;
  it does not appear here.
- ***T*<sub>e</sub>** (`T_\mathrm{e}`), the term energy of an ion state above the ion's ground state, as the
  registry stores it, only if you need it in an equation; otherwise "the energy of the excited state of
  the ion", in cm⁻¹ and eV. *T* is temperature elsewhere; say once what *T*<sub>e</sub> means, or avoid it.
- ***R*<sub>e</sub>** and ***D*<sub>0</sub>** as 19.1 defines them (never the gas constant *R* in this section).
- **Spins:** arrows ↑↓ in the diagram; "parallel" and "paired" in words. Not *α* and *β* (19.2's
  integrals).

**Collisions:** *R*<sub>e</sub> against the gas constant; *I* (above); *T*<sub>e</sub> against temperature; σ as an
orbital label against the collision cross-section *σ* of Part I and 11.1 (a different chapter; the label
is upright, the cross-section italic).

**Terms** (`\term` once each): σ orbital, π orbital (molecular-orbital sense; 19.1 terms σ and π *bonds*),
gerade and ungerade (or "g and u labels"), s–p mixing, bond order, paramagnetism (paramagnetic),
diamagnetism (diamagnetic), photoelectron spectroscopy, highest occupied molecular orbital (HOMO). Do not
`\term` LCAO, bonding and antibonding orbital (19.2), Hund's rules, singlet, triplet (18.4), Pauli
principle, building-up principle (18.3), photoelectric effect (13.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source; 3
should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every section; decide in your script how
to handle any that touch you, and say so in your note). **Two of the three should-fix flags are yours, N1
and N2**, described with the keys below; they change the ionization energies to the excited ion states by
0.01–0.07 eV, not the orbital order.

**Your keys:**

- **Diatomic constants** (Huber–Herzberg via the NIST WebBook, ground states):
  `species.B2.diatomic_constants_X_huber_herzberg` (*r*<sub>e</sub> 1.590 Å, *ω*<sub>e</sub> 1051.3 cm⁻¹; ground state a
  triplet), `species.C2…` (*r*<sub>e</sub> 1.24253 Å, *ω*<sub>e</sub> 1854.71; ground state a singlet, with a triplet only
  716.24 cm⁻¹ above), `species.N2…` (1.097685 Å, 2358.57), `species.O2…` (1.20752 Å, 1580.193),
  `species.F2…` (1.41193 Å, 916.64).
- **O<sub>2</sub>'s states:** `species.O2.electronic_states_huber_herzberg` (the triplet ground state at 0, two
  singlet states at 7918.1 and 13195.1 cm⁻¹).
- **Ions:** `species.N2+.diatomic_constants_states_huber_herzberg` (ground state *r*<sub>e</sub> 1.11642 Å; the
  states left by removing an electron from 3σ<sub>g</sub> (ground), 1π<sub>u</sub> (*T*<sub>e</sub> 9166.95 cm⁻¹) and 2σ<sub>u</sub>
  (25461.46 cm⁻¹)), `species.O2+.diatomic_constants_states_huber_herzberg` (ground state *r*<sub>e</sub> 1.1164 Å;
  the a, A, b rows give the states left by removing a 1π<sub>u</sub> or 3σ<sub>g</sub> electron). **Flag N1
  (should-fix):** the WebBook prints O<sub>2</sub><sup>+</sup>'s ground state as two spin–orbit components, the lower at
  *T*<sub>e</sub> = 0 and the upper at 197.3 cm⁻¹; the stored X row has no numeric *T*<sub>e</sub> (only `T_e_printed`),
  so a script that reads *T*<sub>e</sub> fails on it or mistakes 197.3 cm⁻¹ for the ground state. In your script, treat
  the X state's *T*<sub>e</sub> as 0 (the lower component, from which the a, A, b values and *I*(O<sub>2</sub>) = 12.070 eV are
  measured), say so in a comment and in your note, and print nothing about the splitting.
- **Formation enthalpies at 0 K** (CCCBDB): `species.{B,C,N,O,F}.dHf_0_g_cccbdb` (559.91 ± 5; 711.19
  ± 0.45; 470.82 ± 0.40; 246.84; 77.27 ± 0.30 kJ mol⁻¹), `species.{B2,C2}.dHf_0_g_cccbdb` (829.81 ± 15;
  822.39 ± 10). N<sub>2</sub>, O<sub>2</sub>, F<sub>2</sub> are reference states (zero). Registry derive: *D*<sub>0</sub> of B<sub>2</sub> 290.01
  (±16), C<sub>2</sub> 599.99 (±10), N<sub>2</sub> 941.64, O<sub>2</sub> 493.68, F<sub>2</sub> 154.54, H<sub>2</sub> 432.08 kJ mol⁻¹; in eV 3.006,
  6.218, 9.759, 5.117, 1.602, 4.478. Bond orders 1, 2, 3, 2, 1 follow *r*<sub>e</sub> 1.590, 1.243, 1.098, 1.208,
  1.412 Å.
- **Ionization energies:** `species.N2.ionization_energy_cccbdb` (15.581 ± 0.008 eV),
  `species.O2.ionization_energy_cccbdb` (12.070 eV); `atomic_data.ionization_energies_asd` (N 14.53413,
  O 13.618055 eV). Registry derive: *D*<sub>0</sub>(N<sub>2</sub><sup>+</sup>) = *D*<sub>0</sub>(N<sub>2</sub>) + *I*(N) − *I*(N<sub>2</sub>) = 8.713 eV
  and *r*<sub>e</sub> rises 1.0977 → 1.1164 Å; *D*<sub>0</sub>(O<sub>2</sub><sup>+</sup>) = 6.665 eV and *r*<sub>e</sub> falls 1.2075 → 1.1164 Å.
  The ionization energies to the ion states, *I*(N<sub>2</sub>) + *T*<sub>e</sub>: 15.581 (3σ<sub>g</sub>), 16.718 (1π<sub>u</sub>),
  18.738 eV (2σ<sub>u</sub>); O<sub>2</sub>: 12.070 (1π<sub>g</sub>), 16.157 and 17.112 (two states from 1π<sub>u</sub>), 18.214 eV
  (3σ<sub>g</sub>). **Flag N2 (should-fix): these sums are not adiabatic ionization energies.** *T*<sub>e</sub> runs from
  minimum to minimum, while an adiabatic ionization energy runs from *v* = 0 to *v* = 0, so the excited ion
  states need *T*<sub>0</sub> = *T*<sub>e</sub> + *G*′(0) − *G*″(0) (or the *ν*<sub>00</sub> the WebBook prints). The checker's corrected
  values: N<sub>2</sub><sup>+</sup> 16.699 eV (1π<sub>u</sub>, *ν*<sub>00</sub> = 9015.57 cm⁻¹) and 18.751 eV (2σ<sub>u</sub>, *ν*<sub>00</sub> =
  25566.04 cm⁻¹) instead of 16.718 and 18.738; O<sub>2</sub><sup>+</sup> about 16.10, 17.038 and 18.17 eV instead of 16.157,
  17.112 and 18.214. **Compute them in your script** from *T*<sub>e</sub> plus the zero-point energies of the two
  states, *G*(0) ≈ *ω*<sub>e</sub>/2 − *ω*<sub>e</sub>*x*<sub>e</sub>/4 from the stored constants of the ion state and the neutral
  (state the approximation in a comment), and check against the checker's values; or quote the
  minimum-to-minimum sums to 0.1 eV and call them that. Either way, in the text say "the energy needed to reach
  each state of the ion" and never "vertical". The orbital order (3σ<sub>g</sub> above 1π<sub>u</sub> in N<sub>2</sub>) is unaffected.
  The neutral's own *ω*<sub>e</sub>, *ω*<sub>e</sub>*x*<sub>e</sub> are in `species.N2.diatomic_constants_X_huber_herzberg` and
  `species.O2.…` (15.3's keys).
- **Constants:** `constants.h`, `c`, `e`, `N_A`.

**How to handle O<sub>2</sub>'s doubled 1π<sub>u</sub> band.** Removing a 1π<sub>u</sub> electron from O<sub>2</sub> gives two ion states
(about 16.10 and 17.04 eV after flag N2), because the hole's spin can be parallel or opposite to the two unpaired 1π<sub>g</sub>
electrons. That is a fine piece of evidence for the unpaired electrons, but it complicates "one band per
orbital". Use N<sub>2</sub> for the clean orbital-order evidence (three ion states, one per orbital, showing 3σ<sub>g</sub>
above 1π<sub>u</sub>: s–p mixing) and O<sub>2</sub> for its low first ionization energy (the electron comes from an
antibonding orbital, easier to remove than N<sub>2</sub>'s, script), and mention the doubling in one hedged
sentence or leave it out.

**Missing.** No magnetic susceptibility of O<sub>2</sub>, B<sub>2</sub> or N<sub>2</sub> (the triplet ground states are the stored
evidence; no number for the strength of the attraction); no photoelectron spectrum as a curve (only
ionization energies to the ion states: plot them as levels, never as a fabricated spectrum); no 2s and 2p
orbital energies of the atoms (state the growing 2s–2p separation across the period qualitatively and hedge
it; if you want numbers, propose sourced atomic orbital energies in your note); no data for He<sub>2</sub> (say in a
clause that its bond order is zero and that it forms no chemical bond; do not discuss its van der Waals
dimer); no Li<sub>2</sub> or Be<sub>2</sub> constants in this registry (18.3's note stores Li<sub>2</sub>'s bond length from the
CCCBDB; leave Li<sub>2</sub> and Be<sub>2</sub> out or add sourced values). A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s193-…}` from `compute/ch19/ch19_03.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write ° and *
as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

None in the outline. The section counts electrons and compares numbers; Chapter 19's mathematics is in
19.2. If the Worked example's thermochemical cycle needs a word, it is the same additive bookkeeping as
Hess's law (3.1, `sec-ch03-transitions`, cite in a clause), not a Math note.

## 7. References to imitate for form, not content

`book/src/ch03_02.tex` (a table of thermochemical data with a finding-first caption, and Hess-type
bookkeeping), `book/src/ch04_02.tex` (Figure 4.4, a comparison of many substances against one rule, with its
exceptions explained), `book/src/ch03_01.tex` (a cycle in a Worked example), their practice and solution
files, and `book/compute/ch03/ch03_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch19_03.tex` | replace the placeholder; starts `\section{Bond order and magnetism in diatomic molecules}\label{sec-ch19-diatomics}` (numbers as 19.3) |
| `SB/src/ch19_03_practice.tex` | `\practicegroup{sec-ch19-diatomics}`, then `\practiceitem{prc-ch19-dia-…}{…}` and `\challengeitem{chl-ch19-dia-…}{…}` |
| `SB/src/ch19_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch19/ch19_03.py` | every number; writes `SB/compute/out/ch19_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch19_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch19/19-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P19.n and C19.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md`
(authoritative). In your prose call them Practice items and Challenges.

Labels, hyphens only, free part starting with `dia-`: `eq-ch19-dia-…`, `fig-ch19-dia-…`,
`tab-ch19-dia-…`, `ex-ch19-dia-…`, `der-ch19-dia-…`, `prc-ch19-dia-…`, `chl-ch19-dia-…`. `\val` keys
start with `s193-`. Number the bond-order definition (`eq-ch19-dia-order`) and the ion cycle
(`eq-ch19-dia-cycle`); later sections may cite them. Do not edit the chapter file `SB/src/ch19.tex`, the
opener stub, the placeholders, Chapters 0–18, the style files or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements
(no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s193/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch19\.S3|Ch19|Ch19\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is
done, and remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s193/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s193/src/ch19_03.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read
σ<sub>g</sub>, π<sub>u</sub>, the configurations with their superscripts, and the bond order fraction sensibly; a long
configuration in running text must break at 320 px (write it as separate math pieces or in a table cell).
Table 1 needs a marked header row, at most six or seven columns, quantity-calculus headings (*R*<sub>e</sub>/pm,
*D*<sub>0</sub>/(kJ mol⁻¹)) and right-aligned numeric cells in HTML. **Figure 1 is a schematic** (TikZ, built
with the pipeline in `spec/figures_and_accessibility.md` §1): every schematic gets a human editor's review;
keep it clean, test it at column width, and give it a long description that lists every level and its
electrons. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Lead, as text.** After the entry (§11): one diagram of molecular orbitals, filled by the rules of
  atoms, explains the bond lengths, the bond energies and the magnetism of the diatomic molecules of the
  second period, and photoelectron spectra show that its levels are real.
- **Orbitals along the axis and around it, as text.** From 19.2's pair, built now from 2s and 2p: two 2s
  orbitals give a σ pair; the two 2p orbitals pointing along the axis give a σ pair; the four
  perpendicular 2p orbitals give two π pairs, each degenerate (two orientations). g and u from inversion
  through the center (named, with the German words in a clause; the rule that bonding σ is g and bonding π
  is u, from the signs of the lobes). σ and π here are molecular orbitals; 19.1's σ and π bonds are their
  electron-pair counterparts (one clause, cite).
- **When 2s and 2p mix, as text with Figure 1.** Two orderings: for O<sub>2</sub> and F<sub>2</sub> the σ orbital from 2p
  lies below the π pair; for B<sub>2</sub>, C<sub>2</sub> and N<sub>2</sub> it lies above, because orbitals of the same symmetry
  (2s-derived and 2p-derived σ<sub>g</sub>) mix and push apart when the 2s and 2p energies are close (hedged; the
  2s–2p separation grows across the period, qualitative). Figure 1 shows both diagrams side by side and
  is the diagram the opener promises.
- **Counting bonds from orbitals, as text with Table 1.** The filling rule (18.3, cite), the bond order
  (`eq-ch19-dia-order`, `\term`), and the comparison with *R*<sub>e</sub> and *D*<sub>0</sub> for B<sub>2</sub> to F<sub>2</sub>: bond
  orders 1, 2, 3, 2, 1; bond lengths shortest at N<sub>2</sub>; *D*<sub>0</sub> largest at N<sub>2</sub>. Table 1
  (`tab-ch19-dia-order`): molecule, valence electrons, bond order, unpaired electrons, *R*<sub>e</sub>/pm,
  *D*<sub>0</sub>/(kJ mol⁻¹) (and, if it fits, *D*<sub>0</sub>/eV); optional H<sub>2</sub> row from 19.1's numbers (recomputed) as
  the reference single bond. The finding-first caption: bond order rises and falls across the period, and
  bond length and bond energy follow it. Then the honest exceptions: B<sub>2</sub> and F<sub>2</sub> both have bond order
  1 but differ by about a factor of two in *D*<sub>0</sub> (script; hedge the usual reason, the repulsion of the
  filled π and π* levels in F<sub>2</sub>, as an interpretation), and bond order is a count, not a measured
  quantity. One clause on He<sub>2</sub> (bond order zero, no chemical bond) using 19.2's asymmetry (cite), and one
  sentence on how 3.2's dissociation enthalpy of O<sub>2</sub> at 298.15 K relates to your *D*<sub>0</sub> (cite 19.1, which
  explains the few kJ mol⁻¹).
- **Two unpaired electrons in oxygen, as text.** The chapter opener's liquid oxygen (in a clause): O<sub>2</sub>
  has two electrons for the two degenerate π<sub>g</sub> orbitals, and with parallel spins, one in each, the
  energy is lower (18.4's rule, cite); the molecule is a triplet (the stored ground state) and paramagnetic
  (`\term`): its two unpaired electrons are small magnets (17.3, cite), and a magnet pulls the liquid into
  its field. N<sub>2</sub> has all its electrons paired and is diamagnetic. B<sub>2</sub> is a triplet too, which only the
  mixed ordering explains (its two π<sub>u</sub> electrons): the strongest evidence for s–p mixing. C<sub>2</sub> is a
  singlet but has a triplet only 716 cm⁻¹ above (script, in eV and as a multiple of *k*<sub>B</sub>*T* at
  298.15 K if helpful; hedge any claim about what that does). O<sub>2</sub>'s two singlet states lie 0.98 and
  1.64 eV above (script): the same electrons with paired spins.
- a **Common misconception** worded as the wrong idea: "A common reading of the Lewis structure of O<sub>2</sub>,
  with its double bond and every electron paired, is that oxygen has no unpaired electrons." Reply: a
  Lewis structure counts electrons in pairs by construction and cannot represent two electrons that share
  two degenerate orbitals; the orbital diagram puts them in separate π<sub>g</sub> orbitals with parallel spins,
  bond order 2 as in the Lewis structure, and the measured triplet ground state confirms it. "Not X but
  rather Y" if it reads naturally. The chapter varies its openers: 19.1 "It is tempting to say …", 19.2
  "Some students expect …", 19.4 "Some students take for granted …".
- a **Worked example** (`ex-ch19-dia-ions`): "Does taking an electron away strengthen or weaken the bond?"
  For N<sub>2</sub><sup>+</sup>: the cycle *D*<sub>0</sub>(N<sub>2</sub><sup>+</sup>) = *D*<sub>0</sub>(N<sub>2</sub>) + *I*(N) − *I*(N<sub>2</sub>)
  (`eq-ch19-dia-cycle`, derived in two lines as Hess's law: N<sub>2</sub><sup>+</sup> → N<sub>2</sub> by adding an electron,
  N<sub>2</sub> → 2 N, N → N⁺ by removing one); numbers from the script; the bond weakens and lengthens (109.8 →
  111.6 pm), because the electron came from a bonding orbital (3σ<sub>g</sub>): bond order 3 to 2½. What the
  student would ask: why add *I*(N) and subtract *I*(N<sub>2</sub>)? (Follow the electron.) Your turn: O<sub>2</sub><sup>+</sup>
  (answer in brackets: *D*<sub>0</sub> rises; *R*<sub>e</sub> falls from about 120.8 to 111.6 pm, script), where the electron
  leaves an antibonding orbital and the bond order rises from 2 to 2½. One sentence after the box closes the
  entry's puzzle.
- **Measuring orbital energies with light, as text with Figure 2.** Photoelectron spectroscopy
  (`\term`): light of known photon energy ejects electrons from gaseous molecules (the photoelectric effect
  of 13.2, cite), and the kinetic energy of each electron gives the energy needed to remove it; each band
  corresponds to removing an electron from one orbital, so the ionization energies map the orbital
  energies (an approximation, said so in words, no name). For N<sub>2</sub>, three ion states at 15.58, about 16.70 and
  18.75 eV (script, corrected as flag N2 says): the electron from 3σ<sub>g</sub> is the easiest to remove, so 3σ<sub>g</sub>
  lies above 1π<sub>u</sub>, the mixed ordering of Figure 1. The **HOMO** (`\term`) of N<sub>2</sub> is therefore a σ
  orbital. For O<sub>2</sub>, the first ionization energy, 12.07 eV, is lower than N<sub>2</sub>'s by about 3.5 eV (script):
  its HOMO is the antibonding π<sub>g</sub>. Hedge the O<sub>2</sub> doubling as described in §5. Removing a 1π<sub>u</sub>
  electron from N<sub>2</sub> leaves an ion whose bond is longer (the A state's *r*<sub>e</sub>, script), as expected for a
  bonding electron; one sentence if it fits.

Box count: Common misconception, Worked example, plus an optional In practice; never two of a type
adjacent. **In practice** only if a real application with a stored number fits, for example the two
singlet states of O<sub>2</sub> (stored at 7918.1 and 13195.1 cm⁻¹) as the reactive "singlet oxygen" of
photochemistry and photodynamic therapy: that needs a sourced registry entry for the application and the
emission wavelength (the stored *T*<sub>e</sub> is the energy between minima, not the observed band). If you
cannot source it, leave the box out and say so in your note. No A look back, no historical image (a
photograph of liquid oxygen between magnet poles may exist on Wikimedia Commons; it is not a historical
image: propose it in your note with its file-page license if you think it teaches, and do not add it).

Figures (two):

1. **One diagram explains the magnetism** (`fig-ch19-dia-mo`, TikZ schematic): two molecular-orbital
   energy-level diagrams side by side, N<sub>2</sub> (mixed ordering, σ above π) and O<sub>2</sub> (unmixed ordering),
   each with the atomic 2s and 2p levels at the sides, the valence molecular orbitals in the middle with
   their labels, and the electrons as arrows (O<sub>2</sub>'s two parallel π<sub>g</sub> electrons). Energies schematic
   (say so in the caption), with no numerical axis; the vertical order is the message. Message: N<sub>2</sub>'s
   electrons are all paired, while O<sub>2</sub>'s last two occupy two degenerate antibonding orbitals with parallel
   spins. Long description: every level, its label, its electrons, in order.
2. **The ion states of N<sub>2</sub> and O<sub>2</sub>** (`fig-ch19-dia-pes`, matplotlib from the stored data): the
   ionization energies to each ion state as horizontal levels (or a stick plot) on one energy axis in eV,
   N<sub>2</sub> left and O<sub>2</sub> right, each labeled with the orbital that lost the electron. Not a simulated
   spectrum: no band shapes. Message: the easiest electron to remove from N<sub>2</sub> comes from a σ orbital, and
   O<sub>2</sub>'s, from an antibonding π orbital, takes about 3.5 eV less. If you prefer, fold it into Table 2
   instead of a figure.

Each figure with caption (finding first), alt text and long description through `\val` (or literal text for
the schematic, Unicode), and CSV of the plotted data for Figure 2.

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: the bond order
and the number of unpaired electrons of O<sub>2</sub>⁻ (superoxide) and O<sub>2</sub>²⁻ (peroxide), predicted, with which
of O<sub>2</sub><sup>+</sup>, O<sub>2</sub>, O<sub>2</sub>⁻, O<sub>2</sub>²⁻ has the longest bond (no stored lengths for the anions: a
prediction only, said so); *D*<sub>0</sub> of B<sub>2</sub>, C<sub>2</sub>, N<sub>2</sub>, O<sub>2</sub> and F<sub>2</sub> from the 0 K formation enthalpies,
with the uncertainty of B<sub>2</sub>'s; the energy of O<sub>2</sub>'s lowest singlet state in eV and kJ mol⁻¹, and the
wavelength of a photon with that energy (cite 13.2 or 0.1's photon relation; say it is an estimate from
the stored term energy); which of N<sub>2</sub> and N<sub>2</sub><sup>+</sup> has the larger vibrational wavenumber, and why (stored
*ω*<sub>e</sub>; cite 15.3 for what *ω*<sub>e</sub> measures); the configuration and magnetism of C<sub>2</sub> and of B<sub>2</sub> in both
orderings, and which ordering B<sub>2</sub>'s triplet ground state selects. Challenges 1–3, for example: the cycle
for O<sub>2</sub><sup>+</sup> and N<sub>2</sub><sup>+</sup>, and the change in bond order against the change in *D*<sub>0</sub> and *R*<sub>e</sub> for
both (do the four numbers agree with the bond-order picture?); the ionization energies of N<sub>2</sub> to its three
ion states, the *R*<sub>e</sub> of each ion state (stored), and what each says about the orbital the electron left
(bonding, weakly antibonding); a rough correlation of *D*<sub>0</sub> with bond order across Table 1, and why
B<sub>2</sub> and F<sub>2</sub> fall off it. Each with a full worked solution whose numbers come from the compute script.
Vary contexts (the atmosphere and combustion for O<sub>2</sub>, interstellar and flame chemistry for C<sub>2</sub> only if
sourced, the laboratory). Avoid heteronuclear molecules (19.4), term symbols (Chapter 23) and Koopmans'
theorem by name (20.3).

**Interactives.** None in the text. In your note, name where one would go: an orbital diagram in which the
student adds electrons one at a time for B<sub>2</sub> to Ne<sub>2</sub> and toggles s–p mixing, with the bond order and the
unpaired electrons updating (Figure 1 and Table 1 are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does taking one electron from N<sub>2</sub> weaken its bond, while taking one from O<sub>2</sub>
  strengthens it, and why is O<sub>2</sub> magnetic when N<sub>2</sub> is not?
- **Answer:** The valence electrons of both molecules fill one set of σ and π molecular orbitals, bonding and
  antibonding, ordered slightly differently in the two because 2s and 2p mix more in nitrogen; N<sub>2</sub> loses a
  bonding electron and O<sub>2</sub> an antibonding one, O<sub>2</sub>'s last two electrons sit unpaired in two degenerate
  antibonding orbitals, and the photoelectron energies confirm the order.
- **Steps** (one per subsection):
  1. Orbitals along the axis and around it (σ, π, g and u).
  2. When 2s and 2p mix (the two orderings, Figure 1).
  3. Counting bonds from orbitals (bond order against *R*<sub>e</sub> and *D*<sub>0</sub>, Table 1).
  4. Two unpaired electrons in oxygen (paramagnetism, the misconception).
  5. Taking one electron away (the ions, Worked example).
  6. Measuring orbital energies with light (photoelectron evidence, Figure 2).
- **Entry: a puzzle.** Ionizing N<sub>2</sub> lengthens its bond and lowers its dissociation energy; ionizing O<sub>2</sub>
  shortens its bond and raises its dissociation energy (both from the script, stated as numbers in the first
  paragraph). A Lewis structure gives no reason; by the end of the first page the reader knows that one
  diagram will explain both the ions and the magnet of the chapter opening. The other Chapter 19 entries
  differ: 19.1 opens with a historical episode (1927), 19.2 with a striking number (one electron's bond),
  19.4 with the result itself.

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **3.1** (`sec-ch03-transitions`): Hess's law (term), `eq-ch03-trn-reverse`; your ion cycle is an
  application: cite in a clause.
- **3.2** (`sec-ch03-formation`): bond dissociation enthalpy (term) with H–H (`s32-b-HH`) and O=O
  (`s32-b-OO`) at 298.15 K; formation enthalpies of N, O, H atoms in Table 3.2 (`tab-ch03-frm-table`,
  298.15 K). Your *D*<sub>0</sub> values are the 0 K counterparts (19.1 explains the difference); do not repeat
  3.2's O=O number as yours.
- **11.2** (`sec-ch11-catalysis`): "the triple bond of nitrogen, one of the strongest bonds in chemistry";
  your Table 1 shows why (bond order 3, the largest *D*<sub>0</sub> of the period): you may cite 11.2 in a clause.
- **1.2** (`sec-ch01-speeds`): N<sub>2</sub> and O<sub>2</sub> as the gases of air (Table 1.1, `tab-ch01-ide-air`, is 1.1's);
  context only.
- **0.1** (`sec-ch00-units`): the photon relation `eq-ch00-uni-photon` for a Practice item that turns an
  energy into a wavelength.

Molecules and data already used elsewhere: O=O and N≡N only as 298.15 K bond enthalpies (3.2) and as
gases of air (Chapter 1); N<sub>2</sub>'s and O<sub>2</sub>'s force constants in 15.3 (Part III, parallel). Nothing on
molecular orbitals, magnetism or photoelectron spectra exists before Part III.
