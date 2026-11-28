# Section packet: 23.2 Fluorescence and phosphorescence

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s232/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 23.2 *Fluorescence and phosphorescence*, Chapter 23 *Electronic spectroscopy*, the
  second of three sections. It delivers the second part of the chapter's "Why it matters" (the glow of
  a fluorescent protein in a living cell).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 250 words on the lead and the entry; 500 on the Jablonski diagram with
  Figure 1; 200 on the misconception; 400 on Kasha's rule, the Stokes shift and the mirror image; 500
  on lifetimes and quantum yields with the Math note; 350 on the Worked example; 450 on quenching with
  Figure 2; 400 on energy transfer with its Math note and Figure 3; 150 on the In practice box.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 23.2 | Fluorescence and phosphorescence | 4 | The Jablonski diagram; internal conversion, fluorescence, intersystem crossing and phosphorescence; Kasha's rule and the Stokes shift; lifetimes and quantum yields; quenching and the Stern–Volmer plot; Förster resonance energy transfer as a molecular ruler | Competing first-order processes: rate constants add; the steepness of a 1/*r*<sup>6</sup> dependence |

- **Section structure** (`outline/part4_sections.md`, approved): Key idea "An excited molecule loses
  its energy through competing first-order paths, emission, internal conversion and intersystem
  crossing, so lifetimes and quantum yields are rate constants in disguise." Entry: a green fluorescent
  protein absorbs blue light and emits green, a few nanoseconds later; both the color shift and the
  delay are read from one diagram. Five subsections, kept in this order (§10). The Key idea may be
  reworded (at most about 30 words), not changed in substance.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("Jablonski diagram",
  "Kasha's rule", "Stokes shift", "Stern–Volmer plot", "Förster resonance energy transfer"); rename only
  borrowed wording. From memory, not from a checked contents page (the style checker checks): Atkins
  17B "Decay of excited states" has "Fluorescence and phosphorescence" and "Dissociation and
  predissociation"; its photophysics topic has "Quenching" and "Resonance energy transfer". The
  section title is the standard name and stays; do not use "Decay of excited states" or "Resonance energy
  transfer" alone as a subsection heading. The working titles below are better.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the colors of dyes and
  gemstones, the glow of a fluorescent protein in a living cell, and the laser in a barcode scanner all
  begin with an electron moving to a higher orbital and differ in what happens next." **You deliver
  the second part**: GFP's glow, and what happens next in general. Do not repeat the opener's sentence;
  refer back to it in a clause at most.

## 2. Neighbors

**Before and after this section (Chapter 23):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 23.1 | Electronic transitions in molecules | 4 | Term symbols of diatomic molecules in brief (Σ, Π; multiplicity; the g and u of Section 19.3; O<sub>2</sub>'s triplet ground state named); selection rules; the Franck–Condon principle and vibrational structure; chromophores: π → π\*, n → π\*, d–d and charge-transfer transitions (β-carotene's color from Section 20.2 revisited); colors of transition-metal complexes, qualitatively | The square of an overlap integral as a relative intensity |
| 23.3 | Lasers and photochemistry | 4 | Stimulated emission and population inversion; three- and four-level lasers; coherence and monochromaticity; pulsed lasers for fast kinetics (Section 10.1); photochemical reactions: quantum yield of a reaction, ozone formation and destruction in the stratosphere, retinal isomerization in vision | Steady-state rate equations for level populations |

23.1 and 23.3 are written at the same time and are placeholders in SB. Cite 23.1
(`sec-ch23-transitions`) for the Franck–Condon principle and vibrational structure of a band (your
mirror image rests on it), chromophores and the spin selection rule in molecules; cite 23.3
(`sec-ch23-lasers`) only if you use its one forward pointer (below). Their planned Key ideas (not
final): 23.1, an electronic transition happens at a fixed nuclear geometry, so the band's vibrational
structure measures how much the bond changes in the excited state; 23.3, a laser needs more molecules in
an upper level than in a lower one, which stimulated emission then amplifies, and light can also drive
reactions, with a quantum yield counting product per photon. From Chapter 22 you lean on 22.1
(`sec-ch22-light`): absorption, spontaneous emission, the Beer–Lambert law and lifetime broadening.

**Who owns what in Part IV.** All fourteen sections are written in parallel, each in its own sandbox.
Cite the others only by section label, never their equations, figures, tables, boxes or `\val` keys.
The owners in this table are the same in all six Chapter 23–24 packets.

