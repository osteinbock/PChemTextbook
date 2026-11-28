# Section packet: 20.1 Two views of the same bonds: hybrids and delocalized orbitals

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s201/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section opens Chapter 20, the last chapter of Part III.

## 1. Assignment

- **Section:** 20.1 *Two views of the same bonds: hybrids and delocalized orbitals*, Chapter 20 *Larger
  molecules and electronic-structure calculations*, the first of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the puzzle; 600 on water's photoelectron energies
  and its four valence orbitals, with Figure 1; 600 on the change of basis (Math note) and why the total
  is the same; 450 on hybrids of any s share from a bond angle; 350 on the Worked example; 300 on the
  misconception; 600 on the Walsh diagram (Figure 2) with H<sub>2</sub>O against H<sub>2</sub>S.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 20.1 | Two views of the same bonds: hybrids and delocalized orbitals | 4 | Hybrid (localized) and delocalized molecular orbitals as two views of one wavefunction; the molecular orbitals of H<sub>2</sub>O and its photoelectron spectrum; bond angles from orbital energies (a Walsh diagram for AH<sub>2</sub>, qualitatively) | A linear combination as a change of basis, in words |

  The title was renamed by the title check (draft 0.1 was "Localized and delocalized orbitals in polyatomic
  molecules", close to Engel & Reid "How Different Are Localized and Delocalized Bonding Models?"). Avoid
  these subsection headings (from memory, not from a checked contents page; the style checker checks): "How
  Different Are Localized and Delocalized Bonding Models?", "Constructing Hybrid Orbitals for Nonequivalent
  Ligands", "Predicting Molecular Structure Using Qualitative Molecular Orbital Theory" (Engel & Reid);
  "Different Hybrid Orbitals Are Used for the Bonding Electrons and the Lone Pair Electrons in Water", "Why is
  BeH2 Linear and H2O Bent?", "Photoelectron Spectroscopy Can Be Used to Study Molecular Orbitals"
  (McQuarrie & Simon 10); "Polyatomic molecules", "Hybridization" (Atkins 9A, 9E). Headings that state the
  physics are better ("Four energies for eight electrons", "Same electrons, different orbitals", "Hybrids
  of any proportion", "Bending changes the orbital energies").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit it):
  "a laptop now predicts the structure and vibrational frequencies of a medium-sized molecule in minutes;
  knowing what the calculation assumes decides whether to trust its numbers." 20.4 delivers the
  calculations. **No modern timing is stored** (the registry's timings are from an old workstation), so no
  section may print "minutes on a laptop" as a number; the orchestrator owns the opener. Your section is the
  bridge: the orbitals that calculations produce are delocalized, while chemists draw localized bonds, and
  both are right.

## 2. Neighbors

**After this section (Chapter 20):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 20.2 | π electrons: delocalization and aromaticity | 4 | The Hückel approximations; secular determinants for ethene, butadiene and benzene; delocalization energy; aromaticity and the 4*n* + 2 rule; the HOMO–LUMO gap and the colors of polyenes, compared with the box model of Section 15.1 | Matrices and their eigenvalues; finding eigenvalues numerically (static code and a figure, a candidate for the interactives pass) |
| 20.3 | Mean-field orbitals and the choice of basis | 4 | The Hartree–Fock idea: each electron in the average field of the others; iterating to self-consistency; Slater and Gaussian basis functions; minimal, split-valence and polarized basis sets; Koopmans' theorem and ionization energies; what Hartree–Fock misses | Iterating to a fixed point; convergence |
| 20.4 | Beyond the mean field: correlation, density functionals and predictions | 5 | Correlation energy; MP2, coupled cluster; density functional theory in words; geometry optimization, vibrational frequencies and reaction energies; accuracy against cost; a worked calculation (static code); a free AI chat assistant as an optional helper | Power-law scaling of cost with molecular size on a log–log plot |

**Before:** Chapter 19 (all four sections written in parallel, placeholders in SB). You build on 19.1
(`sec-ch19-pairbond`: sp, sp², sp³ hybrids and their ideal angles; measured angles of CH<sub>4</sub>, NH<sub>3</sub>, H<sub>2</sub>O;
the misconception "methane is tetrahedral because its carbon is sp³ hybridized", answered by "hybrids
describe the geometry, they do not cause it"), 19.2 (`sec-ch19-lcao`: the LCAO), 19.3
(`sec-ch19-diatomics`: σ and π orbitals, photoelectron spectroscopy and the HOMO, both terms), 19.4
(`sec-ch19-polar`: unequal sharing). Their planned Key ideas (not final): 19.1, two electrons with paired
spins between two nuclei lower the energy along a potential-energy curve, and hybrids of s and p account for
bond angles; 19.3, the valence electrons of the second-period diatomics fill one set of σ and π orbitals,
whose filling sets bond order and magnetism, and photoelectron spectra show their energies.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its
own sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or
`\val` keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation; the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>; the electron-pair picture of H<sub>2</sub>; σ and π bonds; **sp, sp², sp³ hybrids and ideal angles**; CH<sub>4</sub>, C<sub>2</sub>H<sub>4</sub>, C<sub>2</sub>H<sub>2</sub>, NH<sub>3</sub>, H<sub>2</sub>O geometries (angles below tetrahedral "because of lone pairs", hedged, no number) | 19.1 |
| LCAO; *S*, *α*, *β*; the 2 × 2 secular equations; *E*<sub>±</sub>; H<sub>2</sub><sup>+</sup>; *E*<sub>h</sub> for Chapter 19 | 19.2 |
| σ and π orbitals of homonuclear diatomics; g and u; s–p mixing; bond order; paramagnetism; photoelectron spectroscopy (term), ionization energies as a map of orbital energies (in words); HOMO (term) | 19.3 |
| Heteronuclear diatomics; electronegativity; dipole moments; the ionic limit | 19.4 |
| **Localized and delocalized orbitals as two descriptions of one wavefunction (change of basis); water's four valence ionization energies (measured) and the character of its four valence orbitals; hybrid s character from a measured bond angle, for non-integer hybrids (H<sub>2</sub>O, H<sub>2</sub>S, NH<sub>3</sub>); a qualitative Walsh diagram (term) for AH<sub>2</sub>, H<sub>2</sub>O against H<sub>2</sub>S** | **20.1** |
| Hückel approximations; matrices, eigenvalues, eigenvectors (taught); ethene, butadiene, benzene, cyclobutadiene; delocalization energy; aromaticity; LUMO, HOMO–LUMO gap; polyene colors | 20.2 |
| Hartree–Fock method, self-consistent field; orbital energies *ε*<sub>*i*</sub>; iteration (helium); Slater and Gaussian basis functions; basis sets; **water's computed Hartree–Fock orbital energies against its photoelectron spectrum, and Koopmans' theorem (term)**; what Hartree–Fock misses | 20.3 |
| Correlation energy; MP2, CCSD, CCSD(T); density functional theory; water's computed geometries and frequencies; cost against accuracy; the worked calculation; the optional AI chat assistant | 20.4 |

So in this section: water's **measured** photoelectron energies (Pohl et al.) are yours; its **computed**
Hartree–Fock orbital energies and their comparison with the measured ones are 20.3's (do not print them;
20.3 cites your table of measured values). Without a computed orbital energy you can still draw the orbital
diagram from the measured ionization energies, which 19.3 has established as a map of orbital energies
(cite). The symmetry labels of water's orbitals (1b<sub>1</sub>, 3a<sub>1</sub>, 1b<sub>2</sub>, 2a<sub>1</sub>) are names here, from
the molecule's symmetry; group theory comes in Chapter 21, whose Section 21.3 revisits your water orbitals.
Do not point to Chapter 21 (the pointer rule allows only the next few sections). Describe each orbital by its
shape and role first, and give its label as a name.

**Chapter 20's shared examples, so that no calculation is done twice.** **20.1: water's measured
valence ionization energies and orbitals, the angles of H<sub>2</sub>O, H<sub>2</sub>S and NH<sub>3</sub> as hybrid s shares, the
Walsh diagram.** 20.2: ethene, butadiene, benzene, cyclobutadiene, polyenes and β-carotene. 20.3: helium
(the script's own Hartree–Fock), water's Hartree–Fock energies and orbital energies across bases. 20.4:
water's correlated energies, geometries and frequencies, methanol's timings.

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Bond lengths in pm (Chapter 0 prints the ethane bond in pm; the registry stores Å, so
  multiply by 100 in the script). Energies of orbitals and ionization in eV, with kJ mol⁻¹ beside them where
  a Part I quantity is compared (1 eV per molecule corresponds to *eN*<sub>A</sub>, about 96.485 kJ mol⁻¹,
  computed from `constants.e` and `constants.N_A`). Computed total energies in *E*<sub>h</sub> (20.3 defines it
  for Chapter 20 if you do not use it; you should not need it). Angles in degrees (`\si{\degree}`).
- **Measured, computed by our script, or computed in a benchmark database:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below, so that the Chapter 20 writers agree.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.3** (`sec-ch18-pauli`): the Slater determinant (two electrons) and antisymmetry. Your claim that
  mixing the occupied orbitals among themselves leaves the many-electron wavefunction unchanged is a
  property of determinants; state it for the total electron density, which you can show in two lines (§6),
  and cite 18.3 for the determinant in a clause. Do not prove the determinant property.
- **17.2** (`sec-ch17-orbitals`): real p orbitals as combinations of complex ones; that is a change of
  basis too, and you may cite it as the first example the student met ("as the real p orbitals of
  Section 17.2 are combinations of the complex ones").
- **14.3** (`sec-ch14-operators`): orthogonal functions (the integral of a product vanishes); your change
  of basis keeps orbitals orthogonal and normalized; cite for orthogonality.
- **14.4** (`sec-ch14-uncertainty`): vectors and the dot product as the picture behind an overlap; a change
  of basis is a rotation of axes in that picture; one clause, citing 14.4, if it helps.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its
target; the natural one is to 20.3 ("Section 20.3 computes these orbital energies and compares them with the
spectrum"), which 20.3 delivers. Use it or none.

## 3. Prerequisites the reader brings

General chemistry: VSEPR and lone pairs, water as bent with two lone pairs, hybrids as a recipe, the
"rabbit ears" picture of water's lone pairs. Part III (parallel): orbital shapes (17.2), orthogonality
(14.3), the Slater determinant (18.3), hybrids and their ideal angles (19.1), the LCAO (19.2), photoelectron
spectroscopy and the HOMO (19.3). Mathematics: a linear combination; the cosine of an angle; vectors and the
dot product (14.4).

## 4. Notation (`spec/notation.md`)

**Listed:** *ψ* (§5); *e*, *N*<sub>A</sub> (§2).

**Not in notation.md; use these forms and list them in your note** (chapter-wide forms set in Chapter 19):

- ***ψ*<sub>1</sub>, *ψ*<sub>2</sub>, …** for delocalized orbitals of the whole molecule; ***φ*<sub>1</sub>, *φ*<sub>2</sub>, …** for
  localized ones (hybrids, bond orbitals, lone pairs). Chapter-wide rule (19.1): *φ* for atom-centered or
  localized orbitals, *ψ* for orbitals of the whole molecule. *φ* is the azimuthal angle in Chapters 16–17
  and the fugacity coefficient in Part I, neither of which appears here.
- **Water's orbital labels** 2a<sub>1</sub>, 1b<sub>2</sub>, 3a<sub>1</sub>, 1b<sub>1</sub> (lowercase, upright, the numeral counting orbitals
  of the same kind from the lowest, the 1a<sub>1</sub> being the O 1s core), written in text as
  `$1\mathrm{b}_1$`. The registry's Pohl entry prints the ion state of the 1b<sub>1</sub> hole as "X̃²A<sub>1</sub>", a
  misprint in the source confirmed by the numbers check (flag N8; a b<sub>1</sub> hole gives ²B<sub>1</sub>): **print no
  ion-state label**, only the orbital labels.
- ***θ*** for the HAH bond angle (the polar angle *θ* of Chapters 16–17 and the Celsius temperature of Part I
  do not appear here).
- **Hybrid composition:** a hybrid s + *λ*p (normalized by 1/(1 + *λ*²)<sup>1/2</sup>) has the s share 1/(1 + *λ*²).
  *λ* is the wavelength (§5) in Part III, and Chapter 20 has no wavelength in this section; still, to avoid a
  second meaning in the chapter (20.2 uses wavelengths), **write the mixing parameter as *λ* only if no
  better choice exists; prefer writing the s share directly**, *f*<sub>s</sub> (propose), with the relation
  cos *θ* = −*f*<sub>s</sub>/(1 − *f*<sub>s</sub>) for two equivalent hybrids (equivalently cos *θ* = −1/*λ*² with *λ*² =
  (1 − *f*<sub>s</sub>)/*f*<sub>s</sub>). *f* is the fugacity in Part I (a different part). Decide one form, say why in your
  note.
- **Ionization energy *I*** as 19.3 and 19.4 write it, with the orbital in parentheses, *I*(1b<sub>1</sub>).

**Collisions:** *λ* (above); *θ* (above); *ψ* and *φ* (above).

**Terms** (`\term` once each): localized orbital (localized molecular orbital), delocalized orbital
(delocalized molecular orbital), change of basis if it reads as a term (or leave it to the Math note in plain
words), lone pair only if no earlier section terms it (general chemistry; probably no `\term`), Walsh diagram,
s character (if used as a term). Do not `\term` hybrid orbital, hybridization (19.1), photoelectron
spectroscopy, HOMO (19.3), Slater determinant (18.3), molecular orbital (19.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source; 3
should-fix, N1, N2, N6, and 7 suggestions; every finding concerns every section; decide in your script how
to handle any that touch you, and say so in your note). **Yours: N8** (the Pohl misprint is confirmed: label
the bands by orbital; if you ever print an ion-state label, the ground state of H<sub>2</sub>O⁺ is X ²B<sub>1</sub>, never the
source's ²A<sub>1</sub>; the four values and the CC BY 3.0 license are confirmed; they are secondary statements to
0.1 eV). The check also confirmed the experimental geometries of H<sub>2</sub>O, NH<sub>3</sub> and H<sub>2</sub>S.

**Your keys:**

- **Water's valence photoelectron energies:** `species.H2O.photoelectron_vertical_be_pohl` (vertical
  binding energies of the gas-phase molecule, 1b<sub>1</sub> 12.6, 3a<sub>1</sub> 14.8, 1b<sub>2</sub> 18.6, 2a<sub>1</sub> 32.6 eV;
  Pohl et al., Chem. Sci. 10, 848 (2019), CC BY, from its Introduction, which cites earlier measurements;
  values to 0.1 eV). The CCCBDB lists 12.600 eV as the experimental vertical first ionization energy
  (`species.H2O.koopmans_ie_hf_cccbdb`, `experimental_vertical_IE`, 20.3's key): it agrees; you need only
  Pohl. The O 1s core (about 540 eV) is not stored: say "far deeper" without a number, or add it with a
  source.
- **Geometries:** `species.H2O.bond_angle_HOH_cccbdb` (104.4776°) and `bond_length_OH_cccbdb` (0.958 Å);
  `species.H2S.bond_angle_HSH_cccbdb` (92.11°) and `bond_length_SH_cccbdb` (1.336 Å);
  `species.NH3.bond_angle_HNH_cccbdb` (106.67°). Water's angle and bond length, not source-checked in the
  Chapter 0 numbers check (CCCBDB was down on 2026-11-13), are confirmed by the Chapter 19 check.
- **Check values for your script** (computed by the packet agent, not to be typed): for two equivalent
  hybrids at angle *θ*, cos *θ* = −1/*λ*²; water's 104.48° gives *λ*² = 4.00 and an s share of 0.200 in each
  O–H bonding hybrid, so the two lone-pair hybrids (if equivalent) share the remaining s; H<sub>2</sub>S's 92.11°
  gives an s share of about 0.036, nearly pure p bonds; NH<sub>3</sub>'s 106.67° gives about 0.22 for three
  equivalent hybrids (the relation for three equivalent hybrids at mutual angle *θ* is the same pairwise
  formula: check it in your script).
- **Constants:** `constants.e`, `N_A`.

**Missing.** **No photoelectron or orbital energies for H<sub>2</sub>S, CH<sub>4</sub>, NH<sub>3</sub>, BeH<sub>2</sub> or CH<sub>2</sub>** (the
registry agent's CCCBDB lookups failed); the Walsh diagram is qualitative and its comparison rests on the
two angles. No computed orbital pictures (no quantum chemistry program is installed; the database stores
energies, not orbitals): describe orbital shapes in words and, if you draw them, as schematic sketches
(TikZ), reviewed like every schematic. No measured angle of BeH<sub>2</sub> (do not claim it is linear unless you
add a source; the Walsh argument predicts linear for four valence electrons, which you may say as a
prediction). A value you need that is not there is proposed in your note with its source and added to SB's
registry with full source, never typed into the text.

Every number reaches the text through `\val{s201-…}` from `compute/ch20/ch20_01.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write ° and * as
plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **A linear combination as a change of basis, in words**, at the step from delocalized to localized
   orbitals: two orbitals *ψ*<sub>1</sub> and *ψ*<sub>2</sub> can be replaced by *φ*<sub>±</sub> = (*ψ*<sub>1</sub> ± *ψ*<sub>2</sub>)/√2, which are
   again normalized and orthogonal (14.3, cite); like describing the same arrow by its components along two
   rotated axes (14.4's vector picture, cite), nothing about the electrons changes, only the functions we use
   to describe them; with both orbitals doubly occupied, the total density is the same, since
   |*φ*<sub>+</sub>|² + |*φ*<sub>−</sub>|² = |*ψ*<sub>1</sub>|² + |*ψ*<sub>2</sub>|² (the cross terms cancel; show this in the text or in a
   short display, not in the Math note). One to four sentences, in words as the outline asks.

If you derive the relation between angle and s share, you use the dot product of two hybrid directions and
the orthogonality of the hybrids (14.3, 14.4, cite); explain the step in the text in two or three lines and
name the rule, without a second Math note, or leave the derivation to a Challenge. Each Math note is one to
four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch03_02.tex` (the benzene paragraph: a picture that holds for most molecules and fails for one,
stated plainly; and mean bond enthalpies, which you cite as the success of the localized picture),
`book/src/ch04_01.tex` (two ways of counting that give the same answer), `book/src/ch02_05.tex` (a Math note
on a change of variables), their practice and solution files, and `book/compute/ch03/ch03_02.py`. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch20_01.tex` | replace the placeholder; starts `\section{Two views of the same bonds: hybrids and delocalized orbitals}\label{sec-ch20-hybrids}` (numbers as 20.1) |
| `SB/src/ch20_01_practice.tex` | `\practicegroup{sec-ch20-hybrids}`, then `\practiceitem{prc-ch20-hyb-…}{…}` and `\challengeitem{chl-ch20-hyb-…}{…}` |
| `SB/src/ch20_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch20/ch20_01.py` | every number; writes `SB/compute/out/ch20_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch20_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch20/20-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P20.n and C20.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). In
your prose call them Practice items and Challenges.

Labels, hyphens only, free part starting with `hyb-`: `eq-ch20-hyb-…`, `fig-ch20-hyb-…`, `tab-ch20-hyb-…`,
`ex-ch20-hyb-…`, `der-ch20-hyb-…`, `prc-ch20-hyb-…`, `chl-ch20-hyb-…`. `\val` keys start with `s201-`.
Number the change of basis (`eq-ch20-hyb-basis`), the density identity (`eq-ch20-hyb-density`) and the
angle relation (`eq-ch20-hyb-angle`); 20.2 and 20.3 may cite them. Do not edit the chapter file
`SB/src/ch20.tex`, the opener stub, the placeholders, Chapters 0–19, the style files or the build scripts;
if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the
axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s201/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch20\.S1|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is done,
and remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server
you did not start. Run `python -I tools/column_gaps.py sandboxes/s201/book_print.pdf --pages a-b` from ROOT
with your section's printed pages and fix any column that ends more than 10 percent of the text height
short because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s201/src/ch20_01.tex`
and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and
Edit tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks
its `\keyidea`. Check that MathML reads 1b<sub>1</sub> and 3a<sub>1</sub> sensibly (upright letters with a subscript
digit), and the square root and the cosine relation; set the density identity and any line with numbers as
`align` lines and check the 320 px reflow. Table 1 needs a marked header row, quantity-calculus headings
(*I*/eV) and right-aligned numeric cells in HTML. **Figure 2 is a schematic** (TikZ): every schematic gets a
human editor's review; keep it clean and give it a long description that lists every curve and how it moves
with the angle. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in
this order:

- **Lead, as text (after the puzzle, §11).** Both pictures of water are right: the delocalized orbitals,
  which the photoelectron spectrum sees, and the localized bonds and lone pairs, which chemists draw, are two
  descriptions of one and the same set of electrons, and the angle of the molecule can be read in either.
- **Four energies for eight electrons, as text with Table 1 and Figure 1.** Water's eight valence electrons
  fill four orbitals, each seen as one band (cite 19.3 for photoelectron spectroscopy and the HOMO): 2a<sub>1</sub>,
  deep, mostly O 2s; 1b<sub>2</sub> and 3a<sub>1</sub>, the in-plane orbitals that bond O to the two H atoms (3a<sub>1</sub> with a
  large lone-pair share); 1b<sub>1</sub>, the HOMO, an O 2p orbital perpendicular to the molecular plane, with no H
  contribution by symmetry, a lone pair. Table 1 (`tab-ch20-hyb-pes`): orbital label, description,
  *I*/eV (measured, vertical). Figure 1: the four levels as an energy diagram. Each orbital spreads over the
  whole molecule (delocalized, `\term`).
- **Same electrons, different orbitals, as text with Math note 1.** Localized orbitals (`\term`): two O–H bond
  orbitals and two lone pairs, built as combinations of the four delocalized ones (the change of basis, Math
  note 1, `eq-ch20-hyb-basis`); the total density unchanged (`eq-ch20-hyb-density`), and the many-electron
  wavefunction too (18.3's determinant, in a clause, no proof). What each view is good for: localized bonds
  carry over from molecule to molecule (3.2's mean bond enthalpies work because of it, cite); delocalized
  orbitals have definite energies, which is why each gives a band in the spectrum and why calculations
  (20.3) produce them. The puzzle resolved: the two lone pairs of the localized picture are equivalent
  combinations of 1b<sub>1</sub> and 3a<sub>1</sub>, whose energies differ by 2.2 eV (script); an electron removed from water
  leaves the ion in a state of definite energy, which belongs to a delocalized orbital (hedged in one clause:
  the spectrum measures the ion's states).
- **Hybrids of any proportion, as text with the Worked example.** 19.1's sp, sp² and sp³ (cite) are special
  cases; a hybrid can have any s share, and for two equivalent hybrids the angle between them fixes it
  (`eq-ch20-hyb-angle`; derive in a few lines from orthogonality of the two hybrids, or state and leave the
  derivation to a Challenge). Then NH<sub>3</sub> and H<sub>2</sub>S (script), the second nearly pure p.
- a **Worked example** (`ex-ch20-hyb-water`): "How much s character do water's O–H bonding hybrids have?"
  From the measured angle: cos *θ*, then the s share (0.20, script), then what is left for the lone pairs
  (the s shares of all four hybrids add to one, since there is one 2s orbital; so each lone-pair hybrid, if
  the two are equivalent, has 0.30, script). What the student would ask: is water then "sp⁴"? (The label
  follows from *λ*² = 4 and is just a name for this s share.) Your turn: H<sub>2</sub>S (answer in brackets, the s
  share).
- a **Common misconception** worded as the wrong idea: "It is tempting to think that the localized and the
  delocalized orbitals describe two different distributions of the electrons, so that the photoelectron
  spectrum of water proves the localized picture wrong." Reply with `eq-ch20-hyb-density`: the total density,
  and every property computed from the full wavefunction, is the same; what differs is the energy assigned to
  each orbital, which is defined only for the delocalized orbitals (hedged). "Not X but rather Y" if it reads
  naturally. The chapter varies its openers: 20.2 "Some students picture …", 20.3 "A common reading of …",
  20.4 "It seems natural to expect …"; keep yours.
- **Bending changes the orbital energies, as text with Figure 2.** A Walsh diagram (`\term`) for AH<sub>2</sub>,
  qualitative: the energies of the four valence orbitals as the HAH angle closes from 180° toward 90° (labels at
  both ends: the linear molecule's orbitals in words); 3a<sub>1</sub> falls steeply on bending (it gains s character
  and H overlap), 1b<sub>2</sub> rises gently, 1b<sub>1</sub> stays nearly flat, 2a<sub>1</sub> falls slightly. With four valence
  electrons the molecule would be linear; with eight, as in water, the falling 3a<sub>1</sub> is filled and the
  molecule bends (hedged: the diagram's argument is qualitative, and the angle is a balance with the rising
  1b<sub>2</sub>). H<sub>2</sub>S bends further, close to 90° (script), consistent with its nearly pure p bonding hybrids from
  the previous subsection (hedge the usual reason: s and p mix less in the heavier atom). No other
  molecules.

Box count: Worked example, Common misconception, plus one Math note; never two of a type adjacent. No In
practice box is planned (if you find a real application with a stored number, propose it). No A look back,
no historical image.

Figures (two):

1. **Water's four valence levels** (`fig-ch20-hyb-levels`, matplotlib from the stored data): the four
   measured ionization energies as levels on an energy axis (eV, plotted downward as negative binding energies
   or upward as ionization energies: choose one and label the axis clearly), each labeled with its orbital and a
   short description ("O 2p lone pair, out of plane"), two arrows per level for the electrons. Optional small
   schematic sketches of each orbital beside its level only if a human-reviewable TikZ drawing is simple
   enough; otherwise text labels. Message: water's eight valence electrons occupy four levels of different
   energy, with two non-equivalent lone-pair levels at the top.
2. **Bending lowers water's filled 3a<sub>1</sub> orbital** (`fig-ch20-hyb-walsh`, TikZ schematic): qualitative
   orbital energies against the HAH angle from 90° to 180°, four curves labeled at the bent end with water's
   labels, a vertical marker at water's angle (computed value printed in the long description through `\val`
   only if you build the TikZ from the script; otherwise describe "about 104°" in the caption from `\val`),
   energies in arbitrary units (say so). Message: the orbital that holds water's third pair falls as the molecule
   bends.

Each figure with caption (finding first; "measured vertical ionization energies" for Figure 1; "schematic,
qualitative energies" for Figure 2), alt text and long description, and CSV of the plotted data for
Figure 1.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where
it really helps), for example: the s share of the bonding hybrids in NH<sub>3</sub> from its measured angle, and the
s share left for its lone pair (Math skill: solving a cosine relation); the angle predicted for two equivalent
hybrids with s shares of one quarter, one third and one half, matched to 19.1's sp³, sp², sp (cite);
showing that *φ*<sub>±</sub> = (*ψ*<sub>1</sub> ± *ψ*<sub>2</sub>)/√2 are normalized and orthogonal when *ψ*<sub>1</sub> and *ψ*<sub>2</sub> are
(Math skill: expanding a product); the energy difference between water's two lone-pair levels in kJ mol⁻¹
and as a multiple of *k*<sub>B</sub>*T* at 298.15 K; from a Walsh diagram (given qualitatively), predicting whether
an AH<sub>2</sub> molecule with six valence electrons is bent or linear. Challenges 1–3, for example: derive the
angle relation from the orthogonality of two hybrids s + *λ*p<sub>1</sub> and s + *λ*p<sub>2</sub>, where p<sub>1</sub> and p<sub>2</sub>
point along the two bonds (14.4's dot product, cite); show that rotating two doubly occupied orbitals by any
angle, not only 45°, leaves the total density unchanged; compare the s shares from the angles of H<sub>2</sub>O, NH<sub>3</sub>
and CH<sub>4</sub>, and say what they suggest about lone pairs (hedged). Each with a full worked solution whose numbers
come from the compute script. Vary contexts (the atmosphere for water and H<sub>2</sub>S, the laboratory). Avoid π
systems (20.2), computed orbital energies and Koopmans' theorem (20.3), and symmetry operations (Chapter 21).

**Interactives.** None in the text. In your note, name where one would go: a viewer that rotates water's two
lone-pair orbitals continuously from the delocalized pair (1b<sub>1</sub>, 3a<sub>1</sub>) to the equivalent localized
pair while showing that the total density stays fixed (Figure 1 and the density identity are the static
equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and
put long qualifications after it rather than between subject and verb or verb and object; short fronted
phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Water has two equivalent lone pairs in every Lewis structure, yet its photoelectron spectrum
  shows two lone-pair bands 2.2 eV apart: which picture is right?
- **Answer:** Both. The delocalized orbitals and the localized bonds and lone pairs are two choices of
  orbitals for the same electrons, related by a change of basis that leaves the total density unchanged;
  energies belong to the delocalized orbitals, transferable bonds to the localized ones, and the bond angle can
  be read in either picture, as an s share of hybrids or as the energy of an orbital that falls on bending.
- **Steps** (one per subsection):
  1. Four energies for eight electrons (the spectrum, Table 1, Figure 1).
  2. Same electrons, different orbitals (change of basis, Math note, the density identity).
  3. Hybrids of any proportion (the angle relation, Worked example, misconception).
  4. Bending changes the orbital energies (the Walsh diagram, H<sub>2</sub>O against H<sub>2</sub>S).
- **Entry: a puzzle.** The two lone pairs of water in a general-chemistry drawing look identical; the
  measured ionization energies of the two highest orbitals differ by 2.2 eV (script). By the end of the first
  page the reader knows the answer will be "both, for different purposes". The other Chapter 20 entries
  differ: 20.2 opens with a number the book already has (Section 3.2's benzene stabilization) and a
  historical episode, 20.3 with the method itself (a calculation that must know its answer before it can
  start), 20.4 with a striking number (the energy Hartree–Fock misses, set against a bond energy).

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **3.2** (`sec-ch03-formation`): mean bond enthalpies (term), "Mean bond enthalpies are useful because they
  carry over from one molecule to the next"; the O–H mean bond enthalpy of water (`s32-b-OH`) and the two
  different O–H steps (`s32-b-oh1`, `s32-b-oh2`, "the second O–H bond belongs not to water but rather to
  the hydroxyl radical"). Cite 3.2 for transferable bonds as the success of the localized picture; you may
  note in a clause that the two different steps are not a contradiction of two equal O–H bonds (they break
  different molecules).
- **0.1** (`sec-ch00-units`): Figure 0.1 uses the mean O–H bond enthalpy; Example 0.1's Your turn turns it
  into a wavelength (**taken**).
- **3.1** (`sec-ch03-transitions`), **6.x**: water's enthalpy of vaporization and phase behavior: unrelated.
- **12.2** (`sec-ch12-liquids`): the Stokes–Einstein radius of a water molecule; unrelated.

Molecules and data already used elsewhere: water everywhere in Part I as a substance; its geometry (bond
length and angle) only in Chapter 0's registry (not printed in the text of Chapter 0: check with a search of
`book/src/ch00_01.tex` before you claim otherwise). Nothing on water's orbitals, photoelectron spectrum,
hybrids beyond sp³ or Walsh diagrams exists before Part III.
