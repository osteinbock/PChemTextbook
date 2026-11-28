# Section packet: 20.3 Mean-field orbitals and the choice of basis

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s203/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2.

## 1. Assignment

- **Section:** 20.3 *Mean-field orbitals and the choice of basis*, Chapter 20 *Larger molecules and
  electronic-structure calculations*, the third of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 250 words on the lead; 450 on the mean-field idea and orbital energies; 500 on
  iterating to self-consistency (helium in the script, the Math note, Figure 1); 450 on Slater and Gaussian
  functions (Figure 2); 450 on basis sets and their names with water's energy ladder (Table 1); 350 on the
  Worked example (Koopmans' theorem for water); 300 on Koopmans' theorem in general and the HOMO across
  bases; 250 on the misconception; 200 on what Hartree–Fock misses.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 20.3 | Mean-field orbitals and the choice of basis | 4 | The Hartree–Fock idea: each electron in the average field of the others; iterating to self-consistency; Slater and Gaussian basis functions; minimal, split-valence and polarized basis sets; Koopmans' theorem and ionization energies; what Hartree–Fock misses | Iterating to a fixed point; convergence |

  The title was renamed by the title check (draft 0.1 was "Self-consistent fields and basis sets", which
  joins Atkins 8B.4 "Self-consistent field orbitals" and 9E.3 "Basis functions and basis sets"). Avoid these
  subsection headings (from memory, not from a checked contents page; the style checker checks):
  "Self-consistent field orbitals", "Basis functions and basis sets", "The Hartree–Fock formalism", "The
  Roothaan equations", "Basis sets", "Calculational techniques", "The central challenge" (Atkins 8B, 9E, 9F);
  "An SCF-LCAO-MO Wave Function Is a Molecular Orbital Formed from a Linear Combination of Atomic Orbitals and
  Whose Coefficients Are Determined Self-Consistently" (McQuarrie & Simon 9); "Electronic Structure of
  Many-Electron Molecules", "Molecular Structure and Energy Levels from Computational Chemistry" (Engel &
  Reid). Standard names ("The Hartree–Fock method", "Koopmans' theorem") are acceptable under the title
  principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("Each electron in
  the field of the others", "A calculation that must agree with itself", "Functions to build orbitals from",
  "From two functions to hundreds", "Orbital energies and the energy to remove an electron", "What an
  average field cannot see").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's): "a laptop now
  predicts the structure and vibrational frequencies of a medium-sized molecule in minutes; knowing what the
  calculation assumes decides whether to trust its numbers." No modern timing is stored, so no section prints a
  laptop time. Your section states the first assumption every such calculation makes (an average field) and
  the first choice (a basis), and shows what each costs in accuracy.

## 2. Neighbors

**Before and after this section (Chapter 20):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 20.2 | π electrons: delocalization and aromaticity | 4 | The Hückel approximations; secular determinants for ethene, butadiene and benzene; delocalization energy; aromaticity and the 4*n* + 2 rule; the HOMO–LUMO gap and the colors of polyenes, compared with the box model of Section 15.1 | Matrices and their eigenvalues; finding eigenvalues numerically (static code and a figure, a candidate for the interactives pass) |
| 20.4 | Beyond the mean field: correlation, density functionals and predictions | 5 | Correlation energy; post-Hartree–Fock methods named and ranked (MP2, coupled cluster); density functional theory in words; geometry optimization, vibrational frequencies and reaction energies; accuracy against computational cost; a worked calculation shown as input and output; a free AI chat assistant as an optional helper | Power-law scaling of cost with molecular size on a log–log plot |

20.1 and 20.2 are written at the same time and are placeholders in SB. Cite 20.1 (`sec-ch20-hybrids`) for
delocalized orbitals, water's four valence orbitals and **its table of measured ionization energies** (you
compare the computed orbital energies with them, from the same registry key); cite 20.2
(`sec-ch20-huckel`) for matrices, eigenvalues and eigenvectors (terms; the Hückel model as a calculation with
fixed parameters, which yours removes). Their planned Key ideas (not final): 20.1, localized bonds and
delocalized orbitals are two descriptions of the same electrons, and energies belong to the delocalized
orbitals; 20.2, the Hückel model's matrix reproduces benzene's stabilization and the 4*n* + 2 rule but gives
patterns rather than absolute energies.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its own
sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or `\val`
keys. The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation; the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>; the electron-pair picture; σ and π bonds; hybrids | 19.1 |
| LCAO; *S*, *α*, *β*; the 2 × 2 secular equations and determinant; *E*<sub>±</sub>; H<sub>2</sub><sup>+</sup> and **the variation ladder of trial functions, with the database's large-basis H<sub>2</sub><sup>+</sup> result** (rows named "a minimal set of Gaussian functions" and "large sets"; it leaves the names of basis sets to you); *E*<sub>h</sub> for Chapter 19 | 19.2 |
| σ and π orbitals; bond order; paramagnetism; photoelectron spectroscopy (term), **ionization energies as a map of orbital energies, stated in words as an approximation, without a name**; HOMO (term) | 19.3 |
| Heteronuclear diatomics; electronegativity; dipole moments | 19.4 |
| Localized and delocalized orbitals; **water's four valence orbitals and their measured ionization energies (Table 1 there)**; hybrid s character; the Walsh diagram | 20.1 |
| Hückel approximations; **matrices, eigenvalues and eigenvectors (taught)**; delocalization energy; aromaticity; LUMO, HOMO–LUMO gap | 20.2 |
| **Hartree–Fock method and self-consistent field (terms); the mean field and orbital energies *ε*<sub>*i*</sub>; iterating to self-consistency (helium, computed in the script); Slater-type and Gaussian-type basis functions; minimal, split-valence and polarized basis sets and the names a reader meets (STO-3G, 3-21G, 6-31G\*, cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ); water's Hartree–Fock energy across seven bases; Koopmans' theorem (term), tested on helium and on water's four valence orbitals and its HOMO across bases; what Hartree–Fock misses (helium's gap to the exact energy, in words and one number); *E*<sub>h</sub> defined for Chapter 20** | **20.3** |
| **Correlation energy (term)**, which names your gap and cites your helium number; MP2, CCSD, CCSD(T); density functional theory; water's geometries (including Hartree–Fock's) and frequencies; cost against accuracy (methanol timings, including HF's); the worked calculation; the optional AI chat assistant | 20.4 |

So in this section: say what Hartree–Fock misses and give helium's gap as one number, but **do not
`\term` "correlation energy"** (20.4's term) and do not compute water's correlation energy (20.4's entry);
one sentence that the next section takes up the missing energy is your one allowed forward pointer, and 20.4
delivers it. Geometries and frequencies, including those at the Hartree–Fock level, are 20.4's: leave them
out, or mention in one clause that a better basis also changes the computed structure, with no numbers.
Methanol's timings are 20.4's. Do not re-teach matrices (20.2) or the variation principle (18.1), and cite
19.2 for the first ladder of trial functions.

**Chapter 20's shared examples, so that no calculation is done twice.** 20.1: water's measured photoelectron
energies, H<sub>2</sub>S, NH<sub>3</sub>. 20.2: ethene, butadiene, benzene, cyclobutadiene, polyenes. **20.3: helium (your
script's own Hartree–Fock calculation), water's Hartree–Fock total energies across bases, its Hartree–Fock
orbital energies (cc-pVTZ, and STO-3G if used) and its Koopmans ionization energies across bases.** 20.4:
water's correlated energies, geometries and frequencies, methanol's timings.

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Computed total energies in *E*<sub>h</sub> (`constants.E_h`; **you define it for Chapter 20**, in a
  clause, as *e*²/4π*ε*<sub>0</sub>*a*<sub>0</sub>, about 27.211 eV, citing 19.2 where Chapter 19 defined it), with eV and
  kJ mol⁻¹ beside them where a chemical energy is compared (1 *E*<sub>h</sub> per molecule is about
  2625.5 kJ mol⁻¹, computed from `constants.E_h` and `constants.N_A`); ionization and orbital energies in eV.
  Bond lengths in pm, angles in degrees (if any appear).
- **Measured, computed by our script, or computed in a benchmark database** (CCCBDB, with method and basis):
  text and captions say which. Never call a calculation "exact".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs. Total energies of water to the digits the differences need (the ladder spans about 1.1 *E*<sub>h</sub>; four
  decimals suffice, and differences printed in m*E*<sub>h</sub> or eV are clearer than seven-figure totals).
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms
  of §4 below.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.1** (`sec-ch18-approx`): the variation principle (a better trial function gives a lower energy, never
  below the true one); your basis-set ladder is its consequence: cite.
- **18.2** (`sec-ch18-helium`): helium's ground-state energy by first-order perturbation theory and by the
  variation principle with one effective nuclear charge *Z*<sub>eff</sub>, each against experiment (its example).
  **Your helium calculation is the next rung of the same ladder** (a self-consistent orbital in a basis of
  several functions): cite 18.2 for the single-exponent result and say that the Hartree–Fock orbital improves
  on it; do not recompute 18.2's numbers in the text (your script may compute them to place your result, if you
  print nothing of 18.2's as yours). Helium's measured energy, from the sum of its two ionization energies, is
  18.2's comparison too: cite it, and recompute it in your script from the ASD keys.
- **18.3** (`sec-ch18-pauli`): antisymmetry, the Slater determinant, **exchange as a consequence of
  antisymmetry, qualitatively**. Hartree–Fock is a single determinant: cite 18.3 for it and for exchange; your
  mean field includes the exchange term, which you describe in one clause as the part of the field that comes
  from antisymmetry (no exchange operator).
- **17.1–17.2** (`sec-ch17-hydrogen`, `sec-ch17-orbitals`): the hydrogen-like orbitals and their exponential
  radial form, *e*<sup>−*Zr*/*a*<sub>0</sub></sup> for 1s; a Slater function has this form; cite.
- **15.3** (`sec-ch15-oscillator`): the Gaussian function (its Math note); a Gaussian basis function is the same
  shape in three dimensions: cite for the shape.
- **14.3** (`sec-ch14-operators`): operators and eigenvalue equations; the Hartree–Fock equation is one, for an
  operator that depends on its own solutions.

**After this section (forward links).** At most one pointer, only to the next few sections, delivered by its
target: "the energy an average field misses is the subject of Section 20.4", which 20.4 delivers.

## 3. Prerequisites the reader brings

General chemistry: nothing on calculations; the names of computational methods may be familiar from papers.
Part I: none beyond energy units. Part III (parallel): operators and eigenvalue equations (14.3), orbitals and
their radial forms (17.1–17.2), the Gaussian function (15.3), the variation principle (18.1), helium with
*Z*<sub>eff</sub> (18.2), the Slater determinant and exchange (18.3), the LCAO and the variation ladder (19.2),
photoelectron spectra and the HOMO (19.3), delocalized orbitals and water's photoelectron energies (20.1),
matrices and eigenvectors (20.2). Mathematics: iteration (new here), the exponential and the Gaussian.

## 4. Notation (`spec/notation.md`)

**Listed:** *Ψ*, *ψ*, *Ĥ*, *E* (§5); *e*, *ε*<sub>0</sub>, *a*<sub>0</sub>, *m*<sub>e</sub>, *N*<sub>A</sub>, *h* (§2); *Z* (§5).

**Not in notation.md; use these forms and list them in your note:**

- ***ε*<sub>*i*</sub>**, the orbital energy of orbital *i* (Green Book usage; propose). Collisions: the Lennard-Jones
  well depth *ε* (Part I) and the molar absorption coefficient *ε* (Part IV) are other parts; the vacuum
  permittivity is always *ε*<sub>0</sub>, so **index orbitals from 1**, never 0, and write the HOMO's energy as
  *ε*<sub>HOMO</sub> (`\varepsilon_\mathrm{HOMO}`). Use the same epsilon glyph as the book's *ε*<sub>0</sub> (check which
  of `\epsilon` and `\varepsilon` the book uses for *ε*<sub>0</sub> in `book/src` and match it).
- ***E*<sub>HF</sub>** (`E_\mathrm{HF}`), the Hartree–Fock total energy; ***E***, the exact energy (or "the measured
  energy" for helium, from its ionization energies); the gap *E* − *E*<sub>HF</sub> in words (20.4 names it
  *E*<sub>corr</sub>).
- ***F̂***, the Fock operator (propose; *F* is the Faraday constant in Part I, a different part; the hat marks the
  operator), written only if you show the Hartree–Fock equation, *F̂ψ*<sub>*i*</sub> = *ε*<sub>*i*</sub>*ψ*<sub>*i*</sub>, which reads as
  14.3's eigenvalue equation (cite). No Coulomb or exchange operator symbols (words).
- ***χ*<sub>*μ*</sub>** for basis functions? **No**: *μ* is the reduced mass and dipole elsewhere. Write basis functions
  ***χ*<sub>1</sub>, *χ*<sub>2</sub>, …** with numeric indices (Green Book uses *χ*; propose), and orbitals *ψ*<sub>*i*</sub> =
  Σ *c*<sub>*ij*</sub>*χ*<sub>*j*</sub> only if you need the expansion in symbols. *χ* is electronegativity in 19.4, a different
  section. Chapter-wide: *φ* for localized or atom-centered orbitals (20.1), *ψ* for molecular orbitals, *χ* for
  basis functions.
- ***ζ***, the exponent of a Slater function, e<sup>−*ζr*</sup>, and of a Gaussian function, e<sup>−*ζr*²</sup> (propose one
  letter for both, with units *a*<sub>0</sub>⁻¹ and *a*<sub>0</sub>⁻² stated; not *α*, which is the Coulomb integral in 20.2,
  the same chapter). If a checker prefers *α* for the Gaussian exponent, the chapter reader decides.
- ***N***, the number of basis functions (propose; 20.4 uses the same *N* for its cost plots).
- ***I***, the ionization energy (19.3's form), and Koopmans' theorem as *I*<sub>*i*</sub> ≈ −*ε*<sub>*i*</sub>.
- **Spin:** in words or arrows; not *α* and *β*.
- **Iteration counter** in the Math note: a generic *x*<sub>*n*+1</sub> = *g*(*x*<sub>*n*</sub>) with *n* the step (inside the Math
  note only; *n* is the principal quantum number elsewhere in Part III, so keep it in the Math note or write
  "step 1, step 2" in the text).

**Collisions:** *ε* (above); *F* (above); *χ* (above); *ζ* (no other use in Part III that we know of);
*N*; *n* (above); *α*, *β* not used.

**Terms** (`\term` once each): Hartree–Fock method, mean field (if it reads as a term), self-consistent field
(SCF), orbital energy (if no earlier section terms it), basis function, basis set, Slater-type orbital (or
Slater function), Gaussian-type orbital (or Gaussian function in this sense), minimal basis set, split-valence
basis set, polarization functions, diffuse functions (if you explain "aug-"), Koopmans' theorem. Do not `\term`
correlation energy (20.4), Slater determinant, exchange (18.3), variation principle (18.1), matrix, eigenvector
(20.2), photoelectron spectroscopy, HOMO (19.3), LUMO (20.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check
`work/ch19/flags_registry.json` (**complete, 2026-11-14**: every new value agrees with its source,
including all 35 water energies, both orbital-energy sets and the 11 Koopmans values; 3 should-fix, N1, N2,
N6, and 7 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). **Yours: N6 (should-fix)**, on the history entries (below). The Chapter 17–18
registry note (`work/ch17/registry_values.md`) covers helium's ionization energies.

**Your keys:**

- **Water, Hartree–Fock total energies:** `species.H2O.energies_cccbdb` (one entry: rows for HF, B3LYP, MP2,
  CCSD, CCSD(T); columns STO-3G, 3-21G, 6-31G\*, cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ; *E*<sub>h</sub>). **The HF row
  is yours** (−74.965901 to −76.066676); the other rows are 20.4's. Registry derive: the HF energy falls by
  1.1008 *E*<sub>h</sub> from STO-3G to aug-cc-pVQZ, monotonically through the seven bases (variational). Each energy
  is at the geometry optimized at that level (check the entry's `conditions`; say "at its own optimized
  geometry" if so).
- **Water, Hartree–Fock orbital energies:** `species.H2O.hf_orbital_energies_cccbdb` (HF/cc-pVTZ: −20.5510,
  −1.3533, −0.7220, −0.5779, −0.5054 *E*<sub>h</sub> for the five occupied orbitals, LUMO 0.1442; and HF/STO-3G).
  Registry derive: Koopmans ionization energies from HF/cc-pVTZ 13.75 (1b<sub>1</sub>), 15.73 (3a<sub>1</sub>), 19.65 (1b<sub>2</sub>),
  36.83 (2a<sub>1</sub>), 559.22 eV (O 1s) against 12.6, 14.8, 18.6, 32.6 eV measured
  (`species.H2O.photoelectron_vertical_be_pohl`, 20.1's table: recompute from the key, cite 20.1); same order,
  each 0.9–4.2 eV too high. The O 1s value has no stored measurement: print it only as "far deeper" or with a
  sourced value.
- **Water, Koopmans' HOMO across bases:** `species.H2O.koopmans_ie_hf_cccbdb` (11 bases from STO-3G 10.684 to
  aug-cc-pVQZ 13.918 eV; `experimental_vertical_IE` 12.600). Registry derive: it converges to 13.92 eV, 1.3 eV
  above experiment; the cc-pVTZ HOMO (−0.5054 *E*<sub>h</sub> = 13.753 eV) matches the table's 13.752.
- **Helium for your own calculation:** `atomic_data.ionization_energies_asd` (He I 24.587389011 and He II
  54.4177655282 eV): the measured total energy of helium relative to He²⁺ + 2e⁻ is minus their sum (script; in
  *E*<sub>h</sub>, about −2.9034). `constants.E_h`, `a_0`.
- **History:** `history.hartree-scf-1928`, `history.fock-1930`, `history.koopmans-theorem-1934` (bibliographic
  Crossref entries; the papers were not read). **Flag N6 (should-fix):** the entries' statements that Hartree
  "introduced the self-consistent field method", that Fock "extended Hartree's method" and that Koopmans
  "related orbital energies to ionization energies" go beyond what Crossref metadata supports, although they
  are the standard history. Until the registry entries carry a page locator or an open secondary source, use
  the names only as the names of the method and the theorem ("the Hartree–Fock method", "Koopmans' theorem"),
  with years at most as the entries' metadata gives them (the year a paper appeared is supported), and make
  no claim about who introduced what; say in your note how you handled it. No anecdotes about how the
  calculations were done.

**Your script's own Hartree–Fock calculation (recommended; the outline's "calculations a student would run
appear as results computed in the section's script").** Helium in a basis of *N* s-type Gaussian functions
centered on the nucleus, closed shell, one doubly occupied orbital: all integrals have closed forms (overlap,
kinetic, nuclear attraction and the two-electron repulsion of s Gaussians on one center), the Fock matrix is
the one-electron matrix plus the Coulomb term of the current density (with one doubly occupied orbital the
exchange term cancels half of the Coulomb term, leaving *F* = *h* + *J*; state it), and the iteration starts from
a guess (for example the one-electron orbitals) and stops when the energy changes by less than a stated
tolerance. Choose the exponents yourself (for example optimized, or a geometric series; they are model choices,
said so). **Check values from the packet agent's own test (not to be typed):** one optimized Gaussian gives
−2.3010 *E*<sub>h</sub>; two, −2.7471; three, −2.8357; four, −2.8552; six, −2.8612; the Hartree–Fock limit for helium is
known to be near −2.8617 *E*<sub>h</sub>; with a fixed four-function basis, the energy settles to 10⁻⁶ *E*<sub>h</sub> in about
seven iterations from a crude start; the orbital energy of the six-function result is about −0.918 *E*<sub>h</sub>, so
Koopmans' theorem gives about 24.98 eV against the measured 24.59 eV. Verify every one of these yourself (for
example by checking that one Gaussian on hydrogen gives −4/(3π) *E*<sub>h</sub> at the exponent 8/(9π) *a*<sub>0</sub>⁻²). The
script's results then give: the iteration (Figure 1), the basis ladder for helium (a column of Table 1 or a
sentence), Koopmans for helium (the Your turn), and helium's gap to the measured energy (what Hartree–Fock
misses). This is the section's only calculation from scratch; keep the listing out of the text (the outline asks
for no code here).

**Slater against Gaussian, for Figure 2:** fit one, two and three Gaussians to a 1s Slater function by least
squares in your script (your own fit, a model choice; do not claim it reproduces any published basis). The
database's STO-3G is such a three-Gaussian fit; its published exponents are not stored and are not needed.

**Missing.** No stored geometries or frequencies for this section (20.4's); no orbital pictures (no program
installed; describe in words); no basis-function counts for water (the methanol counts of 20.4's timing entry
are for methanol: if you want water's counts, compute them from the basis definitions in words, for example a
minimal basis has one function per occupied atomic orbital, and give a number only if your script derives it
from a rule you state); no published STO-3G parameters; no measured O 1s ionization energy of water. A value you
need that is not there is proposed in your note with its source and added to SB's registry with full source,
never typed into the text.

Every number reaches the text through `\val{s203-…}` from `compute/ch20/ch20_03.py`. Values earlier chapters
printed are recomputed from the registry in your own script. In matplotlib labels write ° and * as plain
Unicode characters, never mathtext (the basis name 6-31G* has an asterisk: write it as a plain `*`).

## 6. Math to explain at first use

1. **Iterating to a fixed point; convergence**, at the self-consistency loop: when an unknown must satisfy
   *x* = *g*(*x*), we may guess *x*, compute *g*(*x*), use the result as the next guess, and repeat; if the
   changes shrink from step to step the guesses approach the fixed point, and we stop when a change falls
   below a chosen tolerance; the loop converges when *g* changes more slowly than its argument near the fixed
   point, and it can oscillate or run away otherwise. Hartree–Fock is such a loop, with the orbitals as *x* and
   the field they create as *g* (helium's energies from the script show the shrinking changes). One to four
   sentences, in the flow where the loop is introduced.

The basis expansion is a linear combination (19.2, 20.1, cite) and its coefficients come from a matrix
eigenvalue problem (20.2, cite); do not re-teach either. Each Math note is one to four sentences; a step
explained in a Math note is not explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch10_03.tex` (a numerical procedure shown as steps and a figure, without code),
`book/src/ch01_04.tex` (an equation solved numerically, with a Math note), `book/src/ch00_03.tex`
(approximations stated with their conditions), `book/src/ch04_04.tex` (a model fitted and its limits stated),
their practice and solution files, and `book/compute/ch10/ch10_03.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch20_03.tex` | replace the placeholder; starts `\section{Mean-field orbitals and the choice of basis}\label{sec-ch20-hartreefock}` (numbers as 20.3) |
| `SB/src/ch20_03_practice.tex` | `\practicegroup{sec-ch20-hartreefock}`, then `\practiceitem{prc-ch20-har-…}{…}` and `\challengeitem{chl-ch20-har-…}{…}` |
| `SB/src/ch20_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch20/ch20_03.py` | every number, including the helium Hartree–Fock calculation; writes `SB/compute/out/ch20_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch20_03_*` |
| `work/ch20/20-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P20.n and C20.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). In your prose
call them Practice items and Challenges.

Labels, hyphens only, free part starting with `har-`: `eq-ch20-har-…`, `fig-ch20-har-…`, `tab-ch20-har-…`,
`ex-ch20-har-…`, `der-ch20-har-…`, `prc-ch20-har-…`, `chl-ch20-har-…`. `\val` keys start with `s203-`. Number
the Hartree–Fock equation if you write it (`eq-ch20-har-hf`), the Slater and Gaussian forms
(`eq-ch20-har-sto`, `eq-ch20-har-gto`) and Koopmans' theorem (`eq-ch20-har-koopmans`); 20.4 may cite them. Do
not edit the chapter file `SB/src/ch20.tex`, the opener stub, the placeholders, Chapters 0–19, the style files
or the build scripts; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s203/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch20\.S3|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s203/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short because
of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s203/src/ch20_03.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. If
the print build stops at `\chaptersummary` with "perhaps a missing \item", your section lacks its `\keyidea`.
Basis-set names contain digits, hyphens, asterisks and plus signs (6-31G\*, aug-cc-pVQZ): write them in text
mode, consistently (decide once whether the asterisk is `*` in text or `$^{*}$`, and check what MathML or a
screen reader makes of it; the plain text form is safer), and keep them from breaking across lines at a hyphen
(a non-breaking form, `\mbox{…}` if both builds accept it). Table 1 needs a marked header row, at most five or six
columns, quantity-calculus headings (*E*<sub>HF</sub>/*E*<sub>h</sub>, *I*/eV) and right-aligned numeric cells in HTML. Check
that MathML reads *ε*<sub>*i*</sub>, *ε*<sub>HOMO</sub>, *E*<sub>h</sub>, *F̂* and *ζ* sensibly. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Lead, as text: the method itself (§11).** Each electron moves in the average field of all the others, a field
  that depends on the orbitals we are trying to find; the calculation therefore guesses the orbitals, computes
  their field, solves for new orbitals and repeats until the two agree, and every orbital is built from a chosen
  set of functions whose size limits the answer.
- **Each electron in the field of the others, as text.** The problem (the repulsion between electrons couples
  their motions; 18.2's helium, cite); the idea: replace the repulsion each electron feels by that of the
  average charge cloud of the others, including the part that comes from antisymmetry (18.3's exchange, one
  clause); the result is one equation per orbital, an eigenvalue equation (14.3) whose operator contains the
  orbitals themselves (*F̂ψ*<sub>*i*</sub> = *ε*<sub>*i*</sub>*ψ*<sub>*i*</sub>, optional), and one orbital energy *ε*<sub>*i*</sub> per orbital. The
  Hartree–Fock method (`\term`; the history entries for the names and years, no more). The many-electron
  wavefunction is one determinant (18.3).
- **A calculation that must agree with itself, as text with Math note 1 and Figure 1.** The self-consistent
  field (`\term`): guess, field, new orbitals, repeat (Math note 1); helium from the script: the energy at each
  step and its convergence (Figure 1); the converged energy against 18.2's single-exponent result (cite; lower,
  as the variation principle requires, 18.1).
- **Functions to build orbitals from, as text with Figure 2.** Slater functions e<sup>−*ζr*</sup> have the shape of
  hydrogen's orbitals (17.2, cite) and a cusp at the nucleus; Gaussian functions e<sup>−*ζr*²</sup> (15.3's shape, cite)
  are wrong at the nucleus and fall off too fast, but integrals over products of Gaussians on different atoms
  have closed forms, which makes them the practical choice; several Gaussians together imitate one Slater
  function (Figure 2: the script's least-squares fits).
- **From two functions to hundreds: basis sets, as text with Table 1.** A minimal basis set has one function
  per occupied atomic orbital (STO-3G, three Gaussians imitating each Slater function); a split-valence set
  gives each valence orbital two functions of different sizes (3-21G, 6-31G), so that the orbital can shrink or
  swell in the molecule; polarization functions (the asterisk in 6-31G\*; d functions on O) let an orbital bend
  toward a bond; the correlation-consistent sets (cc-pVDZ, cc-pVTZ, cc-pVQZ) add shells systematically, and
  "aug-" adds diffuse functions for loosely held electrons. Decode the names once, plainly; give no history
  beyond the registry. Table 1 (`tab-ch20-har-ladder`): basis, kind (minimal, split-valence, polarized,
  correlation-consistent), *E*<sub>HF</sub> of water/*E*<sub>h</sub>, the change from the previous row in m*E*<sub>h</sub> or eV, and,
  if it fits, the Koopmans HOMO ionization energy/eV from the 11-basis entry for the same bases. Message: the
  energy falls with every improvement, by large steps at first and then by little (variational, 18.1), toward a
  limit that is not the exact energy. One sentence on the cost (more functions, more work), without numbers:
  20.4 owns the timings.
- a **Worked example** (`ex-ch20-har-koopmans`): "How well do Hartree–Fock orbital energies predict water's
  photoelectron spectrum?" Koopmans' theorem (`\term`; `eq-ch20-har-koopmans`, *I*<sub>*i*</sub> ≈ −*ε*<sub>*i*</sub>, stated
  with its assumption: the other orbitals do not change when one electron leaves). Convert the four cc-pVTZ
  valence orbital energies from *E*<sub>h</sub> to eV (units carried) and set them beside the measured values (20.1's
  table, recomputed and cited); the order is right and each value is too high by 0.9 to 4.2 eV (script). What
  the student would ask: why too high? (Two errors of opposite sign, hedged: the ion's orbitals relax, lowering
  its energy, while the missing electron repulsion effects of the next section push the other way; for the
  outer orbitals of water the first wins.) Your turn: helium, from your script's orbital energy against its
  measured first ionization energy (answer in brackets).
- **Orbital energies and the energy to remove an electron, as text.** The HOMO across the 11 bases (script):
  the Koopmans value rises from the minimal basis and settles about 1.3 eV above the measured 12.6 eV, so a
  larger basis does not remove an error that belongs to the method rather than to the basis. One sentence
  links back to 19.3's statement that ionization energies map orbital energies (cite): this is the theorem
  behind it, and its limit.
- a **Common misconception** worded as the wrong idea: "A common reading of an orbital energy is that it is the
  energy of one electron, so that the total energy of a molecule is the sum of the energies of its occupied
  orbitals, two per orbital." Reply with helium from the script: twice the orbital energy differs from the
  Hartree–Fock total energy by the repulsion between the two electrons, which each orbital energy counts once,
  so the sum counts it twice (*E*<sub>HF</sub> = 2*ε*<sub>1</sub> − (repulsion), numbers from the script; state the
  relation in words or one line). Hückel's π energy of 20.2 was such a sum, which is one more reason its *β* is
  only a parameter (one clause, cite). The chapter varies its openers: 20.1 "It is tempting to think …", 20.2
  "Some students picture …", 20.4 "It seems natural to expect …".
- **What an average field cannot see, as text.** Each electron in an average field moves as if the others were
  a smooth cloud, while real electrons avoid each other at every instant (qualitative; hedged; no "Coulomb hole"
  term needed); the energy of the best average-field calculation therefore lies above the exact energy, and for
  helium the script's near-limit result lies above the measured energy by about 0.042 *E*<sub>h</sub>, about 1.1 eV or
  110 kJ mol⁻¹ (script values; check), only about 1.4 percent of the total but larger than many reaction energies
  (compare with one Part I number, for example the hydrogenation enthalpy of cyclohexene from 3.2, cite, if the
  comparison is fair; say it is a comparison of sizes). The pointer to 20.4 here.

Box count: Worked example, Common misconception, plus one Math note; never two of a type adjacent. An **In
practice** box fits if you want it and the budget allows: "Reading a method line" (how to read "HF/6-31G\*" or
"B3LYP/cc-pVTZ" in a paper's methods: method before the slash, basis after; the number attached can be water's
energy at one of them, from the registry), but 20.4 uses the same notation for its tables, so if you add the box,
20.4 cites it; otherwise explain the slash notation in one sentence at Table 1. No A look back, no historical
image.

Figures (two):

1. **The field and the orbitals agree after a few rounds** (`fig-ch20-har-scf`): helium's Hartree–Fock energy
   (or the change in energy, on a logarithmic axis) against the iteration number, from the script, for one
   stated basis and starting guess; the converged value as a thin line. Message: each round brings the energy
   closer to a fixed value, and the changes shrink by a roughly constant factor (if they do; describe what the
   script shows). A log-scale change plot carries the convergence better; choose one and say why.
2. **Gaussians can imitate a Slater function except at the nucleus** (`fig-ch20-har-sto`): a 1s Slater function
   (exponent 1, in units of *a*<sub>0</sub>) and its least-squares fits by one, two and three Gaussians, against *r* in
   *a*<sub>0</sub> (or pm), from the script; an inset or second panel near *r* = 0 only if needed. Message: three
   Gaussians follow the Slater function closely except at the nucleus, where only the Slater function has a
   cusp. Brand colors with distinct dash patterns.

Table 1 as above. Each figure with caption (finding first; "computed in this section's script"), alt text and long
description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: a fixed-point iteration for a simple chemical relation (for example the
self-consistent pH of a weak acid solution, iterating [H⁺] = (*K*<sub>a</sub>(*c* − [H⁺]))<sup>1/2</sup>, with 8.3's acid
constant, cite: Math skill, iteration and convergence; use a stored *K*<sub>a</sub>, never typed); converting water's HF
orbital energies from *E*<sub>h</sub> to eV and kJ mol⁻¹; the change in water's HF energy between two bases in kJ mol⁻¹,
and whether it is large on the scale of a bond enthalpy (3.2, cite); decoding three basis-set names into what
they contain; Koopmans' prediction for water's 2a<sub>1</sub> band and its error. Challenges 1–3, for example: show for
a single Gaussian on hydrogen that the energy is minimized at a stated exponent and compare the result with the
exact −½ *E*<sub>h</sub> (Math skill: minimizing a function of one parameter, 18.1, cite; the integrals given); helium's
basis ladder from the script (one to six Gaussians) and how fast it approaches its limit; why the Koopmans error
of water's HOMO does not shrink with the basis (hedged). Each with a full worked solution whose numbers come from
the compute script. Vary contexts (the atmosphere, the laboratory, photoelectron spectroscopy). Avoid correlated
methods and timings (20.4), geometries and frequencies (20.4), and Hückel parameters (20.2).

**Interactives.** None in the text. In your note, name where one would go: a stepper that runs the helium
self-consistent field one iteration at a time, with the basis size and the starting guess as controls, showing
the energy and the orbital (Figure 1 is its static equivalent). Calculations a student would run appear only as
the script's results, never as runnable code.

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put
long qualifications after it rather than between subject and verb or verb and object; short fronted phrases and
varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How can a calculation find the orbitals of many electrons when each electron's motion depends on
  all the others, and what do the choices made along the way cost?
- **Answer:** By replacing the others with their average field and iterating until orbitals and field agree, in
  a basis of functions large enough that adding more no longer lowers the energy; the result orders and nearly
  places the photoelectron bands, but it misses the energy of electrons avoiding each other, which no basis can
  supply.
- **Steps** (one per subsection):
  1. Each electron in the field of the others (the mean field, orbital energies).
  2. A calculation that must agree with itself (self-consistency, Math note, helium, Figure 1).
  3. Functions to build orbitals from (Slater and Gaussian, Figure 2).
  4. From two functions to hundreds (basis sets, water's ladder, Table 1).
  5. Orbital energies and the energy to remove an electron (Koopmans, Worked example, the misconception).
  6. What an average field cannot see (helium's gap; the pointer to 20.4).
- **Entry: the method itself.** State the circularity at once, plainly: to compute the field an electron feels
  we need the other electrons' orbitals, and to compute those we need the field; the way out, guessing and
  repeating until nothing changes, is the whole method, and the first page should say so and say what the
  section will measure (an energy ladder and a spectrum). The other Chapter 20 entries differ: 20.1 a puzzle
  (water's two lone-pair bands), 20.2 a number the book already has (benzene's stabilization) with Hückel's
  1931 work, 20.4 a striking number (the energy Hartree–Fock misses, set against a bond energy).

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **0.2** (`sec-ch00-calculus`): exponentials (term); **0.3** (`sec-ch00-estimates`): approximations made on
  purpose, "an approximation stated with its condition is a result" (its Key idea), and the misconception that an
  approximation is an error (**taken**: do not repeat it; you may cite 0.3 when you say that Hartree–Fock is a
  controlled approximation).
- **1.4** (`sec-ch01-vdw`): an equation solved numerically (the cubic, Math note): the first numerical solution in
  the book; your iteration is a different numerical idea; cite only if you compare.
- **8.3** (`sec-ch08-solution`): acid ionization constants (term) and weak acids, for the iteration Practice item
  (use its registry keys; do not repeat its examples: check `book/src/ch08_03.tex` and its practice file for which
  acids and concentrations are taken).
- **10.3** (`sec-ch10-sequence`): Euler steps for coupled rate equations, shown as steps and a figure: a model for
  showing a numerical procedure without code.
- **3.2** (`sec-ch03-formation`): reaction and bond enthalpies for a size comparison of helium's gap (one clause).

Molecules and data already used elsewhere: water in all of Part I as a substance, never as a calculation; helium
as a gas (Chapters 1–2). In Part III (parallel, cite only): helium's energy by perturbation and by one
variational exponent (18.2), water's measured photoelectron energies (20.1). Nothing on Hartree–Fock, basis sets
or Koopmans' theorem exists before this section.