| Topic | Owner |
| --- | --- |
| Symmetry operations, point groups, polarity and chirality | 21.1 (`sec-ch21-pointgroups`) |
| Representations, characters, the C<sub>2v</sub> and C<sub>3v</sub> tables, the labels a<sub>1</sub>, b<sub>1</sub>, b<sub>2</sub> | 21.2 (`sec-ch21-characters`) |
| Integrals that vanish by symmetry; direct products; normal-mode species, infrared and Raman activity; the symmetry argument behind electronic selection rules; weak "forbidden" bands through vibronic coupling (qualitatively) | 21.3 (`sec-ch21-selection`) |
| Absorption, spontaneous and stimulated emission; Raman in outline; the Beer–Lambert law as spectroscopists use it, absorbance *A*, molar absorption coefficient *ε*; the transition dipole moment **μ**<sub>fi</sub>; level populations from the Boltzmann factor; Doppler and lifetime broadening | 22.1 (`sec-ch22-light`) |
| Rotational spectra, *B̃* | 22.2 (`sec-ch22-rotation`) |
| Δ*v* = ±1, anharmonicity *x*<sub>e</sub>, Morse levels, overtones, Birge–Sponer | 22.3 (`sec-ch22-vibration`) |
| P and R branches; Raman scattering, polarizability; nuclear spin statistics, briefly | 22.4 (`sec-ch22-bands`) |
| Normal modes, 3*N* − 6; exclusion rule; group frequencies; greenhouse gases | 22.5 (`sec-ch22-normalmodes`) |
| Molecular term symbols (Σ, Π, Δ; 2*S* + 1; g and u; + and −) and the state letters X, A, a; O<sub>2</sub>'s three lowest states named; electronic selection rules of diatomic molecules and the Laporte rule; the Franck–Condon principle, vertical transitions, vibrational progressions, Franck–Condon factors; chromophores; π → π\*, n → π\*, d–d and charge-transfer transitions; complementary colors; colors of transition-metal ions and of a gemstone (ruby) qualitatively; β-carotene's band shape | 23.1 (`sec-ch23-transitions`) |
| **Jablonski diagram; S<sub>0</sub>, S<sub>1</sub>, T<sub>1</sub>; vibrational relaxation, internal conversion, intersystem crossing, fluorescence, phosphorescence; Kasha's rule, Stokes shift, mirror image; fluorescence lifetime, quantum yield (the general term), radiative and nonradiative rate constants; quenching, Stern–Volmer; FRET, Förster distance; GFP's absorption and emission** | **23.2** (`sec-ch23-fluorescence`) |
| Population inversion, pumping, gain; three- and four-level lasers; the ruby laser of 1960 (its emitting level and red line); He–Ne and neodymium lasers; coherence, monochromaticity; pulsed lasers for kinetics; photochemical reactions, the quantum yield of a reaction, counting photons; chain reactions with yields above one; the Chapman cycle and stratospheric ozone; retinal isomerization | 23.3 (`sec-ch23-lasers`) |
| Nuclear spin, *I*, *m*<sub>*I*</sub>; nuclear magneton, nuclear *g*-factor, magnetogyric ratio *γ*; levels in a field, the resonance condition; Larmor frequency and precession (first in the book); population difference and sensitivity | 24.1 (`sec-ch24-nuclear`) |
| Shielding constant *σ*, chemical shift *δ*; typical shifts; spin–spin coupling, *J*; first-order multiplets; equivalence; second-order spectra briefly; exchange and coalescence | 24.2 (`sec-ch24-shifts`) |
| Net magnetization, rotating frame, 90° and 180° pulses; free-induction decay and the Fourier transform; *T*<sub>1</sub>, *T*<sub>2</sub>; MRI and its contrast; EPR: *g*-values, hyperfine coupling, radicals and spin labels | 24.3 (`sec-ch24-pulsed`) |

So in this section: absorption and spontaneous emission are 22.1's (use, cite, no `\term`); the
Franck–Condon factor and the vibrational structure of a band are 23.1's (your mirror image cites them in
a clause); the term **quantum yield** is yours (`\term`, in its general sense, events of one kind per
photon absorbed, then applied to fluorescence), and 23.3 extends it to reactions without a second
`\term`. Stimulated emission and lasers are 23.3's: say nothing about them. Your figures are your own;
23.3 draws its own laser level schemes.

**Chapter 23's shared examples, so that no calculation is done twice.** 23.1: β-carotene's band,
O<sub>2</sub>'s states, the Franck–Condon molecules (I<sub>2</sub>, N<sub>2</sub><sup>+</sup>), the chromophore table, ruby's color.
**23.2: GFP (entry and, recommended, the Worked example), one second fluorophore for the Your turn
(fluorescein or quinine, as the registry stores), one quenching system, one FRET pair.** 23.3: ruby,
He–Ne and neodymium lasers, a photon-counting case, a photochemical chain, the Chapman cycle, retinal.
Molecular oxygen as a quencher of excited states is yours, in a clause, if your quenching system uses
it; singlet oxygen's energy is 19.3's and 23.1's.

