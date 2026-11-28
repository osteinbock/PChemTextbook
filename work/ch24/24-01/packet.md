# Section packet: 24.1 Nuclear spins in a magnetic field

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s241/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 24.1 *Nuclear spins in a magnetic field*, Chapter 24 *Magnetic resonance*, the first of
  three sections. **It delivers the first part of the chapter's "Why it matters"** (the size of the gap
  NMR detects).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: 300 words on the lead and the entry; 650 on nuclei with spin and Table 1;
  550 on levels in a field and the resonance condition with Figure 1; 650 on precession; 550 on the
  population difference with its Math note; 350 on the Worked example; 200 on the misconception; 150
  on an optional A look back.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 24.1 | Nuclear spins in a magnetic field | 4 | Nuclear spin and magnetic moment, by analogy with the electron spin of Section 17.3; nuclear *g*-factor and magnetogyric ratio; energy levels in a field and the resonance condition; the Larmor frequency (precession explained here, where it is first needed); population differences and why sensitivity rises with field strength | The small-*x* approximation for a population difference |

- **Section structure** (`outline/part4_sections.md`, approved): Key idea "A nucleus with spin is a
  small magnet whose levels split in a field; radio waves at the Larmor frequency flip it, and the tiny
  population difference sets the sensitivity." Entry (striking number): the gap NMR detects is less
  than a millionth of a bond energy (ratio from the script), and an excess of only a few nuclei per
  million makes the whole signal. Four subsections, kept in this order (§10). The Key idea may be
  reworded (at most about 30 words), not changed in substance. **Check the entry's "a few nuclei per
  million" against your script**: at the fields of chemistry spectrometers the computed excess may be
  tens per million; print what the script gives at the field you choose, in words that match it.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("Larmor frequency",
  "resonance condition", "magnetogyric ratio"); rename only borrowed wording. The outline's title check
  records Atkins 12A "The energies of nuclei in magnetic fields" and Engel & Reid 17.2 (2nd ed.) "The
  Energy of Nuclei of Nonzero Nuclear Spin in a Magnetic Field"; from memory (the style checker checks),
  Atkins 12A also has "The NMR spectrometer". Do not use those as headings. The working titles below are
  better.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the energy gap NMR detects
  is less than a millionth of a chemical bond energy, yet it maps every hydrogen in a molecule and, in an
  MRI scanner, every organ in a body." **You deliver the first clause**: the gap and the bond energy as
  numbers from your script, and the ratio. The opener states the idea in words; your entry turns it into
  numbers and adds the population excess. Do not repeat the opener's sentence; refer back to it in a
  clause ("the gap of the chapter opening").

## 2. Neighbors

