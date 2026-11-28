# Section packet: 23.3 Lasers and photochemistry

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s233/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 23.3 *Lasers and photochemistry*, Chapter 23 *Electronic spectroscopy*, the last of
  three sections. It delivers the third part of the chapter's "Why it matters" (the laser in a barcode
  scanner).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. Five subsections in four pages is tight: a fair split is 250 words on the lead and the
  entry; 450 on inversion with the Math note; 550 on three- and four-level lasers with Figures 1 and 2;
  150 on the misconception; 350 on what makes laser light special; 450 on light-driven reactions; 350
  on the Worked example; 500 on ozone and vision; 150 on the In practice box.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 23.3 | Lasers and photochemistry | 4 | Stimulated emission and population inversion; three- and four-level lasers; coherence and monochromaticity; pulsed lasers for fast kinetics (Section 10.1); photochemical reactions: quantum yield of a reaction, ozone formation and destruction in the stratosphere, retinal isomerization in vision | Steady-state rate equations for level populations |

  The outline's decision 4 places photochemistry here rather than in kinetics, because it needs excited
  states.
- **Section structure** (`outline/part4_sections.md`, approved): Key idea "A laser needs more molecules
  in an upper level than in a lower one, which stimulated emission then amplifies; light can also drive
  reactions, with a quantum yield counting product per photon." Entry: the first laser, a ruby rod in
  1960 (registry history entry), and why it needed three levels. Five subsections, kept in this order
  (§10). The Key idea may be reworded (at most about 30 words), not changed in substance.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("population inversion",
  "three-level and four-level lasers", "quantum yield"); rename only borrowed wording. From memory, not
  from a checked contents page (the style checker checks): Atkins 17C "Lasers" has "Population
  inversion", "Cavity and mode characteristics", "Pulsed lasers", "Time-resolved spectroscopy",
  "Examples of practical lasers"; do not copy those as headings (the standard term "population
  inversion" may appear in your text and in a heading that says more, such as "Turning a population
  upside down"). The working titles below are better.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the colors of dyes and
  gemstones, the glow of a fluorescent protein in a living cell, and the laser in a barcode scanner all
  begin with an electron moving to a higher orbital and differ in what happens next." **You deliver the
  third part**, in a clause where laser light's properties are explained, and only with what the
  registry sources (if it stores which laser early barcode scanners used, name it; otherwise speak of
  lasers in general and say in your note that the opener's example needs a source). Do not repeat the
  opener's sentence.

## 2. Neighbors

**Before this section (Chapter 23):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 23.2 | Fluorescence and phosphorescence | 4 | The Jablonski diagram; internal conversion, fluorescence, intersystem crossing and phosphorescence; Kasha's rule and the Stokes shift; lifetimes and quantum yields; quenching and the Stern–Volmer plot; Förster resonance energy transfer as a molecular ruler | Competing first-order processes: rate constants add; the steepness of a 1/*r*<sup>6</sup> dependence |

23.1 and 23.2 are written at the same time and are placeholders in SB. Cite 23.1
(`sec-ch23-transitions`) for chromophores, the Franck–Condon principle and **ruby's color** (the two
broad d–d absorption bands of Cr<sup>3+</sup> that serve as your pump bands; 23.1 owns them if the registry
stores them, and its writer tells the orchestrator if not, in which case you describe the pump bands
yourself in one sentence); cite 23.2 (`sec-ch23-fluorescence`) for lifetimes as inverse sums of rate
constants, the quantum yield (its term; you extend it to reactions without a second `\term`) and
intersystem crossing. 23.2 may close with a forward pointer to you ("a molecule whose excited state is
fed faster than it decays can be made to amplify light"); your first subsection delivers it. Their
planned Key ideas (not final): 23.1, an electronic transition happens at a fixed nuclear geometry, so
the band's vibrational structure measures how much the bond changes in the excited state; 23.2, an
excited molecule loses its energy through competing first-order paths, emission, internal conversion
and intersystem crossing, so lifetimes and quantum yields are rate constants in disguise. From Chapter
22 you lean on 22.1 (`sec-ch22-light`): **stimulated emission** (its term), absorption, spontaneous
emission, the Beer–Lambert law, populations from the Boltzmann factor, line widths.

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
| Jablonski diagram; S<sub>0</sub>, S<sub>1</sub>, T<sub>1</sub>; vibrational relaxation, internal conversion, intersystem crossing, fluorescence, phosphorescence; Kasha's rule, Stokes shift, mirror image; fluorescence lifetime, quantum yield (the general term), radiative and nonradiative rate constants; quenching, Stern–Volmer; FRET, Förster distance; GFP's absorption and emission | 23.2 (`sec-ch23-fluorescence`) |
| **Population inversion, pumping, gain; three- and four-level lasers; the ruby laser of 1960 (its emitting level and red line); He–Ne and neodymium lasers; coherence, monochromaticity; pulsed lasers for kinetics; photochemical reactions, the quantum yield of a reaction, counting photons; chain reactions with yields above one; the Chapman cycle and stratospheric ozone; retinal isomerization** | **23.3** (`sec-ch23-lasers`) |
| Nuclear spin, *I*, *m*<sub>*I*</sub>; nuclear magneton, nuclear *g*-factor, magnetogyric ratio *γ*; levels in a field, the resonance condition; Larmor frequency and precession (first in the book); population difference and sensitivity | 24.1 (`sec-ch24-nuclear`) |
| Shielding constant *σ*, chemical shift *δ*; typical shifts; spin–spin coupling, *J*; first-order multiplets; equivalence; second-order spectra briefly; exchange and coalescence | 24.2 (`sec-ch24-shifts`) |
| Net magnetization, rotating frame, 90° and 180° pulses; free-induction decay and the Fourier transform; *T*<sub>1</sub>, *T*<sub>2</sub>; MRI and its contrast; EPR: *g*-values, hyperfine coupling, radicals and spin labels | 24.3 (`sec-ch24-pulsed`) |

So in this section: stimulated emission is 22.1's (use it, cite, no `\term`; do not re-derive why a
stimulated photon copies the first); the populations at thermal equilibrium are 22.1's Boltzmann
populations (cite; compute one ratio for a visible transition only if it carries your point);
the quantum yield is 23.2's term (cite in a clause; *Φ* for a reaction is new, §4). **If 22.1 uses the
Einstein coefficients with symbols** (its placeholder will not show it), do not adopt them: write every
rate as a rate constant (§4), which avoids *A* (absorbance) and *B* (magnetic field, virial
coefficient), and say in your note that the chapter reader should check. Flash photolysis is 10.1's
term; femtosecond flashes are 0.1's (cite, no new example from them).

**Chapter 23's shared examples, so that no calculation is done twice.** 23.1: β-carotene's band,
O<sub>2</sub>'s states, the Franck–Condon molecules (I<sub>2</sub>, N<sub>2</sub><sup>+</sup>), the chromophore table, ruby's color. 23.2:
GFP, a second fluorophore, one quenching system, one FRET pair. **23.3: the ruby laser (entry), the
He–Ne line (13.1's key) and a neodymium laser, one photon-counting case (the Worked example), one
photochemical chain (hydrogen and chlorine, if sourced), the Chapman cycle, retinal.**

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

General chemistry: lasers as everyday devices; the ozone layer and UV protection as words; photons and
*E* = *hν*. Part I: ozone's formation from oxygen is never spontaneous and needs work (5.1). Part II:
flash photolysis (10.1); first-order decay and lifetimes (10.2); the Euler method and an intermediate
that rises and falls (10.3); the steady-state approximation, chain reactions, chain carriers and third
bodies, and the Cl and ClO chain that destroys ozone (10.5); the Boltzmann factor (11.1, 13.3). Part
III: photon energies and counting photons from a power (13.2, 0.1, Example 0.1 on whether visible light
can break a bond); the He–Ne laser line (13.1); mercury's lamp lines (18.4); *D*<sub>0</sub> of O<sub>2</sub> (19.3).
Part IV (parallel): stimulated emission, Beer–Lambert, populations (22.1); ruby's bands (23.1);
lifetimes and quantum yields (23.2).

## 4. Notation (`spec/notation.md`)

**Listed:** *k* rate constant (§4); *λ*, *ν* (§5); *A* absorbance, *ε* (§6); *h*, *c*, *e*, *N*<sub>A</sub>,
*k*<sub>B</sub> (§2); *n* amount of substance (§3); [O<sub>3</sub>], [O] concentrations (§3); *t* time; M as a third body
(10.5's use, upright, as in O + O<sub>2</sub> + M). Photons in reaction equations as *hν* (O<sub>2</sub> + *hν* → 2 O), the
standard chemical shorthand, said once.

**Not in notation.md; use these forms and list them in your note:**

- **Level populations:** *N*<sub>0</sub>, *N*<sub>1</sub>, *N*<sub>2</sub>, *N*<sub>3</sub> (number of molecules or ions per unit volume, or
  a fraction of the total, said which), levels numbered upward from the ground level 0 and drawn so in
  Figure 1: in the three-level scheme 0 is the ground and lower laser level, 1 the upper laser level,
  2 the pump band; in the four-level scheme 0 is the ground level, 1 the lower laser level, 2 the upper
  laser level, 3 the pump band. Say "inversion means more in the upper than in the lower laser level"
  in words so that the numbering never carries the argument. *N*<sub>A</sub> keeps its meaning.
- **Rate constants between levels:** *k*<sub>21</sub>, *k*<sub>10</sub> and so on (first order, s⁻¹, upright or italic
  numeral subscripts as the book writes them; check 10.3's *k*<sub>1</sub>, *k*<sub>2</sub>), and a **pump rate
  constant** *k*<sub>p</sub> (first order in the lower population, proportional to the pump light's intensity).
  No *W*, *A* or *B* for rates (*W* is Part V's count of microstates; *A* absorbance; *B* field).
- ***Φ*** for the **quantum yield of a reaction** (amount of product formed, or reactant used, per amount
  of photons absorbed); 23.2 writes *Φ*<sub>F</sub> for fluorescence. *Φ* is the work function in 13.2
  (`eq-ch13-pho-einstein`): a different chapter; do not set the two side by side.
- ***n*<sub>ph</sub>** for an amount of photons in mol (upright "ph"), *P* for a light power in W (11.1's steric
  factor *P* does not appear here), *t* for the irradiation time. Do not use the old unit "einstein" for
  a mole of photons; say "a mole of photons".
- **Wavelengths:** *λ*<sub>pump</sub>, *λ*<sub>laser</sub> (upright subscripts); a threshold wavelength *λ*<sub>max</sub> only if
  you define it in words where it appears (23.1 uses *λ*<sub>max</sub> for a band maximum: prefer
  "the longest wavelength that can …" in words, or *λ*<sub>thr</sub>, proposed).

**Collisions:** *N*<sub>A</sub> against the populations *N*<sub>0</sub> … (above); *Φ* (above); *k*<sub>B</sub> against the rate
constants; M the third body (upright label) against molar mass *M* (italic, not used here); *P* power
against pressure *p* (lowercase, not used here); *A* absorbance only where you compute the absorbed
fraction 1 − 10<sup>−*A*</sup> (22.1, cite).

**Terms** (`\term` once each): population inversion, pumping (or optical pumping), gain (if used),
three-level laser, four-level laser, metastable level (if used), coherence (or coherent light),
monochromatic light (or monochromaticity), photochemical reaction (or photochemistry), primary
quantum yield (if you distinguish it), Chapman cycle (or Chapman mechanism), photoisomerization (or the
retinal term your text needs). Do not `\term` stimulated emission, spontaneous emission (22.1), quantum
yield, intersystem crossing, fluorescence lifetime (23.2), chromophore (23.1), flash photolysis (10.1),
chain reaction, chain carriers, third body, steady-state approximation (10.5), photon (13.2), Euler
method (10.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Read the Chapter 21–22 notes (`work/ch21/registry_values.md`, check
`work/ch21/flags_registry.json`) for any key you share with 22.1. Earlier notes you may need:
`work/ch13/registry_values.md` (the He–Ne line, photon constants), `work/ch19/registry_values.md` and its
check (O<sub>2</sub>'s *D*<sub>0</sub> from 0 K formation enthalpies), `work/ch17/registry_values.md`. No values are
copied into this packet; the data you need:

- **The ruby laser:** a `history` entry for the first laser (who, where, when, what); ruby's emitting
  level, its lifetime and its red line; ruby's absorption bands are 23.1's (cite; if 23.1 cannot store
  them, the Chapter 23 note says so and you use them yourself).
- **Other lasers:** the He–Ne red line from 13.1's key (13.1 prints it in Example 13.1's Your turn and
  in a Practice item; recompute from the same key and rounding, cite in a clause); a neodymium laser's
  line and its diode-pump wavelength, if stored, for the four-level example and the energy bookkeeping
  of the misconception.
- **Short pulses:** `materials.femtochemistry` (0.1's key; "some tens of femtoseconds", a statement,
  not a number) and `kinetics.fast_reaction_methods` (10.1's key, the time resolution of flash
  photolysis over the decades). Cite, do not re-tell 0.1's ICN example.
- **Photon counting (Worked example):** a chemical actinometer (potassium ferrioxalate, or as stored)
  with its quantum yield at a stated wavelength, or a stored photoreaction with its yield. Mercury's
  ultraviolet lamp line is 18.4's key (recompute if you use it as the lamp).
- **A chain with a yield above one:** the photochemical reaction of hydrogen with chlorine and its
  quantum yield (a range with its conditions), if stored; otherwise speak of chain reactions in words
  and cite 10.5.
- **Ozone:** O<sub>2</sub>'s dissociation energy at 0 K from 19.3's keys (`species.O.dHf_0_g_cccbdb` and O<sub>2</sub>
  as the reference state; 19.3 printed *D*<sub>0</sub>(O<sub>2</sub>): recompute with the same rule and rounding), from which
  your script computes the longest wavelength that can split O<sub>2</sub> (an estimate from the energy alone,
  said so; the real absorption begins at shorter wavelengths, hedged); ozone's ultraviolet absorption
  band and the ranges of UV it removes, for the In practice box (Chapter 23 registry). 5.1's ozone
  thermochemistry (`species.O3.dHf_298_g`, `S_298_g`) only by citation.
- **Vision:** retinal's isomerization quantum yield and time in rhodopsin, if stored (one paragraph).
- **Constants:** `constants.h`, `c`, `e`, `N_A`, `k_B`.

**Missing, probably.** Rate constants of the four Chapman steps (keep the cycle qualitative, or use
them only in a Challenge if stored); the barcode-scanner history. A value you need that is not there is
proposed in your note with its source and added to SB's registry with full source, never typed into the
text.

Every number reaches the text through `\val{s233-…}` from `compute/ch23/ch23_03.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *
and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

**Steady-state rate equations for level populations** (Math note, outline). The populations obey rate
equations like those of a reaction sequence (10.3, cite), d*N*<sub>2</sub>/d*t* = (gain from below) − (loss
downward); in steady operation every population is constant, so each d*N*/d*t* = 0 turns the
differential equations into algebraic ones that give the population ratios directly. 10.5's Math note
said the same for an intermediate (`eq-ch10-mec-ss`, cite); here it is first used in Chapter 23, so
say it again in one to three sentences, at the place it is used. Use it twice: for two levels, where
the steady state can never give more molecules above than below (pumping and stimulated emission
between the same two levels balance at best at equality), and for four levels, where the lower laser
level stays nearly empty because it drains faster than it fills.

Figure 2 integrates the same equations in time; the Euler method of 10.3 (`eq-ch10-seq-euler`, cite)
or a library solver in the script, said in the caption, without a Math note.

## 7. References to imitate for form, not content

`book/src/ch10_03.tex` (rate equations integrated step by step, Figure 10.6 of an intermediate that
rises and falls), `book/src/ch10_05.tex` (the steady state, a chain mechanism written as numbered
steps), `book/src/ch05_01.tex` (ozone's thermodynamics, for the link only), `book/src/ch13_02.tex` (photon
counting), `book/figures/src/ch19_03_mo.tex` (a TikZ level diagram), their practice and solution
files, and `book/compute/ch10/ch10_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples,
§6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch23_03.tex` | replace the placeholder; starts `\section{Lasers and photochemistry}\label{sec-ch23-lasers}` (numbers as 23.3) |
| `SB/src/ch23_03_practice.tex` | `\practicegroup{sec-ch23-lasers}`, then `\practiceitem{prc-ch23-las-…}{…}` and `\challengeitem{chl-ch23-las-…}{…}` |
| `SB/src/ch23_03_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch23/ch23_03.py` | every number; writes `SB/compute/out/ch23_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch23_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch23/23-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P23.n and C23.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro may not be defined in SB yet: then end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `las-`: `eq-ch23-las-…`, `fig-ch23-las-…`,
`tab-ch23-las-…`, `ex-ch23-las-…`, `der-ch23-las-…`, `prc-ch23-las-…`, `chl-ch23-las-…`. `\val` keys
start with `s233-`. Number the four-level rate equations (`eq-ch23-las-rate`), the steady-state
population ratio if you derive one (`eq-ch23-las-ss`) and the quantum yield of a reaction
(`eq-ch23-las-yield`); later sections may cite them. Do not edit the chapter file `SB/src/ch23.tex`, the
opener stub, the placeholders, Chapters 0–22, the style files or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements
(no `tryit`, no `\tryit`) and no code listings. Chapter 23's one A look back is planned for 23.1; tell the
ruby story in the text, not in a box.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s233.js` and set its `FILTER` line there to
`/^(Ch23\.S3|Ch23|Ch23\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s233/html/index.html SB\audit_s233.js SB\axe_s233.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s233/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s233/src/ch23_03.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
reaction equations with *hν* and M, the subscripted populations and rate constants, and that the
Chapman steps, set as a numbered list of reactions (as 10.5 sets its mechanism, `align*`), reflow at
320 px. **Figure 1 is a schematic** (TikZ, built with the pipeline in
`spec/figures_and_accessibility.md` §1): every schematic gets a human editor's review; keep it clean,
test it at column width, tell pump, fast decay and laser transitions apart by line style and label,
never by color alone, and give it a long description that lists every level and arrow of both schemes.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: steady-state populations, the quantum yield of a reaction).
In this order:

- **Lead, as text.** After the entry (§11): light is amplified when stimulated emission outruns
  absorption, which needs more molecules in the upper level than in the lower, a population that thermal
  equilibrium never gives and a pump must build; the same absorbed photons can instead break bonds or
  twist molecules, and the quantum yield counts what each photon achieves, from the ozone layer to the
  retina.
- **Turning a population upside down, as text with the Math note.** Stimulated emission (22.1, cite):
  a photon passing an excited molecule triggers a second photon of the same energy, direction and phase,
  so light crossing a medium gains photons from the upper level and loses them to the lower; it grows
  only if the upper level holds more, a **population inversion** (`\term`). At equilibrium the Boltzmann
  populations of 22.1 (cite) always favor the lower level, so inversion needs **pumping** (`\term`), by
  light, a discharge or a current. Math note (§6), then the two-level result: pumping between the same
  two levels at best equalizes them, never inverts them (derive in three lines; `eq-ch23-las-ss` if you
  number it). Hence a laser needs at least three levels. This subsection delivers 23.2's pointer, if
  23.2 writes one.
- **Three-level and four-level lasers, as text with Figures 1 and 2.** **Three-level laser** (`\term`):
  ruby, the entry's laser; the flash lamp pumps Cr<sup>3+</sup> into the broad bands that give ruby its color
  (23.1, cite), the ions fall within a short time to a long-lived (**metastable**, `\term` if used) level
  and emit the red line to the ground level, which is also the lower laser level; inversion therefore
  needs more than half of all the ions out of the ground level, which is why ruby needed an intense
  flash (closes the entry's question). **Four-level laser** (`\term`): the lower laser level lies above
  the ground level and empties quickly, so a small upper population already inverts; the He–Ne laser of
  13.1 (cite, its line recomputed) and a neodymium laser as examples, one sentence each, no plasma or
  crystal physics. The mirrors of a cavity in one sentence (they send the light back through the medium
  many times and select one direction), no mode theory.
- **Figure 1** (`fig-ch23-las-schemes`, TikZ schematic, flag for human review): the three-level and the
  four-level scheme side by side (two panels, compared directly), levels numbered as in §4 and named,
  pump arrows up, fast nonradiative steps as wavy or dashed arrows, the laser transition as a bold
  straight arrow, with "fast" and "slow" written on the arrows. Energies schematic, said in the caption.
  Message: in four levels the laser ends on a level that drains at once, so inversion is easy; in three
  it ends on the crowded ground level. Long description: every level and arrow of both panels.
- **Figure 2** (`fig-ch23-las-inversion`, matplotlib, computed): the four populations (or the upper and
  lower laser levels only, if clearer) against time after the pump is switched on, from the rate
  equations `eq-ch23-las-rate` with stated, round illustrative rate constants (say in the caption that
  they are chosen to show the behavior, not those of a particular laser, or use stored ones if the
  registry has a full set). Message: the upper laser level fills while the lower stays nearly empty, so
  inversion arrives within a few lifetimes of the upper level and then holds. CSV of the curves. If the
  section runs long, this is the figure to cut (one computed sentence can carry its point).
- a **Common misconception** worded as the wrong idea: "A common reading of 'light amplification' is
  that a laser makes light out of nothing, or more light than it is given." Reply: every laser photon is
  paid for by a pump photon or by electrical work; in a four-level laser each cycle loses the energy of
  the fast steps as heat, so at best the ratio of the laser photon's energy to the pump photon's
  survives (computed from the stored neodymium wavelengths, or in words); amplification means more
  photons in one beam, direction and color, not more energy than the pump supplied. The chapter varies
  its openers: 23.1 "It is tempting to think …", 23.2 "Some students picture …", 23.3 "A common
  reading of …".
- **What makes laser light special, as text.** **Coherence** (`\term`): stimulated photons share phase
  and direction, so the beam stays narrow and its waves add in step (13.1's interference, cite in a
  clause); **monochromatic light** (`\term`): the cavity and the gain select a far narrower band than
  the line widths of 22.1 (cite; a number only if stored). The chapter opener's barcode scanner in a
  clause (§1). **Short pulses**: a laser can store its inversion and release it at once; pulses of
  nanoseconds made flash photolysis (10.1, cite) far faster, and pulses of some tens of femtoseconds
  follow bonds as they break (0.1, cite; no new example). A one-sentence link to 23.2: the lifetimes of
  excited states are measured with such pulses.
- **Light-driven reactions, as text with the Worked example.** A **photochemical reaction** (`\term`)
  starts when a molecule absorbs a photon whose energy reaches a bond or an isomerization barrier (0.1's
  Example 0.1, cite, asked whether visible light can break H<sub>2</sub>). The quantum yield of a reaction
  (23.2's term, cite), *Φ* = amount of reactant used (or product formed) / amount of photons absorbed
  (`eq-ch23-las-yield`); the amount of photons from power, time and photon energy (13.2, cite), and the
  absorbed share from the absorbance, 1 − 10<sup>−*A*</sup> (22.1, cite). Limiting cases: *Φ* < 1 when the excited
  molecule has other paths (23.2's competing rate constants, cite); *Φ* ≫ 1 when the photon starts a
  chain, as hydrogen and chlorine do (stored yield; 10.5's chain reaction, chain carriers, cite; one or
  two sentences; contrast with 10.5's thermal hydrogen–bromine chain, which is 10.5's Worked example and
  not to be redone).
- a **Worked example** (`ex-ch23-las-yield`): "How many molecules does one photon change?" A stated
  irradiation (lamp or laser power, wavelength, time, absorbance of the sample) and a measured amount of
  product in a stored actinometer or photoreaction; method in a sentence; the amount of photons
  absorbed; *Φ*. 13.2's Practice item `prc-ch13-pho-laser` already counts photons per second from a
  laser power: your example must go further (the absorbed share and the yield) and use another light
  source. What the student would ask: why count only absorbed photons? (Unabsorbed photons do
  nothing.) Your turn: the time needed to convert a stated amount at the same power, answer in brackets
  from the script.
- **Ozone and vision, as text with the In practice box.** The **Chapman cycle** (`\term`), four steps set
  as a numbered list of reactions (as 10.5 numbers its steps): O<sub>2</sub> + *hν* → 2 O, needing ultraviolet
  photons, with the longest wavelength from your *D*<sub>0</sub>(O<sub>2</sub>) (computed, an estimate from the energy
  alone, said so); O + O<sub>2</sub> + M → O<sub>3</sub> + M (10.5's third body, cite); O<sub>3</sub> + *hν* → O<sub>2</sub> + O, which
  absorbs the ultraviolet that reaches less far; O + O<sub>3</sub> → 2 O<sub>2</sub>. The cycle turns ultraviolet light
  into heat while keeping a steady amount of ozone (10.5's steady state, cite in a clause); sunlight
  supplies the Gibbs energy that 5.1 showed ozone's formation needs (cite in a clause, no number from
  5.1). Chlorine's catalytic chain is 10.5's (cite, one clause, do not repeat its steps). Vision, one
  paragraph: retinal in rhodopsin switches from 11-*cis* to all-*trans* on absorbing one photon, a
  **photoisomerization** (`\term` if used), with a stored quantum yield and time if available; the twist
  of one bond starts the nerve signal (hedged, no biochemistry beyond a clause).
- an **In practice** box (`\begin{practice}{…}`), short (about 150 words): ozone and the ultraviolet the
  stratosphere removes, with stored numbers (the absorption band of ozone, which UV ranges it blocks,
  and one quantity a student can compute, such as the photon energy at the band's edge against a C–C or
  C–H bond enthalpy from Part I, cite). Registry source required; if none is stored, leave the box out and
  say so in your note.

Box count: Common misconception, Worked example, In practice. Never two of a type adjacent. No A look
back (the ruby story is the entry, in the text). No forward pointer is needed; if you write one, only
to Chapter 24's opening section and only if it serves.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: the
Boltzmann ratio of the upper to the lower level of a visible laser transition at room temperature,
and the temperature that would be needed for equal populations (an estimate; 22.1's Boltzmann
populations, cite); the photon energy and the photons per pulse of a neodymium laser pulse of stated
energy (different from 13.2's item); the fraction of a pump photon's energy that a laser photon carries
(ruby or neodymium, stored lines); the longest wavelength that can split O<sub>2</sub> or O<sub>3</sub>, from Part I or
19.3 energies (recomputed); a quantum yield from an irradiation and a product amount; the number of
HCl molecules formed per photon in a chain with a stated yield; the energy one retinal molecule receives
from a photon at its absorption maximum, against the energy of a C=C π bond (hedged). **Challenges**
(1–3), for example: the steady-state populations of a three-level laser against the pump rate constant,
and the pump rate at which inversion begins (threshold), with the reason it is so high for ruby; the
steady-state ozone concentration of the Chapman cycle from stored rate constants and photolysis rates (only
if stored), or the ratio [O]/[O<sub>3</sub>] from the two fast steps; the irradiation time a photoreactor needs,
with the absorbed share changing as the reactant is used up (Euler steps, 10.3, cite). Vary contexts
(medicine and materials processing, the atmosphere, vision, the laboratory). Avoid term symbols (23.1)
and fluorescence quantum yields (23.2) as the main idea. Each with a full worked solution whose numbers
come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a four-level scheme with
pump and decay sliders, showing the populations as Figure 2 does and the moment inversion appears
(Figure 2 is its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How did a ruby rod lit by a flash lamp give a beam more intense, in one color and one
  direction, than any lamp, and how does light, once absorbed, drive chemistry from the stratosphere to
  the eye?
- **Answer:** Stimulated emission adds photons that copy the one that triggered them, so a medium with
  more molecules in the upper level than in the lower amplifies light; thermal populations never invert,
  so a pump must fill an upper level while the lower one stays empty, which four levels make easy and
  three (ruby) make hard; absorbed photons can also break bonds or twist them, and the quantum yield,
  product per photon, measures how well, below one for a single step and far above one for a chain.
- **Steps** (one per subsection):
  1. Turning a population upside down (inversion; two levels cannot do it; the Math note).
  2. Three-level and four-level lasers (ruby against He–Ne and neodymium; Figures 1 and 2; the
     misconception).
  3. What makes laser light special (coherence, monochromaticity, short pulses).
  4. Light-driven reactions (the quantum yield of a reaction; the Worked example; chains).
  5. Ozone and vision (the Chapman cycle, retinal; In practice).
- **Entry: a historical episode** (the section structure's). The first laser, a ruby rod pumped by a
  flash lamp in 1960 (stored history entry: who, where, when), and the question it poses: ruby's red
  line ends on the ground level, so the flash had to lift more than half of the chromium ions at once.
  By the end of the first page the reader knows that the section explains why inversion is needed and
  why ruby made it hard, and that the same absorbed photons can drive reactions. If the registry has no
  history entry, open instead with the result (a laser amplifies only where the upper level outnumbers
  the lower) and say so in your note. The other Chapter 23 entries differ: 23.1 opens with a striking
  observation (orange β-carotene, colorless benzene), 23.2 with its result (GFP's color shift and delay).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **0.1** (`sec-ch00-units`): femtosecond laser flashes and ICN's breakup (text and a Practice item;
  do not reuse); Example 0.1 (`ex-ch00-uni-photon`), whether visible light can break H<sub>2</sub>'s bond
  (cite for the photon-against-bond comparison); `eq-ch00-uni-photon`.
- **5.1** (`sec-ch05-gibbs`): ozone from oxygen is never spontaneous; an ozone generator needs
  electrical work (the thermodynamic side of your Chapman cycle; cite, no number reused).
- **10.1** (`sec-ch10-rates`): flash photolysis (term), the time resolution of flashes over the decades
  (`kinetics.fast_reaction_methods`); the In practice box makes OH by a laser flash.
- **10.2, 10.3** (`sec-ch10-time`, `sec-ch10-sequence`): first-order decay, the lifetime 1/*k*; rate
  equations of a sequence, an intermediate that rises and falls (Figure 10.6), the Euler method
  `eq-ch10-seq-euler`.
- **10.5** (`sec-ch10-mechanisms`): the steady-state approximation `eq-ch10-mec-ss` and its Math note;
  chain reaction, chain carriers, initiation, propagation, termination, third body (terms); the Cl and
  ClO chain that destroys stratospheric ozone (two steps in the text); the hydrogen–bromine chain as
  Example 10.5 (do not redo it).
- **11.1, 13.3** (`sec-ch11-collisions`, `sec-ch13-discrete`): the Boltzmann factor (Math notes).
- **13.1** (`sec-ch13-waves`): the He–Ne laser's red line (Example 13.1's Your turn, a Practice item),
  interference.
- **13.2** (`sec-ch13-photons`): *E* = *hν*, photon momentum; Practice item `prc-ch13-pho-laser`
  counts photons from a violet laser's power (do not repeat it as your example).
- **18.4** (`sec-ch18-terms`): mercury's lamp lines and the intercombination line (a UV lamp for
  photochemistry, if you use it).
- **19.3** (`sec-ch19-diatomics`): *D*<sub>0</sub>(O<sub>2</sub>) from 0 K formation enthalpies; Practice item
  `prc-ch19-dia-singlet` (singlet oxygen in photochemistry; do not repeat).

Molecules and data already used elsewhere: ozone's thermochemistry (5.1) and its reaction with NO
(10.1–10.4), the Cl/ClO chain (10.5), the He–Ne line (13.1, 13.2), O<sub>2</sub>'s *D*<sub>0</sub> (19.3), ICN (0.1). Nothing
on population inversion, laser schemes, quantum yields of reactions, the Chapman cycle or vision exists
before Part IV.