**Chapter-wide rules for Chapters 23 and 24** (all six packets carry them):

- **Units.** Wavelengths in nm; wavenumbers in cm⁻¹; photon and transition energies in eV, with
  kJ mol⁻¹ beside them where a Part I or Part III quantity is compared (1 eV per molecule corresponds to
  *eN*<sub>A</sub>, computed from `constants.e` and `constants.N_A`); lifetimes in ns, ps or ms as fits; rate
  constants of first-order steps in s⁻¹, of quenching in L mol⁻¹ s⁻¹; magnetic fields in T (mT in
  EPR); NMR frequencies in MHz, couplings in Hz, shifts in ppm; relaxation times in ms or s.
- **Part III conventions.** Vectors with `\vect{}` (**μ**, **B**, **M**). Constants in the text at four
  figures; more digits only inside a chain that needs them, said where it happens. Measured ionization
  energies at 0.001 eV. Four-digit numbers ungrouped (2500, not 2,500; thousands commas in prose from 10,000 up; see
  `writer_common_v4.md`). Never a `\val` key whose value has a thousands comma inside `\SI` or `\num`:
  write `\val{key}~\si{unit}`, and run `python -I tools/si_comma_check.py SB` before your final builds.
- **Measured, computed by our script, or computed elsewhere:** text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs.
- **Symbols not yet in `spec/notation.md`** are proposed in your note in the format of §9, in the
  forms of §4 below.
- **History** (names, dates, "first") only with a checked source in the registry's `history` section.
- **Proportion.** The editor-in-chief removed an overgrown In practice box and a figure from Part III:
  keep boxes short, and let every figure do one job.

## 3. Prerequisites the reader brings

