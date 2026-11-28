# Section packet: 20.4 Beyond the mean field: correlation, density functionals and predictions

Chapters 19–20 wave, built 2026-11-14 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–12 are
merged and edited (semester 1 is complete in draft). Part III (Chapters 13–20) is being packeted and
written in parallel, so no Part III section exists in `book/` yet. You work only in your sandbox
`sandboxes/s204/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part III only, in under a minute (print) and about two minutes (HTML), and its
references into Chapters 0–12 print the right numbers as plain text, without links. Read Chapters
0–12 in `ROOT/book/src`. Every other Part III section is a heading-only placeholder while it is
written; cite it only as `Section~\ref{sec-…}`. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. **This section closes Part III.**

## 1. Assignment

- **Section:** 20.4 *Beyond the mean field: correlation, density functionals and predictions*, Chapter 20
  *Larger molecules and electronic-structure calculations*, the last of four sections and the last of Part III.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself; a writer who ends below it says why in the writer note. A fair split: 300 words on the
  lead (the striking number); 400 on the correlation energy; 500 on MP2 and coupled cluster, ranked, with
  Table 1; 450 on density functional theory in words; 450 on geometry optimization and computed structures
  (Table 2); 450 on frequencies, with the misconception; 500 on cost against accuracy, the Math note, Figure 1
  and the Worked example; 350 on the worked calculation (input and output); 300 on the optional AI chat
  assistant (In practice box); 100 to close Part III without summarizing it.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 20.4 | Beyond the mean field: correlation, density functionals and predictions | 5 | Correlation energy; post-Hartree–Fock methods named and ranked (MP2, coupled cluster); density functional theory in words (the density as the variable, exchange–correlation functionals); geometry optimization, vibrational frequencies and reaction energies; accuracy against computational cost; a worked calculation shown as input and output (static code; a candidate for the interactives pass); the book's own setup instructions are complete without any assistant; a short passage on a free AI chat assistant as an optional helper when something goes wrong: the student pastes the command or error message into the chat and copies the suggested fix back (no agent that runs commands on the student's computer, no paid plan, and no product named, since products change); the numbers come from the quantum chemistry program, never from the assistant, and the student checks them (the computed geometry against an experimental structure, the frequencies against a measured spectrum); one Practice item has students run the calculation, with or without an assistant, and record what they checked and how | Power-law scaling of cost with molecular size on a log–log plot |

  **Outline decision 7** (software): the computational chemistry program for the worked calculation is a
  choice for the part editor, **not yet made**; the print edition shows the input and the output; ease of
  installation on Windows, Mac and Linux and the least installing (a free browser notebook counts if it needs no
  paid account) are the criteria. Draft 1.2: "the setup instructions stand on their own; the assistant is an
  optional free chat helper." **Consequences for you** (§10): write the worked calculation and the Practice item
  so that they do not depend on a program or on setup instructions that do not exist yet; name no program and no
  AI product; and say in your note exactly what must be replaced once the part editor chooses.

  The title was renamed by the title check (draft 0.1 was "Electron correlation, density functional theory and
  computed properties", which joins Atkins 9E.3 and 9F.5 headings). Avoid these subsection headings (from memory,
  not from a checked contents page; the style checker checks): "Electron correlation", "Configuration
  interaction", "Many-body perturbation theory", "The coupled-cluster method", "Density functional theory"
  alone, "Practical calculations", "Graphical presentations", "Applications" (Atkins 9F); "Molecular Structure
  and Energy Levels from Computational Chemistry" (Engel & Reid). Standard names ("Density functional theory",
  "Coupled cluster") are acceptable under the title principle (`spec/CHANGELOG.md`, 2026-11-12); headings that
  state the physics are better ("The energy of electrons avoiding each other", "A ladder of better methods",
  "The density instead of the wavefunction", "Finding the bottom of the surface", "Frequencies to compare with a
  spectrum", "What each step up costs", "A calculation from start to finish", "When the calculation will not
  run").
- **Chapter idea** (the outline's "Why it matters"; the opener stub is the orchestrator's, do not edit it): "a
  laptop now predicts the structure and vibrational frequencies of a medium-sized molecule in minutes; knowing
  what the calculation assumes decides whether to trust its numbers." **You deliver the second half**: what the
  calculations assume and how to check them. **The first half has no stored number:** the registry's only
  timings were measured with an old program version on one old workstation (`species.CH3OH.timings_cccbdb`,
  Gaussian 98 on an IBM RS6000), so you must not print "minutes on a laptop" or any modern timing; use the
  stored timings as measured on that machine, for their ratios and slopes, and say so. The orchestrator owns the
  opener's wording.

## 2. Neighbors

**Before this section (Chapter 20):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 20.3 | Mean-field orbitals and the choice of basis | 4 | The Hartree–Fock idea: each electron in the average field of the others; iterating to self-consistency; Slater and Gaussian basis functions; minimal, split-valence and polarized basis sets; Koopmans' theorem and ionization energies; what Hartree–Fock misses | Iterating to a fixed point; convergence |

**After:** Part IV begins with Chapter 21 (symmetry), and Chapter 22 treats vibrational spectra (the normal
modes of water, 22.5; anharmonicity, 22.3). No pointer to them (the pointer rule allows only the next few
sections, and they are not yours to deliver).

20.1–20.3 are written at the same time and are placeholders in SB. Cite 20.3 (`sec-ch20-hartreefock`) for the
Hartree–Fock method, the self-consistent field, basis sets and their names (terms), water's Hartree–Fock energy
ladder, Koopmans' theorem, and **helium's gap between the Hartree–Fock limit and the measured energy** (its
closing number, which you name the correlation energy: "the gap that Section 20.3 found for helium"); 20.3
points to you ("the energy an average field misses is the subject of Section 20.4"), and you deliver it. Cite
20.2 (`sec-ch20-huckel`) only if you contrast a fitted-parameter model with a first-principles one. Their
planned Key ideas (not final): 20.3, a mean-field calculation iterates orbitals and field to agreement in a
chosen basis, orders the photoelectron bands nearly right, and misses the energy of electrons avoiding each
other.

**Who owns what in Chapters 19 and 20.** All eight sections are written at the same time, each in its own
sandbox. Cite the others only by section label, never their equations, figures, tables, boxes or `\val` keys.
The owners in this table are the same in all eight packets; the detail in each row varies with what your section needs.

| Topic | Owner |
| --- | --- |
| The Born–Oppenheimer approximation (term) and the potential-energy curve; *R*<sub>e</sub>, *D*<sub>e</sub>, *D*<sub>0</sub>; curvature at the minimum as 15.3's force constant; the electron-pair picture; hybrids | 19.1 |
| LCAO; *S*, *α*, *β*; secular equations; H<sub>2</sub><sup>+</sup> and the variation ladder; *E*<sub>h</sub> for Chapter 19 | 19.2 |
| σ and π orbitals; bond order; paramagnetism; photoelectron spectroscopy; HOMO | 19.3 |
| Heteronuclear diatomics; electronegativity; dipole moments | 19.4 |
| Localized and delocalized orbitals; water's measured valence ionization energies; hybrid s character; the Walsh diagram | 20.1 |
| Hückel approximations; matrices, eigenvalues, eigenvectors; delocalization energy; aromaticity; LUMO, HOMO–LUMO gap | 20.2 |
| Hartree–Fock method, self-consistent field (terms); orbital energies *ε*<sub>*i*</sub>; helium's SCF in the script; Slater and Gaussian functions; basis sets and their names (terms); water's HF energy ladder; Koopmans' theorem (term); helium's Hartree–Fock gap (one number, not named); *E*<sub>h</sub> for Chapter 20 | 20.3 |
| **Correlation energy (term), with helium's gap (cite 20.3) and water's basis-limited value; MP2, CCSD, CCSD(T) named and ranked (terms: Møller–Plesset perturbation theory, coupled cluster); density functional theory in words (terms: density functional theory, exchange–correlation functional), B3LYP as one functional; geometry optimization (term) and water's computed structures at all stored levels, Hartree–Fock included; harmonic frequencies, experimental harmonics and fundamentals, scale factors; reaction energies; cost against accuracy (methanol's measured timings, log–log slopes); the worked calculation as input and output; the optional free AI chat assistant; the Practice item that runs a calculation** | **20.4** |

So in this section: everything about water's computed geometries and frequencies is yours, including the
Hartree–Fock rows (20.3 leaves them to you). Do not repeat 20.3's energy ladder (cite it) or Koopmans' theorem.
Normal modes, anharmonicity and spectra are Part IV's: name water's three vibrations in a clause ("one bending
and two stretching vibrations"), say that the measured bands are fundamentals and that anharmonicity puts them
below the harmonic values (one sentence, hedged, no pointer), and teach nothing more.

**Chapter 20's shared examples, so that no calculation is done twice.** 20.1: water's measured photoelectron
energies, H<sub>2</sub>S, NH<sub>3</sub>. 20.2: ethene, butadiene, benzene, cyclobutadiene, polyenes. 20.3: helium's SCF,
water's HF energies across bases and its HF orbital energies. **20.4: water's correlated energies (MP2, CCSD,
CCSD(T), B3LYP), its computed geometries and harmonic frequencies at all stored levels against experiment, and
methanol's timings.**

**Chapter-wide rules for Chapters 19 and 20** (all eight packets carry them):

- **Units.** Computed total energies in *E*<sub>h</sub> (20.3 defines it for Chapter 20; cite), with kJ mol⁻¹ beside
  them where a chemical energy is compared (1 *E*<sub>h</sub> per molecule is about 2625.5 kJ mol⁻¹, computed from
  `constants.E_h` and `constants.N_A`). Bond lengths in pm (the registry stores Å: multiply by 100 in the
  script). Angles in degrees. Vibrational wavenumbers in cm⁻¹ (*ν̃*). Times in s (and min or h where clearer).
- **Measured, computed by our script, or computed in a benchmark database** (CCCBDB, with method and basis):
  text and captions say which. Never call a calculation "exact".
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
  Energies of water to the digits that differences need; differences in m*E*<sub>h</sub> or kJ mol⁻¹ are clearer than
  seven-figure totals.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the forms of §4
  below.

**Overlap with Part III (written in parallel; cite by label only).**

- **18.1** (`sec-ch18-approx`): first-order perturbation theory, "second order named, not developed". MP2 is
  second-order perturbation theory applied to the Hartree–Fock wavefunction: cite 18.1 and say only that much.
- **18.2** (`sec-ch18-helium`): helium's energy and its measured value; **20.3** has the Hartree–Fock gap. Cite
  them; do not recompute helium's numbers in the text as yours.
- **19.1** (`sec-ch19-pairbond`): the potential-energy curve and its minimum, the curvature as the force
  constant; a geometry optimization finds the minimum of 11.1's potential-energy surface (cite 11.1 and 19.1),
  and a harmonic frequency comes from its curvature (cite 19.1 and 15.3, `sec-ch15-oscillator`). One or two
  sentences; no new derivation.
- **14.2** (`sec-ch14-born`): the probability density; the electron density of density functional theory is the
  number of electrons times it, summed over electrons (one clause, cite).
- **13.2** (`sec-ch13-photons`): nothing needed.

**After this section (forward links).** None. You **deliver** 20.3's pointer (the missing energy). Do not point
to Part IV.

## 3. Prerequisites the reader brings

General chemistry: computational chemistry as a black box seen in papers; method names (B3LYP, DFT) possibly
seen. Part I: atomization and reaction enthalpies (3.2, `sec-ch03-formation`). Part II: a log–log plot whose slope
is an order (10.1, `sec-ch10-rates`). Part III (parallel): the Born interpretation and probability density
(14.2), the oscillator and force constant (15.3), perturbation theory (18.1), helium (18.2), exchange (18.3), the
potential-energy curve and its curvature (19.1), Hartree–Fock, basis sets and Koopmans' theorem (20.3). Practical:
students have a laptop or a browser; many use a free AI chat assistant; none is assumed to have a paid plan or
admin experience.

## 4. Notation (`spec/notation.md`)

**Listed:** *Ψ*, *ψ*, *Ĥ*, *E* (§5); *ν̃* in cm⁻¹ (§6); *k*<sub>B</sub>, *N*<sub>A</sub>, *h*, *c* (§2).

**Not in notation.md; use these forms and list them in your note:**

- ***E*<sub>corr</sub>** (`E_\mathrm{corr}`), the correlation energy, *E*<sub>corr</sub> = *E* − *E*<sub>HF</sub> (negative), with
  *E*<sub>HF</sub> as 20.3 writes it. A basis-limited value is "the correlation energy within a basis" (say so).
- **Method names** upright as text: HF, MP2, CCSD, CCSD(T), B3LYP; "level of theory" written method/basis, as
  in B3LYP/cc-pVTZ (20.3 explains the slash notation, or you do, once).
- ***ρ*(**r**)**, the electron density (`\rho(\mathbf{r})`, propose; *ρ* is the mass density in 1.1's hydrostatic
  pressure, a different part). An exchange–correlation functional in words, or *E*<sub>xc</sub>[*ρ*] once with square
  brackets explained in a clause ("a functional: a number computed from a whole function").
- ***N***, the number of basis functions (20.3's form); the cost law ***t* ∝ *N*<sup>*b*</sup>** inside the Math note,
  with *b* the exponent defined there only (*b* is a van der Waals constant in Part I, a different part); in the
  text, "the slope of the log–log plot". Do not use *k* or *n* for the exponent (rate constant, quantum number).
- ***t***, the wall-clock time of a calculation (time, as everywhere).
- ***ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub>** only if you need water's three vibrations as symbols (the spectroscopists' numbering:
  symmetric stretch, bend, antisymmetric stretch; state it once, from the registry entry's order); otherwise
  name them in words. The CCCBDB scale factor in words ("an empirical scale factor"), no symbol.
- ***R*<sub>e</sub>** for the computed or measured O–H bond length if you need a symbol (19.1's), and *θ* for the HOH angle
  (20.1's).

**Collisions:** *ρ* (above); *b* (above); *N*; *ε*<sub>*i*</sub> not needed; *R* never the gas constant here.

**Terms** (`\term` once each): correlation energy (electron correlation), Møller–Plesset perturbation theory (MP2),
coupled cluster (CCSD, CCSD(T)), density functional theory, electron density (if 14.2 does not term it; it terms
"probability density"), exchange–correlation functional, geometry optimization, harmonic frequency (if used as a
term), scale factor (if used as a term). Do not `\term` Hartree–Fock method, self-consistent field, basis set,
Koopmans' theorem (20.3), potential-energy surface (11.1), force constant, zero-point energy (15.3), Born–Oppenheimer
approximation (19.1), perturbation theory (18.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 19–20 values were merged into the book registry on 2026-11-14. Read **in full**
`work/ch19/registry_values.md` (it covers both chapters) and its numbers check `work/ch19/flags_registry.json`.
The check is **complete (2026-11-14)**: every new value agrees with its source, including all 35 water energies, the
10 geometries, the 7 frequency sets with scale factors and the 30 methanol timings with the basis-function counts; 3
should-fix (N1, N2, N6) and 7 suggestions; every finding concerns every section; decide in your script how to handle
any that touch you, and say so in your note. **Yours: N3** (the database's printed scaled frequencies come from
unrounded harmonics and differ from scale factor × stored harmonic by 1 cm⁻¹ in four places: **recompute every scaled
value in your script and never cite the database's printed scaled numbers**; do not mix the two) and **N10** (the
formal cost exponents need a source with a page locator before they are printed; the checker's one candidate, a 2024
Chem. Sci. review, is CC BY-NC 3.0, acceptable for citing a fact, not for reusing figures, and its page was not
confirmed). The Kohn–Sham entry is supported by its title (N6 does not touch it). The experimental geometry of water is
confirmed.

**Your keys:**

- **Water, total energies:** `species.H2O.energies_cccbdb` (rows HF, B3LYP, MP2, CCSD, CCSD(T); columns STO-3G,
  3-21G, 6-31G\*, cc-pVDZ, cc-pVTZ, cc-pVQZ, aug-cc-pVQZ; *E*<sub>h</sub>; check the entry's `conditions` for frozen core
  and geometry). Registry derive: *E*(CCSD(T)) − *E*(HF): cc-pVTZ −0.2744, cc-pVQZ −0.2943, aug-cc-pVQZ −0.2969 *E*<sub>h</sub>
  (frozen core, basis-limited; **not the full correlation energy**, which is larger in size: say "at least" or
  "within this basis"). Rank the methods by the share of CCSD(T)'s correlation energy that MP2 and CCSD recover in
  the same basis (script). **B3LYP's total energy is not comparable** with the wavefunction energies: it lies below
  CCSD(T) in every basis (script), which does not make it "better"; density functionals are not variational in the
  sense of 18.1, and their total energies are judged only through differences (structures, reaction energies). Say
  this plainly: it is a trap for students who compare the numbers in one table.
- **Water, computed geometries:** `species.H2O.geometry_calc_cccbdb` (*r*<sub>OH</sub> and angle: HF/STO-3G 0.9894 Å,
  100.027°; HF/6-31G\*; HF/cc-pVTZ; HF/cc-pVQZ 0.9396 Å, 106.219°; B3LYP/6-31G\*; B3LYP/cc-pVTZ; MP2/6-31G\*;
  MP2/cc-pVTZ; CCSD(T)/cc-pVTZ; CCSD(T)/cc-pVQZ 0.9579 Å, 104.116°). Experiment:
  `species.H2O.bond_length_OH_cccbdb` (0.958 Å) and `bond_angle_HOH_cccbdb` (104.4776°). These two experimental
  values, not source-checked in the Chapter 0 numbers check (CCCBDB was down on 2026-11-13), are confirmed by the
  Chapter 19 check. Registry derive: HF/cc-pVQZ too short and too wide;
  CCSD(T)/cc-pVQZ 95.79 pm, 104.1°.
- **Water, computed harmonic frequencies:** `species.H2O.vibrational_frequencies_calc_cccbdb` (harmonic *ν̃*<sub>1</sub>,
  *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> and the CCCBDB scale factor for HF/STO-3G, HF/6-31G\*, HF/cc-pVTZ, B3LYP/6-31G\*,
  B3LYP/cc-pVTZ (3800, 1640, 3901; 0.9666), MP2/cc-pVTZ, CCSD(T)/cc-pVTZ). Experiment:
  `species.H2O.vibrational_frequencies_cccbdb` (fundamentals 3657, 1595, 3756; harmonics 3832, 1649, 3943 cm⁻¹;
  Shimanouchi; Huber–Herzberg). Registry derive (scale factor × harmonic): B3LYP/cc-pVTZ 3673, 1585, 3771;
  MP2/cc-pVTZ 3661, 1569, 3776; HF/cc-pVTZ 3756, 1595, 3847; CCSD(T)/cc-pVTZ 3743, 1626, 3846 (flag N3: the page prints values
  from unrounded harmonics, 1 cm⁻¹ different in four places; print what your script computes from the stored values
  and say nothing about the page's numbers). **Compare like with like** (§10): computed harmonic against experimental harmonic first.
- **Methanol, timings:** `species.CH3OH.timings_cccbdb` (wall-clock single-point times in s for HF, B3LYP, MP2FC,
  CCSD, CCSD(T) in six bases, and a row of basis-function counts, 38 to 184; Gaussian 98 on an IBM RS6000, as the
  entry says). Registry derive: log–log slopes from cc-pVTZ (116 functions) to aug-cc-pVTZ (184): HF 3.41, B3LYP 3.17,
  MP2FC 3.51, CCSD 5.02, CCSD(T) 4.61; a fit over all six bases gives lower slopes (fixed overhead dominates the
  small bases); "these are measured times on one old machine, not the formal scalings". Note that the six bases
  are not a single family (6-31G\*, 6-311+G\*\*, cc-pVDZ, aug-cc-pVDZ, cc-pVTZ, aug-cc-pVTZ), so the time depends on
  more than the count; two-point slopes are rough. Hedge accordingly.
- **For the striking number:** water's atomization enthalpy at 298.15 K as 3.2 computed it (`s32-at-h2o`;
  recompute from the same keys in `book/compute/ch03/ch03_02.py`: `species.H.dHf_298_g`, `species.O.dHf_298_g`,
  `species.H2O.dHf_298_g`). A 0 K value is not available: the stored `species.H2O.janaf_table_gas` starts at
  298.15 K and no 0 K formation enthalpy of water is stored, so use 3.2's 298.15 K atomization enthalpy and say so (the
  comparison is one of sizes, and the few kJ mol⁻¹ of thermal energy do not matter to it). Check value (not to be typed): the cc-pVQZ-to-aug basis-limited
  correlation energy, about 0.297 *E*<sub>h</sub> ≈ 780 kJ mol⁻¹, against an atomization enthalpy of about
  920–930 kJ mol⁻¹: comparable in size.
- **History:** `history.kohn-sham-1965` (bibliographic; the paper was not read). Attribute to Kohn and Sham only the
  method as the entry describes. No Nobel or other claims without a registry entry.
- **Constants:** `constants.E_h`, `N_A`, `h`, `c`.

**Missing.** **No formal cost-scaling exponents** (HF *N*⁴, MP2 *N*⁵, CCSD *N*⁶, CCSD(T) *N*⁷ are not stored, and flag N10 found
no page locator for them): use only the measured slopes, said to be measured on one old machine; if you want the
formal values, add them from a citable open source to SB's registry first, with the source, and keep them apart from
the measured ones. **No computed reaction energies** (the CCCBDB entries hold water alone; no H<sub>2</sub>, O<sub>2</sub>, atom or
other molecule energies at these levels): treat reaction energies in words (a reaction energy is a difference of
total energies at one level of theory, where errors partly cancel; cite 3.2 for the measured quantities it is
compared with), or add CCCBDB energies of H<sub>2</sub> and O<sub>2</sub> (or of the H and O atoms) at the same levels with full source
and compute one reaction energy, said to be electronic (no zero-point or thermal corrections) unless you add them.
**No modern timing** (see §1). **No calculation run for the book** (no quantum chemistry program is installed in this
environment, and the program is not chosen): see §10 for the worked calculation. A value you need that is not there
is proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s204-…}` from `compute/ch20/ch20_04.py`. Values earlier chapters printed
are recomputed from the registry in your own script. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext (basis names such as 6-31G* contain a plain `*`).

