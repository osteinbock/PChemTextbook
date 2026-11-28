# Section packet: 24.3 Pulsed NMR, MRI and EPR

Chapters 23–24 wave, built 2026-11-15 by a packet agent of the orchestrator, following
`agents/context_packet.md` (all twelve headings). Paths are relative to the project folder
`Documents/OpenPChemTextbook2026/` (ROOT). The real book source is `book/`, where Chapters 0–20 are
merged and edited (Parts I–III are complete in draft). Part IV (Chapters 21–24) is being packeted and
written in parallel, so no Part IV section exists in `book/` yet. You work only in your sandbox
`sandboxes/s243/` (called SB below), a **short book** (`work/short_sandbox_2026-11-14.md`): it builds
the front matter and Part IV only, and its references into Chapters 0–20 print the right numbers as
plain text, without links. Read Chapters 0–20 in `ROOT/book/src`. Every other Part IV section is a
heading-only placeholder while it is written; cite it only as `Section~\ref{sec-…}`. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part IV belongs to semester 2.

## 1. Assignment

- **Section:** 24.3 *Pulsed NMR, MRI and EPR*, Chapter 24 *Magnetic resonance*, the last of three
  sections and the last section of Part IV. It delivers the third part of the chapter's "Why it
  matters" (MRI maps every organ in a body).
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. **This is the fullest section of the part** (outline decision 3: the editor-in-chief
  kept EPR here as a short last subsection), with five subsections, three figures and three boxes; it
  stays inside the band only if every part is lean. A fair split: 250 words on the lead and the entry;
  450 on the net magnetization and the rotating frame with Figure 1; 650 on the free-induction decay and
  the Fourier transform with Figure 2; 400 on relaxation with its Math note; 300 on the Worked example;
  450 on MRI; 150 on the misconception; 150 on the In practice box; 450 on EPR with Figure 3. If you run
  long, shorten MRI and EPR prose before cutting the Fourier transform, which the outline asks you to
  teach.
- **Outline row, verbatim** (`outline/part4_spectroscopy.md`, draft 0.2, approved by the
  editor-in-chief on 2026-11-15):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 24.3 | Pulsed NMR, MRI and EPR | 4 | The vector model and the rotating frame; 90° and 180° pulses; the free-induction decay and its Fourier transform; longitudinal and transverse relaxation (*T*<sub>1</sub>, *T*<sub>2</sub>); magnetic resonance imaging and its contrast; electron paramagnetic resonance: *g*-values (the electron's *g* from Section 17.3), hyperfine coupling, radicals and spin labels | The Fourier transform as splitting a signal into its frequencies (taught here, beyond a Math note); exponential relaxation |

- **Section structure** (`outline/part4_sections.md`, approved): Key idea "A short radio pulse tips the
  net magnetization, whose decaying signal holds every frequency at once; relaxation times give MRI its
  contrast, and the same physics with electron spins is EPR." Entry (striking application): an MRI
  scanner tells gray matter from white without any dye, using only how fast the water protons forget a
  pulse. Five subsections, kept in this order (§10). The Key idea may be reworded (at most about 30
  words), not changed in substance.
- **Titles.** Under the revised rule 4 (2026-11-15) standard names stay ("rotating frame",
  "free-induction decay", "Fourier transform", "spin–lattice relaxation", "hyperfine coupling",
  "*g*-value"); rename only borrowed wording. From memory, not from a checked contents page (the style
  checker checks): Atkins 12C "Pulse techniques in NMR" has "The magnetization vector", "Spin
  relaxation", "Spin decoupling", "The nuclear Overhauser effect"; 12D "Electron paramagnetic
  resonance" has "The g-value", "Hyperfine structure". Do not use those as headings. The working titles
  below are better.
- **Chapter idea** (the opener stub is the orchestrator's, do not edit it): "the energy gap NMR detects
  is less than a millionth of a chemical bond energy, yet it maps every hydrogen in a molecule and, in an
  MRI scanner, every organ in a body." **You deliver the last clause** (MRI). Do not repeat the opener's
  sentence.

## 2. Neighbors

**Before this section (Chapter 24):**

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 24.1 | Nuclear spins in a magnetic field | 4 | Nuclear spin and magnetic moment, by analogy with the electron spin of Section 17.3; nuclear *g*-factor and magnetogyric ratio; energy levels in a field and the resonance condition; the Larmor frequency (precession explained here, where it is first needed); population differences and why sensitivity rises with field strength | The small-*x* approximation for a population difference |
| 24.2 | Chemical shifts and spin–spin coupling | 4 | Shielding and the δ scale; typical shifts and what sets them; spin–spin coupling constants; first-order multiplets and their intensities; chemically and magnetically equivalent nuclei; second-order spectra, briefly; chemical exchange and coalescence as a way to measure rate constants (Chapter 10) | Binomial coefficients and Pascal's triangle |

24.1 and 24.2 are written at the same time and are placeholders in SB. Cite them only by label and
restate what you use in words. From 24.1 (`sec-ch24-nuclear`): nuclear spin, *γ*, the resonance
condition *ν* = *γB*/2π, precession at the Larmor frequency (explained there, the first time in the
book), the small population excess, and the sentence that the sign of *γ* decides which level lies
lower (for ¹H the α state; for the electron, whose moment points against its spin, the opposite). From
24.2 (`sec-ch24-shifts`): the chemical shift *δ* in ppm (for the water–fat shift), the *n* + 1 rule and
binomial intensities from Pascal's triangle (for the methyl radical's four EPR lines), and exchange. 24.2
may close with a forward pointer to you ("how a spectrometer records all these lines at once", or "the
same splitting rule gives the pattern of a radical in EPR"); deliver it. Their planned Key ideas (not
final): 24.1, a nucleus with spin is a small magnet whose levels split in a field, radio waves at the
Larmor frequency flip it, and the tiny population difference sets the sensitivity; 24.2, electrons shield
each nucleus by a few parts per million, which spreads a molecule's nuclei across the δ scale, and
neighboring spins split each signal into a multiplet that counts them. From Chapter 22: 22.1
(`sec-ch22-light`) owns lifetime broadening (your line width from *T*<sub>2</sub> is its NMR case; cite).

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
| Shielding constant *σ*, chemical shift *δ*; typical shifts; spin–spin coupling, *J*; first-order multiplets; equivalence; second-order spectra briefly; exchange and coalescence | 24.2 (`sec-ch24-shifts`) |
| **Net magnetization; the rotating frame; radio-frequency pulses, 90° and 180° pulses; free-induction decay; the Fourier transform (taught); longitudinal and transverse relaxation, *T*<sub>1</sub>, *T*<sub>2</sub>, inversion recovery; line width from *T*<sub>2</sub>; MRI: field gradients, *T*<sub>1</sub>- and *T*<sub>2</sub>-weighted contrast, contrast agents; EPR: *g*-values, hyperfine coupling, radicals, spin labels** | **24.3** (`sec-ch24-pulsed`) |

So in this section: the precession of one moment is 24.1's (cite; the net magnetization precesses the
same way); a chemical shift is 24.2's (cite; use *δ* for the water–fat difference without defining it
again); Pascal's triangle is 24.2's (cite for the methyl radical, no new Math note). Two-dimensional
NMR, the nuclear Overhauser effect and decoupling stay out (outline decision 6: two-dimensional NMR
beyond a mention is left out of version 1); one clause naming two-dimensional NMR is allowed.