General chemistry: fluorescence and glow-in-the-dark as words; singlet and triplet perhaps not.
Part II: first-order decay, half-life and the lifetime 1/*k* (10.2); the sum of rate constants in an
approach to equilibrium (10.3); the steady-state approximation (10.5); encounter-limited reactions and
the diffusion-controlled rate constant (12.2), which also introduced GFP as a label in living cells.
Part III: photon energies (13.2, 0.1); spin, singlet, triplet, Δ*S* = 0 and the slow intercombination
line of mercury (17.3, 18.4); vibrational levels (15.3). Part IV (parallel): absorption, spontaneous
emission, the Beer–Lambert law (22.1); Franck–Condon factors and chromophores (23.1).

## 4. Notation (`spec/notation.md`)

**Listed:** *k* rate constant (§4); *t*<sub>1/2</sub> (§4); *λ*, *ν* (§5); *ν̃* in cm⁻¹, *A*, *ε* (§6);
*h*, *c*, *e*, *N*<sub>A</sub>, *k*<sub>B</sub> (§2); [Q] amount concentration (§3, *c*<sub>B</sub> or [B]); *D* and *η* if you
recall 12.2's diffusion-controlled rate constant (§4; *η* is viscosity, so it is not available for an
efficiency).

**Not in notation.md; use these forms and list them in your note:**

- **State labels:** upright S<sub>0</sub>, S<sub>1</sub>, S<sub>2</sub>, T<sub>1</sub> (`\mathrm{S}_1`, `\mathrm{T}_1`) for the ground singlet,
  the excited singlets and the lowest triplet of a polyatomic molecule, said once. They are labels, not
  quantities: the italic entropy *S*, total spin *S* (18.4) and temperature *T* stay italic, and
  Chapter 24's relaxation times *T*<sub>1</sub>, *T*<sub>2</sub> are italic quantities in another chapter.
- **Rate constants of the excited state:** *k*<sub>F</sub> (fluorescence, the radiative rate constant of S<sub>1</sub>),
  *k*<sub>IC</sub> (internal conversion), *k*<sub>ISC</sub> (intersystem crossing), *k*<sub>P</sub> (phosphorescence), *k*<sub>q</sub>
  (quenching, second order), *k*<sub>T</sub> (energy transfer), upright subscripts. Avoid *k*<sub>r</sub> and
  *k*<sub>nr</sub> as symbols (the subscript r reads as "reaction" in Part I's Δ<sub>r</sub>); "the nonradiative rate
  constants" in words, or *k*<sub>IC</sub> + *k*<sub>ISC</sub>.
- ***τ*** for the lifetime of the excited state, 1/(sum of its first-order rate constants), and *τ*<sub>0</sub>
  without quencher. 10.2 called 1/*k* "the lifetime" and 10.3 used *τ* for a relaxation time
  (`eq-ch10-seq-tau`); yours is the same idea, said in a clause.
- ***Φ*<sub>F</sub>** for the fluorescence quantum yield (and *Φ*<sub>P</sub> if you need phosphorescence's);
  ***Φ*<sub>T</sub>** for the efficiency of energy transfer (the quantum yield of transfer). Not *E* (energy)
  and not *η* (viscosity, which 12.2's *k*<sub>d</sub> uses). Name "FRET efficiency, often written *E*" once in
  words if helpful. *Φ* is the work function in 13.2 (`eq-ch13-pho-einstein`): a different chapter,
  but say nothing that invites the confusion.
- ***r*** for the donor–acceptor distance and ***R*<sub>0</sub>** for the Förster distance (the distance at
  which transfer and the donor's own decay are equally fast). *R* alone is the gas constant and
  *R*<sub>e</sub> a bond length (19.1); neither appears here, but keep *R*<sub>0</sub> always with its subscript.
- **Wavelengths of the two bands:** *λ*<sub>abs</sub> and *λ*<sub>em</sub> (upright subscripts), and the Stokes shift as
  a difference of wavenumbers, *ν̃*<sub>abs</sub> − *ν̃*<sub>em</sub>, in cm⁻¹.
- **Concentrations:** [Q] for the quencher; [S<sub>1</sub>] for the concentration of excited molecules, if an
  equation needs it.

**Collisions:** *k*<sub>B</sub> against the rate constants (always with the subscript); *τ* (lifetime here; the
reduced temperature *τ* of 2.3 is proposed only for Part I); *Φ* (above); *r* and *R*<sub>0</sub> (above);
*T*<sub>1</sub> upright label against *T* temperature (above); *E* energy (never the efficiency here).

**Terms** (`\term` once each): Jablonski diagram, vibrational relaxation, internal conversion,
intersystem crossing, fluorescence, phosphorescence, Kasha's rule, Stokes shift, mirror-image rule (or
unbolded), fluorescence lifetime, quantum yield, quenching, Stern–Volmer equation (or plot), Förster
resonance energy transfer (FRET), Förster distance. Do not `\term` singlet, triplet,
intercombination line (18.4), first-order reaction, half-life (10.2), relaxation time (10.3),
diffusion-controlled rate constant (12.2), spontaneous emission (22.1), Franck–Condon factor (23.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Read the Chapter 21–22 notes (`work/ch21/registry_values.md`, check
`work/ch21/flags_registry.json`) for any key you share with 22.1. Earlier notes you may need:
`work/ch13/registry_values.md`. No values are copied into this packet; the data you need:

- **GFP:** absorption and emission maxima, fluorescence quantum yield and lifetime of one named variant
  in one stated medium. 12.2 used `species.GFP_S65T.diffusion_saline_swaminathan` for its diffusion; if
  the Chapter 23 agent adds the optical data under the same species (S65T, or EGFP), use that variant
  throughout and say which in the text once.
- **A second fluorophore** (fluorescein in base, quinine in acid, or as stored): quantum yield and
  lifetime, for the Your turn and a Practice item.
- **Quenching:** a measured Stern–Volmer data set (quencher concentrations with intensity or lifetime
  ratios) for one fluorophore–quencher pair, with temperature and solvent; or, failing that, a stored
  *k*<sub>q</sub> and *τ*<sub>0</sub> from which the script computes the line (then Figure 2 says "computed from the
  stored constants", and no points are drawn as if measured). For the comparison with the encounter
  limit, the solvent's viscosity (the key 12.2 used, or the Chapter 23 agent's).
- **FRET:** the Förster distance of one named donor–acceptor pair, and the numbers of the In practice
  experiment (a DNA or protein ruler; history source if a "first" is told).
- **Phosphorescence** (one clause or a Practice item): a stored triplet lifetime of one named molecule,
  if the registry has one.
- **Constants:** `constants.h`, `c`, `e`, `N_A`, `k_B`.

**Missing, probably.** Measured emission spectra as curves (a mirror-image figure would need both
spectra of one dye; none is planned). A value you need that is not there is proposed in your note with
its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s232-…}` from `compute/ch23/ch23_02.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *
and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **Competing first-order processes: rate constants add** (Math note, outline). When several
  first-order steps drain one species, −d[S<sub>1</sub>]/d*t* = (*k*<sub>F</sub> + *k*<sub>IC</sub> + *k*<sub>ISC</sub>)[S<sub>1</sub>], so the decay
  is the single exponential of 10.2 (`eq-ch10-tim-first`, cite) with the sum as its rate constant, and
  each path takes the share *k*<sub>i</sub>/Σ*k*. Two to four sentences, where the lifetime equation
  (`eq-ch23-flu-tau`) first appears; 10.3's sum of the forward and reverse constants is the same
  arithmetic in another setting (one clause, cite).
- **The steepness of a 1/*r*<sup>6</sup> dependence** (Math note, outline): doubling a distance divides a
  1/*r*<sup>6</sup> rate by 2<sup>6</sup> = 64, so the transfer efficiency falls from nearly one to nearly zero over a
  factor of about four in distance around *R*<sub>0</sub> (the numbers from the script); this is why the
  method works as a ruler only between about half and twice *R*<sub>0</sub> (hedged). One to three sentences.

The Stern–Volmer equation needs no new Math note (it is the same sum with one more term); a Challenge
can derive it with 10.5's steady-state approximation (cite `eq-ch10-mec-ss`).

## 7. References to imitate for form, not content

`book/src/ch10_02.tex` and `book/src/ch10_03.tex` (first-order decay, lifetimes and a sum of rate
constants, with computed figures), `book/src/ch12_02.tex` (the encounter limit, GFP in a cell),
`book/src/ch18_04.tex` (Figure 18.6, a level diagram drawn from tabulated levels with allowed lines),
`book/figures/src/ch19_03_mo.tex` (a TikZ level diagram), their practice and solution files, and
`book/compute/ch10/ch10_03.py`, `book/compute/ch12/ch12_02.py` (if present). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch23_02.tex` | replace the placeholder; starts `\section{Fluorescence and phosphorescence}\label{sec-ch23-fluorescence}` (numbers as 23.2) |
| `SB/src/ch23_02_practice.tex` | `\practicegroup{sec-ch23-fluorescence}`, then `\practiceitem{prc-ch23-flu-…}{…}` and `\challengeitem{chl-ch23-flu-…}{…}` |
| `SB/src/ch23_02_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch23/ch23_02.py` | every number; writes `SB/compute/out/ch23_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch23_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch23/23-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P23.n and C23.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro may not be defined in SB yet: then end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `flu-`: `eq-ch23-flu-…`, `fig-ch23-flu-…`,
`tab-ch23-flu-…`, `ex-ch23-flu-…`, `der-ch23-flu-…`, `prc-ch23-flu-…`, `chl-ch23-flu-…`. `\val` keys
start with `s232-`. Number the lifetime as the inverse sum (`eq-ch23-flu-tau`), the quantum yield
(`eq-ch23-flu-yield`), the Stern–Volmer equation (`eq-ch23-flu-sv`) and the transfer efficiency
(`eq-ch23-flu-fret`); 23.3 and later sections may cite them. Do not edit the chapter file
`SB/src/ch23.tex`, the opener stub, the placeholders, Chapters 0–22, the style files or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s232.js` and set its `FILTER` line there to
`/^(Ch23\.S2|Ch23|Ch23\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s232/html/index.html SB\audit_s232.js SB\axe_s232.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s232/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s232/src/ch23_02.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
state labels S<sub>1</sub> and T<sub>1</sub>, the subscripted rate constants and the (*r*/*R*<sub>0</sub>)<sup>6</sup> fraction sensibly, and
that a long sum of rate constants in running text breaks at 320 px (separate math pieces). **Figure 1
is a schematic** (TikZ, built with the pipeline in `spec/figures_and_accessibility.md` §1): every
schematic gets a human editor's review; keep it clean, test it at column width, tell processes apart by
line style (straight for radiative, wavy or dashed for nonradiative) and by label, never by color
alone, and give it a long description that lists every level and every arrow. Wait for every build to
finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: lifetime, quantum yield, Stern–Volmer, transfer efficiency).
In this order:

