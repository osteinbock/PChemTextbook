# Section packet: 21.3 Symmetry and selection rules

Chapters 21–22 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited. Part IV (Chapters 21–24) is being packeted and written in parallel, so no Part IV
section exists in `book/` yet. You work only in your sandbox `sandboxes/s213/` (called SB below), a
**short book** (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part IV only, and its
references into Chapters 0–20 print the right numbers as plain text, without links. Read Chapters 0–20
in `ROOT/book/src`. Every other Part IV section is a heading-only placeholder while it is written; cite
it only as `Section~\ref{sec-…}`. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part IV belongs to semester 2.

Several Part III titles changed on 2026-11-15 under the revised rule 4 (15.3 is now "The harmonic
oscillator", 20.1 "Hybrid and delocalized orbitals", 20.4 "Correlation and density functionals";
`work/book_map.md` still prints some older titles). Cite sections by label, never by title.

## 1. Assignment

- **Section:** 21.3 *Symmetry and selection rules*, Chapter 21 *Molecular symmetry*, the last of three
  sections. **It delivers the third part of the chapter's "Why it matters"** (which vibrations a spectrometer
  can see).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself; a writer who ends below it says why in the writer note. A fair split: 250 words on the
  lead and the methane entry; 650 on vanishing integrals with the Math note on direct products; 650 on water's
  orbitals from symmetry-adapted combinations with Figure 1; 600 on counting water's vibrations with Table 1;
  450 on infrared, Raman and electronic rules, closing the entry; 400 on the Worked example; 250 on the
  misconception; 200 on the In practice box.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 21.3 | Symmetry and selection rules | 4 | Integrals that vanish by symmetry; symmetry-adapted linear combinations (water's orbitals of Section 20.1, now derived rather than quoted); counting normal modes and assigning their symmetry species; which modes are infrared or Raman active (used in Section 22.5); selection rules for electronic transitions (used in Chapter 23) | Direct products of representations |

- **Section structure** (`outline/part4_sections.md`, draft 0.1), kept: Key idea "An integral over all of space
  vanishes unless the product in it contains the totally symmetric species, so symmetry alone decides which
  orbitals mix and which transitions a spectrum can show." Entry: a striking result (3*N* − 6 vibrations, many
  with no infrared band). Subsections in order: integrals that vanish; orbitals built to match the symmetry;
  counting vibrations by symmetry; which vibrations a spectrometer sees. **Changed here** (say so in your note if
  you keep the changes): (1) the structure says "odd functions recalled from Section 22.1's Math note"; 22.1 comes
  *after* this section, so recall the Math note of **15.3** (`sec-ch15-oscillator`, the integral of an odd function
  vanishes) and the parity rule of **17.3** instead; (2) the entry names a concrete molecule, methane (nine
  vibrations, two infrared bands), because water, ammonia and formaldehyde, the molecules the section can treat
  with its two tables, have no infrared-inactive vibration; (3) the Worked example is CH<sub>2</sub>O, because 21.2's
  Worked example reduces ammonia's N–H stretches; (4) the structure's misconception ("a symmetry-forbidden transition
  never shows up at all", answered with vibronic coupling) is replaced, because vibronic coupling and the Laporte rule
  are 23.1's (orchestrator note, 2026-11-15): you state in one sentence that forbidden bands still appear weakly, and
  the misconception box takes another real wrong idea (§10).
- **Title** (rule 4, revised 2026-11-15): standard names, kept. Avoid borrowed subsection headings such as
  "Vanishing integrals", "Applications to orbitals", "Selection rules" alone, "The symmetries of molecular
  vibrations", "Infrared activity", "Raman activity" alone (Atkins 10C and 11D, from memory, not a checked contents
  page) and "Using Symmetry to Determine Which Vibrational Modes Are Infrared Active" (Engel & Reid style). Headings
  that state the physics are better ("Integrals that vanish", "Orbitals built to match the symmetry", "Counting
  vibrations by symmetry", "Which vibrations a spectrometer sees").
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "whether a molecule has a dipole moment,
  whether it is chiral, and which of its vibrations a spectrometer can see are all decided by its symmetry before any
  energy is calculated." **You deliver the last part**: the species of *x*, *y*, *z* and of the quadratic functions
  decide which vibrations absorb and which scatter, with no energy calculated. Do not repeat the opener's sentence.

## 2. Neighbors

**Before this section (Chapter 21):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 21.1 | Symmetry operations and point groups | 4 | Symmetry elements and operations (identity, rotations, reflections, inversion, improper rotations); assigning a point group with a flow chart; examples from H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene and C<sub>60</sub>; polarity and chirality read from the point group | A group: a set closed under combination, with an identity and inverses |
| 21.2 | Representations and character tables | 4 | Operations represented by matrices acting on a basis; characters; irreducible representations and their labels (A, B, E, T); reading a character table (C<sub>2v</sub>, C<sub>3v</sub>); reducing a representation with the reduction formula; where the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> of Section 20.1 come from | Matrix multiplication; the trace of a matrix |

21.1 (`sec-ch21-pointgroups`) and 21.2 (`sec-ch21-characters`) are written at the same time and are placeholders in
SB. **You cannot cite their tables or equations by label**: cite the section, and reproduce what you need. In
particular, **you need the C<sub>2v</sub> character table**: print it again as your own compact table only if your
pages allow, or (preferred) give in the text the few characters you use and cite Section 21.2 for the table; the
reduction formula you use is 21.2's (cite the section, write it again in one display without a number if you need it
on the page). Their planned Key ideas (not final): 21.1, a molecule's symmetry is the set of operations that leave it
indistinguishable from itself, that set forms a group, and the group alone tells whether the molecule can be polar or
chiral; 21.2, each symmetry operation acts on orbitals or displacements as a matrix, and the traces of those matrices,
the characters, sort everything a molecule has into a few symmetry species listed in the character table.