**After this section (Chapter 24):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 24.2 | Chemical shifts and spin–spin coupling | 4 | Shielding and the δ scale; typical shifts and what sets them; spin–spin coupling constants; first-order multiplets and their intensities; chemically and magnetically equivalent nuclei; second-order spectra, briefly; chemical exchange and coalescence as a way to measure rate constants (Chapter 10) | Binomial coefficients and Pascal's triangle |
| 24.3 | Pulsed NMR, MRI and EPR | 4 | The vector model and the rotating frame; 90° and 180° pulses; the free-induction decay and its Fourier transform; longitudinal and transverse relaxation (*T*<sub>1</sub>, *T*<sub>2</sub>); magnetic resonance imaging and its contrast; electron paramagnetic resonance: *g*-values (the electron's *g* from Section 17.3), hyperfine coupling, radicals and spin labels | The Fourier transform as splitting a signal into its frequencies (taught here, beyond a Math note); exponential relaxation |

24.2 and 24.3 are written at the same time and are placeholders in SB. Their planned Key ideas (not
final): 24.2, electrons shield each nucleus by a few parts per million, which spreads a molecule's
nuclei across the δ scale, and neighboring spins split each signal into a multiplet that counts them;
24.3, a short radio pulse tips the net magnetization, whose decaying signal holds every frequency at
once, relaxation times give MRI its contrast, and the same physics with electron spins is EPR. **Both
build on your resonance condition and your precession**: 24.2 writes the local field with a shielding
constant, 24.3 sums your precessing moments into a net magnetization and tips it. Neither can cite your
equations (parallel writing); they restate the resonance condition in words and cite this section. From
Chapter 22: 22.1 (`sec-ch22-light`) owns absorption, spontaneous and stimulated emission and level
populations from the Boltzmann factor; 22.4 (`sec-ch22-bands`) mentions nuclear spin briefly, for the
statistics that make rotational line intensities alternate. You define the nuclear spin quantum number
properly; cite 22.4 in a clause if it helps.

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
| **Nuclear spin, *I*, *m*<sub>*I*</sub>; nuclear magneton, nuclear *g*-factor, magnetogyric ratio *γ*; levels in a field, the resonance condition; Larmor frequency and precession (first in the book); population difference and sensitivity; nuclear magnetic resonance (term); the table of NMR nuclei** | **24.1** (`sec-ch24-nuclear`) |
| Shielding constant *σ*, chemical shift *δ*; typical shifts; spin–spin coupling, *J*; first-order multiplets; equivalence; second-order spectra briefly; exchange and coalescence | 24.2 (`sec-ch24-shifts`) |
| Net magnetization, rotating frame, 90° and 180° pulses; free-induction decay and the Fourier transform; *T*<sub>1</sub>, *T*<sub>2</sub>; MRI and its contrast; EPR: *g*-values, hyperfine coupling, radicals and spin labels | 24.3 (`sec-ch24-pulsed`) |

So in this section: one nucleus in a uniform field, its levels, its precession and the populations of
many such nuclei. No shielding, no chemical shift, no coupling (24.2); no net magnetization as a vector
that a pulse tips, no relaxation, no Fourier transform, no electron resonance (24.3). You may say in a
clause that the many precessing moments add to a small net moment along the field, which is what an
instrument detects; 24.3 develops it. The level populations come from the Boltzmann factor as 22.1 uses
it (cite 22.1 and 11.1), but the small-*x* treatment of the difference is yours.

**Chapter 24's shared examples, so that no calculation is done twice.** **24.1: ¹H and ¹³C in one
stated magnet (the Worked example), the table of NMR nuclei, the entry's gap against a bond energy, the
population excess at one field and temperature.** 24.2: ethanol (entry and Figure 1), one molecule for
the Worked example, one exchanging molecule for coalescence (In practice). 24.3: water and fat protons
(the free-induction decay), gray and white matter, an inversion-recovery series, a contrast agent, the
methyl radical, a nitroxide spin label. The electron's *g*-factor and the EPR frequency are 24.3's: do
not compute an electron resonance here (a clause comparing the nuclear magneton with 17.3's Bohr
magneton is yours).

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

General chemistry and organic chemistry: an NMR spectrum as a picture many have seen, protons and
carbon-13 as the nuclei observed, an MRI scan as a word. Part III: a magnet's energy in a field,
*E* = −*μ*<sub>*z*</sub>*B*, the moment of a circulating charge, *e*/2*m*<sub>e</sub> per unit of angular momentum, the Bohr
magneton, the electron *g*-factor, spin quantum numbers and the Stern–Gerlach experiment (17.3);
vectors, the cross product, torque, the vector model and its cones (16.1, 16.2); stationary states
whose phase turns as e<sup>−i*Et*/*ħ*</sup> (14.1); spin functions α and β (18.3); photon energies (13.2);
radio waves in NMR named (13.1). Part II and Chapter 0: the Boltzmann factor (11.1, 13.3); energy
on the scale of *RT* (0.1); the linear approximation e<sup>*x*</sup> ≈ 1 + *x* (0.3). Part IV (parallel):
populations from the Boltzmann factor, absorption and stimulated emission (22.1); nuclear spin
statistics (22.4).

## 4. Notation (`spec/notation.md`)

**Listed:** *g* for the nuclear (and electron) *g*-factor (§6; degeneracy *g* is Part V only); *h*,
*ħ*, *e*, *k*<sub>B</sub>, *N*<sub>A</sub> (§2); *ν* frequency (§5); *E* energy; *T* temperature. 17.3 writes *μ*<sub>B</sub>
(Bohr magneton), *g*<sub>e</sub> (electron *g*-factor, printed with its CODATA minus sign, `s173-ge`), *B* for
the magnetic field in tesla and *E* = −*μ*<sub>*z*</sub>*B*; use them as 17.3 does (*g*<sub>e</sub> is pending in the
notation batch).

**Not in notation.md; use these forms and list them in your note:**

- ***I*** for the **nuclear spin quantum number** and ***m*<sub>*I*</sub>** for its component quantum number
  (*m*<sub>*I*</sub> = *I*, *I* − 1, …, −*I*), as 17.3's *s* and *m*<sub>*s*</sub>. *I* is the moment of inertia in
  Chapter 16 and in 22.2 and the ionization energy in 19.3–19.4: neither appears in Chapter 24.
- ***μ*<sub>N</sub>** for the **nuclear magneton**, *eħ*/2*m*<sub>p</sub> (17.3's Bohr magneton with the proton mass),
  and ***g*<sub>N</sub>** for the nuclear *g*-factor of a given nucleus (with the nucleus in parentheses where
  needed, *g*<sub>N</sub>(¹³C)). *μ*<sub>B</sub> is the chemical potential of species B in Part I; it does not appear
  here, and 17.3 already uses *μ*<sub>B</sub> for the Bohr magneton.
- ***γ*** for the **magnetogyric ratio** (also called the gyromagnetic ratio, named once), the moment per
  unit of angular momentum, *μ*<sub>*z*</sub> = *γħm*<sub>*I*</sub> and *γ* = *g*<sub>N</sub>*μ*<sub>N</sub>/*ħ*; with the nucleus as
  a label when two appear, *γ*(¹H), *γ*(¹³C). *γ* is the heat-capacity ratio of Chapter 2 and, with a
  species label, an activity coefficient; neither appears here. Its unit, rad s⁻¹ T⁻¹ (or s⁻¹ T⁻¹), said
  once, and *γ*/2π in MHz T⁻¹ where frequencies are wanted.
- **Magnetic moment:** **μ** (`\vect{\mu}`) and its component *μ*<sub>*z*</sub>, as in 17.3. In Chapter 24 *μ*
  means a magnetic moment; the electric dipole **μ** of 22.1 and the reduced mass *μ* of 15.3 do not
  appear. Say so in a clause.
- ***B*<sub>0</sub>** for the static field of a magnet (17.3's *B*, with the subscript once two fields could be
  confused; 24.3 adds *B*<sub>1</sub> for the radio-frequency field). The second virial coefficient *B* and the
  rotational constant *B̃* do not appear.
- ***ν*<sub>L</sub>** for the **Larmor frequency**, *γB*<sub>0</sub>/2π, and ***ω*<sub>L</sub>** = *γB*<sub>0</sub> for the angular
  frequency of precession (13.1's *ω* = 2π*ν*, cite). A spectrometer is named by the Larmor frequency of
  ¹H in its magnet ("a 400 MHz spectrometer"), said once; 24.2 uses the same convention.
- **Spin states and populations:** α (*m*<sub>*I*</sub> = +½) and β (*m*<sub>*I*</sub> = −½), as 18.3's spin functions
  (cite); ***N*<sub>α</sub>**, ***N*<sub>β</sub>** for their populations, *N* for the total. α and β are 19.2's and
  20.2's integrals in other chapters and 22.4's polarizability *α*: say nothing that invites the
  confusion.

**Collisions:** *I* (above); *γ* (above); **μ** magnetic here (above); *μ*<sub>N</sub>, *μ*<sub>B</sub> (above); *B*<sub>0</sub>
(above); *g*<sub>N</sub> positive for ¹H (its moment points along its spin) against 17.3's negative *g*<sub>e</sub>
(the electron's moment points against its spin): say in one sentence that the sign of *γ* decides which
level lies lower, so that for ¹H the α state is lower, while for the electron of 17.3 the lower state
has the spin against the field; 24.3 relies on this sentence for EPR.

**Terms** (`\term` once each): nuclear spin, nuclear spin quantum number, nuclear magneton, nuclear
*g*-factor, magnetogyric ratio, nuclear magnetic resonance (NMR), resonance condition, precession,
Larmor frequency. Do not `\term` Bohr magneton, electron *g*-factor, Stern–Gerlach experiment, spin
quantum number (17.3), torque (16.1), cross product, vector model, space quantization (16.2), spin
functions (18.3), linear approximation (0.3), stimulated emission (22.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Read the Chapter 21–22 notes (`work/ch21/registry_values.md`, check
`work/ch21/flags_registry.json`) for any key you share with 22.1 or 22.4 (nuclear spins). Earlier
notes: `work/ch17/registry_values.md` (`constants.mu_B`, `constants.g_e` with its sign, `constants.m_p`),
`work/ch15/registry_values.md` (nuclide masses). No values are copied into this packet; the data you
need:

- **Nuclei** (Table 1, the Worked example): for ¹H, ²H, ¹³C, ¹⁴N, ¹⁵N, ¹⁹F, ³¹P, the spin *I*, the
  magnetic moment or *g*-factor (or *γ* directly, CODATA for the proton), and the natural abundance; the
  spin zero of ¹²C and ¹⁶O. The existing nuclide entries (`nuclides.H-1`, `H-2`, `C-12`, `N-14`, `O-16`,
  `F-19`) hold masses; the Chapter 23 agent adds the magnetic data (as new fields or new nuclides).
  Compute *γ* and *ν*<sub>L</sub> in your script from what is stored, and say which.
- **A bond energy for the entry's ratio:** recompute one already in the book (the H–H bond, 19.1's
  *D*<sub>0</sub> from 0 K formation enthalpies, or 3.2's H–H bond enthalpy at 298.15 K), with the same keys
  and rounding, and cite where it was printed.
- **Fields:** the field of one stated spectrometer (a round ¹H frequency, said as chosen, or a stored
  commercial field if the registry has one) and, for a Practice item, an MRI field; values chosen for
  an item are said to be chosen.
- **History** (A look back, optional): the first NMR signals in bulk matter (1946), only if the Chapter
  23 registry has a `history` entry; otherwise leave the box out.
- **Constants:** `constants.h`, `e`, `m_p`, `mu_B`, `g_e`, `k_B`, `N_A`.

**Missing, probably.** A photograph of an early spectrometer (none planned; no download). A value you
need that is not there is proposed in your note with its source and added to SB's registry with full
source, never typed into the text.

Every number reaches the text through `\val{s241-…}` from `compute/ch24/ch24_01.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
α, β and superscript mass numbers as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **The small-*x* approximation for a population difference** (Math note, outline). With
  *x* = Δ*E*/*k*<sub>B</sub>*T* ≪ 1, the Boltzmann ratio *N*<sub>β</sub>/*N*<sub>α</sub> = e<sup>−*x*</sup> ≈ 1 − *x* (0.3's
  `eq-ch00-est-exp`, cite), so *N*<sub>α</sub> − *N*<sub>β</sub> ≈ *N*<sub>α</sub>*x* and, since the two populations are each very
  nearly *N*/2, (*N*<sub>α</sub> − *N*<sub>β</sub>)/*N* ≈ *x*/2 = *γħB*<sub>0</sub>/2*k*<sub>B</sub>*T*. Show every step (the
  replacement of *N*<sub>α</sub> by *N*/2 named as the second approximation); check the condition with the
  script's *x* at room temperature; one sentence on when it fails (very low temperature or very high
  field, a Challenge).
- **The cross product for the torque**, only if your precession argument uses it: one sentence recalling
  16.2's right-hand rule and that **μ** × **B** is perpendicular to both (`eq-ch16-ang-cross`, cite), at
  its first use in Chapter 24. Skip it if you describe the torque in words with 16.2's wrench.

## 7. References to imitate for form, not content

`book/src/ch17_03.tex` (a magnetic moment from angular momentum, *E* = −*μ*<sub>*z*</sub>*B*, the Stern–Gerlach
A look back), `book/src/ch16_02.tex` (vectors, the cross product, the cones of Figure 16.4 and their
TikZ source `book/figures/src/ch16_02_cross.tex`), `book/src/ch13_03.tex` (a Boltzmann factor at room
temperature), their practice and solution files, and `book/compute/ch17/ch17_03.py`. The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch24_01.tex` | replace the placeholder; starts `\section{Nuclear spins in a magnetic field}\label{sec-ch24-nuclear}` (numbers as 24.1) |
| `SB/src/ch24_01_practice.tex` | `\practicegroup{sec-ch24-nuclear}`, then `\practiceitem{prc-ch24-nuc-…}{…}` and `\challengeitem{chl-ch24-nuc-…}{…}` |
| `SB/src/ch24_01_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch24/ch24_01.py` | every number; writes `SB/compute/out/ch24_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch24_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch24/24-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P24.n and C24.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro may not be defined in SB yet: then end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `nuc-`: `eq-ch24-nuc-…`, `fig-ch24-nuc-…`,
`tab-ch24-nuc-…`, `ex-ch24-nuc-…`, `der-ch24-nuc-…`, `prc-ch24-nuc-…`, `chl-ch24-nuc-…`. `\val` keys
start with `s241-`. Number the moment (`eq-ch24-nuc-moment`, *μ*<sub>*z*</sub> = *γħm*<sub>*I*</sub>), the energy levels
(`eq-ch24-nuc-energy`), the resonance condition (`eq-ch24-nuc-resonance`, *ν*<sub>L</sub> = *γB*<sub>0</sub>/2π) and the
population difference (`eq-ch24-nuc-excess`); later chapters and the chapter reader may cite them. Do
not edit the chapter file `SB/src/ch24.tex`, the opener stub, the placeholders, Chapters 0–23, the style
files or the build scripts; if you need a new command, ask in your note. The box environments are
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`),
`lookback` and `mathnote`. No interactive elements (no `tryit`, no `\tryit`) and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s241.js` and set its `FILTER` line there to
`/^(Ch24\.S1|Ch24|Ch24\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s241/html/index.html SB\audit_s241.js SB\axe_s241.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s241/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s241/src/ch24_01.tex` and meet `spec/voice_textbook.md` §6. Run Python as `python -I`; write
LaTeX and scripts with the Write and Edit tools. If the print build stops at `\chaptersummary` with
"perhaps a missing \item", your section lacks its `\keyidea`. Check that MathML and the HTML read the
isotope labels (¹H, ¹³C as `${}^{1}\mathrm{H}$`), *m*<sub>*I*</sub>, *γ*/2π and the vector **μ** × **B**
sensibly. Table 1 needs a marked header row, at most six or seven columns, quantity-calculus headings
(*γ*/(10<sup>7</sup> rad s⁻¹ T⁻¹) or (*γ*/2π)/(MHz T⁻¹), *ν*<sub>L</sub>/MHz) and right-aligned numeric cells in HTML. If
you draw a precession schematic, it is TikZ, built with the pipeline in
`spec/figures_and_accessibility.md` §1, flagged for human review. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: the resonance condition, the population difference). In
this order:

- **Lead, as text.** After the entry (§11): a nucleus with spin is a small magnet; in a field its
  orientations have energies a tiny step apart, radio waves of exactly the matching frequency flip it,
  which is the frequency at which its moment turns about the field, and the signal comes from the small
  excess of nuclei in the lower level, which grows with the field.
- **Nuclei with spin, as text with Table 1.** By analogy with 17.3 (cite): many nuclei carry an
  angular momentum of their own, **nuclear spin** (`\term`), with the **nuclear spin quantum number** *I*
  (`\term`) in place of *s* and 2*I* + 1 values of *m*<sub>*I*</sub>. ¹H and ¹³C have *I* = ½ like the electron;
  ²H and ¹⁴N have *I* = 1; ¹²C and ¹⁶O have *I* = 0 and are invisible, which is why organic NMR watches
  ¹H and the rare ¹³C (one sentence on even–even nuclei at most, hedged). The moment: 17.3's ring of
  charge gives *e*/2*m* per unit of angular momentum; with the proton's mass the unit is the **nuclear
  magneton** (`\term`), smaller than 17.3's Bohr magneton by the mass ratio (the script's number); a
  **nuclear *g*-factor** (`\term`) corrects for the nucleus's inner structure, as *g*<sub>e</sub> did for the
  electron (no nuclear physics). The **magnetogyric ratio** *γ* (`\term`), moment per unit of angular
  momentum, so *μ*<sub>*z*</sub> = *γħm*<sub>*I*</sub> (`eq-ch24-nuc-moment`). Its sign (§4): positive for ¹H, so its moment
  points along its spin.
- **Table 1** (`tab-ch24-nuc-nuclei`): nucleus, *I*, *γ* (or *γ*/2π), natural abundance/%, and *ν*<sub>L</sub>/MHz
  in the magnet of the Worked example (computed, said so in the caption). Finding-first caption: each
  nucleus resonates at its own frequency in one magnet, and the proton has the largest *γ* of the
  common nuclei (or what the stored data show). Five to seven rows.
- **Levels in a field and the resonance condition, as text with Figure 1.** 17.3's *E* = −*μ*<sub>*z*</sub>*B*
  (cite) gives *E* = −*γħm*<sub>*I*</sub>*B*<sub>0</sub> (`eq-ch24-nuc-energy`): for *I* = ½ two levels, α below β for
  positive *γ*, their gap *γħB*<sub>0</sub> proportional to the field. Radio waves are absorbed (22.1, cite) when
  *hν* equals the gap, and the photon's one unit of angular momentum (17.3's selection rule, cite)
  allows Δ*m*<sub>*I*</sub> = ±1, so for any *I* the levels are equally spaced and one line results; the
  **resonance condition** (`\term`) *ν* = *γB*<sub>0</sub>/2π (`eq-ch24-nuc-resonance`). Limiting case: no field,
  no gap. A number: the ¹H frequency in the chosen magnet, and the gap in J mol⁻¹ against *RT* (0.1's
  energy scale, cite), which delivers the opener's comparison once more in molar units. **Nuclear
  magnetic resonance** (`\term`, NMR) named here.
- **Figure 1** (`fig-ch24-nuc-levels`, matplotlib, computed): the energies of the α and β levels of ¹H
  against *B*<sub>0</sub> (from zero to the field of a large commercial magnet, chosen and said so), with a
  vertical double arrow at the Worked example's field labeled with its frequency; optionally ¹³C's pair
  as dashed lines with a smaller slope. Message: the gap grows in proportion to the field, so a stronger
  magnet raises the frequency. CSV of the lines.
- **A spin that precesses, as text.** Precession is explained here for the first time in the book
  (Part III avoided it). Classical picture first: a magnetic moment tied to an angular momentum in a field
  feels a torque **μ** × **B**<sub>0</sub> (16.1's torque, 16.2's cross product and wrench, cite; the Math note of
  §6 if you use the symbol form), perpendicular to the moment and to the field; a torque changes the
  angular momentum in its own direction (16.1, cite), so the spin does not swing into the field but its
  tip moves around it at a fixed angle, like a spinning top under gravity, a **precession** (`\term`). The
  rate is *ω*<sub>L</sub> = *γB*<sub>0</sub>, the **Larmor frequency** (`\term`) *ν*<sub>L</sub> = *γB*<sub>0</sub>/2π, the same as the
  resonance frequency (show it in two or three lines from d**L**/d*t* = **μ** × **B**<sub>0</sub> = *γ***L** × **B**<sub>0</sub>, or
  state it with a hedge-free sentence and put the derivation in a Challenge; say which in your note). The
  quantum picture in a sentence or two: a spin in a superposition of α and β has *x* and *y* components
  that turn at (*E*<sub>β</sub> − *E*<sub>α</sub>)/*h*, because each stationary state's phase turns at its own rate
  (14.1's `eq-ch14-sch-stationary`, cite), and its *z* component lies on 16.2's cone (cite Figure 16.4).
  Resonance, read this way: radio waves whose field turns with the precessing moment push it steadily,
  as pushes in step with a swing do (an analogy kept physical; one sentence; 24.3 develops the pulse).
- **Why stronger magnets see more, as text with the Math note, the Worked example and the
  misconception.** The populations of α and β follow the Boltzmann ratio (22.1, 11.1, cite); the
  excess is tiny because the gap is tiny (Math note, §6; `eq-ch24-nuc-excess`): (*N*<sub>α</sub> − *N*<sub>β</sub>)/*N*
  ≈ *γħB*<sub>0</sub>/2*k*<sub>B</sub>*T*. Absorption and stimulated emission (22.1, cite) cancel except for the
  excess, so the signal is proportional to it: twice the field, twice the excess, and in addition a
  faster precession induces a larger voltage in the detector coil (hedged, no exponent unless sourced).
  Limiting cases: *T* → 0 puts every spin in α (the approximation fails first, a Challenge); a larger *γ*
  means a larger excess (¹H against ¹³C), and ¹³C also suffers from its low abundance.
- a **Worked example** (`ex-ch24-nuc-magnet`): "At what frequencies do ¹H and ¹³C resonate in a stated
  magnet, and how large is the excess of protons in the lower level at room temperature?" Method in a
  sentence; *ν*<sub>L</sub> for both from *γ*; *x* and the excess per million; the excess of protons in a stated
  sample (for example the protons of 1 mL of water, from its density and molar mass in Part I's
  registry keys, cited), a large number that is still a small fraction. What the student would ask: why
  not cool the sample? (The excess grows as 1/*T*, but the sample is a liquid near room temperature; one
  clause.) Your turn: ¹⁹F or a different field, answer in brackets from the script.
- a **Common misconception** worded as the wrong idea: "Some students picture the nuclear spins of a
  sample in a magnet all lined up along the field, like compass needles." Reply: the field only tilts the
  odds, by the excess just computed; each spin keeps a component across the field and precesses about it
  (16.2's cones, cite), and only the sum over the whole sample has a small net moment along the field,
  which is what an NMR instrument detects. The chapter varies its openers: 24.1 "Some students picture
  …", 24.2 "It is tempting to think …", 24.3 "A common reading of …". Place it after the Worked example
  (never adjacent to another misconception).
- an optional **A look back** (Chapter 24's only one): the first NMR signals in bulk matter (1946), text
  only, about 150 words, if the registry history entry exists; tell what the experiment teaches (a
  resonance found in ordinary paraffin wax or water, not in a beam as Stern and Gerlach's was, 17.3's A
  look back, cite), not biographies. If the box would sit beside the misconception, place it at the end of
  the first subsection instead.

Box count: Worked example, Common misconception, optional A look back; a Quick example only if a step
needs one (for example the nuclear magneton against the Bohr magneton). Never two of a type adjacent. No
forward pointer is needed; at most one, to 24.2 or 24.3, delivered by its target ("the electrons around
each nucleus shift this frequency slightly, Section 24.2").

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: the
resonance frequencies of ¹⁹F and ³¹P in a stated magnet (fluorinated drugs, phosphates in cells); the
field needed for a spectrometer of stated ¹H frequency, and its ¹³C frequency; the levels and allowed
transitions of ²H or ¹⁴N (*I* = 1) and why one line still results; the gap at a stated MRI field in
J mol⁻¹ against *RT* at body temperature (0.1, cite); the population excess of protons at body
temperature in a stated MRI field, and how many excess protons a stated volume of water holds; the
precession period of a proton in the Worked example's magnet; why ¹²C and ¹⁶O give no NMR signal and
²H does. **Challenges** (1–3), for example: the exact population difference, tanh(*x*/2), against the
small-*x* result, and the temperature at which they differ by 1 percent in a stated magnet; the Larmor
frequency derived from the torque, d**L**/d*t* = *γ***L** × **B**<sub>0</sub>, by following the tip of **L** around the
field; the relative sensitivity of ¹³C and ¹H with a stated rule for how the signal grows with *γ*
(the rule given in the item, not asserted in the text) and natural abundance. Vary contexts (organic
synthesis, medicine, materials, biology). Avoid chemical shifts and couplings (24.2) and pulses and
relaxation (24.3). Each with a full worked solution whose numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: a field-strength slider
that moves the two levels of Figure 1 apart, with the resonance frequency and the population excess
updating, and a precessing arrow beside it (Figure 1 and Table 1 are its static equivalent).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How can radio waves, whose photons carry less than a millionth of a bond energy, detect
  the hydrogen atoms of a molecule at all, and why do chemists buy ever stronger magnets?
- **Answer:** A nucleus with spin is a small magnet; in a field its orientations are split by an energy
  proportional to the field, radio waves at the Larmor frequency, the rate at which the moment precesses
  about the field, flip it, and at room temperature the lower level holds only a tiny excess of nuclei,
  an excess, and with it the signal, that grows with the field.
- **Steps** (one per subsection):
  1. Nuclei with spin (*I*, the nuclear magneton, *g*<sub>N</sub>, *γ*; Table 1).
  2. Levels in a field and the resonance condition (Figure 1).
  3. A spin that precesses (the Larmor frequency, classically and in a sentence of quantum mechanics).
  4. Why stronger magnets see more (the population excess, the Math note, the Worked example, the
     misconception).
- **Entry: a striking number** (the section structure's). The gap a proton's NMR line measures, in a
  stated magnet, against the energy of a chemical bond (both from the script, with the ratio), and the
  population excess that makes the whole signal (from the script, in words that match its size). The
  chapter opening states the idea; you give the numbers and refer back in a clause. By the end of the
  first page the reader knows that the section explains where the gap comes from and why so small an
  excess is enough. The other Chapter 24 entries differ: 24.2 opens with its result (ethanol's
  spectrum), 24.3 with a striking application (MRI tells gray matter from white without a dye).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **17.3** (`sec-ch17-spin`): *E* = −*μ*<sub>*z*</sub>*B* in a field *B* in tesla; the moment of a circulating charge,
  −(*e*/2*m*<sub>e</sub>)*L*; `eq-ch17-spi-spin`, `eq-ch17-spi-bohr` (Bohr magneton, term),
  `eq-ch17-spi-moment` (*μ*<sub>*z*</sub> = *g*<sub>e</sub>*μ*<sub>B</sub>*m*<sub>*s*</sub>, with *g*<sub>e</sub> printed negative, `s173-ge`); the
  Stern–Gerlach experiment (term) and its A look back; the selection rule (term) from the photon's one
  unit of angular momentum; Example 17.3 is sodium's spin–orbit constant (not yours).
- **16.1** (`sec-ch16-ring`): angular velocity, angular momentum, moment of inertia, torque (terms);
  angular momentum changes only when a torque acts.
- **16.2** (`sec-ch16-angmom`): vectors, the cross product (`eq-ch16-ang-cross`, term), the wrench and
  torque, `eq-ch16-ang-cone`, the cones of Figure 16.4, vector model, space quantization (terms); "as long
  as no torque acts, **L** keeps its size and direction".
- **14.1** (`sec-ch14-schrodinger`): stationary states and their turning phase (`eq-ch14-sch-stationary`).
- **18.3** (`sec-ch18-pauli`): spin functions α and β (term).
- **13.1, 13.2** (`sec-ch13-waves`, `sec-ch13-photons`): radio waves in NMR named in Figure 13.3's
  discussion; *ω* = 2π*ν* (`eq-ch13-wav-omega`); *E* = *hν* (`eq-ch13-pho-photon`).
- **0.1** (`sec-ch00-units`): energies on the scale of *RT*, Figure 0.1 (thermal energy against bonds).
- **0.3** (`sec-ch00-estimates`): the linear approximation, `eq-ch00-est-exp` (e<sup>*x*</sup> ≈ 1 + *x*).
- **11.1, 13.3** (`sec-ch11-collisions`, `sec-ch13-discrete`): the Boltzmann factor (Math notes).
- **19.1, 3.2** (`sec-ch19-pairbond`, `sec-ch03-formation`): *D*<sub>0</sub>(H<sub>2</sub>) and bond enthalpies, for the
  entry's comparison (recompute, cite).

Molecules and data already used elsewhere: silver atoms in the Stern–Gerlach experiment (17.3), the
Bohr magneton and *g*<sub>e</sub> (17.3), the proton mass in reduced masses (15.3, 17.1). Nothing on nuclear spin,
precession, NMR frequencies or nuclear populations exists before Part IV.