- **Lead, as text.** After the entry (§11): within picoseconds of absorbing, a molecule slides to the
  lowest level of its first excited singlet, and from there several first-order paths compete for it,
  light (fluorescence), heat (internal conversion) and a spin flip to the triplet (intersystem
  crossing), whose rate constants fix both the delay and the share of photons returned; a quencher or a
  nearby acceptor adds one more path, which measures a concentration or a distance.
- **The Jablonski diagram, as text with Figure 1 and the misconception.** The **Jablonski diagram**
  (`\term`): S<sub>0</sub>, S<sub>1</sub>, S<sub>2</sub> and T<sub>1</sub> with their vibrational levels; absorption from S<sub>0</sub> (22.1 and
  23.1, cite); **vibrational relaxation** (`\term`) to the bottom of S<sub>1</sub> by collisions with the solvent;
  **internal conversion** (`\term`) between states of the same multiplicity; **intersystem crossing**
  (`\term`) between singlet and triplet, slow because it breaks the spin rule (18.4's Δ*S* = 0, cite) and
  allowed only through spin–orbit coupling, as mercury's intercombination line is (18.4, cite);
  **fluorescence** (`\term`), emission S<sub>1</sub> → S<sub>0</sub> with no change of spin; **phosphorescence**
  (`\term`), emission T<sub>1</sub> → S<sub>0</sub>, spin-forbidden and therefore slow. Why the triplet lies below the
  singlet of the same configuration: Hund's first rule (18.4, cite), one clause. Orders of magnitude of
  the times, if the registry sources them; otherwise relative words with a hedge.
- **Figure 1** (`fig-ch23-flu-jablonski`, TikZ schematic, flag for human review): S<sub>0</sub>, S<sub>1</sub>, S<sub>2</sub>, T<sub>1</sub>
  as thick lines with thin vibrational levels, the singlets in one column and T<sub>1</sub> offset to the right
  and lower than S<sub>1</sub>; straight arrows for absorption, fluorescence and phosphorescence, wavy or dashed
  arrows for vibrational relaxation, internal conversion and intersystem crossing; labels on every
  arrow. Energies schematic, said in the caption. Message: emission comes from the bottom of S<sub>1</sub> or
  T<sub>1</sub>, whatever level absorption reached. Long description: every level and every arrow, in order.
- a **Common misconception** worded as the wrong idea: "Some students picture phosphorescence as
  fluorescence that is simply slower." (Avoid "simply" in your own prose; inside the italic statement it
  belongs to the wrong idea, or reword: "… as fluorescence that happens to take longer.") Reply: the two
  differ in the state that emits, not only in time; phosphorescence starts from a triplet reached by
  intersystem crossing, and its slowness is the spin rule bending; a heavy atom or oxygen speeds up
  both crossing steps (hedged, one clause). The chapter varies its openers: 23.1 "It is tempting to
  think …", 23.2 "Some students picture …", 23.3 "A common reading of …".