**Who owns what in Chapter 21.** All three sections are written at the same time, each in its own sandbox. Cite the
others only by section label, never their equations, figures, tables, boxes or `\val` keys. The owners are the same in
all three packets.

| Topic | Owner |
| --- | --- |
| Symmetry element and symmetry operation (terms); identity *E*, rotation *C*<sub>*n*</sub> and principal axis, reflection *σ* (σ<sub>v</sub>, σ<sub>h</sub>, σ<sub>d</sub>), inversion *i*, improper rotation *S*<sub>*n*</sub>; doing two operations in a row; the C<sub>2v</sub> group table; group and order of a group (terms, Math note); point group (term); the flow chart and the Schoenflies names; H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub>; CO<sub>2</sub> and SO<sub>2</sub>; the polarity rule; chiral and enantiomer; the C<sub>2v</sub> axis convention | 21.1 |
| Representation, basis, matrix representative, character, class, irreducible representation, symmetry species (terms); Math notes on matrix multiplication and the trace; Mulliken labels A, B, E, T with subscripts 1, 2, g, u and primes; totally symmetric species (term); the C<sub>2v</sub> and C<sub>3v</sub> character tables with their *x*, *y*, *z*, rotation and quadratic columns; the reduction formula; oxygen's 2p orbitals in water as a<sub>1</sub> + b<sub>1</sub> + b<sub>2</sub>; NH<sub>3</sub>'s three N–H stretches as A<sub>1</sub> + E | 21.2 |
| **Integrals that vanish by symmetry; direct products (Math note); symmetry-adapted linear combination (term); water's orbitals from the hydrogen 1s combinations; normal mode (term, brief) and 3*N* − 6 stated; counting vibrations by symmetry (water 2A<sub>1</sub> + B<sub>2</sub>; CH<sub>2</sub>O in the Worked example); infrared and Raman activity rules; the symmetry rule for electronic transitions; methane's vibrations that no infrared band shows; Psi4's labels of water's modes** | **21.3** |

**Who owns what next door, in Chapters 22 and 23** (parallel; cite by label only):

| Topic | Owner |
| --- | --- |
| Transition dipole moment (term), why a transition needs it (an oscillating dipole), gross and specific selection rules (terms), the atomic Δ*l* = ±1 recalled, the Beer–Lambert law, populations, line widths | 22.1 (`sec-ch22-light`) |
| Raman scattering in detail: polarizability (term), Stokes and anti-Stokes lines, rotational and vibrational Raman spectra | 22.4 (`sec-ch22-bands`) |
| Normal modes in full: drawings, 3*N* − 5 for linear molecules and the Math note on degrees of freedom; CO<sub>2</sub>'s modes; the exclusion rule (term); group frequencies; greenhouse gases | 22.5 (`sec-ch22-normalmodes`) |
| Molecular term symbols, the spin and parity rules for electronic transitions applied, the Laporte rule named and applied to d–d bands, vibronic coupling explained, Franck–Condon, chromophores | 23.1 (`sec-ch23-transitions`) |

So in this section:

- **The transition integral.** Light drives a transition between two states only if the integral of
  *ψ*<sub>f</sub>\* *x* *ψ*<sub>i</sub> (or with *y* or *z*) over all space is not zero; state this as the condition,
  in one or two sentences, and leave its physics and its name to 22.1. This is **your one forward pointer**: "the
  reason, an oscillating dipole, is the subject of Section 22.1", which 22.1 delivers. Do not `\term` "transition
  dipole moment".
