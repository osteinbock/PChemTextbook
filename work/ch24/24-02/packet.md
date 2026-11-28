# Section packet: 24.2 Chemical shifts and spin–spin coupling

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s242/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 24.2 *Chemical shifts and spin–spin coupling*, Chapter 24 *Magnetic resonance*, the
  second of three sections. It delivers the second part of the chapter's "Why it matters" (NMR maps
  every hydrogen in a molecule).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. Five subsections and four boxes in four pages is tight: a fair split is 250 words on the
  lead and the entry; 450 on shielding and the δ scale with the Quick example; 400 on what sets a shift
  with Table 1; 600 on coupling and multiplets with the Math note and Figure 1; 150 on the
  misconception; 300 on equivalence and second-order spectra; 350 on the Worked example; 550 on exchange
  and coalescence with Figure 2; 150 on the In practice box.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 24.2 | Chemical shifts and spin–spin coupling | 4 | Shielding and the δ scale; typical shifts and what sets them; spin–spin coupling constants; first-order multiplets and their intensities; chemically and magnetically equivalent nuclei; second-order spectra, briefly; chemical exchange and coalescence as a way to measure rate constants (Chapter 10) | Binomial coefficients and Pascal's triangle |

- **Section structure** (`outline/part4_sections.md`, approved): Key idea "Electrons shield each nucleus
  by a few parts per million, which spreads a molecule's nuclei across the δ scale, and neighboring spins
  split each signal into a multiplet that counts them." Entry (result first): the NMR spectrum of
  ethanol, three signals in a 3:2:1 ratio, two of them split into patterns that say which group sits
  next to which. Five subsections, kept in this order (§10). The Key idea may be reworded (at most about
  30 words), not changed in substance.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("chemical shift", "spin–spin
  coupling", "coalescence"); rename only borrowed wording. From memory, not from a checked contents page
  (the style checker checks; the outline's title check records Atkins 12B.1 "The chemical shift" and
  12B.4 "The origin of spin-spin coupling"): Atkins 12B also has "The origins of shielding constants",
  "The fine structure", "Conformational conversion and exchange processes". Do not use those as
  headings. The working titles below are better.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the energy gap NMR detects
  is less than a millionth of a chemical bond energy, yet it maps every hydrogen in a molecule and, in an
  MRI scanner, every organ in a body." **You deliver the second clause**: how a spectrum maps the
  hydrogens of a molecule. Do not repeat the opener's sentence.

## 2. Neighbors

**Before and after this section (Chapter 24):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 24.1 | Nuclear spins in a magnetic field | 4 | Nuclear spin and magnetic moment, by analogy with the electron spin of Section 17.3; nuclear *g*-factor and magnetogyric ratio; energy levels in a field and the resonance condition; the Larmor frequency (precession explained here, where it is first needed); population differences and why sensitivity rises with field strength | The small-*x* approximation for a population difference |
| 24.3 | Pulsed NMR, MRI and EPR | 4 | The vector model and the rotating frame; 90° and 180° pulses; the free-induction decay and its Fourier transform; longitudinal and transverse relaxation (*T*<sub>1</sub>, *T*<sub>2</sub>); magnetic resonance imaging and its contrast; electron paramagnetic resonance: *g*-values (the electron's *g* from Section 17.3), hyperfine coupling, radicals and spin labels | The Fourier transform as splitting a signal into its frequencies (taught here, beyond a Math note); exponential relaxation |

24.1 and 24.3 are written at the same time and are placeholders in SB. Cite 24.1
(`sec-ch24-nuclear`) for nuclear spin, the magnetogyric ratio *γ*, the resonance condition (restate it
in words or as *ν* = *γB*/2π without citing its equation number), the Larmor frequency, the convention
that a spectrometer is named by its ¹H frequency, and the population excess; cite 24.3
(`sec-ch24-pulsed`) only through its one forward pointer, if you use it (below). Their planned Key ideas
(not final): 24.1, a nucleus with spin is a small magnet whose levels split in a field, radio waves at
the Larmor frequency flip it, and the tiny population difference sets the sensitivity; 24.3, a short
radio pulse tips the net magnetization, whose decaying signal holds every frequency at once, relaxation
times give MRI its contrast, and the same physics with electron spins is EPR. **24.3 uses your binomial
intensities** for the EPR hyperfine pattern of the methyl radical (it cites this section for Pascal's
triangle) and may use your δ scale for the water–fat shift of MRI.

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
| Population inversion, pumping, gain; three- and four-level lasers; the ruby laser of 1960 (its emitting level and red line); He–Ne and neodymium lasers; coherence, monochromaticity; pulsed lasers for kinetics; photochemical reactions, the quantum yield of a reaction, counting photons; chain reactions with yields above one; the Chapman cycle and stratospheric ozone; retinal isomerization | 23.3 (`sec-ch23-lasers`) |
| Nuclear spin, *I*, *m*<sub>*I*</sub>; nuclear magneton, nuclear *g*-factor, magnetogyric ratio *γ*; levels in a field, the resonance condition; Larmor frequency and precession (first in the book); population difference and sensitivity | 24.1 (`sec-ch24-nuclear`) |
| **Shielding constant *σ*, chemical shift *δ*, ppm, the TMS reference; deshielding by electronegative neighbors and ring currents (cite 16.1); measured shifts of named molecules; spin–spin coupling and the coupling constant *J*; first-order multiplets, the *n* + 1 rule, binomial intensities; chemical and magnetic equivalence; second-order spectra briefly; chemical exchange, coalescence and a rate constant from it** | **24.2** (`sec-ch24-shifts`) |
| Net magnetization, rotating frame, 90° and 180° pulses; free-induction decay and the Fourier transform; *T*<sub>1</sub>, *T*<sub>2</sub>; MRI and its contrast; EPR: *g*-values, hyperfine coupling, radicals and spin labels | 24.3 (`sec-ch24-pulsed`) |

So in this section: the spectrum as a plot of absorption against δ, without asking how it is recorded
(pulses and the Fourier transform are 24.3's; say "an NMR spectrum" and let 24.3 explain the
measurement). Line widths from relaxation are 24.3's: in your coalescence figure, give the lines a
stated, chosen natural width without explaining it, or cite 24.3 in a clause. Two-dimensional NMR is
left out of version 1 beyond a mention (outline decision 6).

**Chapter 24's shared examples, so that no calculation is done twice.** 24.1: ¹H and ¹³C in one stated
magnet, the table of NMR nuclei, the gap against a bond energy, the population excess. **24.2: ethanol
(entry and Figure 1), measured shifts of a small series of named molecules (Table 1), one molecule for
the Worked example (recommended: an ester of formula C<sub>4</sub>H<sub>8</sub>O<sub>2</sub>, ethyl acetate against methyl
propanoate, if the registry stores both), one exchanging molecule for coalescence (an amide's two
methyl groups, In practice).** 24.3: water and fat protons, gray and white matter, an inversion-recovery
series, a contrast agent, the methyl radical, a nitroxide spin label.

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

Organic chemistry: proton NMR spectra read by rules (shift ranges, the *n* + 1 rule, integrals), often
without the physics; TMS as the reference. Part I–II: rate constants, Arrhenius plots (10.4), the
Eyring equation and the Gibbs energy of activation (11.1). Part III: diamagnetism as a weak opposing
moment induced in electron clouds (19.3); the ring current of benzene (16.1); electronegativity (19.4);
the Pauli principle and spin pairing in bonds (18.3, 19.1); counting arrangements with factorials
(18.4's Eq. 18.18). Part IV (parallel): the resonance condition, *γ*, the Larmor frequency (24.1).

## 4. Notation (`spec/notation.md`)

**Listed:** *k* rate constant (§4); *ν* frequency (§5); *h*, *k*<sub>B</sub>, *R* (§2, *R* only if you use 11.1's
Eyring equation in molar form); *T* temperature; Δ<sup>‡</sup>*G* Gibbs energy of activation (§4). From 24.1
(parallel, list them as used): *γ* magnetogyric ratio, *B*<sub>0</sub> static field, *ν*<sub>L</sub> Larmor frequency,
*I* nuclear spin quantum number, α and β spin states.

**Not in notation.md; use these forms and list them in your note:**

- ***σ*** for the **shielding constant**, in *B*<sub>loc</sub> = (1 − *σ*)*B*<sub>0</sub>, dimensionless and of order
  10<sup>−6</sup> to 10<sup>−5</sup> for protons (say "parts per million" in words rather than a number not from the
  script). *σ* is the Lennard-Jones size and the collision cross-section of Part I and 11.1, the symmetry
  plane of Chapter 21 and the symmetry number of Part V; the upright σ of 19.3's orbitals is a label. None
  appears in this section: keep it so.
- ***B*<sub>loc</sub>** (upright "loc") for the local field at the nucleus.
- ***δ*** for the **chemical shift**, *δ* = (*ν* − *ν*<sub>ref</sub>)/*ν*<sub>ref</sub> × 10<sup>6</sup>, in ppm, with
  ***ν*<sub>ref</sub>** the frequency of the reference (TMS) and ***ν*<sub>0</sub>** the spectrometer's ¹H frequency where
  you convert a shift to hertz (24.1 names spectrometers by it). "ppm" is written as a word-unit after
  the number, never as a unit in `\si`. *δ* is the partial charge of 19.4 (`eq-ch19-pol-dipole`), in
  another chapter.
- ***J*** for the **coupling constant**, in Hz, with the number of bonds as a left superscript and the
  nuclei as a subscript when needed, <sup>3</sup>*J*<sub>HH</sub> (`${}^{3}J_\mathrm{HH}$`). *J* is the rotational
  quantum number in Chapter 22 and the total angular momentum quantum number in 18.4: never in this
  section.
- ***n*** for the number of equivalent neighboring nuclei in the *n* + 1 rule, said once (the amount of
  substance *n* does not appear).
- **Binomial coefficients** in 18.4's factorial form, *n*!/[*k*!(*n* − *k*)!] (`eq-ch18-ter-count` uses it),
  with Pascal's triangle shown as a small table or inline rows, not as a new symbol.
- **Exchange:** Δ*ν* for the separation of two exchanging lines in Hz (at the stated spectrometer
  frequency); *k* for the first-order rate constant of exchange (one direction), ***k*<sub>c</sub>** at
  coalescence. The coalescence temperature in words, or ***T*<sub>c</sub>** if an equation needs it, said once
  (Part I's critical temperature *T*<sub>c</sub> does not appear in Part IV; list the collision in your note).
- **Spin systems** (second-order, briefly): the letters A, B, X for nuclei close in shift (A, B) or far
  apart (X) only if you use them, upright, said once; otherwise in words.

**Collisions:** *σ*, *δ*, *J*, *T*<sub>c</sub> (above); *k*<sub>B</sub> against the exchange rate constant *k*; *ν*<sub>0</sub>
(spectrometer) against 22.x's band origins (another chapter); A and B as spin-system letters (upright)
against absorbance *A* and the field *B* (italic): avoid the letters if a sentence would hold both.

**Terms** (`\term` once each): shielding, shielding constant, chemical shift, deshielding (or
deshielded), spin–spin coupling, coupling constant, multiplet, first-order spectrum, *n* + 1 rule (or
unbolded), chemically equivalent, magnetically equivalent, second-order spectrum, chemical exchange,
coalescence. Do not `\term` ring current (16.1), diamagnetic (19.3), electronegativity (19.4), Eyring
equation, Gibbs energy of activation (11.1), nuclear magnetic resonance, Larmor frequency, resonance
condition, magnetogyric ratio (24.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Read the Chapter 21–22 notes (`work/ch21/registry_values.md`, check
`work/ch21/flags_registry.json`) for any key you share. Earlier notes you may need:
`work/ch19/registry_values.md` (electronegativities for 19.4's Table 19.4), `work/ch17/registry_values.md`
(constants). No values are copied into this packet; the data you need:

- **Ethanol** (entry, Figure 1): measured ¹H shifts of the CH<sub>3</sub>, CH<sub>2</sub> and OH protons and the
  CH<sub>3</sub>–CH<sub>2</sub> coupling constant, with the solvent and the spectrometer frequency of the source. The
  existing `species.C2H5OH` holds thermochemistry only; the Chapter 23 agent adds the NMR data. The OH
  shift depends on concentration and solvent (say so in a clause).
- **Table 1:** measured ¹H shifts of a small series of named molecules that shows the two effects you
  explain, for example CH<sub>4</sub>, CH<sub>3</sub>Cl, CH<sub>2</sub>Cl<sub>2</sub>, CHCl<sub>3</sub> (electronegative neighbors), and ethene,
  benzene and an aldehyde proton (π electrons and ring currents), each with its solvent or phase. This
  packet changes the section structure's "typical ¹H shifts" to measured values of named molecules:
  each value then carries a registry source, and a table of ranges would come close to the tables of
  commercial texts (rule 4). Ranges may still be said in a sentence if the registry sources them.
- **The Worked example's molecule(s):** shifts, integrals and multiplicities (and *J* if you print it)
  of the stored C<sub>4</sub>H<sub>8</sub>O<sub>2</sub> esters, or the Chapter 23 agent's choice.
- **Coalescence** (Figure 2, In practice): one exchanging system with its two shifts (or Δ*ν* at a stated
  field), the coalescence temperature or a rate constant at a stated temperature, and, if stored, its
  measured Δ<sup>‡</sup>*G* or Arrhenius parameters (an amide's hindered rotation, or as stored). The lines'
  natural width for the computed figure is a chosen value, said so.
- **Constants:** `constants.h`, `k_B`, `R` (for the Eyring step, 11.1's form).

**Missing, probably.** Measured spectra as curves (Figure 1 is computed from stored shifts and
couplings, said so in the caption, never presented as a recorded spectrum); ¹³C shifts (not needed). A
value you need that is not there is proposed in your note with its source and added to SB's registry
with full source, never typed into the text.

Every number reaches the text through `\val{s242-…}` from `compute/ch24/ch24_02.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
δ and superscripts as plain Unicode characters, never mathtext, and draw the δ axis increasing to the
left, as spectra are printed (say so in the caption).

## 6. Math to explain at first use

**Binomial coefficients and Pascal's triangle** (Math note, outline). *n* equivalent neighbors of spin ½
can be arranged with *k* spins α and *n* − *k* spins β in *n*!/[*k*!(*n* − *k*)!] ways (18.4 counted
arrangements the same way, `eq-ch18-ter-count`, cite); these numbers, the binomial coefficients, give
the relative intensities of the *n* + 1 lines, and each row of Pascal's triangle follows from the row
above by adding neighbors, which is how a new neighbor splits each line of the old pattern in two.
One to four sentences, at the place the multiplet intensities first appear; show the first rows (to
*n* = 3 or 4) as a small inline display or a tiny table. Do not restate it in the Worked example.

No other Math note: δ is a ratio; the coalescence rate constant is stated, not derived.

## 7. References to imitate for form, not content

`book/src/ch19_04.tex` (Table 19.4 and a trend explained by electronegativity), `book/src/ch16_01.tex`
(the ring current, which you cite), `book/src/ch10_04.tex` and `book/src/ch11_01.tex` (Arrhenius and
Eyring, for the In practice box), `book/src/ch18_04.tex` (counting arrangements, a finding-first table),
their practice and solution files, and `book/compute/ch19/ch19_04.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch24_02.tex` | replace the placeholder; starts `\section{Chemical shifts and spin--spin coupling}\label{sec-ch24-shifts}` (numbers as 24.2) |
| `SB/src/ch24_02_practice.tex` | `\practicegroup{sec-ch24-shifts}`, then `\practiceitem{prc-ch24-shi-…}{…}` and `\challengeitem{chl-ch24-shi-…}{…}` |
| `SB/src/ch24_02_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch24/ch24_02.py` | every number; writes `SB/compute/out/ch24_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch24_02_*` |
| `work/ch24/24-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P24.n and C24.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro may not be defined in SB yet: then end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `shi-`: `eq-ch24-shi-…`, `fig-ch24-shi-…`,
`tab-ch24-shi-…`, `ex-ch24-shi-…`, `der-ch24-shi-…`, `prc-ch24-shi-…`, `chl-ch24-shi-…`. `\val` keys
start with `s242-`. Number the local field (`eq-ch24-shi-local`), the chemical shift (`eq-ch24-shi-delta`)
and the coalescence rate constant (`eq-ch24-shi-coal`); later sections may cite them. Do not edit the
chapter file `SB/src/ch24.tex`, the opener stub, the placeholders, Chapters 0–23, the style files or the
build scripts; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s242.js` and set its `FILTER` line there to
`/^(Ch24\.S2|Ch24|Ch24\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s242/html/index.html SB\audit_s242.js SB\axe_s242.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s242/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s242/src/ch24_02.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read
<sup>3</sup>*J*<sub>HH</sub>, *δ* with "ppm", the binomial fraction and Pascal's rows sensibly, that formulas such as
CH<sub>3</sub>CH<sub>2</sub>OH and CH<sub>2</sub>Cl<sub>2</sub> are set with `\mathrm` subscripts (as earlier chapters set formulas),
and that Table 1 has a marked header row, quantity-calculus headings (*δ*/ppm), right-aligned numeric
cells in HTML and at most six or seven columns. Figures 1 and 2 need long descriptions that name every
multiplet (position, number of lines, relative intensities, integral) and every curve. Wait for every
build to finish before reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: the shift, multiplet intensities, the coalescence rate). In
this order:

- **Lead, as text.** After the entry (§11): the electrons around each nucleus weaken the field it feels
  by a few parts per million, an amount set by its chemical surroundings, so each kind of proton
  resonates at its own place on the δ scale; the spins of neighboring protons split each signal into a
  multiplet that counts them; and protons that trade places fast enough merge their signals, which
  measures how fast they trade.
- **Electrons that shield, as text with the Quick example.** The field induces a circulation of the
  electrons that opposes it at the nucleus (19.3's weak diamagnetic response, cite in a clause), so
  *B*<sub>loc</sub> = (1 − *σ*)*B*<sub>0</sub> (`eq-ch24-shi-local`), with the **shielding constant** *σ* (`\term`
  shielding, shielding constant). The resonance condition of 24.1 (cite) then shifts each nucleus by a few
  parts per million. The **chemical shift** (`\term`) *δ* (`eq-ch24-shi-delta`), relative to TMS, with the
  reason the reference sits near one end (its protons are strongly shielded; hedged). Why *δ* does not
  depend on the magnet: both frequencies scale with *B*<sub>0</sub>, so their ratio does not (one line of
  algebra). Larger *δ* means less shielding (**deshielded**, `\term`), and spectra print *δ* increasing to
  the left, the old "downfield" convention (said once, in words).
- a **Quick example** (`\begin{quick}`, 3–5 lines): a shift in hertz from *δ* and the spectrometer
  frequency, at two spectrometers (the same *δ*, twice the hertz at twice the field).
- **What sets a shift, as text with Table 1.** Electronegative neighbors draw electron density away and
  deshield (19.4's electronegativity, cite; the CH<sub>4</sub> to CHCl<sub>3</sub> series of Table 1); π electrons in a
  ring circulate in the field (16.1's ring current, cite) and add to the field at the outer ring
  protons, which is why benzene's protons are strongly deshielded (hedged as the accepted explanation,
  as 16.1 hedges it); aldehyde protons lie far downfield (one clause). No ¹³C shifts, no shielding
  theory beyond these words.
- **Table 1** (`tab-ch24-shi-shifts`): molecule, proton type, solvent or phase, *δ*/ppm (measured, from
  the registry). Finding-first caption: each chlorine moves the methane proton further from TMS, and
  protons on π systems lie furthest of all (or what the stored data show). Five to eight rows.
- **Neighbors that split a signal, as text with the Math note, Figure 1 and the misconception.** The
  spin of a neighboring proton, α or β, slightly raises or lowers the field felt by its neighbor,
  through the bonding electrons (one or two sentences; the pairing of 18.3 and 19.1 cited for why the
  bond carries the spin information, hedged; no Fermi contact theory). **Spin–spin coupling** (`\term`)
  with the **coupling constant** *J* (`\term`) in Hz, the same at every field (unlike the shift in
  hertz). *n* equivalent neighbors give *n* + 1 lines (`\term` multiplet; *n* + 1 rule) spaced by *J*,
  with binomial intensities (Math note, §6). Ethanol (Figure 1): the CH<sub>3</sub> signal is a triplet (two CH<sub>2</sub>
  neighbors), the CH<sub>2</sub> a quartet (three CH<sub>3</sub> neighbors), the integrals 3:2:1, which delivers the entry.
  The OH is a single line because it exchanges (the last subsection closes this).
- **Figure 1** (`fig-ch24-shi-ethanol`, matplotlib, computed): ethanol's first-order spectrum at a
  stated field, from the stored shifts and coupling with a chosen line width, *δ* increasing to the left,
  each multiplet labeled with its group and integral, and the multiplet structure readable (an expanded
  inset or labels with the line spacing *J*). Caption: "computed from measured shifts and coupling
  constants", and the finding first (the triplet and the quartet say that CH<sub>3</sub> and CH<sub>2</sub> are
  neighbors). CSV of the curve.
- a **Common misconception** worded as the wrong idea: "It is tempting to think that the three protons
  of a methyl group split one another's signal, so that the triplet of ethanol's CH<sub>3</sub> comes from the
  protons on its own carbon." Reply: equivalent nuclei do not show their coupling to one another (stated
  as a result; the reason is that their levels shift together, one clause, hedged); the triplet counts
  the two CH<sub>2</sub> protons next door. The chapter varies its openers: 24.1 "Some students picture …", 24.2
  "It is tempting to think …", 24.3 "A common reading of …".
- **Equivalent nuclei, as text with the Worked example.** **Chemically equivalent** (`\term`) nuclei are
  exchanged by a symmetry operation or by fast internal rotation (21.1's operations, cite in a clause)
  and share one shift; **magnetically equivalent** (`\term`) nuclei, in addition, couple equally to every
  other nucleus; one example where the two differ, named, without a figure (a 1,1-difluoroethene or a
  para-disubstituted benzene, hedged), or leave the distinction to one sentence. **Second-order
  spectra** (`\term`), briefly: when Δ*ν* in hertz is not much larger than *J*, the multiplets lean toward
  each other and the simple rules fail (one or two sentences, no analysis); a stronger magnet spreads the
  shifts in hertz while *J* stays fixed, so the spectrum becomes first order (`\term` first-order
  spectrum), one more reason for strong magnets (24.1, cite).
- a **Worked example** (`ex-ch24-shi-ester`): "Which ester is it?" Two stored spectra (shifts, integrals,
  multiplicities) of the two C<sub>4</sub>H<sub>8</sub>O<sub>2</sub> esters, or one spectrum and the two candidate structures; the
  method in a sentence (integrals count protons, multiplicities count neighbors, the shift of the CH<sub>2</sub>
  quartet tells whether it sits on oxygen or on the carbonyl carbon, Table 1's electronegativity trend);
  the assignment. What the student would ask: why is the methyl next to the carbonyl a singlet? (No
  protons on the neighboring carbon.) Your turn: the other ester's spectrum predicted, answer in brackets
  from the stored data. If only one ester is stored, use a different simple molecule from the registry
  and keep the method.
- **Signals that merge, as text with Figure 2 and the In practice box.** **Chemical exchange** (`\term`):
  a proton that moves between two sites, A and B, with a first-order rate constant *k* (10.1's rate
  constant, cite). Slow exchange: two lines, Δ*ν* apart; fast: one line at the average shift; in between,
  the lines broaden and merge at **coalescence** (`\term`), where for two equally populated sites without
  coupling *k*<sub>c</sub> = πΔ*ν*/√2 (`eq-ch24-shi-coal`, stated, with its conditions, not derived). The
  comparison that decides: *k* against Δ*ν* in hertz, so the same exchange coalesces at a higher
  temperature in a stronger magnet (one sentence). Ethanol's OH closes the entry: in an ordinary sample
  it exchanges with traces of water or acid faster than its coupling, so it is a single line and its
  coupling to CH<sub>2</sub> averages out (hedged; very dry samples show it, one clause if sourced).
- **Figure 2** (`fig-ch24-shi-coal`, matplotlib, computed): line shapes of two equally populated
  exchanging sites at several rate constants (slow, near *k*<sub>c</sub>, fast), stacked, from the standard
  two-site exchange line shape (named in the caption as the model, with the chosen Δ*ν* and natural line
  width; no derivation in the text). Message: as exchange speeds up, two lines broaden, merge at *k*<sub>c</sub>
  and narrow into one. CSV of the curves.
- an **In practice** box (`\begin{practice}{…}`), short (about 150 words): a rate constant from
  coalescence, for the stored amide (or other system): Δ*ν* at the stated field gives *k*<sub>c</sub>, and 11.1's
  Eyring equation (`eq-ch11-cls-eyring`, cite) turns *k*<sub>c</sub> at the coalescence temperature into
  Δ<sup>‡</sup>*G* (computed by your script, compared with the stored value if there is one). One sentence on why
  the C–N bond resists rotation (partial double bond, hedged). Registry source required; if none is
  stored, put the calculation in a Practice item instead and say so in your note.

Box count: Quick example, Common misconception, Worked example, In practice (four, the maximum). Never two
of a type adjacent. **One forward pointer at most**, delivered by 24.3: "how a spectrometer records all
these lines at once (Section 24.3)", or "the same splitting rule gives the pattern of a radical in EPR
(Section 24.3)". You may also leave it out.

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: a shift
in hertz at a benchtop and at a high-field spectrometer, and the separation of two signals at each; the
multiplicities and intensities predicted for the groups of a named molecule (diethyl ether, an isopropyl
group with its septet, 1-chloropropane), predictions said to be first order; which protons of named
molecules are chemically equivalent; whether two signals with a stated Δ*ν* and *J* give a first-order
pattern at two fields (the ratio Δ*ν*/*J*); *k*<sub>c</sub> from a stated Δ*ν*; Δ<sup>‡</sup>*G* from *k*<sub>c</sub> and a coalescence
temperature (11.1, cite); assigning the spectrum of another simple compound from stored data.
**Challenges** (1–3), for example: the pattern of a proton coupled to two different sets of neighbors
(a doublet of triplets or a triplet of doublets), its line positions and intensities built by splitting
twice; the coalescence temperature at a second field from the same Δ<sup>‡</sup>*G* (Eyring, solved for the
temperature by trial or by the method of 13.2's Math note, cite); an Arrhenius activation energy from two
exchange rate constants (10.4, cite). Vary contexts (organic synthesis, drug analysis, conformational
change in biomolecules, the laboratory). Avoid pulses, relaxation and EPR (24.3). Each with a full
worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: the coalescence figure with
an exchange-rate slider (the section structure's candidate), and an ethanol spectrum with a field
slider showing *J* fixed while the shifts in hertz spread (Figures 1 and 2 are their static
equivalents).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How does the NMR spectrum of ethanol show three kinds of protons in a 3:2:1 ratio and tell
  which group sits next to which?
- **Answer:** The electrons around each nucleus shield it from the field by a few parts per million, an
  amount set by its surroundings, which places each kind of proton at its own δ; the spins of neighboring
  protons, felt through the bonding electrons, split each signal into *n* + 1 lines with binomial
  intensities, while equivalent protons do not split one another; and protons that trade places faster
  than their frequencies differ merge into one line, which turns the spectrum into a clock for fast
  reactions.
- **Steps** (one per subsection):
  1. Electrons that shield (*σ*, *δ*, field independence; the Quick example).
  2. What sets a shift (electronegativity, ring currents; Table 1).
  3. Neighbors that split a signal (*J*, *n* + 1, Pascal's triangle; Figure 1; the misconception).
  4. Equivalent nuclei (chemical and magnetic equivalence, second-order spectra; the Worked example).
  5. Signals that merge (exchange and coalescence; Figure 2; In practice).
- **Entry: the result first** (the section structure's). Ethanol's spectrum: three signals with areas
  in the ratio 3:2:1, one a triplet, one a quartet, one a single line (stored shifts from the script),
  and the claim that these three facts say which group is bonded to which. By the end of the first page
  the reader knows that shielding places the signals and coupling splits them. The other Chapter 24
  entries differ: 24.1 opens with a striking number (the gap against a bond energy), 24.3 with a
  striking application (MRI tells gray matter from white without a dye).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **16.1** (`sec-ch16-ring`): the ring current (term), "the accepted explanation of several unusual
  magnetic properties of benzene and its relatives", from the two senses of circulation in a field.
- **19.3** (`sec-ch19-diatomics`): diamagnetic (term): a field induces a small opposing moment in
  electron clouds; paramagnetic (term).
- **19.4** (`sec-ch19-polar`): electronegativity (term), the Pauling and Mulliken scales, Table 19.4
  (`tab-ch19-pol-chi`), partial charges with the symbol *δ* (`eq-ch19-pol-dipole`; a different use).
- **18.3, 19.1** (`sec-ch18-pauli`, `sec-ch19-pairbond`): the Pauli principle, spin pairing in a bond
  (terms).
- **18.4** (`sec-ch18-terms`): counting arrangements with factorials, `eq-ch18-ter-count`, and its Math
  note on choosing which spin–orbitals are filled.
- **21.1** (parallel, `sec-ch21-pointgroups`): symmetry operations, for chemical equivalence.
- **10.1, 10.4** (`sec-ch10-rates`, `sec-ch10-arrhenius`): rate constants and their units; the Arrhenius
  equation `eq-ch10-arr-arrhenius` and two-temperature form `eq-ch10-arr-two`.
- **11.1** (`sec-ch11-collisions`): the Eyring equation `eq-ch11-cls-eyring`, Gibbs energy of
  activation (terms); its Quick example uses sucrose (not yours).
- **10.3** (`sec-ch10-sequence`): fast equilibria followed after a temperature jump, relaxation (terms):
  another way the book measures fast rates (one clause if it helps).
- **13.2** (`sec-ch13-photons`): the Math note on solving *f*(*x*) = 0 numerically (for a Challenge).

Molecules and data already used elsewhere: ethanol's thermochemistry and vapor pressure (Part I, its
`species.C2H5OH` keys), its elimination from blood (10.2's In practice); benzene's ring model (16.1);
the chloromethanes nowhere yet. Nothing on chemical shifts, couplings or NMR line shapes exists before
Part IV.