**Chapter 24's shared examples, so that no calculation is done twice.** 24.1: ¹H and ¹³C in one stated
magnet, the table of NMR nuclei, the gap against a bond energy, the population excess. 24.2: ethanol, a
series of measured shifts, the ester Worked example, an amide's coalescence. **24.3: the protons of
water and fat (Figure 2), gray and white matter (entry, MRI contrast), an inversion-recovery series
computed from one stored *T*<sub>1</sub> (Worked example), one gadolinium contrast agent (In practice), the
methyl radical (Figure 3), a nitroxide spin label.**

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

General knowledge: an MRI scan as a medical image; radicals as reactive species with an unpaired
electron. Chapter 0 and Part II: exponential decay, the semi-log plot (0.2); first-order decay and the
lifetime 1/*k* (10.2); relaxation toward equilibrium with a relaxation time (10.3). Part III: waves,
period and angular frequency, superposition (13.1); complex numbers and Euler's formula (14.1);
orthogonal functions, whose product integrates to zero (14.3, Figure 14.5); vectors and the cross
product (16.2); the electron's spin, the Bohr magneton, the electron *g*-factor printed with its CODATA
minus sign, the Stern–Gerlach experiment (17.3); paramagnetic and unpaired electrons (19.3). Part IV
(parallel): lifetime broadening (22.1); nuclear spin, *γ*, resonance, precession, populations (24.1);
*δ*, multiplets, Pascal's triangle (24.2).

## 4. Notation (`spec/notation.md`)

**Listed:** *g* for the electron (and nuclear) *g*-factor (§6); *h*, *ħ*, *e*, *k*<sub>B</sub> (§2); *ν*
frequency (§5); *t* time; vectors bold through `\vect{}` (§1). From 17.3: *μ*<sub>B</sub> (Bohr magneton),
*g*<sub>e</sub>, *B* in tesla, *E* = −*μ*<sub>*z*</sub>*B*. From 24.1 and 24.2 (parallel, list them as used): *γ*, *B*<sub>0</sub>,
*ν*<sub>L</sub>, *ω*<sub>L</sub>, *I*, α and β, *δ*.

**Not in notation.md; use these forms and list them in your note:**

- **Net magnetization:** **M** (`\vect{M}`), the sum of the nuclear moments per unit volume (or of the
  sample, said which), with ***M*<sub>0</sub>** its equilibrium value along the field and ***M*<sub>*z*</sub>**,
  ***M*<sub>*xy*</sub>** its components along and across the field. *M* is molar mass in Part I and M a third
  body in 10.5 and 23.3 (upright); 18.4's *M*<sub>*L*</sub>, *M*<sub>*S*</sub> are quantum numbers in another chapter.
- ***B*<sub>1</sub>** for the amplitude of the radio-frequency field (24.1 writes *B*<sub>0</sub> for the static field).
- **Rotating frame:** axes *x*′, *y*′ (primes), *z* along the field, said once. (23.1 uses primes for upper
  states, in another chapter.)
- ***θ*** for the flip angle of a pulse, *θ* = *γB*<sub>1</sub>*t*<sub>p</sub>, with ***t*<sub>p</sub>** the pulse duration
  (upright "p"). *θ* is the polar angle of 16.3 and the provisional Celsius temperature of notation §1;
  neither appears here.
- ***T*<sub>1</sub>** and ***T*<sub>2</sub>** (italic *T*, numeral subscripts) for the longitudinal and transverse relaxation
  times, never without the subscript (outline decision 7). They are times, not temperatures; temperature
  hardly appears in this section (say "at body temperature" in words). 23.2's upright state label T<sub>1</sub>
  is another chapter.
- **Field gradient:** d*B*/d*x* (a derivative, 0.2 and 12.1 cite, no new letter), or ***G*** proposed, said
  once (Gibbs energy *G* does not appear). Recommended: d*B*/d*x*, which needs no proposal.