- **Emission from the lowest excited state, as text.** **Kasha's rule** (`\term`): emission comes from
  the lowest excited state of a multiplicity, because internal conversion and vibrational relaxation
  from higher states are far faster than emission (hedged; one clause on rare exceptions at most, named
  only with a source). The **Stokes shift** (`\term`): emission lies at longer wavelength than
  absorption, because the molecule absorbs from the bottom of S<sub>0</sub> into upper vibrational levels of S<sub>1</sub>
  and emits from the bottom of S<sub>1</sub> into upper vibrational levels of S<sub>0</sub> (23.1's Franck–Condon
  factors, cite), and the solvent rearranges around the excited molecule (hedged); compute GFP's shift
  in cm⁻¹ and eV from the stored maxima, which closes the first half of the entry. The mirror image
  (`\term` mirror-image rule, or unbolded): when the vibrational spacings of S<sub>0</sub> and S<sub>1</sub> are alike, the
  emission band is the absorption band reflected about the 0–0 line; words only, no figure.
- **Lifetimes and quantum yields, as text with the Math note and the Worked example.** The decay of S<sub>1</sub>
  after a short flash (10.1's flash photolysis, cite in a clause) is first order with the sum of the
  rate constants (Math note, §6): *τ* = 1/(*k*<sub>F</sub> + *k*<sub>IC</sub> + *k*<sub>ISC</sub>) (`eq-ch23-flu-tau`), the
  **fluorescence lifetime** (`\term`). The **quantum yield** (`\term`), photons emitted per photon
  absorbed, is the radiative share, *Φ*<sub>F</sub> = *k*<sub>F</sub>/(sum) = *k*<sub>F</sub>*τ* (`eq-ch23-flu-yield`).
  Limiting cases: *Φ*<sub>F</sub> → 1 when the nonradiative paths vanish, so the lifetime reaches its longest,
  1/*k*<sub>F</sub>; a fast competitor shortens the lifetime and lowers the yield together. The measured pair
  (*τ*, *Φ*<sub>F</sub>) gives every rate constant, which is the Key idea. The delay of the entry is *τ* (closes the
  second half of the entry).
- a **Worked example** (`ex-ch23-flu-gfp`): "How fast does an excited GFP molecule emit, and how fast
  does it lose its energy as heat?" From the stored *τ* and *Φ*<sub>F</sub> of GFP: *k*<sub>F</sub> = *Φ*<sub>F</sub>/*τ* and the
  nonradiative sum (1 − *Φ*<sub>F</sub>)/*τ*; the fraction of molecules still excited after a stated time
  (10.2's exponential). What the student would ask: does a longer lifetime mean brighter emission? (No:
  only if the extra time comes from slower nonradiative paths.) Your turn: the second fluorophore
  (§2), answer in brackets from the script.
- **Quenching, as text with Figure 2.** A **quencher** Q (`\term` quenching) adds a path with
  pseudo-first-order rate constant *k*<sub>q</sub>[Q] (10.1's isolation, cite in a clause). The
  **Stern–Volmer equation** (`\term`), *Φ*<sub>F,0</sub>/*Φ*<sub>F</sub> = *τ*<sub>0</sub>/*τ* = 1 + *k*<sub>q</sub>*τ*<sub>0</sub>[Q]
  (`eq-ch23-flu-sv`), from the sum of rate constants in two lines; a straight line in [Q] whose slope
  is *k*<sub>q</sub>*τ*<sub>0</sub>. From the slope and the stored *τ*<sub>0</sub>, *k*<sub>q</sub>; compare it with 12.2's
  diffusion-controlled rate constant at the solvent's viscosity (`eq-ch12-dif-kd`, cite; recompute in your
  script): a *k*<sub>q</sub> near that limit means quenching at nearly every encounter (hedged). Equal
  intensity and lifetime ratios mark collisional quenching; one sentence that a ground-state complex
  lowers the intensity without changing the lifetime, if it helps.
- **Figure 2** (`fig-ch23-flu-sv`, matplotlib): *Φ*<sub>F,0</sub>/*Φ*<sub>F</sub> (or *I*<sub>0</sub>/*I*) against [Q] for the stored
  system, measured points with the fitted line, or the computed line alone (§5), said in the caption.
  Message: the ratio rises in a straight line whose slope is *k*<sub>q</sub>*τ*<sub>0</sub>. CSV of the plotted data.
- **A ruler for nanometers, as text with the Math note and Figure 3.** **Förster resonance energy
  transfer** (`\term`, FRET): an excited donor hands its energy to a nearby acceptor without a photon,
  through the interaction of their transition dipoles (22.1's transition dipole, cite; no derivation),
  at a rate *k*<sub>T</sub> = (1/*τ*<sub>D</sub>)(*R*<sub>0</sub>/*r*)<sup>6</sup>, where *R*<sub>0</sub> is the **Förster distance** (`\term`). With
  the sum of rate constants again, the efficiency *Φ*<sub>T</sub> = 1/[1 + (*r*/*R*<sub>0</sub>)<sup>6</sup>] (`eq-ch23-flu-fret`).
  Limiting cases: one half at *r* = *R*<sub>0</sub>; near one well inside, near zero well outside (Math note,
  §6). What sets *R*<sub>0</sub> (the overlap of the donor's emission with the acceptor's absorption, the donor's
  yield, orientation), one sentence, hedged. Measuring *Φ*<sub>T</sub> from the donor's lifetime with and without
  the acceptor, 1 − *τ*<sub>DA</sub>/*τ*<sub>D</sub>, one sentence (or a Practice item).
- **Figure 3** (`fig-ch23-flu-fret`, matplotlib, computed): *Φ*<sub>T</sub> against *r*/*R*<sub>0</sub> (or against *r* in nm
  for the stored pair), with *R*<sub>0</sub> marked and the range from half to twice *R*<sub>0</sub> shaded or bracketed.
  Message: the efficiency falls from nearly one to nearly zero within a factor of four in distance. CSV.
  If the section runs long, Figure 3 is the one to fold into a sentence with two computed numbers.