## 6. Math to explain at first use

1. **Power-law scaling of cost with molecular size on a log–log plot**, at the cost comparison: if the time grows as
   *t* ∝ *N*<sup>*b*</sup>, then log *t* = log(constant) + *b* log *N*, a straight line of slope *b* on logarithmic axes; 10.1
   used the same plot to read a reaction order from initial rates (`fig-ch10-rat-loglog`, `eq-ch10-rat-log`, cite, and
   do not re-teach the logarithm rules of its Math note); what is new here is the reading: doubling *N* multiplies the
   time by 2<sup>*b*</sup>, so a slope of 3 means eight times longer and a slope of 5 thirty-two times longer, and
   extrapolating far beyond the measured range is risky. One to four sentences; the numbers in the Worked example.
   A larger molecule needs more basis functions in proportion to its number of atoms (one clause), which is why the
   slope against *N* is also the slope against size.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch10_01.tex` (a log–log plot read for a slope, with a Math note and an In practice box),
`book/src/ch03_03.tex` (measurement against prediction, with errors stated), `book/src/ch04_03.tex` (an In practice
box on a real device with numbers), `book/src/ch00_03.tex` (approximations stated with their conditions),
`book/src/ch10_03.tex` (a numerical procedure shown without code), their practice and solution files, and
`book/compute/ch10/ch10_01.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not
from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch20_04.tex` | replace the placeholder; starts `\section{Beyond the mean field: correlation, density functionals and predictions}\label{sec-ch20-correlation}` (numbers as 20.4) |
| `SB/src/ch20_04_practice.tex` | `\practicegroup{sec-ch20-correlation}`, then `\practiceitem{prc-ch20-cor-…}{…}` and `\challengeitem{chl-ch20-cor-…}{…}` |
| `SB/src/ch20_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch20/ch20_04.py` | every number; writes `SB/compute/out/ch20_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch20_04_*` |
| `work/ch20/20-04/draft/writer_note.md` | your note (storyline at the top), including **what must be replaced once the part editor chooses the program** |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P20.n and C20.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (authoritative). In your prose call them
Practice items and Challenges.

Labels, hyphens only, free part starting with `cor-`: `eq-ch20-cor-…`, `fig-ch20-cor-…`, `tab-ch20-cor-…`,
`ex-ch20-cor-…`, `der-ch20-cor-…`, `prc-ch20-cor-…`, `chl-ch20-cor-…`. `\val` keys start with `s204-`. Number the
correlation energy (`eq-ch20-cor-ecorr`) and the cost law (`eq-ch20-cor-cost`). Do not edit the chapter file
`SB/src/ch20.tex`, the opener stub, the placeholders, Chapters 0–19, the style files or the build scripts; if you need
a new command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements (no `tryit`,
no `\tryit`).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe audit:
copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s204/html/index.html` in the
browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch20\.S4|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`; read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port
8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run `python -I
tools/column_gaps.py sandboxes/s204/book_print.pdf --pages a-b` from ROOT with your section's printed pages and fix
any column that ends more than 10 percent of the text height short because of your content. Run `python -X utf8 -I
tools/prose_stats.py sandboxes/s204/src/ch20_04.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`;
write LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with "perhaps a
missing \item", your section lacks its `\keyidea`. **Tables are this section's main layout risk:** Table 1 (energies)
and Table 2 (geometries) and the frequency comparison each need a marked header row, at most five or six columns
(split a wide table into two rather than widen it), quantity-calculus headings (*R*<sub>e</sub>/pm, *θ*/°, *ν̃*/cm⁻¹,
*E*<sub>corr</sub>/m*E*<sub>h</sub>), consistent precision within a column and right-aligned numeric cells in HTML; method/basis
labels in text mode, kept from breaking at a hyphen. If you keep a `verbatim` block for the worked calculation (§10),
check that veraPDF still passes, that the PDF tags it as readable text, that LaTeXML renders a `<pre>` with no axe
violation, and that it is usable at 320 px; otherwise use a table. Wait for every build to finish before reporting.
Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Lead, as text: the striking number (§11),** then what the section establishes: methods that add the missing
  energy, ranked by what they recover and what they cost; density functionals as a different route; what
  calculations predict (structures, frequencies, reaction energies) and how to check them; a calculation from input to
  output; help when it will not run.
- **The energy of electrons avoiding each other, as text.** The correlation energy (`\term`, `eq-ch20-cor-ecorr`):
  helium's gap from 20.3 (cite, one clause), water's within a basis from the database (script), negative, small as a
  fraction of the total but as large as the energy that holds the molecule together (the entry's number). Why it
  matters for chemistry: when bonds break or form, the correlation energy changes, so mean-field reaction energies
  and barriers can be badly off (hedged; no stored numbers).
- **A ladder of better methods, as text with Table 1.** MP2 (`\term`): second-order perturbation theory on top of
  Hartree–Fock (18.1, cite; nothing more); coupled cluster (`\term`): CCSD and CCSD(T) in words (the wavefunction
  improved by including pairs, and, in (T), an estimate for triples; CCSD(T) is widely used as a reference for small
  molecules, hedged). Table 1 (`tab-ch20-cor-energies`): method, *E*/*E*<sub>h</sub> in cc-pVTZ (and in aug-cc-pVQZ), the
  correlation energy within the basis, and the share recovered relative to CCSD(T) (script). Message: each rung
  recovers more of the missing energy, at a cost (Figure 1). The basis matters too: the correlation energy grows with
  the basis (cc-pVTZ to aug-cc-pVQZ, script), more slowly than the Hartree–Fock energy settles (20.3, cite).
- **The density instead of the wavefunction, as text.** Density functional theory (`\term`, in words): the energy of
  the ground state is fixed by the electron density alone, a function of three coordinates instead of the
  wavefunction's 3*n* (say *n* in words: "three for each electron"; or write "for water's ten electrons, thirty"),
  hedged as the theorem it is (no names beyond the Kohn–Sham history entry); in practice the method solves orbital
  equations like Hartree–Fock's (Kohn and Sham, 1965, as the entry describes), with the unknown part of the energy in
  an exchange–correlation functional (`\term`) that must be approximated; B3LYP is one widely used approximation (name
  it as the database does; no claim about its popularity without a source). The trap: B3LYP's total energy lies below
  CCSD(T)'s (script), which says nothing about which is better (not variational in 18.1's sense; judged through
  differences only). Cost: close to Hartree–Fock's (the methanol slopes, script).
- **Finding the bottom of the surface, as text with Table 2.** Geometry optimization (`\term`): the program moves the
  nuclei downhill on the Born–Oppenheimer surface (19.1 and 11.1, cite) until the forces vanish. Table 2
  (`tab-ch20-cor-geometry`): level of theory, *R*<sub>e</sub>/pm, *θ*/°, and the errors against experiment, for HF/STO-3G,
  HF/cc-pVQZ, B3LYP/cc-pVTZ, MP2/cc-pVTZ, CCSD(T)/cc-pVQZ (and others if they fit), experiment last. Message:
  Hartree–Fock with a large basis makes the bond too short and the angle too wide; correlated methods and B3LYP come
  within about a picometer and a degree (script).
- **Frequencies to compare with a spectrum, as text with the misconception.** From the curvature at the minimum (19.1,
  15.3, cite) the program computes harmonic frequencies; the comparison must be with **experimental harmonic**
  wavenumbers (stored), not with the measured fundamentals, which anharmonicity puts lower (one hedged sentence, no
  pointer); the empirical scale factors of the database fold anharmonicity and method error into one number, which is
  practical but not physics (hedged). Numbers: CCSD(T)/cc-pVTZ and B3LYP/cc-pVTZ harmonics against experimental
  harmonics; Hartree–Fock's too high by several percent (script).
- a **Common misconception** worded as the wrong idea: "It seems natural to expect that a perfect calculation would
  reproduce the bands a spectrometer records." Reply: a calculation of the harmonic frequency returns the curvature of
  the potential-energy curve at its minimum, while a measured band is the fundamental, the step from the lowest to the
  next vibrational level of the real, anharmonic curve; even the experimental harmonic wavenumbers of water lie above
  its fundamentals by about 50 to 190 cm⁻¹ (script), so a computed harmonic frequency must be compared with the
  experimental harmonic one, or scaled. "Not X but rather Y" if it reads naturally. The chapter varies its openers:
  20.1 "It is tempting to think …", 20.2 "Some students picture …", 20.3 "A common reading of …".
- **What each step up costs, as text with Math note 1, Figure 1 and the Worked example.** Methanol's timings (one old
  workstation, said so): time against the number of basis functions on log–log axes for HF, B3LYP, MP2, CCSD and
  CCSD(T) (Figure 1); the slopes between the two largest bases (script) and why the small bases flatten the lines
  (overhead). Then the trade: Table 1's accuracy against Figure 1's cost.
- a **Worked example** (`ex-ch20-cor-cost`): "How much longer would a CCSD(T) calculation take for a molecule twice
  as large?" With the measured slope between the two largest bases (script), the factor 2<sup>slope</sup> (Math note 1),
  against the factor for B3LYP; then what that means for the measured aug-cc-pVTZ time (in hours, script), with the
  caution that a two-point slope on an old machine is a rough guide. What the student would ask: why not always use
  the best method? (The factor.) Your turn: the factor for a molecule three times as large with MP2 (answer in
  brackets).
- **A calculation from start to finish: the worked calculation, as text and a table (or a static block).** The
  outline asks for "input and output (static code)". Constraints: no program is chosen (decision 7) and none is
  installed, so **no output may be presented as the output of a program run for the book**, and no program's input
  syntax may be imitated. Recommended form: a short input described as a list or a table, program-neutral (molecule
  and starting geometry, charge and spin, method, basis, tasks: optimize, then frequencies), and the results as a
  table of the database's B3LYP/cc-pVTZ structure and harmonic frequencies, labeled "results of this method and basis
  from a benchmark database", with the checks a student would make against experiment (bond length, angle,
  frequencies, the absence of imaginary frequencies at a true minimum, said in words). If the kernel `verbatim`
  environment passes the checks of §9, you may set the program-neutral input as a five-to-ten-line block; it must not
  look like any real program's syntax. In your note, say exactly which block and table must be replaced by a real
  run once the part editor chooses the program, and that the replacement must keep the same checks.
- an **In practice** box (`\begin{practice}{When the calculation will not run}`, title yours): the outline's passage,
  in this order and no further. The book's setup instructions are complete without any assistant (say so first,
  without pointing to a page that does not exist: "the setup instructions for the course's program"). When something
  goes wrong, a free AI chat assistant can help: paste the command or the error message into the chat, and copy the
  suggested fix back; it should never be given control of the computer, it needs no paid plan, and no product is
  named, because products change. The numbers come from the quantum chemistry program, never from the assistant, and
  the student checks them: the computed geometry against an experimental structure (water's 95.8 pm and 104.5° from
  the script) and the frequencies against a measured spectrum (with the harmonic caution above). The box's number is
  that check. Keep it calm and practical, with no claims about how reliable assistants are (none is sourced).

Box count: Worked example, Common misconception, In practice, plus one Math note; never two of a type adjacent
(misconception and Worked example are separated by the cost text, the Worked example and the In practice box by the
worked calculation). No A look back, no historical image.

Figures (one, optionally two):

1. **The most accurate methods grow most steeply in cost** (`fig-ch20-cor-cost`): wall-clock time against the number
   of basis functions for methanol, logarithmic axes, five methods (or three, HF, MP2 and CCSD(T), if five crowd one
   column), measured on one workstation as the registry entry describes; labels on the lines; the slope between the two
   largest bases written beside each line (from the script). Brand colors with fixed dash patterns
   (`spec/figures_and_accessibility.md` §3; five series exceed the four-series palette: use three, or markers in
   addition to dashes, and say so in your note). Caption: "measured single-point times … on one older workstation; the
   slopes are measured, not the formal scaling of the methods". Long description: the times at the smallest and
   largest basis for each method, in words.
2. **Optional: water's computed bond length and angle against experiment** (`fig-ch20-cor-geometry`): points for each
   level of theory in the (*R*<sub>e</sub>, *θ*) plane with the experimental point marked; only if it carries Table 2's
   message better than the table; otherwise keep the table.

Each figure with caption (finding first), alt text and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: water's correlation energy within cc-pVTZ for MP2 and CCSD(T) in kJ mol⁻¹, and the share MP2
recovers; the error of each method's bond length and angle against experiment, and which level you would trust for a
molecule of similar size; the slope of a log–log line through two stated timings (Math skill: slopes on logarithmic
axes, cite 10.1) and the factor for doubling *N*; scaling a computed harmonic frequency with the database's factor and
comparing with the fundamental; why a B3LYP total energy cannot be compared with a CCSD(T) one. **The required
Practice item** (`prc-ch20-cor-run`, a full item with a worked solution): run a geometry optimization and a frequency
calculation of water with the program your course uses, following its setup instructions, with or without a free AI
chat assistant for problems along the way; record the level of theory, the optimized bond length and angle, the three
harmonic wavenumbers, and what you checked and how (geometry against the experimental structure, frequencies against
the experimental harmonic values and the measured fundamentals, the absence of imaginary frequencies, any error message
and how it was resolved, and which numbers came from the program). Its "solution" gives the reference values the
student's numbers should approach for a stated level (the database's B3LYP/cc-pVTZ values from the script, and the
experimental values), the checks a good record contains, and the size of difference that would point to a mistake (for
example a bond length far from 96 pm), without pretending to know the student's output. Challenges 1–3, for example:
estimate, from Figure 1's slopes, the largest molecule (in basis functions) for which each method stays under a stated
time on the measured machine, and why the answer changes on a modern computer (hedged: speed changes the constant, not
the slope); the correlation energy's growth with the basis and what a basis-set limit would be (qualitative unless you
compute an extrapolation and say how); from Tables 1 and 2, argue which level of theory gives the best accuracy per unit
cost for water's geometry. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(atmospheric water, the laboratory, materials). Avoid normal-mode analysis and selection rules (Part IV), Hartree–Fock
details (20.3), and anything about a specific program or AI product.

**Interactives.** None in the text. In your note, name where one would go: a cost-and-accuracy explorer in which the
student picks a method and a basis for water and sees the geometry error, the frequency error and the measured time
(Tables 1–2 and Figure 1 are its static equivalent); and, once the program is chosen, a runnable notebook of the worked
calculation (the candidate the outline names).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together, and put long
qualifications after it rather than between subject and verb or verb and object; short fronted phrases and varied
sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** The mean field misses the energy of electrons avoiding each other: how do calculations recover it,
  what do they then predict well, and how does a student know whether to trust a computed number?
- **Answer:** Perturbation theory and coupled cluster add the correlation energy step by step at a steeply rising cost,
  while density functionals reach it more cheaply through the electron density with an approximate functional; at
  good levels of theory the structure of water comes within about a picometer and a degree of experiment and its
  harmonic frequencies within a few percent, and a student trusts a number only after checking it against a measured
  structure or spectrum.
- **Steps** (one per subsection):
  1. The energy of electrons avoiding each other (correlation energy).
  2. A ladder of better methods (MP2, CCSD, CCSD(T), Table 1).
  3. The density instead of the wavefunction (density functional theory).
  4. Finding the bottom of the surface and frequencies to compare with a spectrum (Table 2, the misconception).
  5. What each step up costs (Figure 1, Math note, Worked example).
  6. A calculation from start to finish, and when it will not run (the worked calculation, the In practice box).
- **Entry: a striking number.** The energy that Hartree–Fock misses for one water molecule is less than half a percent
  of its total energy, yet it is comparable to the whole energy needed to take the molecule apart into atoms (both from
  the script: the basis-limited correlation energy against the atomization enthalpy, cite 3.2). By the end of the first
  page the reader knows that the section will show how that energy is recovered, what it buys and what it costs. The
  other Chapter 20 entries differ: 20.1 a puzzle (water's two lone-pair bands), 20.2 a number the book already has
  (benzene's stabilization) with Hückel's 1931 work, 20.3 the method itself.

## 12. What the book already has (`work/book_map.md`, Chapters 0–12)

Cite by label; never teach again; never reuse an earlier worked example.

- **10.1** (`sec-ch10-rates`): Figure 10.2 (`fig-ch10-rat-loglog`), "On logarithmic axes the initial rate rises along a
  straight line whose slope is the order", Eq. 10.3 (`eq-ch10-rat-log`) and the Math note on the rules of logarithms
  (`\ln(xy)=\ln x+\ln y`, `\ln x^a=a\ln x`). **Your Math note cites it** and adds only the reading of a cost slope; do
  not re-teach the logarithm rules. 10.1 also has an In practice box ("Methane and the hydroxyl radical"): unrelated.
- **3.2** (`sec-ch03-formation`): water's enthalpy of atomization (`s32-at-h2o`, term "enthalpy of atomization") for the
  entry's comparison (recompute, cite); reaction enthalpies from formation enthalpies (Eq. 3.6, `eq-ch03-frm-sum`) for
  what a computed reaction energy is compared with.
- **0.3** (`sec-ch00-estimates`): "an approximation stated with its condition is a result"; the misconception that an
  approximation is an error (**taken**). Cite in a clause when you say that every method is a stated approximation.
- **11.1** (`sec-ch11-collisions`): potential-energy surface (term) and the activated complex; a geometry optimization
  finds a valley of that surface (cite in a clause); barriers (activated complexes) are a natural application of
  calculations, which you may name in one clause without numbers.
- **0.1** (`sec-ch00-units`): energies on the scale of *RT*: if you compare the correlation energy with *RT*, cite it
  (and use *k*<sub>B</sub>*T* per molecule or *RT* per mole explicitly; *R* is the gas constant there, not a distance).

Molecules and data already used elsewhere: water as a substance throughout Part I, its atomization (3.2); methanol as a
fuel and in thermochemistry (3.1, 3.2: Example 3.2 is a methanol reactor, **taken**, unrelated). In Part III (parallel,
cite only): water's measured photoelectron energies (20.1), its Hartree–Fock energies and orbital energies (20.3); water's
vibrations are Part IV's (22.5). Nothing on correlation, density functionals, computed geometries or computational cost
exists before this section.
