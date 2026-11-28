# Section packet: 13.4 Electrons as waves

Chapter 13 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s134/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1–13.3
and 14.1–14.4 are written at the same time in their own sandboxes; in SB they are heading-only placeholders,
and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section closes Chapter 13: after light behaves as particles (13.2),
particles behave as waves, and Chapter 14 builds the theory on that.

## 1. Assignment

- **Section:** 13.4 *Electrons as waves*, Chapter 13 *The evidence for quanta*, the last of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target). A fair split: 300 words on the entry and the
  lead; 550 on the de Broglie relation, its two forms and the electron's wavelength (Math note 1); 450 on the
  Worked example (Davisson and Germer); 350 on Thomson and Reid and on electrons against X-rays; 450 on the
  double slit's geometry (Math note 2); 500 on single electrons and the pattern built dot by dot (Figure 1);
  250 on the misconception; 500 on wave–particle duality and complementarity; 400 on the baseball; 300 on an
  optional In practice box or a closing paragraph.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 13.4 | Electrons as waves | 5 | The de Broglie relation, *p* = *h*/*λ* = *ħk*; electron diffraction (Davisson and Germer, G. P. Thomson); the double-slit experiment with single electrons, the pattern built up one dot at a time; wave–particle duality and complementarity; why a baseball shows no diffraction, with numbers | Orders of magnitude from *λ* = *h*/*p*; interference from a path difference (Section 13.1), with sin *θ* ≈ *θ* for small angles |

  The title passed the title check ("none close"). Avoid subsection headings that copy commercial texts:
  "Wave–particle duality" alone (a standard name, acceptable under the title principle, but a heading that
  states the physics is better), "The de Broglie relation" alone, "Matter waves", "The wave character of
  particles", "Diffraction of electrons". Suggestions: "A wavelength for every moving particle", "Electrons
  bent by a crystal", "One electron at a time", "Wave and particle in one experiment", "Why a baseball goes
  straight".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch13_opener.tex` is the
  orchestrator's, do not edit it): "the color of a star gives its surface temperature, the faint microwave
  glow left over from the early universe gives the temperature of space, and the dark lines in sunlight name
  the elements of the Sun; classical physics explains none of these readings, and one idea, that energy
  comes in quanta, explains all of them." Your section extends the idea in the other direction: not only does
  light come in packets, but electrons travel as waves.

## 2. Neighbors

**Who owns what in Chapter 13.** All four sections are written at the same time. In SB, Sections 13.1–13.3 are
placeholders holding only their heading and label, so refer to them only as `Section~\ref{sec-ch13-waves}`,
`Section~\ref{sec-ch13-photons}`, `Section~\ref{sec-ch13-discrete}`, never to their equations, figures or boxes.
Chapter 14 is written in parallel as well (labels `sec-ch14-schrodinger`, `sec-ch14-born`, `sec-ch14-operators`,
`sec-ch14-uncertainty`).