- **Times in an imaging sequence:** in words ("the time between repetitions", "the time before the
  signal is read"); the MRI abbreviations TR and TE, if used at all, once in words, not as symbols.
- **EPR:** ***g*** for a measured *g*-value of a radical, a positive number; the resonance condition
  *hν* = *gμ*<sub>B</sub>*B* (`eq-ch24-pul-epr`). **Sign:** 17.3 prints *g*<sub>e</sub> with CODATA's minus sign
  (`s173-ge`), because the electron's moment points against its spin; EPR quotes the magnitude, so say
  in one sentence that the free electron's *g*-value is |*g*<sub>e</sub>| (`s173-ge-abs` exists in 17.3; recompute
  from `constants.g_e` in your script), and that the lower level is the one whose moment lies along the
  field (24.1's sentence on the sign of *γ*, cite). ***a*** for the hyperfine coupling constant, in mT
  (the van der Waals *a* and the activity *a*<sub>B</sub> of Part I do not appear).
- **Relaxivity** of a contrast agent in words (no symbol; *r* is 23.2's distance and a radius elsewhere).

**Collisions:** **M** (above); *θ* (above); *T*<sub>1</sub>, *T*<sub>2</sub> (above); *g* the *g*-value (Part V's
degeneracy does not appear); *a* (above); *t* time against *t*<sub>p</sub> (subscript); *ν* for both NMR and EPR
frequencies (say which in each sentence; GHz for EPR, MHz for NMR).

**Terms** (`\term` once each): net magnetization (or magnetization), rotating frame, radio-frequency
pulse (or pulse), 90° pulse, 180° pulse, free-induction decay (FID), Fourier transform, longitudinal
relaxation (spin–lattice relaxation), transverse relaxation (spin–spin relaxation), inversion recovery,
magnetic resonance imaging (MRI), field gradient, contrast agent, electron paramagnetic resonance (EPR;
also called electron spin resonance, ESR), *g*-value, hyperfine coupling, hyperfine coupling constant,
spin label. Spin echo only if you use it (`\term`). Do not `\term` vector model (16.2), relaxation,
relaxation time (10.3), paramagnetic (19.3), Bohr magneton, electron *g*-factor (17.3), precession,
Larmor frequency, resonance condition (24.1), chemical shift, coupling constant (24.2), superposition,
interference (13.1), orthogonal (14.3), semi-log plot (0.2), lifetime broadening (22.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 23–24 values are being added now by a registry agent: read **in full**
`work/ch23/registry_values.md` (it covers Chapters 23 and 24) and its numbers check
`work/ch23/flags_registry.json` as soon as it exists and **before you finalize any number**; every
finding concerns every section, so decide in your script how to handle any that touch you and say so in
your note. Read the Chapter 21–22 notes (`work/ch21/registry_values.md`, check
`work/ch21/flags_registry.json`) for any key you share. Earlier notes: `work/ch17/registry_values.md`
(`constants.mu_B`, `constants.g_e` with its sign, `constants.m_p`). No values are copied into this
packet; the data you need:

- **The proton's magnetogyric ratio** (24.1's key; recompute *ν*<sub>L</sub> in your script) and the
  electron's (or |*g*<sub>e</sub>| and *μ*<sub>B</sub>), for the ratio of EPR to NMR frequencies in one field.
- **Tissue** (entry, MRI): *T*<sub>1</sub> and *T*<sub>2</sub> of gray and white matter at one stated field and body
  temperature, from one source, measured; the shift between the protons of water and of fat, in ppm,
  for Figure 2 (a value from a sourced entry; the field of Figure 2 chosen and said so).
- **Inversion recovery** (Worked example): one stored *T*<sub>1</sub> (gray matter, or a stated water sample) from
  which your script computes the data points (said in the text: "computed from the stored *T*<sub>1</sub>"; no
  invented noise presented as measurement; if you add scatter to practice fitting, say it is added).
- **Contrast agent** (In practice): one gadolinium(III) complex with its measured relaxivity at a stated
  field and temperature, and a typical concentration in blood after a dose, if stored. Registry source
  required.
- **EPR:** the methyl radical's *g*-value and hyperfine coupling constant to its three protons; a
  nitroxide spin label's (TEMPO or as stored) coupling constant to ¹⁴N; the spectrometer frequency of
  one EPR band (a stored typical X-band frequency, or chosen and said so).
- **Constants:** `constants.h`, `mu_B`, `g_e`, `e`, `m_p`, `k_B`.

**Missing, probably.** MRI images (none planned: no photographs, no downloads, no AI images; a computed
or schematic image of a head would mislead and is not wanted). Measured FIDs or EPR spectra as curves
(Figures 2 and 3 are computed, said so). A value you need that is not there is proposed in your note
with its source and added to SB's registry with full source, never typed into the text.

Every number reaches the text through `\val{s243-…}` from `compute/ch24/ch24_03.py`. Values earlier
chapters printed are recomputed from the registry in your own script. In matplotlib labels write °, *,
δ, ′ and subscripts as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

- **The Fourier transform as splitting a signal into its frequencies** (outline: taught in the text,
  beyond a Math note; not a box). Build it in four steps, each one paragraph or less: (1) a
  free-induction decay from one kind of proton is a cosine at its frequency times a decaying
  exponential; from several kinds it is their sum (13.1's superposition, cite); (2) to ask how much of a
  trial frequency *ν* the signal holds, multiply it by cos 2π*νt* and integrate over time; (3) if *ν*
  matches a component, the product stays positive and the integral grows; if not, the product swings
  between positive and negative lobes that cancel, as in 14.3's Figure 14.5 (`fig-ch14-ope-orth`, cite);
  (4) repeating this for every *ν* turns the signal into a spectrum, the **Fourier transform**
  (`\term`), with a peak at each frequency present and a width set by how fast the signal decays (about
  1/π*T*<sub>2</sub>, stated, not derived; 22.1's lifetime broadening, cite). One sentence that a sine term
  handles phase and that the two are combined with 14.1's complex exponentials (`eq-ch14-sch-euler`,
  cite) in practice; a computer does the integrals (the script uses a discrete transform, said in the
  caption). One equation at most for the transform itself, `eq-ch24-pul-ft`, with every symbol defined.
- **Exponential relaxation** (Math note, outline): *M*<sub>*xy*</sub> decays as e<sup>−*t*/*T*<sub>2</sub></sup> and *M*<sub>*z*</sub>
  returns to *M*<sub>0</sub> as 1 − e<sup>−*t*/*T*<sub>1</sub></sup> (or 1 − 2e<sup>−*t*/*T*<sub>1</sub></sup> after a 180° pulse); the gap to
  equilibrium shrinks by the factor e in each relaxation time, as 10.3's concentrations did
  (`eq-ch10-seq-relax`, cite) and as 10.2's first-order decay does (cite), and a plot of the logarithm of
  the gap against *t* is straight with slope −1/*T*<sub>1</sub> (0.2's semi-log plot, cite). One to four
  sentences, at the place the relaxation equations appear; do not restate it in the Worked example.

## 7. References to imitate for form, not content

`book/src/ch14_03.tex` (orthogonal functions and Figure 14.5, which you build on), `book/src/ch10_03.tex`
(relaxation toward equilibrium, a computed figure, a Worked example from a relaxation), `book/src/ch17_03.tex`
(the electron's moment, the A look back you do not repeat), `book/src/ch16_02.tex` and its TikZ source
`book/figures/src/ch16_02_cross.tex` (vectors drawn in three dimensions, for your rotating-frame
schematic), their practice and solution files, and `book/compute/ch14/ch14_03.py`,
`book/compute/ch10/ch10_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from earlier chapters.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch24_03.tex` | replace the placeholder; starts `\section{Pulsed NMR, MRI and EPR}\label{sec-ch24-pulsed}` (numbers as 24.3) |
| `SB/src/ch24_03_practice.tex` | `\practicegroup{sec-ch24-pulsed}`, then `\practiceitem{prc-ch24-pul-…}{…}` and `\challengeitem{chl-ch24-pul-…}{…}` |
| `SB/src/ch24_03_solutions.tex` | `\solution{…}{…}` entries, each ending with a one-line answer (below) |
| `SB/compute/ch24/ch24_03.py` | every number; writes `SB/compute/out/ch24_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch24_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch24/24-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P24.n and C24.n;
`work/practice_challenges_conversion.md` is the record of macros and prefixes). In your prose call them
Practice items and Challenges. Write **4–8 Practice items and 1–3 Challenges**, each with a full worked
solution whose last line is a one-line answer, `\answer{…}` (`spec/formatting.md` §10, 2026-11-15). The
macro may not be defined in SB yet: then end each solution with a line "Answer: …" and the orchestrator
converts it.

Labels, hyphens only, free part starting with `pul-`: `eq-ch24-pul-…`, `fig-ch24-pul-…`,
`tab-ch24-pul-…`, `ex-ch24-pul-…`, `der-ch24-pul-…`, `prc-ch24-pul-…`, `chl-ch24-pul-…`. `\val` keys
start with `s243-`. Number the flip angle (`eq-ch24-pul-angle`), the free-induction decay
(`eq-ch24-pul-fid`), the Fourier transform if you display it (`eq-ch24-pul-ft`), the two relaxation laws
(`eq-ch24-pul-t1`, `eq-ch24-pul-t2`), the frequency in a gradient (`eq-ch24-pul-gradient`) and the EPR
resonance condition (`eq-ch24-pul-epr`). Do not edit the chapter file `SB/src/ch24.tex`, the opener
stub, the placeholders, Chapters 0–23, the style files or the build scripts; if you need a new command,
ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements
(no `tryit`, no `\tryit`) and no code listings. Chapter 24's one A look back is planned for 24.1.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit, headless (it replaces the browser pane): copy `tools/axe/axe.min.js` into `SB/html/`;
copy `tools/axe/audit_all.js` to `SB/audit_s243.js` and set its `FILTER` line there to
`/^(Ch24\.S3|Ch24|Ch24\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (never edit the shared file); run
`node ROOT\tools\axe\headless_axe.mjs http://localhost:8770/sandboxes/s243/html/index.html SB\audit_s243.js SB\axe_s243.json`;
read the result file; remove `axe.min.js` afterward. The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s243/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the
text height short because of your content (three figures in four pages make gaps likely: test early).
Run `python -X utf8 -I tools/prose_stats.py sandboxes/s243/src/ch24_03.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. If the print build stops at `\chaptersummary` with "perhaps a missing \item", your section
lacks its `\keyidea`. Check that MathML and the HTML read **M**, *M*<sub>*xy*</sub>, e<sup>−*t*/*T*<sub>2</sub></sup> (a nested
subscript in a superscript), 90° and the integral of the transform sensibly, and that the relaxation laws
reflow at 320 px. **Figure 1 is a schematic** (TikZ, built with the pipeline in
`spec/figures_and_accessibility.md` §1): every schematic gets a human editor's review; keep it clean,
test it at column width, and give it a long description that states the axes, the field directions and
where **M** starts and ends. Wait for every build to finish before reporting. Render every figure and
look at it.

## 10. Subsections, boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the
section introduces quantitative relations: the flip angle, the relaxation laws, the EPR condition). In
this order:

- **Lead, as text.** After the entry (§11): the small excess of nuclear moments adds to a net
  magnetization along the field; a short radio pulse tips it, and it then precesses and decays, giving a
  signal that holds every frequency of the sample at once, which a Fourier transform separates into a
  spectrum; the two times in which the magnetization recovers depend on how water moves in each tissue,
  which is the contrast of MRI; and unpaired electrons do the same at far higher frequency, in EPR.
- **The net magnetization and the rotating frame, as text with Figure 1.** The moments of 24.1 (cite)
  add to the **net magnetization** **M** (`\term`), *M*<sub>0</sub> along the field at equilibrium (the excess of
  24.1, cite), with no component across it, because the individual moments precess with random phases.
  **M** behaves like a classical vector (16.2, cite; it is a sum over many spins, so the cones of a
  single spin do not restrict it): in a field it precesses at the Larmor frequency. A weak field **B**<sub>1</sub>
  turning at the Larmor frequency, the **radio-frequency pulse** (`\term`), looks static in the
  **rotating frame** (`\term`), a frame that turns with it about *z*; there **B**<sub>0</sub>'s effect vanishes
  (the precession is taken out by the frame's own turning, one sentence) and **M** precesses about **B**<sub>1</sub>,
  through the flip angle *θ* = *γB*<sub>1</sub>*t*<sub>p</sub> (`eq-ch24-pul-angle`). A **90° pulse** (`\term`) lays **M**
  in the *x*′*y*′ plane; a **180° pulse** (`\term`) inverts it. A number: the duration of a 90° pulse for a
  stated *B*<sub>1</sub> (chosen, said so), from the script.
- **Figure 1** (`fig-ch24-pul-frame`, TikZ schematic, flag for human review): rotating-frame axes *x*′,
  *y*′, *z*; **B**<sub>0</sub> along *z* (drawn as a label or a long arrow), **B**<sub>1</sub> along *x*′; **M** starting along
  *z* and tipped by 90° to −*y*′ (or *y*′, by your sign convention, said in the caption) with a curved arrow
  for its path. Message: in the rotating frame a pulse along *x*′ turns **M** about *x*′, and a 90° pulse
  leaves it across the field. Long description: axes, both fields, the start, the path and the end of
  **M**.
- **A signal that holds every frequency, as text with Figure 2.** After a 90° pulse **M** precesses in the
  laboratory across the field and induces a voltage in a coil, the **free-induction decay** (`\term`,
  FID), a cosine at the Larmor frequency of each kind of proton (each shifted by its *δ*, 24.2, cite)
  decaying as the moments get out of step (`eq-ch24-pul-fid`). The Fourier transform, taught here in
  four steps (§6). One pulse excites every frequency at once and the signal can be repeated and added,
  which is why every modern spectrometer works this way (one sentence, hedged; 24.2's spectra are
  recorded so, which delivers 24.2's pointer if it wrote one). Two-dimensional NMR named in a clause at
  most.
- **Figure 2** (`fig-ch24-pul-fid`, matplotlib, computed): (a) the FID of the protons of water and fat at
  a chosen field (two decaying cosines at frequencies a stored *δ* apart, shown in the rotating frame so
  that the beat is visible, said so), (b) its Fourier transform, two lines at the two frequencies.
  Panels compared directly, labeled (a) and (b). Message: the tangled signal holds two frequencies, and
  the transform separates them into two lines. Caption: computed from stated shifts and relaxation time,
  by a discrete Fourier transform. CSV of both panels.
- **Forgetting a pulse, as text with the Math note and the Worked example.** **Longitudinal
  relaxation** (`\term`, also spin–lattice relaxation): *M*<sub>*z*</sub> returns to *M*<sub>0</sub> with the time *T*<sub>1</sub>, as
  the spins hand the pulse's energy to their surroundings (`eq-ch24-pul-t1`); **transverse relaxation**
  (`\term`, also spin–spin relaxation): *M*<sub>*xy*</sub> decays with *T*<sub>2</sub>, as the spins lose their common phase
  (`eq-ch24-pul-t2`), which needs no energy exchange and in liquids and tissue is at least as fast as the
  return of *M*<sub>*z*</sub> (*T*<sub>2</sub> ≤ *T*<sub>1</sub> there, stated with that condition; the strict theoretical bound is
  looser, so do not claim it as a law). Math note (§6). The line width of Figure 2 is set by *T*<sub>2</sub> (cite §6's
  step 4). Both times depend on how fast the molecules around the spins move (one or two sentences,
  hedged; water in tissue against pure water, numbers only if stored). **Inversion recovery** (`\term`):
  a 180° pulse, a delay, a 90° pulse to read *M*<sub>*z*</sub>.
- a **Worked example** (`ex-ch24-pul-t1`): "How long does gray matter take to forget a pulse?" A
  computed inversion-recovery series (delays and signals from the stored *T*<sub>1</sub>, said so); the method in
  a sentence (the signal crosses zero at *t* = *T*<sub>1</sub> ln 2, or the logarithm of the gap is straight with
  slope −1/*T*<sub>1</sub>); *T*<sub>1</sub> recovered from the printed points (the printed result follows from printed
  inputs). What the student would ask: why invert first rather than tip by 90°? (The signal runs over
  twice the range, from −*M*<sub>0</sub> to *M*<sub>0</sub>, and the zero crossing is easy to locate.) Your turn: white
  matter's *T*<sub>1</sub> from its zero crossing, answer in brackets from the script.
- **Pictures from spins, as text with the misconception and the In practice box.** **Magnetic resonance
  imaging** (`\term`, MRI): a **field gradient** (`\term`) makes the field, and with it the Larmor
  frequency, grow along *x* (`eq-ch24-pul-gradient`), so the Fourier transform of the signal becomes a map
  of how many protons sit at each *x*; gradients along other directions and repeated pulses build an image
  (no k-space, no sequence diagrams). Contrast: tissues differ in *T*<sub>1</sub> and *T*<sub>2</sub> (the entry's gray and
  white matter, stored); repeating pulses faster than full recovery makes short-*T*<sub>1</sub> tissue bright
  (a "*T*<sub>1</sub>-weighted" image), waiting before reading the signal makes long-*T*<sub>2</sub> tissue bright (one
  sentence each; the signal fractions for the two tissues at one chosen timing from your script deliver the
  entry). Spin echo in one sentence only if you need it (`\term`).
- a **Common misconception** worded as the wrong idea: "A common reading of an MRI image is that its
  brightness shows where the protons are, so that the brightest regions hold the most water." Reply: the
  brightness is the signal at the chosen timing, which depends on the proton density and on *T*<sub>1</sub> and
  *T*<sub>2</sub>; the same tissue can be bright in one image and dark in another, and regions whose protons have a
  very short *T*<sub>2</sub>, such as bone, stay dark although they contain hydrogen (hedged). The chapter varies its
  openers: 24.1 "Some students picture …", 24.2 "It is tempting to think …", 24.3 "A common reading of …".
  Separate it from the In practice box by at least a paragraph.
- an **In practice** box (`\begin{practice}{…}`), short (about 150 words): MRI contrast agents. A
  gadolinium(III) complex, paramagnetic with seven unpaired electrons (19.3's paramagnetism, cite; the
  count from the configuration, one clause), shortens the *T*<sub>1</sub> of water that meets it; with the stored
  relaxivity and blood concentration your script computes the new *T*<sub>1</sub> (relaxation rates add, the
  rule of 23.2's competing rate constants, cite in a clause). Registry source required; if none is
  stored, leave the box out and say so in your note.
- **Unpaired electrons, as text with Figure 3.** **Electron paramagnetic resonance** (`\term`, EPR,
  also ESR): the electron's moment (17.3, cite) in a field gives two levels, *hν* = *gμ*<sub>B</sub>*B*
  (`eq-ch24-pul-epr`), with the **g-value** (`\term`) of a free electron the magnitude of 17.3's *g*<sub>e</sub>
  (§4; the sign sentence). The ratio of EPR to ¹H NMR frequencies in one field (computed), which is why
  EPR runs in the microwave region at fields where NMR runs at radio frequencies; the stored EPR band's
  frequency and the resonance field it needs. Only species with unpaired electrons are seen, radicals and
  many metal ions (19.3's paramagnetic, cite). A radical's *g*-value departs slightly from the free
  electron's (spin–orbit coupling, 17.3, cite, hedged). **Hyperfine coupling** (`\term`): the field of
  nearby nuclear spins adds to the applied field, so *n* equivalent protons split the line into *n* + 1
  lines with 24.2's binomial intensities (cite, no new Math note), spaced by the **hyperfine coupling
  constant** *a* (`\term`); the methyl radical's four lines (Figure 3). A **spin label** (`\term`): a stable
  nitroxide radical attached to a protein, whose ¹⁴N (*I* = 1, 24.1, cite) gives three lines and whose line
  shape reports how freely the label moves (hedged, one sentence).
- **Figure 3** (`fig-ch24-pul-epr`, matplotlib, computed): the EPR spectrum of the methyl radical at the
  stored *g* and *a*, as the first derivative of the absorption against field in mT (the way EPR spectra
  are recorded, said in the caption, with one sentence in the text), the line positions marked with their
  1:3:3:1 intensities. Message: three equivalent protons split the line into four, with binomial
  intensities. CSV of the curve. If the derivative display needs too much explanation for the space,
  plot the absorption lines instead and say so in the caption.

Box count: Worked example, Common misconception, In practice. Never two of a type adjacent. No forward
pointer: this is the last section of Part IV (a pointer to Part V's statistical mechanics would not be
delivered by the next few sections; leave it out).

**Practice items** (4–8), practicing the section's ideas inside chemical questions, for example: the
duration of a 90° pulse for a stated *B*<sub>1</sub>, and the flip angle of a pulse of stated length; the line
width in hertz of a signal with a stored *T*<sub>2</sub>, and the *T*<sub>2</sub> implied by a measured width; the fraction of
*M*<sub>0</sub> recovered a stated time after a 90° pulse; *T*<sub>1</sub> from the zero crossing of an inversion recovery;
the spread of Larmor frequencies across a stated head width in a stated gradient; which of gray and white
matter is brighter when pulses repeat at a stated interval (stored *T*<sub>1</sub>); the resonance field of a radical
of stored *g* at the stored EPR frequency; the line positions of the methyl radical, or the three lines of
a nitroxide. **Challenges** (1–3), for example: how long an FID must be recorded to resolve two lines a
stated frequency apart, from the Fourier picture (two cosines must drift out of step by at least one cycle);
the repetition interval that maximizes the difference in signal between gray and white matter (setting a
derivative to zero, 18.1's Math note, cite); the EPR pattern of a radical with two sets of equivalent
protons (a stored ethyl or allyl radical, or a hypothetical one, said so). Vary contexts (medicine,
materials, biochemistry, radicals in combustion and in the atmosphere). Avoid chemical shifts and
coupling patterns as the main idea (24.2) and populations (24.1). Each with a full worked solution whose
numbers come from the compute script.

**Interactives.** None in the text. In your note, name where one would go: an FID with sliders for the
two frequencies and *T*<sub>2</sub>, its Fourier transform updating beside it (the section structure's candidate),
and a rotating-frame view of **M** tipped by a pulse of chosen length (Figures 1 and 2 are their static
equivalents).

**The sentence rule** of `spec/style_guide.md` §3 (2026-11-14) applies: keep the main clause together,
and put long qualifications after it rather than between subject and verb or verb and object; short
fronted phrases and varied sentence shapes are welcome. Do not overcorrect.

## 11. Storyline (a proposal; improve it if you find better)

- **Question:** How does an MRI scanner tell gray matter from white without any dye, using only the
  protons of water?
- **Answer:** The spins' small excess adds to a net magnetization along the field; a radio pulse tips it
  across, where it precesses and decays, and the decaying signal holds every frequency present, which a
  Fourier transform sorts into a spectrum; the magnetization recovers with two times, *T*<sub>1</sub> along the field
  and *T*<sub>2</sub> across it, that depend on how the water moves in each tissue; field gradients turn frequency
  into position, and the timing of the pulses turns the two relaxation times into contrast; electron
  spins obey the same physics at far higher frequency, which is EPR.
- **Steps** (one per subsection):
  1. The net magnetization and the rotating frame (pulses; Figure 1).
  2. A signal that holds every frequency (the FID and the Fourier transform; Figure 2).
  3. Forgetting a pulse (*T*<sub>1</sub>, *T*<sub>2</sub>, the Math note; the Worked example).
  4. Pictures from spins (gradients, contrast; the misconception; In practice).
  5. Unpaired electrons (EPR, *g*-values, hyperfine coupling, spin labels; Figure 3).
- **Entry: a striking application** (the section structure's). An MRI image distinguishes gray matter
  from white matter in the living brain without any dye, because their water protons recover from a
  pulse at different rates (the two stored *T*<sub>1</sub> values in the first paragraph). By the end of the first
  page the reader knows that the section explains the pulse, the signal and the recovery, and that the
  same ideas end in EPR. The other Chapter 24 entries differ: 24.1 opens with a striking number (the gap
  against a bond energy), 24.2 with its result (ethanol's spectrum).

## 12. What the book already has (`work/book_map.md`, Chapters 0–20)

Cite by label; never teach again; never reuse an earlier worked example.

- **0.2** (`sec-ch00-calculus`): exponentials, the semi-log plot (term), `eq-ch00-clc-lin`.
- **10.2, 10.3** (`sec-ch10-time`, `sec-ch10-sequence`): first-order decay and the lifetime 1/*k*;
  relaxation and relaxation time (terms), `eq-ch10-seq-relax` (the gap to equilibrium shrinks by e in each
  relaxation time), Figure 10.5 (lactose's relaxation; Example 10.3 is lactose, not yours).
- **13.1** (`sec-ch13-waves`): waves, period, angular frequency, superposition, interference (terms),
  `eq-ch13-wav-omega`.
- **14.1** (`sec-ch14-schrodinger`): complex numbers, Euler's formula `eq-ch14-sch-euler` (terms).
- **14.3** (`sec-ch14-operators`): orthogonal (term), Figure 14.5 (`fig-ch14-ope-orth`, the positive and
  negative areas of a product of two orthogonal functions cancel) and the Math note on sin *x* sin 2*x*: the
  seed of your Fourier transform.
- **16.2** (`sec-ch16-angmom`): vectors, the cross product, vector model (term), Figure 16.3's TikZ.
- **17.3** (`sec-ch17-spin`): the electron's spin and moment, `eq-ch17-spi-bohr`, `eq-ch17-spi-moment`
  with *g*<sub>e</sub> printed negative (`s173-ge`, `s173-ge-abs`), spin–orbit coupling, the Stern–Gerlach A look
  back (do not repeat).
- **19.3** (`sec-ch19-diatomics`): paramagnetic and diamagnetic (terms), unpaired electrons and O<sub>2</sub>.
- **18.1** (`sec-ch18-approx`): the Math note on setting a derivative to zero to find a minimum (for a
  Challenge).
- **12.1** (`sec-ch12-gases`): fluxes driven by gradients (the word "gradient" in another sense; one
  clause at most if it helps).

Molecules and data already used elsewhere: none of tissue, gadolinium complexes, the methyl radical or
nitroxides. The electron's *g*-factor and the Bohr magneton (17.3). Nothing on pulses, relaxation in the
NMR sense, Fourier transforms, MRI or EPR exists before Part IV.