- **Raman activity.** State the rule (a vibration can appear in a Raman spectrum if its species is that of one of
  the quadratic functions *x*<sup>2</sup>, *xy*, …) with a one-clause reason in words (the scattering depends on how
  the light's field deforms the electron cloud, a response that transforms like a product of two coordinates); do
  not `\term` polarizability (22.4's) and do not point to 22.4.
- **Normal modes.** Say in two sentences what a normal mode is (all atoms moving in step at one frequency, each
  mode independent of the others, with water's three as 20.4 named them, symmetric stretch, bend, antisymmetric
  stretch) and that 3*N* coordinates minus three translations and three rotations leave 3*N* − 6; `\term{normal
  mode}` here, since the chapter prints it first. Leave 3*N* − 5, the degrees-of-freedom Math note and the drawings
  to 22.5, and do not draw the modes. CO<sub>2</sub> is 22.5's entry: do not use it.
- **Electronic transitions.** One paragraph: the same integral with orbitals or states of given species; the
  example of water (a b<sub>1</sub> → a<sub>1</sub> excitation allowed with the light's field along *x*; an
  a<sub>1</sub> ↔ a<sub>2</sub> excitation forbidden for any direction, because no coordinate has species
  A<sub>2</sub> in C<sub>2v</sub>); for molecules with a center of inversion, a transition joins g and u only
  (19.3's labels; 17.3's parity rule for atoms is the same rule), stated in general. Then **one sentence** that
  bands forbidden by symmetry still appear weakly, because the molecule is not frozen at its symmetric geometry.
  Do not name the Laporte rule, do not apply it to d–d bands and do not explain or `\term` vibronic coupling: all
  three are 23.1's (orchestrator note, agreed with the Chapter 23–24 packets, 2026-11-15). No term symbols, no spin
  rule, no pointer to Chapter 23.

**Chapter 21's shared examples, so that no calculation is done twice.** 21.1: CO<sub>2</sub>, SO<sub>2</sub>,
H<sub>2</sub>O, NH<sub>3</sub>, CH<sub>4</sub>, benzene, C<sub>60</sub> (point groups and polarity), its Worked example
(allene, dichloroethenes, a chiral molecule). 21.2: water's oxygen 2p orbitals reduced to a<sub>1</sub> + b<sub>1</sub> +
b<sub>2</sub>, a *C*<sub>3</sub> rotation on (*x*, *y*, *z*), NH<sub>3</sub>'s N–H stretches (A<sub>1</sub> + E).
**21.3: water's hydrogen 1s combinations and vibrations (text), CH<sub>2</sub>O's vibrations (Worked example),
methane's vibrations (entry), water's Psi4 labels (In practice).** Cite 21.2's result for oxygen's 2p orbitals in a
clause when you combine them with the hydrogen combinations; do not reduce them again.

**Chapter-wide rules for Chapter 21** (all three packets carry them):

- **Typography of symmetry (proposal, pending the part editor's decision; list it in your note in the form of
  `spec/notation.md` §9).** Symmetry operations and elements in italic, as quantity-like symbols, with upright
  descriptive subscripts: *E*, *C*<sub>2</sub>, *σ*<sub>v</sub>(*xz*), *σ*<sub>v</sub>′(*yz*), *σ*<sub>h</sub>,
  *σ*<sub>d</sub>, *i*, *S*<sub>4</sub> (LaTeX `E`, `C_2`, `\sigma_\mathrm{v}(xz)`, `\sigma_\mathrm{v}'(yz)`, `i`,
  `S_4`). Point groups with an italic letter and upright descriptive subscripts: `C_{2\mathrm{v}}`, `T_\mathrm{d}`.
  Symmetry species upright: `\mathrm{A}_1`, `\mathrm{B}_2`, `\mathrm{E}`, `\mathrm{T}_2`; lowercase upright for one
  orbital or one mode (`\mathrm{a}_1`, `1\mathrm{b}_1`), as 20.1 writes them. The alternative (operations upright too)
  is equally common; whichever the part editor chooses, the three sections apply it alike, so use exactly these forms
  and do not define macros of your own (ask in your note if you want one).
- **Collisions.** *E* is the identity (italic) and E a species (upright); **energy does not appear as *E* in Chapter
  21**, which matters here: the electronic paragraph speaks of "the energy of the excitation" in words. *i* italic is
  the inversion. *σ* is a mirror plane; 19.3's σ orbital labels (upright) may appear in the g/u sentence. *h* is the
  order of the group; **Planck's *h* does not appear** (no photon energies in this section). *χ* is the character.
  *N* is the number of atoms (3*N* − 6); no amount or population *N* here. *x*, *y*, *z* are coordinates;
  *x*<sub>e</sub> (anharmonicity, Chapter 22) does not appear.
- **Axis convention for C<sub>2v</sub>** (21.1 states it): *z* along the *C*<sub>2</sub> axis, the molecule in the
  *yz* plane, *x* perpendicular to the plane. With it the hydrogen 1s combinations are a<sub>1</sub> and b<sub>2</sub>,
  water's out-of-plane 2p orbital is b<sub>1</sub> (20.1's HOMO), and the antisymmetric stretch is B<sub>2</sub>, as Psi4
  printed it (`book/compute/ch20/ch20_04_psi4.json`, `irreps_as_printed`: A1, A1, B2, in order of rising wavenumber).
- **Numbers.** Characters, reduction coefficients, mode counts and 3*N* − 6 for each molecule are results: the script
  computes them and they reach the text through `\val`; numerals that belong to a symbol (*C*<sub>2</sub>,
  A<sub>1</sub>, 3*N* − 6 as a formula) stay literal. Measured wavenumbers come from the registry; computed ones from
  20.4's Psi4 JSON, read by your script. Wavenumbers in cm⁻¹, four-digit numbers ungrouped (3657, not 3,657).
- **Character tables are mathematics**: your script generates the characters it uses from the operation matrices (as
  21.2's does) and checks them; it never types a table.

**Overlap with Part III (cite by label; never teach again).**

- **15.3** (`sec-ch15-oscillator`): the Math note on even and odd functions (the integral of an odd function over a
  symmetric range vanishes), ⟨*x*⟩ = 0, and *ψ*<sub>0</sub>*ψ*<sub>1</sub> odd; this is the one-dimensional case of
  your rule. Cite it in a clause; your Math note is on direct products, not on odd functions.
- **17.3** (`sec-ch17-spin`): parity (term), the selection rule Δ*l* = ±1 (term "selection rule"); your g ↔ u rule is
  its molecular counterpart. Cite, do not re-derive.
- **14.3** (`sec-ch14-operators`): orthogonal (term), `eq-ch14-ope-orth`, Figure 14.5 (`fig-ch14-ope-orth`, positive and
  negative areas that cancel): the picture behind a vanishing integral.
- **19.2** (`sec-ch19-lcao`): the LCAO, overlap integral *S* (`eq-ch19-lca-s`), bonding and antibonding combinations;
  **20.1** (`sec-ch20-hybrids`): water's four valence orbitals and their shapes (Table 20.1, `tab-ch20-hyb-pes`), the sum
  and difference of two orbitals (`eq-ch20-hyb-basis`, *φ*<sub>±</sub> = (*ψ*<sub>1</sub> ± *ψ*<sub>2</sub>)/√2). Your
  symmetry-adapted combinations of the two hydrogen 1s orbitals are 20.1's sum and difference, now with a species each;
  cite 20.1 and show only what is new: that only orbitals of the same species can combine, which **derives** 20.1's
  statement that the out-of-plane 1b<sub>1</sub> stays on oxygen.
- **19.3** (`sec-ch19-diatomics`): g and u, σ<sub>g</sub> and π<sub>u</sub> labels; the g ↔ u rule.
- **20.4** (`sec-ch20-correlation`): water's three harmonic frequencies, numbered *ν̃*<sub>1</sub> (symmetric stretch),
  *ν̃*<sub>2</sub> (bend), *ν̃*<sub>3</sub> (antisymmetric stretch), Table 20.6 (`tab-ch20-cor-freq`), the Psi4 run and its
  output checks (Table 20.7, `tab-ch20-cor-run`). Your In practice reads the species printed in that run; do not
  reprint Table 20.6 or discuss scale factors.

**After this section (forward links).** One pointer only, to 22.1, as above. Do not point to 22.4, 22.5 or Chapter 23
(say what holds, without promising where it is used).

## 3. Prerequisites the reader brings

From 21.1 and 21.2 (parallel): operations, point groups, characters, species, the C<sub>2v</sub> and C<sub>3v</sub>
tables, the reduction formula, the axis convention. Part III: odd and even functions and their integrals (15.3),
orthogonality (14.3), the LCAO and orbital combinations (19.2, 20.1), parity and Δ*l* = ±1 (17.3), g and u (19.3),
water's orbitals (20.1) and its three harmonic frequencies (20.4). General chemistry: infrared spectra as a list of bands.

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ* (§5); *ν̃* in cm⁻¹ (§6), with mode numbers *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> as 20.4 writes
them; dτ for integration over all space as 18.1 and 19.2 write it.

**Not in notation.md; use these forms and list them in your note** (Chapter 21 proposals, pending): the symmetry
typography of §2; *χ*(*R*), Γ with a subscript (Γ<sub>3*N*</sub>, Γ<sub>vib</sub>, Γ<sub>H1s</sub>), *h*, the reduction
formula as 21.2 writes it; the **direct product** written Γ<sub>1</sub> × Γ<sub>2</sub> (or with ⊗; prefer ×, as the
character tables of most chemists do), with characters multiplied operation by operation; symmetry-adapted
combinations as *φ*<sub>a<sub>1</sub></sub> = (1s<sub>A</sub> + 1s<sub>B</sub>)/√2 and *φ*<sub>b<sub>2</sub></sub> =
(1s<sub>A</sub> − 1s<sub>B</sub>)/√2 (20.1's normalization, overlap neglected and said so, or with 19.2's (2 ± 2*S*)
if you keep the overlap). Number the vanishing-integral rule `eq-ch21-sel-rule` if it is a display.

**Collisions:** as in §2. *S* (overlap, 19.2) and *S*<sub>4</sub> (improper rotation) could meet if you keep the
overlap in the normalization: then write the normalization with 20.1's √2 and say that overlap is neglected, or write
"the overlap integral" in words.

**Terms** (`\term` once each): direct product, symmetry-adapted linear combination (SALC, the abbreviation given once),
normal mode, infrared active, Raman active (or "infrared activity", "Raman activity"), forbidden (as in "a forbidden
transition", optional). Do not `\term` vibronic coupling or the Laporte rule (23.1), selection rule, parity
(17.3), orthogonal (14.3), transition dipole moment (22.1), polarizability (22.4), exclusion rule (22.5), harmonic
frequency (20.4), totally symmetric species, character table (21.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 21–22 values are being added now by a registry agent: read **in full** `work/ch21/registry_values.md` (it
covers Chapters 21 and 22) and its numbers check `work/ch21/flags_registry.json` before you finalize any number; decide in
your script how to handle any finding that touches you and say so in your note. Earlier registries: `work/ch13`,
`work/ch15`, `work/ch17`, `work/ch19` (Chapter 20's water data are in `work/ch19`).

**What this section needs** (keys from the note; do not copy values from anywhere else):

- **Water's measured fundamentals** (`species.H2O.vibrational_frequencies_cccbdb`, 20.4's key) for Table 1, and the
  computed harmonic wavenumbers and species of 20.4's Psi4 run, read from `book/compute/ch20/ch20_04_psi4.json`
  (`harmonic_frequencies_cm-1`, `irreps_as_printed`; copy the JSON into `SB/compute/ch20/` if the sandbox lacks it, and
  read it in your script, never by hand). The In practice compares the printed species with yours.
- **Methane's fundamentals** (CCCBDB or NIST, with their species, to be added by the registry agent) for the entry: which
  are infrared active. If the note stores none, state the counts only (nine vibrations from 3*N* − 6, four distinct
  frequencies, two of them infrared active: all from symmetry, computed by the script) and say "two infrared bands" only
  if a measured source confirms it; then propose the entry in your note.
- **Formaldehyde's fundamentals** (CCCBDB, to be added) for the Worked example's last line (which bands a spectrum shows,
  with measured wavenumbers); the counting itself needs no data. Its geometry only if you draw it.
- **No energies** are needed for the orbital subsection; Figure 1 is qualitative. If you want to say that the
  hydrogen combination of species b<sub>2</sub> meets oxygen's p<sub>*y*</sub> to make 20.1's 1b<sub>2</sub>, cite 20.1's
  Table 20.1 instead of reprinting its energies.

Character tables and the T<sub>d</sub> characters for methane (if you use them) are generated by your script from operation
matrices, never from the registry. Every number reaches the text through `\val{s213-…}` from `compute/ch21/ch21_03.py`. In
matplotlib labels write symbols as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

From the outline: **direct products of representations** (`mathnote`, one to four sentences, where the rule first needs
the species of a product): the character of a product of two functions under each operation is the product of their
characters, because each operation multiplies each factor by its character in a one-dimensional species; in C<sub>2v</sub>
every product of two species is a single species (b<sub>1</sub> × b<sub>2</sub> = a<sub>2</sub>, any species times itself =
a<sub>1</sub>), and with a degenerate species the product is reduced like any representation (21.2's formula). The odd-function
integral is 15.3's Math note: cite it, do not repeat it as a Math note (Chapter 21's first use of the idea is a citation, and
the direct product is the new technique).

## 7. References to imitate for form, not content

`book/src/ch20_01.tex` (Table 20.1, labels with a text column; Figure 20.2, a TikZ schematic fed by the script's values
file), `book/src/ch15_03.tex` (the Math note on odd and even functions and the parity argument that follows it),
`book/src/ch20_04.tex` (Table 20.6 of wavenumbers; the Psi4 output read in an enumerated list), their practice and solution
files, and `book/compute/ch20/ch20_01.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong),
not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch21_03.tex` | replace the placeholder; starts `\section{Symmetry and selection rules}\label{sec-ch21-selection}` (numbers as 21.3) |
| `SB/src/ch21_03_practice.tex` | `\practicegroup{sec-ch21-selection}`, then `\practiceitem{prc-ch21-sel-…}{…}` and `\challengeitem{chl-ch21-sel-…}{…}` |
| `SB/src/ch21_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch21/ch21_03.py` | every number; writes `SB/compute/out/ch21_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch21_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch21/21-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P21.n and C21.n); the record of the macros, file
names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). Each solution ends with a one-line
`\answer{…}` (`spec/formatting.md` §10, 2026-11-15); the macro is not yet defined in the style files, so write that line as
"Answer: …" and the orchestrator converts it.

Labels, hyphens only, free part starting with `sel-`: `eq-ch21-sel-…`, `fig-ch21-sel-…`, `tab-ch21-sel-…`, `ex-ch21-sel-…`,
`der-ch21-sel-…`, `prc-ch21-sel-…`, `chl-ch21-sel-…`. `\val` keys start with `s213-`. Label the figure `fig-ch21-sel-salc`, the
table `tab-ch21-sel-water`, the Worked example `ex-ch21-sel-ch2o`. Do not edit the chapter file `SB/src/ch21.tex`, the opener
stub, the placeholders, Chapters 0–20, the style files or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`),
`lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings (the In practice quotes at most
one line of Psi4 output in running text with `\texttt`, as 20.4 does).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit, headless:
copy `tools/axe/axe.min.js` into `SB/html/`, copy `tools/axe/audit_all.js` to `SB/axe_audit.js` and set its `FILTER` line there
(never edit the shared file; other writers audit at the same time) to `/^(Ch21\.S3|Ch21|Ch21\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
then run from ROOT
`node tools/axe/headless_axe.mjs http://localhost:8770/sandboxes/s213/html/index.html sandboxes/s213/axe_audit.js sandboxes/s213/axe_result.json`
and read the result; remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s213/book_print.pdf --pages a-b` from ROOT with your section's printed pages and fix any
column that ends more than 10 percent of the text height short because of your content. Run `python -I tools/si_comma_check.py
sandboxes/s213` and `python -X utf8 -I tools/prose_stats.py sandboxes/s213/src/ch21_03.tex` and meet `spec/voice_textbook.md` §6.
Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the species labels, the direct
products (b<sub>1</sub> × b<sub>2</sub> = a<sub>2</sub>) and Γ<sub>3*N*</sub> sensibly; a long reduction such as
Γ<sub>3*N*</sub> = 3A<sub>1</sub> + A<sub>2</sub> + 2B<sub>1</sub> + 3B<sub>2</sub> in running text must break at 320 px (separate math
pieces at the plus signs). If you print characters in a table, follow 21.2's typesetting (§9 of its packet, repeated here: header
row with the group and the operations, italic operations, upright species, characters in math so −1 has a true minus, at most seven
columns). Table 1 needs a marked header row, at most six columns and quantity-calculus headings (*ν̃*/cm⁻¹). **Figure 1 is a
schematic** (TikZ, built with the pipeline in `spec/figures_and_accessibility.md` §1): every schematic gets a human editor's review;
keep it clean, test it at column width, and give it a long description that names each combination, its species and the oxygen
orbital it meets or does not meet. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; a Worked example is required (the counting of vibrations is a
quantitative procedure). Likely, in this order:

- **Lead, as text.** After the entry (§11): an integral over a whole molecule is zero unless its integrand, taken as a product of
  species, contains the totally symmetric one; that single rule decides which orbitals can combine, how a molecule's vibrations
  divide into species, and which of them absorb infrared light or scatter it.
- **Integrals that vanish, as text with the Math note.** From 15.3's odd function (one dimension, cite) to the general rule: an
  integral over all space is unchanged by every symmetry operation, so if the integrand changes sign under any of them, the integral
  is zero; in species language, the integrand must contain the totally symmetric species (`eq-ch21-sel-rule` if displayed). Direct
  product (Math note). First example: the overlap of oxygen's out-of-plane 2p (b<sub>1</sub>, from 21.2) with either hydrogen
  combination (a<sub>1</sub> or b<sub>2</sub>) is zero by symmetry, so 20.1's 1b<sub>1</sub> stays on oxygen: **derived, not quoted**.
- **Orbitals built to match the symmetry, as text with Figure 1.** The two hydrogen 1s orbitals of water are not a species each, but
  their sum and difference are: a<sub>1</sub> and b<sub>2</sub> (characters from the script; cite 21.2 for the reduction, which gives
  A<sub>1</sub> + B<sub>2</sub>). Symmetry-adapted linear combination (`\term`). Each combines only with oxygen orbitals of its own
  species: the a<sub>1</sub> combination with 2s and 2p<sub>*z*</sub> (giving 20.1's 2a<sub>1</sub> and 3a<sub>1</sub>, and an
  antibonding partner), the b<sub>2</sub> combination with 2p<sub>*y*</sub> (1b<sub>2</sub>), and 2p<sub>*x*</sub> with neither
  (1b<sub>1</sub>). This is 20.1's Table 20.1 explained; the energies stay 20.1's. One sentence: the method builds combinations by
  inspection here; projection operators are left out of this book (outline decision 6).
- **Counting vibrations by symmetry, as text with Table 1.** Normal mode (`\term`, two sentences, §2) and 3*N* − 6 (stated). The 3*N*
  displacement arrows of water as a basis: an atom that an operation moves contributes nothing; an atom left in place contributes
  the character of (*x*, *y*, *z*) for that operation (+3 for *E*, −1 for *C*<sub>2</sub>, +1 for a plane), so
  Γ<sub>3*N*</sub> follows from counting unmoved atoms (script). Reduce (21.2's formula), subtract the species of the translations
  (*x*, *y*, *z*) and the rotations (*R*<sub>*x*</sub>, *R*<sub>*y*</sub>, *R*<sub>*z*</sub>): Γ<sub>vib</sub> = 2A<sub>1</sub> +
  B<sub>2</sub> (script). Table 1 (`tab-ch21-sel-water`): mode (20.4's numbering and names), species, infrared active, Raman active,
  measured fundamental (registry).
- **Which vibrations a spectrometer sees, as text.** Infrared: the transition integral with *x*, *y* or *z* (22.1 pointer) is nonzero
  only for a mode of the species of *x*, *y* or *z*; all three of water's are (A<sub>1</sub>: *z*; B<sub>2</sub>: *y*). Raman: the
  species of a quadratic function (rule and one-clause reason, §2). Then the entry closed: in T<sub>d</sub> the three coordinates
  belong together to one species, T<sub>2</sub>, and methane's nine vibrations divide into A<sub>1</sub> + E + 2T<sub>2</sub> (script,
  from generated T<sub>d</sub> characters), so only the two T<sub>2</sub> sets absorb, while all four kinds can scatter Raman light.
  Give these as a sentence or two with the result; the T<sub>d</sub> reduction itself goes to a Challenge, where the T<sub>d</sub>
  characters are printed (a third character table in the text would overload four pages). Then electronic transitions (one
  paragraph, §2).
- a **Worked example** (`ex-ch21-sel-ch2o`): "How many vibrations does formaldehyde have, of which species, and which can absorb
  infrared light?" Method: 3*N* − 6; Γ<sub>3*N*</sub> from unmoved atoms (C and O lie on the *C*<sub>2</sub> axis; all four atoms lie in
  the molecular plane *yz*); reduction; subtract translations and rotations; read activity from the species of *x*, *y*, *z*. Answer:
  six vibrations, 3A<sub>1</sub> + B<sub>1</sub> + 2B<sub>2</sub> (script), all infrared and Raman active; the measured fundamentals
  (registry) give six bands. What the student would ask: why the out-of-plane wag is the single B<sub>1</sub> (the only motion
  that moves atoms along *x*). Your turn: ammonia's vibrations, 2A<sub>1</sub> + 2E (script; four distinct frequencies, six
  vibrations), all infrared active; answer in brackets. Cite 21.2 for the C<sub>3v</sub> table.
- a **Common misconception** worded as the wrong idea: "A common reading of an infrared-inactive vibration is that the molecule
  does not vibrate that way at all." Reply: the motion exists in every molecule, holds its zero-point energy (15.3) and takes up
  energy on heating like any other mode; it only fails to change the dipole, so light cannot drive it directly, and it shows in the
  Raman spectrum instead (methane's A<sub>1</sub> stretch from the entry, its measured Raman wavenumber if the registry note stores
  it). "Not X but rather Y" if it reads naturally. The chapter varies its openers: 21.1 "It is tempting to think …", 21.2 "Some
  students read …". (Replaces the structure's "a symmetry-forbidden transition never shows up", whose answer, vibronic coupling, is
  23.1's; the one sentence that forbidden bands still appear weakly goes in the electronic paragraph, §2.)
- an **In practice** (`\begin{practice}{Symmetry labels in a calculation}` or a better title): the Psi4 run of Section 20.4 prints a
  species beside each of water's harmonic frequencies, A1, A1 and B2 in order of rising wavenumber (from the JSON, through your script;
  the labels are text, the wavenumbers `\val`), which agree with Table 1 because Psi4 placed the molecule in the *yz* plane as this book
  does; a program that places it in the *xz* plane prints B1 for the same vibration. Two or three sentences on why programs use
  symmetry (they compute the species of each orbital and each mode at no cost and use it to skip integrals that vanish). Under 150
  words; it carries numbers, so it is an In practice and not a misconception.

Box count: Worked example, Common misconception, In practice (three; never two of a type adjacent).

Figures and table:

1. **Water's hydrogen 1s combinations and the oxygen orbitals they meet** (`fig-ch21-sel-salc`, TikZ schematic): the in-phase
   (a<sub>1</sub>) and out-of-phase (b<sub>2</sub>) combinations of the two 1s orbitals, each beside the oxygen orbitals of the same
   species (2s and 2p<sub>*z*</sub> for a<sub>1</sub>, 2p<sub>*y*</sub> for b<sub>2</sub>), and 2p<sub>*x*</sub> (b<sub>1</sub>) shown
   with no partner. Phases by shading and printed signs, never by color alone. Message: only orbitals of the same species combine, so
   the out-of-plane p orbital stays a lone pair on oxygen. Long description: each combination, its species, and its partner or the
   absence of one.
2. **Table 1** (`tab-ch21-sel-water`), finding first: "All three of water's vibrations can absorb infrared light and all three can
   scatter Raman light, because each has the species of a coordinate and of a quadratic function." Columns: mode, species, infrared,
   Raman, measured fundamental *ν̃*/cm⁻¹ (registry); optionally Psi4's harmonic value is not repeated here (20.4's Table 20.6 has it).

Practice items 4–8, practicing the section's ideas inside chemical questions, for example: whether the overlap of an oxygen
2p<sub>*x*</sub> and a 2p<sub>*y*</sub> orbital in water vanishes, by direct product; the hydrogen 1s combinations of ammonia (A<sub>1</sub> +
E) and which nitrogen orbitals each can meet (cite 21.2's result for the 2p orbitals); the vibrations of SO<sub>2</sub> (an air pollutant,
C<sub>2v</sub>: 2A<sub>1</sub> + B<sub>2</sub>, all infrared active; its measured fundamentals if stored) compared with water's; a (Math skill)
item on the C<sub>2v</sub> direct products; which of four excitations in water (b<sub>1</sub> → a<sub>1</sub>, a<sub>1</sub> → a<sub>2</sub>,
b<sub>2</sub> → a<sub>1</sub>, b<sub>1</sub> → b<sub>2</sub>) are allowed, and along which axis the light's field must point; the number of
vibrations of benzene (30, script) and whether every one can be infrared active given that benzene has a center of inversion (say only
what the g/u rule implies: a g vibration cannot absorb). Challenges 1–3, for example: methane's vibrations in T<sub>d</sub> from a given
T<sub>d</sub> character table (printed in the challenge, generated by your script): Γ<sub>3*N*</sub>, the reduction to A<sub>1</sub> + E +
2T<sub>2</sub>, and the infrared and Raman activity, which closes the entry; the vibrations of the chloroform molecule CHCl<sub>3</sub>
(C<sub>3v</sub>) and their activity; a symmetry argument for why an a<sub>2</sub> vibration of a C<sub>2v</sub> molecule (for example
in CH<sub>2</sub>Cl<sub>2</sub>) shows in the Raman spectrum but not in the infrared. Each with a full worked solution whose numbers come
from the compute script. Vary contexts (atmosphere: SO<sub>2</sub>, methane as a greenhouse gas without using 22.5's greenhouse
treatment; solvents; the laboratory). Avoid CO<sub>2</sub> (22.5), the transition dipole by name (22.1), polarizability (22.4) and term
symbols (Chapter 23).

**Interactives.** None in the text. In your note, name where one would go: a viewer of water's or formaldehyde's displacement arrows in
which the student applies each operation, counts unmoved atoms, and watches Γ<sub>3*N*</sub> and its reduction fill in, with the infrared
and Raman columns lighting up (Table 1 and the Worked example are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long qualifications after
it rather than between subject and verb or verb and object; short fronted phrases and varied sentence shapes are welcome. Do not
overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Methane has nine vibrations, yet its infrared spectrum shows only two fundamental bands; why can symmetry alone say
  which motions light can drive?
- **Answer:** An integral over all space vanishes unless its integrand contains the totally symmetric species; the same rule that keeps
  water's out-of-plane 2p orbital from mixing with the hydrogen orbitals sorts the vibrations into species, and only the species of
  *x*, *y* or *z* can absorb, while the species of the quadratic functions can scatter.
- **Steps** (one per subsection):
  1. Integrals that vanish (15.3's odd functions to the general rule; direct products).
  2. Orbitals built to match the symmetry (water's hydrogen combinations; Figure 1).
  3. Counting vibrations by symmetry (Γ<sub>3*N*</sub> of water; Table 1; the Worked example).
  4. Which vibrations a spectrometer sees (infrared, Raman, electronic; methane closed; the misconception; In practice).
- **Entry: a striking count.** Methane's nine vibrations (3*N* − 6, script) and the two infrared bands a spectrometer records (registry,
  if sourced). By the end of the first page the reader knows that one line of a character table explains the difference, and that the
  same rule decides which orbitals combine. The other Chapter 21 entries differ: 21.1 opens with a puzzle (CO<sub>2</sub> and
  SO<sub>2</sub>), 21.2 with the result itself (20.1's labels as rows of a table).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **15.3** (`sec-ch15-oscillator`): the Math note on even and odd functions; the parity of *ψ*<sub>*v*</sub>, ⟨*x*⟩ = 0, the orthogonality
  of *ψ*<sub>0</sub> and *ψ*<sub>1</sub>; Figure 15.6 (`fig-ch15-osc-levels`).
- **14.3** (`sec-ch14-operators`): orthogonal (term), `eq-ch14-ope-orth`, Figure 14.5 (`fig-ch14-ope-orth`).
- **17.3** (`sec-ch17-spin`): parity, selection rule (terms), Δ*l* = ±1, the sodium lines; **18.4** (`sec-ch18-terms`): the atomic
  selection rules Δ*S* = 0 and Δ*L* = 0, ±1 (context only; spin rules are Chapter 23's).
- **19.2** (`sec-ch19-lcao`): LCAO, overlap integral (terms), `eq-ch19-lca-s`, `eq-ch19-lca-psi`; **20.1** (`sec-ch20-hybrids`): delocalized
  orbitals, Table 20.1 (`tab-ch20-hyb-pes`), Figure 20.1 (`fig-ch20-hyb-levels`), `eq-ch20-hyb-basis`, Example 20.1 (`ex-ch20-hyb-water`,
  s character of water's hybrids: do not reuse).
- **19.3** (`sec-ch19-diatomics`): g and u, σ<sub>g</sub>, π<sub>u</sub>.
- **20.4** (`sec-ch20-correlation`): harmonic frequency, scale factor (terms), Table 20.6 (`tab-ch20-cor-freq`), Table 20.7
  (`tab-ch20-cor-run`), the Psi4 run; water's modes numbered *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub>.
- **16.1** (`sec-ch16-ring`): benzene's ultraviolet bands (Table 16.1, `tab-ch16-rin-bands`); context only.

Molecules and data already used elsewhere: water's orbitals (20.1, 20.3), its harmonic and fundamental wavenumbers (20.4), methane's
bond angle (19.1). Nothing on vanishing integrals by symmetry, symmetry-adapted combinations, vibrational species or infrared and Raman
activity exists before Chapter 21; do not reprint 20.4's frequency comparison.