| Topic | Owner |
| --- | --- |
| The electronvolt (the energy an electron gains across one volt), *E* = *hc*/*λ* | 0.1 |
| sin *θ* ≈ *θ* for a small angle in radians (the pendulum), with its 1 percent limit | 0.3 |
| ½*m*⟨*v*²⟩ and molecular speeds | 1.2 |
| An order-of-magnitude estimate keeps the power of ten of each factor (Math note) | 11.1 (citing 0.3) |
| *λ*, *ν*, *k* = 2π/*λ*, *ω*; superposition; **interference from a path difference** (in step at a whole number of wavelengths, out of step at an odd number of half-wavelengths); standing waves; Cu Kα1 as the X-ray example of the spectrum | 13.1 |
| The photon, *E* = *hν* = *ħω*; **photon momentum *p* = *h*/*λ***; *h* against *ħ* (the book writes *ħ* with *ω* and *k*) | 13.2 |
| Line spectra and energy levels; Einstein's solid | 13.3 |
| **The de Broglie relation *λ* = *h*/*p* and *p* = *ħk*; the wavelength of an electron accelerated through a potential difference; electron diffraction by a crystal (Davisson and Germer, Worked example) and by a thin film (Thomson and Reid, in words); an electron and an X-ray photon of the same wavelength; the double slit: path difference *d* sin *θ*, bright fringes at *nλ* = *d* sin *θ*, small angles; single electrons building the pattern; the pattern does not come from electrons interfering with each other (Common misconception); wave–particle duality and complementarity (terms); the baseball's wavelength** | **13.4** |
| The Schrödinger equation from a standing wave and the de Broglie relation; the free particle e<sup>i*kx*</sup> | 14.1 |
| The Born interpretation (|*ψ*|² as a probability density), the Copenhagen interpretation, which cites your complementarity and your single-electron pattern | 14.2 |
| The uncertainty principle, with a baseball (its uncertainty, not its wavelength) | 14.4 |

So in this section: cite 13.1 for the path-difference rule (one clause; do not re-teach constructive and
destructive interference) and **derive the double-slit geometry here**: the path difference *d* sin *θ* for a
distant screen, bright fringes at *nλ* = *d* sin *θ*, and with 0.3's small-angle approximation (cited, not
re-derived) an angular spacing *λ*/*d*. Cite 13.2 for *p* = *h*/*λ* of a photon; de Broglie's step is to read the
same relation backward for a particle (one sentence, without a derivation). Write *p* = *ħk* with 13.1's *k*;
14.1 then uses it. **Say what the wave is only as far as the experiment shows it**: the pattern gives where
electrons are likely to land. **Your one forward pointer**, if you keep it: one clause that Section 14.2 turns
this reading into the rule for every wavefunction (14.2 delivers it: its packet asks it to cite your
single-electron pattern). Do not write a wavefunction *ψ*, |*ψ*|² or the Schrödinger equation (14.1, 14.2). **The
baseball's wavelength is yours; its uncertainty is 14.4's**: do not compute a momentum spread or mention the
uncertainty principle beyond, at most, one clause without numbers. Complementarity is yours as a statement
about experiments (the arrangement that shows the fringes and the arrangement that shows which slit exclude
each other); 14.2 adds only its place in the Copenhagen view.

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.3 | Discrete energies in atoms and solids | 5 | Fraunhofer's dark lines in sunlight, briefly (absorption by atoms in the Sun's atmosphere; candidate image: Fraunhofer's own plate of the solar spectrum, decision 2); emission line spectra and the Balmer formula as data (explained in Section 17.1); line spectra as evidence of discrete energy levels; heat capacities of solids at low temperature: Einstein's model in outline, linking to the Debye *T*<sup>3</sup> law of Section 4.4 | A formula as a difference of two terms, 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T* |

After (first section of the next chapter):

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.1 | The Schrödinger equation | 5 | The time-independent Schrödinger equation, motivated from a standing wave and the de Broglie relation (not derived); the free particle; the time-dependent Schrödinger equation, briefly: how a wavefunction evolves, and why a stationary state has a probability density that does not change in time | Complex numbers: real and imaginary parts, complex conjugate, modulus, Euler's formula (taught here, beyond a Math note); the second derivative of sin *kx* and e<sup>i*kx*</sup>; separating the time from the position variable |

13.1 will establish (cite by section label only): *λ*, *k* = 2π/*λ*, superposition, interference from a path
difference (whole and half wavelengths), standing waves, the spectrum with Cu Kα1. 13.2 will establish: the
photon, *E* = *hν* = *ħω*, photon momentum *p* = *h*/*λ*, the convention of *h* with *λ* and *ħ* with *k*.

**Chapter 13's shared examples, so that no calculation is done twice.** Yours: Davisson and Germer (54 V and
65 V), Thomson and Reid in words, the single-electron double slit of Bach and coworkers, Cu Kα1 against an
electron of the same wavelength, the baseball, and any electron of a chosen energy. 13.1's: the cesium
microwave, the He–Ne and sodium lines as wavelengths, Cu Kα1 as a wavelength only (no electron comparison).
13.2's: stars, the cosmic background, Millikan's sodium, laser photons and a photon's momentum. 13.3's: sodium D
photon energies, the Balmer lines, graphite, copper and lead.

**One set of rules for the whole chapter** (all four packets carry them):