- an **In practice** box (`\begin{practice}{…}`), short (about 150 words): FRET as a ruler in one real
  DNA or protein experiment with its stored numbers (donor, acceptor, *R*<sub>0</sub>, a measured efficiency and
  the distance it implies, computed by your script). Registry source required; if none is stored, leave
  the box out and say so in your note.

Box count: Common misconception, Worked example, In practice; a Quick example only if a step needs one.
Never two of a type adjacent. **One forward pointer at most**, and only if it serves: "a molecule whose
excited state is fed faster than it decays can be made to amplify light (Section 23.3)"; 23.3 delivers
it. You may also leave it out.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: the
Stokes shift of the second fluorophore in cm⁻¹ and eV from its stored maxima; the radiative and
nonradiative rate constants of a dye from *τ* and *Φ*<sub>F</sub>; the lifetime and yield at a stated quencher
concentration from *k*<sub>q</sub> and *τ*<sub>0</sub>; *k*<sub>q</sub> from a Stern–Volmer slope, compared with the diffusion limit;
the donor–acceptor distance from a measured FRET efficiency and *R*<sub>0</sub>; the change in efficiency when a
protein's two labels move apart by a stated amount (Math skill only if it helps); the fraction of
triplets left after one stored phosphorescence lifetime, and why removing dissolved oxygen makes a
phosphor glow longer (qualitative). **Challenges** (1–3), for example: the Stern–Volmer equation from
the steady state of S<sub>1</sub> under constant illumination (10.5's approximation, cite); telling collisional
from static quenching by comparing intensity and lifetime ratios; the FRET efficiency from the donor's
lifetimes with and without the acceptor, and the distance it implies, with its sensitivity to a 10
percent error in *R*<sub>0</sub>. Vary contexts (cell biology, sensors, the laboratory, oxygen). Avoid lasers and
stimulated emission (23.3) and term symbols of diatomic molecules (23.1). Each with a full worked
solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a FRET slider that moves
the acceptor along the efficiency curve, or a Stern–Volmer plot with a quencher-concentration slider
updating the decay curve (Figures 2 and 3 are their static equivalents).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** Why does GFP, lit with blue light, glow green a few nanoseconds later, and what decides
  how much of the absorbed light comes back out?
- **Answer:** The excited molecule relaxes within picoseconds to the lowest level of its first excited
  singlet and emits from there, at lower energy than it absorbed; from that level fluorescence,
  internal conversion and intersystem crossing compete as first-order steps, so the lifetime is the
  inverse sum of their rate constants and the quantum yield the radiative share; a quencher or a nearby
  acceptor adds one more step, which measures a concentration or a distance.
- **Steps** (one per subsection):
  1. The Jablonski diagram (the states and the paths between them; the misconception).
  2. Emission from the lowest excited state (Kasha's rule, the Stokes shift, the mirror image).
  3. Lifetimes and quantum yields (rate constants add; the Worked example).
  4. Quenching (the Stern–Volmer line; the encounter limit).
  5. A ruler for nanometers (FRET; the 1/*r*<sup>6</sup> law; In practice).
- **Entry: the result first** (the section structure's). GFP absorbs blue light and emits green, a few
  nanoseconds later (stored maxima and lifetime, from the script, stated in the first paragraph; 12.2
  introduced GFP as a label in living cells, cite in a clause, and the chapter opener names its glow);
  both the color shift and the delay are read from one diagram, which the reader meets next. The other
  Chapter 23 entries differ: 23.1 opens with a striking observation (orange β-carotene, colorless
  benzene), 23.3 with a historical episode (the ruby laser of 1960).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **10.1** (`sec-ch10-rates`): flash photolysis (term), stopped-flow; the In practice box follows OH by
  its fluorescence after a laser flash (context only); `eq-ch10-rat-pseudo` (pseudo-first order).
- **10.2** (`sec-ch10-time`): `eq-ch10-tim-first`, `eq-ch10-tim-half1`; the lifetime 1/*k* in words;
  Figure 10.3 (first-order decay on a log axis).
- **10.3** (`sec-ch10-sequence`): the sum of the rate constants sets the approach (`eq-ch10-seq-tau`);
  relaxation, relaxation time (terms).
- **10.5** (`sec-ch10-mechanisms`): the steady-state approximation `eq-ch10-mec-ss` and its Math note
  (for a Challenge).
- **12.2** (`sec-ch12-liquids`): the diffusion-controlled rate constant `eq-ch12-dif-kd` (term),
  encounter-limited reactions; GFP's diffusion in saline and in cytoplasm, measured by bleaching its
  fluorescence with a laser (`s122-…`; do not reuse its numbers or its example).
- **13.2, 0.1:** *E* = *hν* (`eq-ch13-pho-photon`), `eq-ch00-uni-photon`.
- **18.4** (`sec-ch18-terms`): singlet, triplet, Hund's first rule (triplet lowest), Δ*S* = 0 and its
  reason; the intercombination line of mercury, with its rate many times smaller than the allowed
  line's (the atomic counterpart of phosphorescence; cite, do not repeat its number).
- **17.3** (`sec-ch17-spin`): spin, spin–orbit coupling.
- **11.1** (`sec-ch11-collisions`): solvent cage, encounter (terms), if you mention how a quencher meets
  the excited molecule.

Molecules and data already used elsewhere: GFP's diffusion (12.2), OH fluorescence as a detector
(10.1), mercury's intercombination line (18.4). Nothing on excited-state decay, quantum yields,
quenching or energy transfer exists before Part IV.
