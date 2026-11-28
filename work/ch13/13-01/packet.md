# Section packet: 13.1 Waves: wavelength, frequency and speed

Chapter 13 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s131/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.2–13.4
and 14.1–14.4 are written at the same time in their own sandboxes; in SB they are heading-only placeholders,
and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2, and **this section opens it**: it is the first page of quantum mechanics a
student reads, although it contains no quantum mechanics.

## 1. Assignment

- **Section:** 13.1 *Waves: wavelength, frequency and speed*, Chapter 13 *The evidence for quanta*, the
  first of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note. The outline's header asks
  the writers of Chapters 13–17 explicitly to write to the target rather than stop early (this stretch is
  short in commercial texts and the editor-in-chief wants it full). A fair split: 450 words on the snapshot
  and the history (Math notes 1 and 2, Figure 1); 450 on the speed, built up from "one wavelength passes in
  one period", and light; 500 on angular frequency and angular wavenumber, with sin(*kx* − *ωt*) moving at
  *ω*/*k* (Math note 3); 200 on the misconception; 300 on the spectroscopist's wavenumber (Math note 4);
  350 on the Worked example; 450 on superposition and interference from a path difference; 300 on standing
  waves (Figure 2); 250 on the electromagnetic spectrum (Figure 3).
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 13.1 | Waves: wavelength, frequency and speed | 4 | A wave seen two ways: as a snapshot in space (wavelength *λ*) and as a history at one place (period *T*, frequency *ν* = 1/*T*); its speed as distance over time, built up from "one wavelength passes in one period": *c* = Δ*x*/Δ*t* = *λ*/*T* = *λν*; angular frequency *ω* = 2π*ν* and angular wavenumber *k* = 2π/*λ*, and why physicists use them (sin(*kx* − *ωt*) moves to the right at *ω*/*k*); the spectroscopist's wavenumber *ν̃* = 1/*λ* in cm<sup>−1</sup>, kept clearly apart from *k*; superposition, interference from a path difference, and standing waves (needed in Sections 13.4, 14.1 and 15.1); the electromagnetic spectrum from radio waves to X-rays, with the speed of light; every quantity explained in the flow of the text with a physical example (a water wave, a guitar string, visible light), never as a list of equations; interactive candidate: a traveling wave with sliders for *λ* and *ν* and a moving marker that shows Δ*x*/Δ*t* (static equivalent: a snapshot and a history side by side) | Taught here: the sine of an angle in radians; a function of position and time read as a snapshot (fixed *t*) and as a history (fixed *x*); radians per second versus cycles per second; reciprocal units (cm<sup>−1</sup>) |

  **Why this section exists** (outline, decision 11): the section must build each quantity up from a physical
  picture, one at a time, so that a student who has never been comfortable with waves can follow. Do not
  hurry; do not stack definitions. "Never as a list of equations" is binding.

  The title passed the title check (closest found: Engel & Reid "Classical Waves and the Nondispersive Wave
  Equation"; Atkins "Time- and frequency-domain signals"). Avoid subsection headings that copy commercial
  texts ("The wave equation", "Classical waves", "Wave motion", "The nature of light"); headings that state
  the physics are better ("A snapshot and a history", "One wavelength per period", "Counting in radians",
  "Waves that add", "Waves held at both ends", "One speed for all light"). Decision 8 leaves the classical
  wave equation out of version 1: do not write it down.
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch13_opener.tex` is the
  orchestrator's, do not edit it): "the color of a star gives its surface temperature, the faint microwave
  glow left over from the early universe gives the temperature of space, and the dark lines in sunlight name
  the elements of the Sun; classical physics explains none of these readings, and one idea, that energy
  comes in quanta, explains all of them." This section supplies the vocabulary for every one of those
  readings (wavelength, frequency, wavenumber, the spectrum) and stays classical.

## 2. Neighbors

**Who owns what in Chapter 13.** All four sections are written at the same time. In SB, Sections 13.2–13.4
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch13-photons}`, `Section~\ref{sec-ch13-discrete}`, `Section~\ref{sec-ch13-matterwaves}`,
never to their equations, figures or boxes. Chapter 14 is written in parallel as well (labels
`sec-ch14-schrodinger`, `sec-ch14-born`, `sec-ch14-operators`, `sec-ch14-uncertainty`).

| Topic | Owner |
| --- | --- |
| *E* = *hc*/*λ* for one photon and *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* per mole (Eq. 0.1), the electronvolt, the visible range 380–700 nm, green light of the candela (540 THz, *λ* = *c*/*ν* as a Quick example), the cesium frequency as the definition of the second, Example 0.1 (violet light against the H–H bond) | 0.1 |
| Exponentials, derivatives, the chain rule, integrals; a first look at partial derivatives | 0.2 |
| e<sup>*x*</sup> ≈ 1 + *x*, the Taylor series, linear approximations | 0.3 |
| A function of position and time read at a fixed instant and at a fixed place (∂/∂*t* "at a fixed place", ∂/∂*x* "at a fixed instant"; the spreading Gaussian profile) | 12.2 |
| **A wave as a snapshot (*λ*) and a history (*T*, *ν* = 1/*T*); *v* = *λ*/*T* = *λν*, and *c* = *λν* for light; the sine in radians; *ω* = 2π*ν*, *k* = 2π/*λ*, sin(*kx* − *ωt*) moving at *ω*/*k*; the spectroscopist's wavenumber *ν̃* = 1/*λ* in cm⁻¹; superposition; interference from a path difference (whole and half wavelengths); standing waves on a string held at both ends, *λ* = 2*L*/*n*, nodes; the electromagnetic spectrum with one example per region; the misconception that *ω* and *ν* are the same quantity in different units (Common misconception); the cesium microwave in five quantities (Worked example)** | **13.1** |
| Blackbody radiation (standing waves in a cavity, cited from you), Planck, Wien's law, stars and the cosmic microwave background, the photoelectric effect, the photon *E* = *hν* = *ħω* and its momentum, *h* and *ħ* | 13.2 |
| Fraunhofer lines, line spectra, the Balmer formula as data, energy levels from lines, heat capacities of solids and Einstein's model | 13.3 |
| The de Broglie relation *p* = *h*/*λ* = *ħk*, electron diffraction, the double slit with *d* sin *θ* = *nλ* and small angles, single electrons, wave–particle duality, the baseball | 13.4 |
| The Schrödinger equation motivated from a standing wave and the de Broglie relation; complex numbers; e<sup>i*kx*</sup> | 14.1 |

So in this section: introduce every wave quantity the Part uses, with the symbols later sections will use,
and stop at classical waves. **No photons, no *E* = *hν*, no *h***: that is 13.2's opening move, and 0.1
already gave *E* = *hc*/*λ* as a units exercise. If you mention that light carries energy, do it in words.
Interference stops at "the path difference is a whole number of wavelengths" (with a two-source picture);
**the double-slit geometry *d* sin *θ* = *nλ* and the small-angle approximation are 13.4's** (its Math note),
so do not derive them. Standing waves stop at a string held at both ends; the particle in a box is 15.1's,
and "a confined wave can only have certain wavelengths" may be said once, without electrons.

**Outline rows of the neighbors, verbatim.** No section precedes 13.1 in the chapter (Section 12.2 closed
Part II). After it:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.2 | Light comes in packets | 5 | Blackbody radiation; the classical prediction and its failure at short wavelengths; Planck's quantization and his distribution; Wien's displacement law, read on the colors of stars (the Sun, a red and a blue star) and on the cosmic microwave background (about 2.7 K, peak near 1 mm); the photoelectric effect and the photon, *E* = *hν* = *ħω*; photon momentum; *h* and *ħ* = *h*/2π, and why the book writes each where it does | Limits of a function for small and large arguments (e<sup>*x*</sup> − 1 ≈ *x* recovers the classical result); finding the maximum of a function, solved numerically for Wien's law |

**Chapter 13's shared examples, so that no calculation is done twice.** Yours: the cesium clock's
microwave (Worked example: wavelength, wavenumber, angular frequency, angular wavenumber), the red He–Ne
laser line and the yellow sodium D line as visible examples (wavelength and frequency only, never a photon
energy), Cu Kα1 as the X-ray example, the visible band, and any chosen illustrative water wave or string.
13.2's: stars, the cosmic microwave background, Millikan's sodium and the mercury lines, photons per second
from a laser. 13.3's: the sodium D lines as Fraunhofer's D and their photon energies, the Balmer lines, the
heat capacities of graphite, copper and lead. 13.4's: Davisson and Germer, the single-electron double slit,
Cu Kα1 against an electron of the same wavelength, the baseball.

**One set of rules for the whole chapter** (all four packets carry them):

- **Units.** Wavelengths in nm for visible and ultraviolet light, pm or nm for X-rays and electron waves,
  µm, mm or cm for infrared and microwaves; the registry stores atomic lines in ångström: convert in the
  script, and print Å at most once per section, only where a historical number is quoted as printed, with
  nm beside it. Frequencies in Hz with prefixes (THz, GHz); angular frequency in rad s⁻¹ (siunitx
  `\radian\per\second`), so that the unit itself marks *ω* against *ν* in Hz; wavenumbers *ν̃* in cm⁻¹;
  angular wavenumbers *k* in m⁻¹ (or nm⁻¹). Energies of photons and electrons in eV (0.1 defined the eV), J
  where a calculation needs SI. Temperatures in K.
- **Air and vacuum wavelengths** (registry check, flags N1 and N8). The NIST Handbook tables store
  wavelengths measured in standard air; *ν* = *c*/*λ*, *ν̃* = 1/*λ* and *E* = *hc*/*λ* need the vacuum wavelength,
  about 0.03 percent longer, which changes the fourth figure. Either take vacuum wavenumbers as differences
  of the NIST ASD energy levels in the registry (`species.Na.energy_levels_asd`; a line's vacuum wavenumber
  is upper level minus lower level), or add a sourced standard-air conversion to SB's registry, or print
  frequencies, wavenumbers and photon energies to three figures, where air and vacuum agree. Print a line
  wavelength from the tables with the decimals NIST prints (the JSON drops trailing zeros: 5889.950 Å is
  stored as 5889.95), and say "in air" where you print it to more than three figures.
- **Measured against computed.** Line wavelengths and the cesium frequency are measured or defined;
  frequencies, wavenumbers, *ω* and *k* derived from them are computed; captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values in scientific notation in math mode with the mantissa and exponent as two
  keys.
- **History** only with a checked `history` entry; none is needed here (Young, Huygens and Maxwell are not
  in the registry: leave them out or add a sourced entry first).
- **Misconception openers vary across the chapter:** 13.1 "It is tempting to think that …", 13.2 "Some
  students expect …", 13.3 "A common reading of … is …", 13.4 "A natural first guess is that …". Never
  "Many students" (`spec/style_guide.md` §9).
- **One A look back in the chapter**, in 13.3 (Fraunhofer's lines, with his plate). None here.
- **Forward pointers**: at most one per section, delivered by its target. 13.1 needs none; if you keep one,
  make it the clause that 13.4 shows electrons interfering too (13.4 delivers it by citing your
  path-difference argument).

## 3. Prerequisites the reader brings

General chemistry: *c* = *λν* as a formula (often memorized without meaning), the visible spectrum and its
colors, the names of the spectral regions (radio, microwave, infrared, visible, ultraviolet, X-rays). Physics:
introductory mechanics and some wave vocabulary (crest, trough), unevenly retained: assume nothing. Calculus:
functions, derivatives (Chapter 0 is the refresher). **The sine and cosine**: from high school, but in degrees,
not radians, and rarely as functions of time; teach radians here (Math note 1). From the book: 0.1 (units,
the eV, the visible range, *λ* = *c*/*ν* once as a Quick example), 12.2 (a function of *x* and *t* at a fixed
instant and a fixed place).

## 4. Notation (`spec/notation.md`)

**Listed:** ***λ***, ***ν*** wavelength and frequency (§5); ***c*** speed of light (§2: concentration is
*c*<sub>B</sub>, always with a label, and does not appear here); ***ν̃*** wavenumber in cm⁻¹ (§6, a Part IV
symbol introduced here first); ***h*** only if you name it (do not: §2 above); typography of §1 (upright d,
e, i; italic quantities).

**Not in notation.md; use these forms and list them in your note** (Chapter 13's writers use the same forms;
the chapter reader collects one batch in the format of `spec/notation.md` §9; outline decision 9 already
proposes *ω* for angular frequency):

- ***T*, the period**, as the outline writes it. *T* is the temperature everywhere else in the book. Rule to
  propose: the period *T* appears in Section 13.1 only, where no temperature appears; from 13.2 on, the period
  is written as 1/*ν* or in words. **Write no temperature in this section** (no speed of sound "at 20 °C",
  no warm string).
- ***v*, the speed of a wave** (and later of a particle), as in Section 1.2 for molecules; *c* for light only.
  The rate *v* of Part II does not appear (notation §8: never two meanings of *v* in one section).
- ***ω* = 2π*ν*, the angular frequency** (decision 9), in rad s⁻¹.
- ***k* = 2π/*λ*, the angular wavenumber**, in m⁻¹. *k* is the rate constant in Part II; the two never meet in
  one section (notation §8 allows that); *k*<sub>B</sub> is always subscripted. Say once, in a clause, that
  *k* here has nothing to do with the rate constant of Chapter 10. Keep *k* and *ν̃* visibly apart: *k* =
  2π*ν̃*, with different units (m⁻¹ against cm⁻¹ by convention) and a factor of 2π (the outline: "kept clearly
  apart").
- ***y*(*x*, *t*), the displacement** of the wave at position *x* and time *t* (the height of the water surface,
  the sideways displacement of a string); ***A*, the amplitude** (propose; *A* is the Helmholtz energy, the
  pre-exponential factor and the absorbance elsewhere, none of which appears in Chapter 13). If you prefer
  to keep the amplitude in words, write *y* = *A* sin(…) once and say "amplitude" after that. Plain *y* is
  free (the vapor mole fraction is always *y*<sub>B</sub>).
- ***L*, the length of a string** held at both ends (propose; 15.1's packet uses *L* for the length of a box,
  so the standing-wave condition *λ* = 2*L*/*n* carries over unchanged). *L* as angular momentum begins in
  Chapter 16.
- ***n* = 1, 2, 3, …, a counting integer** (the number of half-wavelengths on the string; the number of
  wavelengths in a path difference). Say what it counts each time. The amount of substance *n* does not
  appear here, and the principal quantum number not before Chapter 17.
- **Path difference**: in words, or Δ*s* if you need a symbol (propose; *s* is free in Chapter 13). Not Δ*x*,
  which this section uses for the distance a crest moves in Δ*t*.
- ***φ* for a phase** only if you need one; it is the fugacity coefficient of Part I (written `\varphi`
  there) and the azimuthal angle of Chapter 16. Prefer to say "shifted by half a wavelength" in words.

**Collisions:**

- ***λ* wavelength against *λ* mean free path** (Eq. 1.19 of Section 1.2 and 12.1): different parts; in
  Part III *λ* is always a wavelength. No mean free path here.
- ***T* period against *T* temperature:** above; no temperature in this section.
- ***k* angular wavenumber against *k* rate constant:** above.
- ***ν̃* against *k*:** above.
- **The degree sign.** `spec/notation.md` §1 reserves ° for standard states, but the book already prints °C
  (`spec/formatting.md` §7) and, in Section 0.3, an angle as `\SI{…}{\degree}`. Follow 0.3's precedent if you
  need degrees (siunitx `\degree`), prefer radians where the math uses them, and say in your note that you
  followed 0.3 (the conflict is reported to the editor-in-chief).

**Terms** (`\term` once each): wave (if it reads well), wavelength, period, frequency, wave speed (or
"speed of a wave"), amplitude, angular frequency, angular wavenumber, wavenumber, superposition, interference
(constructive and destructive), path difference, standing wave, node, electromagnetic spectrum. The hertz
needs no `\term` (0.1 used it); "traveling wave" may be a term if you contrast it with the standing wave.

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; decide in your script how to handle any that touch you,
and say so in your note). **Yours:** N1 and N8 (air and vacuum wavelengths; printed decimals; see the
chapter rules above) and N12 (the region boundaries, below). The others concern 13.2 (N3–N7), 13.3 (N10,
N11) and 13.4 (N2).

Your keys:

- **Speed of light:** `constants.c` (exact).
- **Visible band:** `materials.visible_light.wavelength_range_nasa` (380–700 nm; 0.1 printed the range and
  its photon energies; you may print the range again and its frequencies, 789–428 THz to three figures from
  the script).
- **Microwave:** `constants.Delta_nu_Cs` (the cesium-133 hyperfine frequency, exact; 0.1 used it to define
  the second and as the example of the prefix giga in its Table 0.1; nobody has computed its wavelength).
  Registry derive: *λ* = 3.26 cm. Script values: *ν̃* = 0.307 cm⁻¹, *ω* = 5.78 × 10¹⁰ rad s⁻¹, *k* = 193 m⁻¹
  (round in the script; the inputs are exact, so the figures are your choice: three or four).
- **Visible lines:** `species.Ne.line_6328_nist_handbook` (the red He–Ne laser line, 6328.1646 Å in air);
  `species.Na.D_lines_nist_handbook` (the yellow sodium doublet, 5889.950 and 5895.924 Å in air). For
  frequencies and wavenumbers, see the air–vacuum rule (to three figures: 474 THz and 1.58 × 10⁴ cm⁻¹ for the
  He–Ne line).
- **X-ray:** `species.Cu.K_alpha1_xray_nist` (Cu Kα1, 1.540 592 9 Å, a vacuum value from NIST SRD 128):
  0.154 nm, about 1.95 × 10¹⁸ Hz.
- **Radio:** nothing stored. The only radio-band number in the registry is the 4080 MHz of Penzias and Wilson
  (`history.cmb-discovery-1965`), which is 13.2's story; you may use it as a frequency example only if 13.2's
  use does not depend on it (it does not), and only as "a radio frequency of 4080 MHz", without the story.
- **Constants:** `constants.h` is not needed. No temperature.

**Missing.** No boundaries of the spectral regions (radio, microwave, infrared, ultraviolet, X-ray): ISO 21348
is not open. Flag N12 found open sources not yet read: the IUPAC "Glossary of terms used in photochemistry,
3rd ed." (Pure Appl. Chem. 79, 293–465 (2007), free PDF at iupac.org) defines ultraviolet as about 100–400 nm
and infrared as about 780 nm–20 µm (UV p. 437, IR p. 354 per the Gold Book), and ITU-R Recommendation V.431
names the radio bands. Either draw Figure 3 with the stored examples and the visible band only and name the
regions in order without boundaries, or read the IUPAC glossary pages, add the ranges to SB's registry with
full source and page, and use them; say which in your note. **No everyday wave numbers** (speed of sound,
the A440 pitch, water-wave speeds, guitar scale lengths) are stored. A water wave or a string may carry
numbers chosen by you as illustrative ("a rope shaken so that crests 2 m apart pass a post every second",
chosen), set in the script and said to be chosen, but no claim about a real instrument or a real sea; if you
want a real one, add a sourced value first. Never compute a real wave's speed from tension or depth: the
wave equation is out of scope (decision 8).

Every number, including alt text and solutions, reaches the text through `\val{s131-…}` from
`compute/ch13/ch13_01.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **The sine of an angle in radians**, where the snapshot is first written as a sine: an angle in radians
   is the arc length on a circle divided by its radius, so a full turn is 2π radians (360 degrees);
   sin *θ* repeats every 2π, rises from 0 to 1 over a quarter turn, and its graph is the shape of the
   snapshot. One to four sentences; the cosine in one clause (the same curve shifted by a quarter turn).
   Section 0.3 used angles in radians (the pendulum, sin *θ* ≈ *θ*) without defining the radian; cite it in a
   clause and do not repeat its small-angle approximation (13.4 uses that).
2. **A function of position and time read two ways**, at the snapshot and the history: *y*(*x*, *t*) at a fixed
   *t* is a curve against *x* (a photograph), at a fixed *x* a curve against *t* (a buoy's record); cite in a
   clause the reading of 12.2 (the concentration profile at a fixed instant). One to three sentences. Do not
   introduce partial derivatives; none is needed.
3. **Radians per second against cycles per second**, at *ω* = 2π*ν*: *ν* counts cycles per second (Hz), *ω*
   counts radians per second, and one cycle is 2π radians; both have the dimension s⁻¹, so the units alone
   do not catch a missing 2π. One to three sentences. (The misconception box then shows the cost of the
   slip; do not explain the same thing twice, `spec/voice_textbook.md` §6.5.)
4. **Reciprocal units (cm⁻¹)**, at the wavenumber: a quantity in cm⁻¹ counts how many of something fit in one
   centimeter (here, wavelengths); converting from m⁻¹ to cm⁻¹ divides by 100, because a centimeter holds a
   hundredth as many wavelengths as a meter. One to three sentences. Note that 0.1 taught prefixes but not
   reciprocal units.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text.

## 7. References to imitate for form, not content

`book/src/ch00_01.tex` (Quick examples with units carried through; the photon passage you must not repeat),
`book/src/ch12_02.tex` (a recent section with Math notes on functions of *x* and *t*, the Gaussian figure,
the misconception box), `book/src/ch01_02.tex` (a figure with alt text and long description through
`\val`), their practice and solution files, and `book/compute/ch12/ch12_02.py` (compute script: registry
reads, `sig()`, figures and CSV). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from earlier chapters. Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch13_01.tex` | replace the placeholder; starts `\section{Waves: wavelength, frequency and speed}\label{sec-ch13-waves}` (numbers as 13.1) |
| `SB/src/ch13_01_practice.tex` | `\practicegroup{sec-ch13-waves}`, then `\practiceitem{prc-ch13-wav-…}{…}` and `\challengeitem{chl-ch13-wav-…}{…}` |
| `SB/src/ch13_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch13/ch13_01.py` | every number; writes `SB/compute/out/ch13_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch13_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch13/13-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P13.n and C13.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `wav-`: `eq-ch13-wav-…`, `fig-ch13-wav-…`, `tab-ch13-wav-…`,
`ex-ch13-wav-…`, `der-ch13-wav-…`, `prc-ch13-wav-…`, `chl-ch13-wav-…`. `\val` keys start with `s131-`. Suggested
equation labels (later sections may cite them): `eq-ch13-wav-speed` (*v* = *λ*/*T* = *λν*), `eq-ch13-wav-light`
(*c* = *λν*), `eq-ch13-wav-sine` (*y* = *A* sin(*kx* − *ωt*)), `eq-ch13-wav-omega` (*ω* = 2π*ν*), `eq-ch13-wav-k`
(*k* = 2π/*λ*), `eq-ch13-wav-wavenumber` (*ν̃* = 1/*λ*), `eq-ch13-wav-standing` (*λ* = 2*L*/*n*); number only
what is referenced later (13.2–14.1 will cite at least the last five). Cross-reference a Practice item or
Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch13.tex`, the
placeholders of other sections, the opener, Chapters 0–12, the style files (`opchem-print.sty`,
`book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need
a new command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no
`tryit`, no `\tryit`, no code listings; name in your note where the outline's interactive (the traveling wave
with sliders) would go and which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s131/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch13\.S1|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s131/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s131/src/ch13_01.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the chain *v* = Δ*x*/Δ*t* =
*λ*/*T* = *λν* and any line with numbers and units; set them as `align` lines and check the 320 px reflow.
Check that MathML reads *ν̃* (`\tilde{\nu}`), *ω*, *λ*, rad s⁻¹ and cm⁻¹ sensibly. Any table (for example
the Worked example's five quantities, or one line per spectral region) needs a marked header row, at most
five or six columns, and quantity-calculus headings (*λ*/nm, *ν*/Hz, *ν̃*/cm⁻¹); check that its numeric cells
right-align in HTML. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces the quantitative relations *c* = *λν*, *ω* = 2π*ν*, *k* = 2π/*λ*, *ν̃* = 1/*λ*). Likely, in this
order:

- **A snapshot and a history, as text with Math notes 1 and 2 and Figure 1.** A concrete wave first (a rope,
  a row of water waves passing a post or buoy, chosen numbers): a photograph shows crests a wavelength apart;
  a record at one place shows the surface rising and falling with a period; the frequency is the number of
  periods per second, *ν* = 1/*T*, in Hz. Then the sine form at a fixed instant and at a fixed place.
- **One wavelength per period: the speed, as text.** Build *v* = Δ*x*/Δ*t* from the picture: in one period a
  crest moves forward exactly one wavelength (the next crest takes its place), so *v* = *λ*/*T* = *λν*
  (`eq-ch13-wav-speed`). Limiting reading: at a fixed speed, a shorter wavelength means a higher frequency.
  For light in vacuum the speed is *c* for every wavelength (`eq-ch13-wav-light`; the meter is defined by it,
  cite 0.1 in a clause). One number: the red He–Ne line or the yellow sodium line (three figures, air–vacuum
  rule). Not the 540 THz green light of 0.1's Quick example.
- **Counting in radians: *ω* and *k*, as text with Math note 3.** Inside the sine, the angle must advance by
  2π per wavelength along *x* and per period in time; hence *k* = 2π/*λ* and *ω* = 2π*ν*, and the traveling
  wave is *y* = *A* sin(*kx* − *ωt*) (`eq-ch13-wav-sine`). Show that a crest, where *kx* − *ωt* stays fixed,
  moves at Δ*x*/Δ*t* = *ω*/*k* = *λν*, the same speed (two lines of algebra). Why physicists use *ω* and *k*:
  the sine takes them directly, without factors of 2π, and quantum mechanics will write energies and momenta
  with them (say this without promising a specific section: "later chapters write …" is a forward pointer;
  prefer "the 2π is then absorbed once, inside *ω* and *k*").
- a **Common misconception** worded as the wrong idea: "It is tempting to think that the angular frequency
  *ω* and the frequency *ν* are the same quantity in two units, so that a value in rad s⁻¹ can be read as a
  value in Hz." Reply with Math note 3's point in one clause (do not repeat it) and a number from the script:
  the cesium microwave has *ν* = 9.19 GHz but *ω* = 5.78 × 10¹⁰ rad s⁻¹, so the slip is a factor of 2π, about
  six; the same holds for *k* against 1/*λ*. "Not X but rather Y" if it reads naturally.
- **The spectroscopist's wavenumber, as text with Math note 4.** *ν̃* = 1/*λ* in cm⁻¹ (`eq-ch13-wav-wavenumber`):
  how many wavelengths fit in a centimeter; it is proportional to the frequency, *ν̃* = *ν*/*c*, so spectra in
  cm⁻¹ are spectra in frequency with a different unit. Kept apart from *k*: *k* = 2π*ν̃*, a factor of 2π and a
  different unit. One number: the He–Ne line in cm⁻¹ (to three figures).
- a **Worked example** (`ex-ch13-wav-cesium`): "The microwave that defines the second." The cesium clock's
  frequency is fixed exactly; find its wavelength, its wavenumber in cm⁻¹, its angular frequency and its
  angular wavenumber, carrying the units. What the student would ask: is a wavelength of a few centimeters
  really a wave of light? (Yes: the same *c*, a different region of the spectrum.) Your turn: the same four
  quantities for the red He–Ne line (answers in brackets, three figures).
- **Waves that add: superposition and interference, as text with a schematic.** Two waves at the same place
  add their displacements (superposition, the property every later use relies on); two crests meeting
  double the height, a crest meeting a trough cancels. Two sources in step: at a point whose distances
  differ by a whole number of wavelengths the waves arrive in step (constructive), by an odd number of half
  wavelengths out of step (destructive); between, partial. A schematic (TikZ, two sources with circular
  crests, or two sine curves added) is optional if a figure carries it better than words; one message.
  Stop there (13.4 does the slits).
- **Waves held at both ends: standing waves, as text with Figure 2.** A string held at both ends (a guitar
  string, length chosen and said so): only waves that fit a whole number of half-wavelengths survive,
  *λ* = 2*L*/*n* (`eq-ch13-wav-standing`), with nodes that never move; the pattern stands because two waves
  traveling in opposite directions add (superposition again). One sentence that confinement selects
  wavelengths, without electrons. Numbers: the first three wavelengths for the chosen *L*.
- **One speed for all light: the electromagnetic spectrum, as text with Figure 3.** From radio waves to
  X-rays, all at *c* in vacuum, ordered by wavelength over some fifteen powers of ten; one stored example
  per region (the radio frequency, the cesium microwave, the visible band with the He–Ne and sodium lines,
  Cu Kα1 for X-rays); region boundaries only if added from the IUPAC glossary (§5).

Box count: Common misconception, Worked example, plus four Math notes (optionally one Quick example, for
instance the sodium line's frequency, placed so that two boxes of a type are never adjacent). No In practice
box is needed; if you find a real application with a sourced number (for example how a spectrometer reports
wavenumbers), it may replace the optional Quick example.

**History.** None, and no historical image.

Figures (three):

1. **A snapshot and a history** (`fig-ch13-wav-snaphist`; the outline's static equivalent of the interactive):
   two panels side by side, *y* against *x* at a fixed instant with *λ* marked between two crests, and *y*
   against *t* at a fixed place with *T* marked between two maxima; the same chosen wave in both, numbers on
   the axes, a marker on one crest in the first panel and the same crest's arrival in the second if it reads
   clearly. Message: the same wave repeats every *λ* in space and every *T* in time. Brand colors, labels on
   the plot, plain Unicode in labels.
2. **Standing waves on a string** (`fig-ch13-wav-standing`): the first three modes (*n* = 1, 2, 3) on the
   chosen length *L*, each drawn at its extremes (solid and dashed), nodes marked with dots; one row per mode
   or three curves offset vertically. Message: only whole numbers of half-wavelengths fit, and the nodes stay
   fixed.
3. **The electromagnetic spectrum** (`fig-ch13-wav-spectrum`): a logarithmic wavelength axis from about 1 pm to
   about 10 m (chosen span) with the stored examples as labeled markers, the visible band shaded (no rainbow
   fill: color must not carry meaning; label the band "visible", and if you color it, keep the label), and a
   second axis or tick labels in frequency (*ν* = *c*/*λ*). Message: one kind of wave, all at the speed of
   light, spans many powers of ten in wavelength. Long description with the examples in words.

Each figure with caption (finding first; "computed from …" where computed), alt text and long description
through `\val`, and CSV of the plotted data (Figures 1 and 3; Figure 2 is a schematic plot, CSV optional).

Practice items 4–8, practicing the section's math inside chemical or physical questions (a "(Math skill)"
label only where it really helps), for example: the period and wavelength of a wave of given frequency and
speed, chosen; the frequency and wavenumber of the yellow sodium line (three figures) and of the Cu Kα1 X-ray;
converting between wavenumber in cm⁻¹ and wavelength for an infrared band (a chosen wavenumber, said to be
illustrative, such as 1,000 cm⁻¹), and the factor by which the frequency exceeds the microwave's; *ω* and *k*
for the He–Ne line, and the check that *ω*/*k* = *c*; reading *λ* and *T* off a written wave, *y* = *A*
sin(*kx* − *ωt*) with chosen *k* and *ω* (Math skill: the sine in radians); the wavelengths of the first four
standing waves on a string and on a string half as long; the path difference that gives the first dark
point between two sources of a chosen wavelength. Challenges 1–3, for example: show that sin(*kx* − *ωt*)
and sin(*kx* + *ωt*) travel in opposite directions and that their sum, 2 sin *kx* cos *ωt*, has nodes at fixed
places (Math skill: the identity sin *a* + sin *b* = 2 sin[(*a* + *b*)/2] cos[(*a* − *b*)/2], stated); for two
in-step sources a chosen distance apart, find the points along the line joining them where the waves
cancel; light from the sodium lamp passes from air into a medium where it travels more slowly (a chosen
factor, said to be illustrative): which of *λ*, *ν* and *ν̃* change, and by how much. Each with a full worked
solution whose numbers come from the compute script. Vary contexts (the laboratory, communication,
astronomy, music). Avoid photons and photon energies (13.2, 13.3), the double-slit formula (13.4) and
matter waves (13.4).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** How do a wave's wavelength, frequency and speed fit together, and how do we write a wave so
  that waves can be added and confined?
- **Answer:** A wave repeats every wavelength in space and every period in time, so it advances one
  wavelength per period, *v* = *λν* (for all light *c*); written as sin(*kx* − *ωt*) with *k* = 2π/*λ* and
  *ω* = 2π*ν*, it moves at *ω*/*k*; waves add, so they interfere by their path difference, and a wave held at
  both ends keeps only wavelengths that fit, with fixed nodes.
- **Steps (one per subsection):** (1) a snapshot and a history: *λ*, *T*, *ν*; (2) one wavelength per period:
  *v* = *λν*, and *c* for light; (3) counting in radians: *ω*, *k* and the moving sine; (4) the wavenumber in
  cm⁻¹, kept apart from *k*; (5) waves that add: superposition, interference and standing waves; (6) one speed
  for all light: the spectrum. (Five subsections if you merge 3 and 4.)
- **Entry: an everyday observation.** A wave passing something fixed (a buoy on a lake, a post in a
  shaken rope), where a reader sees both pictures at once: the crests in space and the bobbing in time.
  The other sections of the chapter open differently (13.2 with a puzzle, 13.3 with a striking number, 13.4
  with a historical episode). By the end of the first printed page the reader should know that the section
  builds *v* = *λν* from two pictures of one wave and then adds waves together.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.1** `sec-ch00-units`: the visible range 380–700 nm (Table 0.1, `tab-ch00-uni-prefixes`), the cesium
  frequency as the definition of the second and the speed of light as that of the meter (Table 0.2,
  `tab-ch00-uni-constants`), a Quick example computing *λ* = *c*/*ν* for green light of 540 THz (the candela's
  frequency), the photon energy *E* = *hc*/*λ* and Eq. 0.1 `eq-ch00-uni-photon`, the electronvolt, Example 0.1
  `ex-ch00-uni-photon` (violet light against the H–H bond), Figure 0.1 `fig-ch00-uni-energies`. **Do not
  repeat the green-light Quick example or any photon energy**; cite 0.1 in a clause for the definitions of
  the meter and the second.
- **0.2** `sec-ch00-calculus`: exponentials, derivatives as slopes, the chain rule; no trigonometric
  functions.
- **0.3** `sec-ch00-estimates`: linear approximations (Eq. 0.8 `eq-ch00-est-linear`), e<sup>*x*</sup> ≈ 1 + *x*
  (Eq. 0.9), the Taylor series (Eq. 0.11), and, in its pendulum paragraph, **sin *θ* ≈ *θ* for a small angle
  in radians**, the derivative of sin *θ* as cos *θ*, the sine's series and its 1 percent limit, with an angle
  printed in degrees (`\degree`). It never defines the radian or treats the sine as a periodic function, so
  both are new here; cite 0.3 in a clause. The small-angle approximation belongs to 13.4's use.
- **6.4** `sec-ch06-surfaces`: the cosine as adjacent side over hypotenuse (the contact angle); nothing more.
- **1.2** `sec-ch01-speeds`: *λ* for the mean free path (Eq. 1.19 `eq-ch01-spd-mfp`) and the speeds *v* of
  molecules; you take *v* for the speed of a wave in the same sense (a speed), and *λ* for a wavelength.
- **12.2** `sec-ch12-liquids`: a function of position and time, *c*<sub>B</sub>(*x*, *t*), read at a fixed
  instant (the profile, Eq. 12.8 `eq-ch12-dif-gauss`, Figure 12.3 `fig-ch12-dif-gauss`) and at a fixed place;
  its Math note on the partial derivative. Cite it in a clause for Math note 2 ("as for the concentration
  profile of Section 12.2"); do not repeat its partial derivatives.
- **Worked examples, molecules and data sets already used** that you must not reuse as examples: 0.1's green
  light and violet light (Example 0.1), the visible range's photon energies. The cesium frequency, the He–Ne
  and sodium lines and Cu Kα1 are unused as wave examples.
- **Terms already defined** (do not `\term` again): scientific notation, SI prefixes, defining constants
  (0.1), partial derivative (0.2), the hertz is used without a term in 0.1.

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