- **Units.** Electron and X-ray wavelengths in pm or nm (the registry stores Å: convert in the script, and print
  Å at most once, where Davisson's numbers are quoted as printed, with nm beside them); electron energies in eV
  (0.1 defined the eV), J where a calculation needs SI; speeds in m s⁻¹; angles in radians or µrad where
  small (see the degree note in §4). Temperatures do not appear.
- **Air and vacuum wavelengths** (registry check, flags N1 and N8): not an issue here (Cu Kα1 is a vacuum
  value; electron wavelengths are computed).
- **Measured against computed.** Davisson's diffraction wavelengths and the experiment's parameters are
  measured or set; de Broglie wavelengths, angles and the simulated pattern are computed; captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values in scientific notation in math mode with the mantissa and exponent as two
  keys.
- **History** only with a checked `history` entry (yours are listed in §5).
- **Misconception openers vary across the chapter:** 13.1 "It is tempting to think that …", 13.2 "Some
  students expect …", 13.3 "A common reading of … is …", 13.4 "A natural first guess is that …". Never
  "Many students" (`spec/style_guide.md` §9).
- **One A look back in the chapter**, in 13.3 (Fraunhofer). Tell your history in the text and in the Worked
  example; no A look back here.
- **Forward pointers**: at most one per section, delivered by its target. Yours: the optional clause to 14.2.

## 3. Prerequisites the reader brings

General chemistry: the electron as a particle with mass and charge; perhaps "electrons have wave properties"
as a slogan; diffraction of X-rays by crystals as a name. Physics: momentum *p* = *mv*, kinetic energy
½*mv*², the energy *eV* gained across a potential difference. From the book: 0.1 (the eV), 0.3 (sin *θ* ≈ *θ*),
1.2 (speeds and kinetic energy), 11.1 (order-of-magnitude estimates), and in parallel 13.1 (path difference,
*k*), 13.2 (photon momentum, *ħ*).

## 4. Notation (`spec/notation.md`)

**Listed:** ***p*** linear momentum (§5; pressure does not appear in Part III), ***λ*** (§5), ***h***, ***ħ***
(§2; *ħ* = *h*/2π computed), ***e*** elementary charge, ***m*<sub>e</sub>** electron mass (§2), ***c*** (only if
you compare speeds with light; not needed), ***E*** energy (§5).

**Not in notation.md; use these forms and list them in your note** (Chapter 13's writers use the same forms;
the chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***k* = 2π/*λ***, the angular wavenumber, as 13.1 writes it; *p* = *ħk*. (*k* is the rate constant in Part II;
  the two never meet in one section; *k*<sub>B</sub> does not appear here.)
- ***m*, the mass of a particle** (the baseball; any particle in general), as Section 1.2 writes it; *m*<sub>e</sub>
  for the electron. ***v*, its speed** (13.1's and 1.2's *v*; no rate *v* here).
- ***E*<sub>k</sub>, kinetic energy** (propose; 13.2 proposes *E*<sub>k,max</sub> for the photoelectric electrons):
  *E*<sub>k</sub> = *p*²/2*m*.
- ***V*, the accelerating potential difference** in *E*<sub>k</sub> = *eV* (propose for this section; *V* is the
  volume in Part I and the potential energy *V*(*x*) from 14.1 on, neither of which appears here). Keep the
  italic quantity *V* visibly apart from the upright unit V ("a potential difference *V* of 54 V"), or write
  the potential difference in words and only the unit in numbers.
- ***d*, the spacing**: of the two slits (center to center) and of the rows of atoms in Davisson and Germer's
  crystal face, which acts as a grating (propose; *d* is the molecular diameter of 1.2 and 11.1, Part I–II).
- ***θ*, the angle** of a diffracted beam or a fringe from the straight-through direction (propose; *θ* is the
  Celsius temperature in Part I, provisional, the contact angle of 6.4 and the fractional coverage of 11.2,
  none of which appears here).
- ***n* = 0, ±1, ±2, …, the order** of a fringe or a diffracted beam (say what it counts; no amount of
  substance and no quantum number in this section).
- **Path difference**: 13.1 may propose Δ*s* (or keep it in words); use its form if it has one, or words.

**Collisions:**

- ***p* momentum against *p* pressure:** Part III.
- ***V* potential difference against *V* potential energy (14.1 on) and volume (Part I):** above.
- ***λ* wavelength against *λ* mean free path:** Part I–II only.
- ***d* and *θ*:** above. ***k***: above.
- **The degree sign.** `spec/notation.md` §1 reserves ° for standard states, but the book already prints °C and,
  in Section 0.3, an angle as `\SI{…}{\degree}`. Davisson quotes "50°": you may print the angle as
  `\SI{50}{\degree}` through `\val` following 0.3's precedent (siunitx), and say in your note that you followed
  0.3 (the conflict is reported to the editor-in-chief). Use radians in every calculation.

**Terms** (`\term` once each): de Broglie relation (and de Broglie wavelength), electron diffraction,
wave–particle duality, complementarity, fringe (if used), diffraction (if 13.1 has not used it as a term;
check its placeholder only for the heading, so `\term` it here if you use the word; the chapter reader resolves
a double). Do not `\term` photon (13.2), interference, superposition, path difference (13.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; decide in your script how to handle any that touch you,
and say so in your note). **Yours:**

- **N2 (should-fix): the spacing between consecutive electrons.** The registry entry tells writers to replace
  the paper's printed 2.3 × 10⁶ m by a computed 1.45 × 10⁷ m (speed over a 1 Hz rate). The check disagrees: the
  1 Hz is the detection rate in the pattern, with the lens set to the central five diffraction orders, so the
  rate through the apparatus is at least 1 Hz and 1.45 × 10⁷ m is only an upper bound; the printed value implies
  about 6 Hz, which these numbers do not rule out. **Do not call the paper's value wrong.** Quote 2.3 × 10⁶ m as
  the authors' estimate, or say "at most about 10⁷ m if every electron were detected"; either makes the point
  that each electron passes the slits long before the next one leaves the source.

Your keys:

- **Constants:** `constants.h`, `constants.e`, `constants.m_e` (9.1093837139 × 10⁻³¹ kg, CODATA 2022), `constants.c`
  (only for the X-ray photon energy).
- **De Broglie:** `history.de-broglie-matter-waves-1924` (the 1924 thesis proposed that electrons and other
  particles have a wavelength *λ* = *h*/*p*; printed in the Annales de Physique in 1925; Nobel 1929 "for his
  discovery of the wave nature of electrons").
- **Davisson and Germer:** `history.davisson-germer-1927` (Bell Telephone Laboratories, New York, early in 1927:
  electrons scattered from a nickel crystal form diffraction beams; 54 V electrons gave a strong beam at a
  colatitude of 50°; with the grating constant of the crystal face, *d* = 2.15 Å, the wavelength is 2.15 × sin 50°
  = 1.65 Å against 1.67 Å from de Broglie's relation; 65 V gave 1.50 Å against 1.52; Nobel 1937 shared with
  G. P. Thomson "for their experimental discovery of the diffraction of electrons by crystals"; from Davisson's
  own BSTJ article of 1928, p. 99). Registry check: 2.15 sin 50° = 1.647 Å; *h*/(2*m*<sub>e</sub>*eV*)<sup>1/2</sup> =
  1.669 Å at 54 V and 1.521 Å at 65 V. **Describe the geometry as the source does**: the beam fell on the crystal
  face along its normal, the strong beam left at 50° from the reversed incident direction (the colatitude), and
  the rows of surface atoms, 2.15 Å apart, acted as a grating, *nλ* = *d* sin *θ* with *n* = 1. Do not present it
  as Bragg reflection from planes (that would need a different spacing and angle). Check the exact wording in
  the entry's `exact_wording` field before you describe it. The Phys. Rev. paper (1927) and the Nature letter
  were not read: use Davisson's numbers only.
- **Thomson and Reid:** `history.thomson-reid-electron-diffraction-1927` (G. P. Thomson and A. Reid in
  Aberdeen sent fast electrons through a thin film and recorded diffraction rings; their letter appeared in
  Nature on June 18, 1927). Film and energies are not stored: words only.
- **The double slit:** `materials.double_slit_electrons.parameters_bach2013` (Bach, Pope, Liou and Batelaan,
  New J. Phys. 15, 033018 (2013), read in arXiv v1: 600 eV electrons from a thermionic tungsten source; slits
  50 nm wide and 280 nm apart (center to center), 4 µm high, milled in a 100 nm silicon nitride membrane; a
  movable mask opens one or both slits; the pattern built up one detected electron at a time at about 1 Hz;
  "the final build-up of the pattern took about 2 hours"; the printed mean spacing between electrons
  2.3 × 10⁶ m). Registry derive: *λ* = 5.007 × 10⁻¹¹ m at 600 eV (relativistic correction −0.03 percent,
  negligible); fringe spacing in angle *λ*/*d* = 1.79 × 10⁻⁴ rad; *v* = 1.453 × 10⁷ m s⁻¹. The distance from
  the slits to the detector is not stored, so give the fringe spacing as an angle, not a distance on the screen.
  **The mask is the duality experiment in one apparatus**: with one slit closed the fringes are gone (say it as
  the entry's conditions say it, or check the paper's wording first).
- **An X-ray and an electron of the same wavelength:** `species.Cu.K_alpha1_xray_nist` (0.154 nm, vacuum).
  Registry derive: the photon has 8047.8 eV; an electron of the same wavelength has 63.4 eV. Meaning: the same
  wavelength costs an electron less than a hundredth of the photon's energy, because *E* = *pc* for a photon
  but *E*<sub>k</sub> = *p*²/2*m*<sub>e</sub> for an electron (script).
- **The baseball:** `materials.baseball.mass_circumference_obr2025` (Official Baseball Rules 2025, Rule 3.01:
  5 to 5¼ ounces avoirdupois, 9 to 9¼ inches around) and `standards.ounce_avoirdupois` (2.834952 × 10⁻² kg;
  the inch as a twelfth of `standards.foot`; read the baseball entry's own `derive` string to see how the
  registry agent converted it). Registry derive: 141.7–148.8 g, diameter
  7.28–7.48 cm; *λ* = *h*/*mv* = 1.14 × 10⁻³⁴ m at an illustrative 40 m s⁻¹ and 0.145 kg. **The speed is
  chosen**: say "a ball thrown at 40 m s⁻¹, chosen as illustrative", not "a fastball" (no pitching speed is
  stored). Pick one mass within the rule's range (its middle, or the upper limit), said so.

**Missing.** No image of the Davisson–Germer apparatus or data under a free license is known. No distance from
slits to detector in Bach et al. No molecule or neutron diffraction data (do not claim fullerenes or neutrons
diffract unless you add a sourced entry). No electron-microscope or surface-diffraction parameters (the
optional In practice box needs a sourced statement, §10). Complementarity is not attributed to Bohr in any
registry entry (`history.bohr-einstein-debate` concerns the uncertainty debate): name the idea without a person,
or add a sourced entry first. A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s134-…}` from
`compute/ch13/ch13_04.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **Orders of magnitude from *λ* = *h*/*p***, at the first comparison of an electron with a heavier or
   faster object: *h* is about 10⁻³³ J s in round numbers (6.6 × 10⁻³⁴), so the wavelength's power of ten is
   that of *h* minus that of *mv*; an electron (about 10⁻³⁰ kg) at 10⁶ m s⁻¹ has *mv* near 10⁻²⁴ kg m s⁻¹ and
   *λ* near 10⁻⁹ m, while anything we can hold, with *mv* near 1 kg m s⁻¹, has *λ* near 10⁻³³ m (round numbers
   from the script). Cite 11.1's Math note on keeping the power of ten (which cites 0.3) in a clause. One to
   four sentences.
2. **Interference from a path difference, with sin *θ* ≈ *θ* for small angles**, at the double slit: for a
   distant screen the two paths from the slits differ by *d* sin *θ* (a right triangle with hypotenuse *d*), so
   13.1's rule gives bright fringes at *d* sin *θ* = *nλ*; since *λ* ≪ *d*, the angles are tiny, and sin *θ* ≈ *θ*
   in radians (0.3, cited; do not repeat its slope argument or its 1 percent limit) gives *θ* ≈ *nλ*/*d*, evenly
   spaced fringes. One to four sentences; a small TikZ sketch of the two paths may carry the geometry
   (Figure 2, optional).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch00_03.tex` (estimates in powers of ten; the small-angle paragraph you cite),
`book/src/ch11_01.tex` (the order-of-magnitude Math note; a historical Worked example in the current
house style), `book/src/ch12_02.tex` (a computed figure, the misconception box, a Worked example with "What
the student would ask"), `book/src/ch01_02.tex` (a figure with alt text and long description through
`\val`), their practice and solution files, and `book/compute/ch12/ch12_02.py` (compute script; for the
simulated pattern, use a seeded random generator so the figure is reproducible). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong). Do not borrow the voice sample's cooking story or
the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch13_04.tex` | replace the placeholder; starts `\section{Electrons as waves}\label{sec-ch13-matterwaves}` (numbers as 13.4) |
| `SB/src/ch13_04_practice.tex` | `\practicegroup{sec-ch13-matterwaves}`, then `\practiceitem{prc-ch13-mat-…}{…}` and `\challengeitem{chl-ch13-mat-…}{…}` |
| `SB/src/ch13_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch13/ch13_04.py` | every number; writes `SB/compute/out/ch13_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch13_04_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch13/13-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P13.n and C13.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `mat-`: `eq-ch13-mat-…`, `fig-ch13-mat-…`, `tab-ch13-mat-…`,
`ex-ch13-mat-…`, `der-ch13-mat-…`, `prc-ch13-mat-…`, `chl-ch13-mat-…`. `\val` keys start with `s134-`. Suggested
equation labels (14.1, 14.4 and later chapters will cite them): `eq-ch13-mat-debroglie` (*λ* = *h*/*p*),
`eq-ch13-mat-hbark` (*p* = *ħk*), `eq-ch13-mat-electron` (*λ* = *h*/(2*m*<sub>e</sub>*eV*)<sup>1/2</sup>),
`eq-ch13-mat-grating` (*nλ* = *d* sin *θ*), `eq-ch13-mat-fringe` (*θ* ≈ *nλ*/*d*); the Worked example
`ex-ch13-mat-davisson`; Figure 1 `fig-ch13-mat-buildup`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch13.tex`, the placeholders of other
sections, the opener, Chapters 0–12, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command,
ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no
`\tryit`, no code listings; name in your note where an interactive would help (the pattern building up as
electrons arrive, with a switch to close one slit) and which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s134/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch13\.S4|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s134/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s134/src/ch13_04.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the chain *λ* = *h*/*p* =
*h*/(2*m*<sub>e</sub>*eV*)<sup>1/2</sup> with numbers and units in the Worked example; set it as `align` lines and
check the 320 px reflow. Check that MathML reads *ħ*, *m*<sub>e</sub>, the square root and sin *θ* sensibly. Any
table (for example electron, X-ray photon and baseball: mass, speed or energy, wavelength) needs a marked header
row, at most five or six columns, and quantity-calculus headings; check that its numeric cells right-align in
HTML. A figure with many thousand dots must stay small as SVG: rasterize the dots inside the SVG (matplotlib
`rasterized=True`) or plot a histogram beside fewer dots, and check the HTML page weight. Wait for every build
to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces the quantitative relation *λ* = *h*/*p*). Likely, in this order:

- **A wavelength for every moving particle, as text with Math note 1.** The entry (§11). Then de Broglie's
  step: a photon of wavelength *λ* carries momentum *h*/*λ* (13.2, cite); de Broglie proposed (1924, registry)
  that the relation runs both ways, so a particle of momentum *p* has the wavelength *λ* = *h*/*p*
  (`eq-ch13-mat-debroglie`), or with 13.1's *k*, *p* = *ħk* (`eq-ch13-mat-hbark`; the book's convention of *ħ* with
  *k*, cite 13.2). For an electron accelerated from rest through a potential difference *V*: *E*<sub>k</sub> = *eV*
  = *p*²/2*m*<sub>e</sub>, so *λ* = *h*/(2*m*<sub>e</sub>*eV*)<sup>1/2</sup> (`eq-ch13-mat-electron`); a note in one clause
  that this holds while the electron is slow compared with light (the correction is 0.03 percent at 600 eV,
  registry). Number: tens of volts give wavelengths near the spacing of atoms in a crystal (Math note 1).
- a **Worked example** (`ex-ch13-mat-davisson`): "Did Davisson and Germer's electrons have de Broglie's
  wavelength?" Data: 54 V; the strong beam at 50°; the row spacing 2.15 Å (0.215 nm). Method: the wavelength the
  crystal reports, *d* sin *θ* with *n* = 1; the wavelength de Broglie predicts, from Eq. `eq-ch13-mat-electron`;
  compare. Answer: 0.165 nm against 0.167 nm (script), "in good agreement with" (the voice's verdict phrase),
  about 1 percent apart (script). What the student would ask: why does the surface act like a pair of slits?
  (Each row of atoms scatters; the scattered waves from neighboring rows differ in path by *d* sin *θ*, as for
  two slits, and many rows sharpen the beam.) Your turn: the 65 V beam (answers 0.150 and 0.152 nm in brackets,
  from the script). History in the text, not the box: Bell Telephone Laboratories, 1927; Thomson and Reid's rings
  from a thin film in Aberdeen the same year; the shared Nobel Prize of 1937 (one motivation quoted at most).
- **Electrons and X-rays of the same wavelength, as text** (short): an X-ray photon of Cu Kα1's 0.154 nm and an
  electron of the same wavelength: 8,048 eV against 63.4 eV (script). Both diffract from crystals in the same
  way; the electron needs far less energy because its energy grows as *p*² while the photon's grows as *p*.
- **One electron at a time: the double slit, as text with Math note 2 and Figure 1.** The geometry first
  (Math note 2; `eq-ch13-mat-grating`, `eq-ch13-mat-fringe`), then the experiment of Bach and coworkers (registry;
  2013): 600 eV electrons, *λ* = 50.1 pm, slits 280 nm apart, fringes 1.79 × 10⁻⁴ rad apart (script), detected one
  at a time at about one per second, the pattern complete after about two hours. Each electron arrives as a single
  dot at one place; the fringes appear only as dots accumulate. With the mask over one slit, the fringes vanish.
  Hedge only what needs hedging (measured facts are stated flat).
- a **Common misconception** worded as the wrong idea: "A natural first guess is that the fringes form because
  the electrons in the beam interfere with one another, as two water waves do." Reply: at about one detected
  electron per second, consecutive electrons are millions of meters apart (the authors' estimate, 2.3 × 10⁶ m,
  flag N2), so each passes the slits alone, and the fringes still build up; the pattern belongs to each electron's
  own passage through both slits, not to collisions or interference between electrons. "Not X but rather Y" if it
  reads naturally.
- **Wave and particle in one experiment: duality and complementarity, as text.** Wave–particle duality (term):
  electrons (and photons, 13.2) arrive as particles, one dot each, but travel as waves, through both slits; which
  behavior shows depends on the arrangement. Complementarity (term): an arrangement that tells which slit each
  electron passed (here, closing one) removes the fringes; one that shows the fringes leaves the path unknown; the
  two descriptions complement each other and are never needed in one measurement. Hedge the interpretation in one
  sentence (these are readings of the experiment; 14.2 states the rule the theory uses). The one forward pointer,
  if kept: the wave fixes where electrons are likely to land, the reading Section 14.2 makes exact.
- **Why a baseball goes straight, as text.** The baseball (registry mass, chosen speed): *λ* = 1.1 × 10⁻³⁴ m
  (script), about 10⁻³³ of its own diameter; to show fringes it would need slits of comparable spacing, and through
  a 1 m opening (chosen) its diffraction angle *λ*/*d* would be about 10⁻³⁴ rad (script). Meaning: the wave is
  there, but far too short to observe, which is why classical mechanics works for everything we can see. A table
  of the section's wavelengths (electron at 54 eV, electron at 600 eV, X-ray photon, baseball; mass or energy and
  *λ*) may carry the comparison (Table 1, optional). Close on the section's consequence: every particle has a
  wavelength *h*/*p*, and only small ones show it.
- an optional **In practice** box (`\begin{practice}{…}`), only with a sourced statement added to SB's
  registry: for example how electron diffraction from crystal surfaces, the descendant of Davisson and Germer's
  experiment, uses electrons of tens to hundreds of electronvolts, with their wavelengths computed in the script;
  no instrument specification or claim about penetration depth without a source. If you cannot source it, leave
  it out and spend the words on the baseball and on duality.

Box count: Worked example, Common misconception, optionally In practice, plus two Math notes; no two of a type
adjacent.

**History.** In the text and the Worked example, from the registry: de Broglie (1924 thesis, Nobel 1929),
Davisson and Germer (1927), Thomson and Reid (1927), the Nobel Prize of 1937, Bach and coworkers (2013) as "an
experiment reported in 2013" (names optional; no citation). At most one Nobel motivation quoted in the section.
**Historical or third-party image:** none is required. Optional: the build-up figure of Bach et al. (New J. Phys.
2013; Crossref lists the published license as CC BY 3.0). Use it only if you verify the license on the
publisher's article page, the figure carries no third-party credit, and you record it in `SB/registry/images.json`
(`\figphoto`, alt text, long description); if you use it, Figure 1 below becomes a second, computed panel or is
dropped. Otherwise propose it in your note.

Figures (one or two, plus an optional table):

1. **Single electrons build up the fringes** (`fig-ch13-mat-buildup`): computed, not measured. Arrivals drawn at
   random from the two-slit pattern for the Bach parameters (600 eV, slits 50 nm wide and 280 nm apart; the
   single-slit envelope from the slit width and the two-slit fringes from the spacing, stated in the caption as the
   model), against the angle in µrad, in three or four panels with increasing numbers of electrons (for example 20,
   200, 2,000 and 20,000, chosen), plus, in the last panel or a separate one, the same number with one slit closed.
   Seeded random numbers. Message: each electron lands at one spot, and the fringes appear only as the spots add up;
   with one slit closed they do not appear. Long description with the counts and the fringe spacing in words. If
   you prefer one panel per message, split it into Figure 1 (build-up) and Figure 2 (one slit against two).
2. Optional **The path difference behind the fringes** (`fig-ch13-mat-slits`): a TikZ sketch of two slits a distance
   *d* apart, two rays to a distant point at angle *θ*, and the short leg *d* sin *θ* marked. Only if the Math note
   needs a picture; every schematic gets an editor's review (`spec/figures_and_accessibility.md` §1).

Each figure with caption (finding first; "computed" said), alt text and long description through `\val`, and CSV
of the plotted data (the arrival angles or the histogram for Figure 1).

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)" label
only where it really helps), for example: the de Broglie wavelength of an electron accelerated through a chosen
potential difference, and the potential difference that gives a wavelength equal to a stated bond length (the C–C
bond of ethane from the registry, as 0.1 used it for the green-light comparison: check the key); the wavelength of
a nitrogen molecule moving at its mean speed at 298 K (computed from 1.2's formula in your own script, citing 1.2;
Math skill: orders of magnitude); the energy of an electron and of a photon with the same wavelength of 0.10 nm
(chosen), and their ratio; the angle of the first bright fringe for 600 eV electrons and for slits twice as far
apart; the speed of an electron whose wavelength equals the Bohr radius `constants.a_0` (only as a length, without
atomic structure); the baseball's wavelength at a different chosen speed, and the speed at which its wavelength
would equal its diameter (an absurdly small speed, script). Challenges 1–3, for example: show that the de Broglie
wavelength of a molecule of molar mass *M* at temperature *T*, moving at 1.2's root-mean-square speed, is *h*/(3*MRT*)
<sup>1/2</sup> × *N*<sub>A</sub> (check the algebra in the script) and evaluate it for helium and for xenon at a chosen
temperature, against their atomic sizes in words (no size data unless stored); for Davisson and Germer's surface
grating, find the angle at which the 54 V beam would appear in second order, and show that it does not exist (sin
*θ* > 1), with the meaning; for the double slit, find how many bright fringes fit inside the central maximum of the
single-slit envelope (first zero at *λ*/*w* for a slit of width *w*, stated; propose *w* in your note). Each with a
full worked solution whose numbers come from the compute script. Vary contexts (the laboratory, materials, gases,
sports). Avoid wavefunctions and the Schrödinger equation (14.1), probability densities (14.2) and the uncertainty
principle (14.4).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** If light, long known as a wave, arrives in packets, do particles such as electrons travel as waves,
  and if so, why does nothing we can hold show it?
- **Answer:** Yes: every particle of momentum *p* has the wavelength *λ* = *h*/*p* (*p* = *ħk*); electrons of tens of
  volts diffract from a crystal at the angle the relation predicts (Davisson and Germer), single electrons build up
  two-slit fringes one dot at a time, and the arrangement decides whether the wave or the particle shows; a
  baseball's wavelength, about 10⁻³⁴ m, is far too short to see.
- **Steps (one per subsection):** (1) a wavelength for every moving particle; (2) electrons bent by a crystal
  (Worked example; Thomson; X-rays against electrons); (3) one electron at a time: the double slit (misconception);
  (4) wave and particle in one experiment: duality and complementarity; (5) why a baseball goes straight.
- **Entry: a historical episode.** Early in 1927, at Bell Telephone Laboratories in New York, electrons of 54 volts
  fired at a nickel crystal came back strongly at one angle, 50°, as X-rays would from a crystal (registry; keep to
  the entry's facts, no anecdote about an accident or a broken tube unless you add a sourced entry). Open with the
  episode in two or three sentences and turn it into the question; the Worked example then does the numbers. The
  other sections of the chapter open differently (13.1 with an everyday observation, 13.2 with a puzzle, 13.3 with a
  striking number). By the end of the first printed page the reader should know that the section shows electrons
  behaving as waves of wavelength *h*/*p* and asks why large objects never do.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.1** `sec-ch00-units`: the electronvolt (defined as the energy an electron gains across one volt, with its value
  per mole), *E* = *hc*/*λ*, a C–C bond length of ethane used to measure a wavelength in bonds (Quick example). Cite
  for the eV; do not repeat the green-light comparison.
- **0.3** `sec-ch00-estimates`: sin *θ* ≈ *θ* for a small angle in radians (the pendulum paragraph, with the derivative
  of the sine and the 1 percent limit, printed in radians and degrees), the Taylor series (Eq. 0.11
  `eq-ch00-est-taylor`), order-of-magnitude estimates (Fermi problems, term). Cite in Math notes 1 and 2.
- **1.2** `sec-ch01-speeds`: ½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T* (Eq. 1.11), *v*<sub>rms</sub> (Eq. 1.12 `eq-ch01-spd-vrms`) and
  *v*<sub>mean</sub> (Eq. 1.15), molecular speeds of nitrogen (Example 1.2 `ex-ch01-spd-n2`: do not reuse its numbers as
  your example; a Practice item that computes a molecule's wavelength from 1.2's formula is new).
- **11.1** `sec-ch11-collisions`: the Math note "An order-of-magnitude estimate keeps the power of ten of each factor
  and rounds its mantissa to one figure (Section 0.3)". Cite for Math note 1.
- **Worked examples and data sets already used:** 0.1's photons; 1.2's nitrogen at room conditions; 11.1's fluorine
  and methane. Davisson and Germer, Bach et al., the baseball and Cu Kα1 against an electron are unused.
- **Terms already defined** (do not `\term` again): order-of-magnitude estimate, Fermi problem, Taylor series (0.3);
  root-mean-square speed, mean speed (1.2); and in parallel photon (13.2), interference, superposition, path
  difference, standing wave (13.1).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
