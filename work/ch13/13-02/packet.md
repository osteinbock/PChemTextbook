# Section packet: 13.2 Light comes in packets

Chapter 13 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s132/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1, 13.3,
13.4 and 14.1–14.4 are written at the same time in their own sandboxes; in SB they are heading-only
placeholders, and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section is where quantum mechanics begins: the first quantum, the first
photon.

## 1. Assignment

- **Section:** 13.2 *Light comes in packets*, Chapter 13 *The evidence for quanta*, the second of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target). A fair split: 300 words on the entry and the
  lead; 650 on the glow of hot bodies and the classical prediction (equipartition, standing waves in a
  cavity, the Rayleigh–Jeans law, Math note 1); 600 on Planck's packets and his distribution (Figure 1);
  450 on Wien's law with the Derivation and Math note 2; 600 on the stars and the cosmic microwave background
  (Figures 2 and 3); 650 on the photoelectric effect and Einstein's photon, with the misconception; 450 on
  the Worked example (Millikan); 300 on photon momentum and on *h* against *ħ*.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 13.2 | Light comes in packets | 5 | Blackbody radiation; the classical prediction and its failure at short wavelengths; Planck's quantization and his distribution; Wien's displacement law, read on the colors of stars (the Sun, a red and a blue star) and on the cosmic microwave background (about 2.7 K, peak near 1 mm); the photoelectric effect and the photon, *E* = *hν* = *ħω*; photon momentum; *h* and *ħ* = *h*/2π, and why the book writes each where it does | Limits of a function for small and large arguments (e<sup>*x*</sup> − 1 ≈ *x* recovers the classical result); finding the maximum of a function, solved numerically for Wien's law |

  The title passed the title check ("none close"). Avoid subsection headings that copy commercial texts:
  "Black-body radiation" alone, "The origins of quantum mechanics", "Energy quantization", "The photoelectric
  effect" alone (a standard name, acceptable under the title principle, but a heading that states the
  physics is better), "Wave–particle duality" (13.4's). Suggestions: "Why hot things glow", "A prediction
  that runs away", "Energy in steps of *hν*", "The peak moves with temperature", "Starlight and the cold
  glow of space", "Light that knocks out electrons", "The momentum of a photon".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch13_opener.tex` is the
  orchestrator's, do not edit it): "the color of a star gives its surface temperature, the faint microwave
  glow left over from the early universe gives the temperature of space, and the dark lines in sunlight name
  the elements of the Sun; classical physics explains none of these readings, and one idea, that energy
  comes in quanta, explains all of them." **You deliver the first two readings** (star colors, the microwave
  background). Keep the numbers consistent with the registry check (flag N3: the background's peak is 1.06 mm
  per unit wavelength but 1.87 mm per unit frequency; "near 1 mm" is the first).

## 2. Neighbors

**Who owns what in Chapter 13.** All four sections are written at the same time. In SB, Sections 13.1,
13.3 and 13.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch13-waves}`, `Section~\ref{sec-ch13-discrete}`, `Section~\ref{sec-ch13-matterwaves}`, never to
their equations, figures or boxes. Chapter 14 is written in parallel as well (labels `sec-ch14-schrodinger`,
`sec-ch14-born`, `sec-ch14-operators`, `sec-ch14-uncertainty`).

| Topic | Owner |
| --- | --- |
| *E* = *hc*/*λ* for one photon and *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* per mole (Eq. 0.1), the electronvolt, the visible range 380–700 nm and its photon energies, *h* as a defining constant of the SI, Example 0.1 (violet light against the H–H bond) | 0.1 |
| e<sup>*x*</sup> ≈ 1 + *x* (Eq. 0.9) and the Taylor series | 0.3 |
| ½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T*; a peak where the derivative is zero (Math note) | 1.2 |
| Root finding by bisection (Math note; cited again in 8.4) | 1.4 |
| Rotation adds *R* to *C*<sub>*V*,m</sub>; vibrations take up energy only once the temperature is high enough | 2.3 |
| The Boltzmann factor exp(−*E*/*RT*) (Math note); *k*<sub>B</sub>*T*/*h* in the Eyring equation | 11.1 |
| Waves: *λ*, *ν*, *c* = *λν*, *ω* = 2π*ν*, *k* = 2π/*λ*, *ν̃* = 1/*λ* in cm⁻¹, superposition, standing waves (*λ* = 2*L*/*n*), the electromagnetic spectrum | 13.1 |
| **Blackbody radiation; equipartition of energy (term) and the classical Rayleigh–Jeans law with its failure at short wavelengths; Planck's quantization (energies in steps of *hν*) and the mean energy of an oscillator; the Planck distribution; Wien's displacement law and its numerical derivation; the colors of the Sun, Betelgeuse and Rigel; the cosmic microwave background and the FIRAS spectrum; the photoelectric effect, the work function and threshold frequency, Einstein's equation; the photon, *E* = *hν* = *ħω*; photon momentum *p* = *h*/*λ*; *h* and *ħ*; Millikan's sodium measurement (Worked example); brighter light does not eject faster electrons (Common misconception)** | **13.2** |
| Fraunhofer lines, line spectra, the Balmer formula as data, energy levels from lines (*ΔE* = *hν*), the sodium D photon energies, the heat capacities of solids and Einstein's model (which uses your mean oscillator energy) | 13.3 |
| The de Broglie relation *p* = *h*/*λ* = *ħk* (from your photon momentum), electron diffraction, the double slit, duality, the baseball | 13.4 |
| The Schrödinger equation; complex numbers | 14.1 |

So in this section: cite 0.1 for *E* = *hc*/*λ* as a units exercise and for the eV, in one clause, and make
*E* = *hν* physics here (the energy of one packet, which 0.1 used without explanation). Cite 13.1 for every
wave quantity and for standing waves (one clause each; do not define *ν*, *λ*, *ω* or cm⁻¹ again). **Deliver
the mean energy of an oscillator, hν/(e<sup>hν/k<sub>B</sub>T</sup> − 1)**, with its two limits: 13.3 restates
it (it cannot cite your equation number while you write) for Einstein's heat capacity. **Do not discuss line
spectra or atoms' energy levels** (13.3), and do not write *p* = *ħk* or any matter wave (13.4). Planck's
oscillators have energies in steps of *hν* above their lowest level; **do not say that the lowest energy is
zero** or that motion stops at absolute zero (zero-point energy is 15.1's and 15.3's; the misconception "all
motion stops at absolute zero" is theirs).

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.1 | Waves: wavelength, frequency and speed | 4 | A wave seen two ways: as a snapshot in space (wavelength *λ*) and as a history at one place (period *T*, frequency *ν* = 1/*T*); its speed as distance over time, built up from "one wavelength passes in one period": *c* = Δ*x*/Δ*t* = *λ*/*T* = *λν*; angular frequency *ω* = 2π*ν* and angular wavenumber *k* = 2π/*λ*, and why physicists use them (sin(*kx* − *ωt*) moves to the right at *ω*/*k*); the spectroscopist's wavenumber *ν̃* = 1/*λ* in cm<sup>−1</sup>, kept clearly apart from *k*; superposition, interference from a path difference, and standing waves (needed in Sections 13.4, 14.1 and 15.1); the electromagnetic spectrum from radio waves to X-rays, with the speed of light; every quantity explained in the flow of the text with a physical example (a water wave, a guitar string, visible light), never as a list of equations; interactive candidate: a traveling wave with sliders for *λ* and *ν* and a moving marker that shows Δ*x*/Δ*t* (static equivalent: a snapshot and a history side by side) | Taught here: the sine of an angle in radians; a function of position and time read as a snapshot (fixed *t*) and as a history (fixed *x*); radians per second versus cycles per second; reciprocal units (cm<sup>−1</sup>) |

After:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.3 | Discrete energies in atoms and solids | 5 | Fraunhofer's dark lines in sunlight, briefly (absorption by atoms in the Sun's atmosphere; candidate image: Fraunhofer's own plate of the solar spectrum, decision 2); emission line spectra and the Balmer formula as data (explained in Section 17.1); line spectra as evidence of discrete energy levels; heat capacities of solids at low temperature: Einstein's model in outline, linking to the Debye *T*<sup>3</sup> law of Section 4.4 | A formula as a difference of two terms, 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T* |

13.1 will establish (cite by section label only): *λ*, *T* (the period, 13.1 only), *ν* = 1/*T*, *v* = *λν* and
*c* = *λν*, *ω* = 2π*ν*, *k* = 2π/*λ*, *ν̃* = 1/*λ* in cm⁻¹, superposition, standing waves *λ* = 2*L*/*n* with
nodes, the spectrum from radio to X-rays. 13.3 will use your mean oscillator energy and your Math note on
the limits; it explains "exponential suppression" again with numbers, citing you, so give the large-argument
limit in your Math note 1 and leave the heat-capacity reading to 13.3.

**Chapter 13's shared examples, so that no calculation is done twice.** Yours: the three stars, the cosmic
microwave background and the FIRAS spectrum, a body at a chosen temperature for the classical comparison,
Millikan's sodium and the mercury lines, the photons per second in a laser beam of a chosen power, the
momentum of a visible photon. 13.1's: the cesium microwave (Worked example), the He–Ne and sodium lines as
wavelengths and frequencies only, Cu Kα1. 13.3's: the sodium D lines' photon energies, the Balmer lines,
graphite, copper and lead. 13.4's: Davisson and Germer, the single-electron double slit, Cu Kα1 against an
electron of the same wavelength, the baseball.

**One set of rules for the whole chapter** (all four packets carry them):

- **Units.** Wavelengths in nm for visible and ultraviolet light, pm or nm for X-rays and electron waves,
  µm, mm or cm for infrared and microwaves; the registry stores atomic lines in ångström: convert in the
  script, and print Å at most once per section, only where a historical number is quoted as printed, with
  nm beside it. Frequencies in Hz with prefixes; angular frequency in rad s⁻¹; wavenumbers in cm⁻¹. Energies
  of photons and electrons in eV (0.1 defined the eV), J where a calculation needs SI. Temperatures in K.
- **Air and vacuum wavelengths** (registry check, flags N1 and N8). The NIST Handbook tables store
  wavelengths measured in standard air; *ν* = *c*/*λ* and *E* = *hc*/*λ* need the vacuum wavelength, about 0.03
  percent longer, which changes the fourth figure. Either take vacuum wavenumbers as differences of NIST ASD
  energy levels in the registry (`species.Hg.energy_levels_asd` holds the 6s6p ³P1 level at 39412.237 cm⁻¹
  above the ground level, which gives the vacuum wavenumber of the 253.7 nm line, but no levels for the other
  lamp lines), or add a sourced standard-air conversion to SB's registry
  (for example the formula of Morton 2000, ApJS 130, 403, which NIST ASD uses), or print frequencies and
  photon energies to three figures, where air and vacuum agree. For Millikan's mercury lines, three figures
  are what his 1916 data support anyway. Print a line wavelength from the tables with the decimals NIST
  prints (the JSON drops trailing zeros), and say "in air" where you print it to more than three figures.
- **Measured against computed.** Stellar temperatures, the background's temperature, the FIRAS spectrum and
  Millikan's slope are measured; Planck curves, peaks and photon energies are computed; captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values in scientific notation in math mode with the mantissa and exponent as two
  keys. Four-digit temperatures without a comma (5772 K), five-digit ones with it (12,000 K).
- **History** only with a checked `history` entry (yours are listed in §5).
- **Misconception openers vary across the chapter:** 13.1 "It is tempting to think that …", 13.2 "Some
  students expect …", 13.3 "A common reading of … is …", 13.4 "A natural first guess is that …". Never
  "Many students" (`spec/style_guide.md` §9).
- **One A look back in the chapter**, in 13.3 (Fraunhofer's lines, with his plate). Tell your history in the
  text, briefly, or inside the Worked example; no A look back here.
- **Forward pointers**: at most one per section, delivered by its target. 13.2 needs none.

## 3. Prerequisites the reader brings

General chemistry: *E* = *hν* and *c* = *λν* as formulas, "photons", the photoelectric effect in a sentence,
blackbody radiation perhaps as a name; the Bohr model (do not use it). Physics: work, kinetic energy ½*mv*²,
electric potential and the volt. Calculus: derivatives, the exponential (Chapter 0). From the book: 0.1 (the
eV, *E* = *hc*/*λ*, *h* as a defining constant), 0.3 (e<sup>*x*</sup> ≈ 1 + *x*), 1.2 (½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T*;
the maximum where the derivative vanishes), 1.4 (bisection), 2.3 (rotation adds *R*; vibrations "take up
energy only once the temperature is high enough", the classical puzzle this chapter resolves), 11.1 (the
Boltzmann factor), and 13.1 (parallel: every wave quantity).

## 4. Notation (`spec/notation.md`)

**Listed:** ***h***, ***ħ*** (§2; ħ is not stored in the registry: compute *h*/2π), ***c***, ***e*** (elementary
charge; Euler's number upright e), ***k*<sub>B</sub>**, ***N*<sub>A</sub>** (§2); ***λ***, ***ν*** (§5); ***p***
linear momentum (§5: pressure does not appear in Part III; say nothing about radiation pressure as a
pressure); ***T*** temperature (§3); ***E*** energy (§5); ***ν̃*** (§6, introduced by 13.1).

**Not in notation.md; use these forms and list them in your note** (Chapter 13's writers use the same
forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***ω*** angular frequency and ***k*** angular wavenumber as 13.1 writes them (decision 9). You need only
  *ω* (in *E* = *ħω*); do not write *k* at all (13.4 writes *p* = *ħk*).
- ***ρ*(*λ*, *T*), the spectral energy density per unit wavelength** (energy per unit volume of the radiation
  per unit range of wavelength), for the Rayleigh–Jeans law and Planck's distribution (propose; *ρ* is the
  mass density of Section 1.1 and 12.1, a different part). If you also need the per-frequency form, write it
  in words or as *ρ*(*ν*, *T*) and say once that the two are different functions with different peaks. Do
  not use *u*, *B*<sub>*ν*</sub> or *I* (*I* is the ionic strength of 7.5 and the moment of inertia of
  Chapter 16; *B* the virial coefficient).
- ***b*, the Wien constant**, *λ*<sub>max</sub>*T* = *b* (flag N7 asks for a symbol before you draft; propose
  *b*, CODATA's symbol; the van der Waals *b* of Part I and the Langmuir *b* of 11.2 are other parts). Write
  the per-frequency peak as *ν*<sub>max</sub> = (numerical factor) × *k*<sub>B</sub>*T*/*h* with the factor from
  the script, without a second constant symbol (no *b*′).
- ***λ*<sub>max</sub>**, ***ν*<sub>max</sub>** (subscript max upright).
- ***T*<sub>eff</sub>, the effective temperature of a star** (upright eff), defined in a clause: the temperature
  of a blackbody that radiates the same power per unit area as the star (the registry's own wording for the
  Sun). Hedge once: a star is not a perfect blackbody, so its spectrum only roughly follows Planck's curve.
- ***Φ*, the work function** (propose; *φ*, written `\varphi`, is the fugacity coefficient of Part I and the
  azimuthal angle of Chapter 16; capital *Φ* is free). ***ν*<sub>0</sub>, the threshold frequency** (subscript
  zero; *λ*<sub>0</sub> = *c*/*ν*<sub>0</sub>).
- ***E*<sub>k,max</sub>, the largest kinetic energy of the ejected electrons** (propose; upright k and max).
  Einstein's equation: *E*<sub>k,max</sub> = *hν* − *Φ*.
- ***V*<sub>s</sub>, the stopping potential** (propose; upright s), with *eV*<sub>s</sub> = *E*<sub>k,max</sub>.
  *V* is the volume in Part I and the potential energy *V*(*x*) from Section 14.1 on; neither appears here.
  Write potentials in V (the unit, upright) and energies *eV*<sub>s</sub> in eV.
- ***m*<sub>e</sub>** if you need the electron mass (listed §2); you should not.
- For Planck's quantized energies, write "0, *hν*, 2*hν*, …, measured from the lowest level" or *E* = *nhν* with
  *n* = 0, 1, 2, … and say what *n* counts (the amount *n* does not appear). Avoid the letter *ε* (Lennard-Jones
  well depth, absorption coefficient).
- A dimensionless ratio: write *hν*/*k*<sub>B</sub>*T* or *hc*/*λk*<sub>B</sub>*T* in full in the displayed
  equations; inside the Math notes and the Derivation a generic *x* is acceptable, as Chapter 0 writes it,
  if you say what it stands for (position *x* does not appear in this section).

**Collisions:**

- ***T* temperature against *T* period** (13.1 only): write the period as 1/*ν* if you need it.
- ***ν*<sub>0</sub>** against nothing; ***ν̃*** against *ν*: keep the tilde visible in MathML.
- ***p* momentum against *p* pressure:** Part III; pressure does not appear.
- ***b*:** above. ***k*<sub>B</sub>** always subscripted; *k* not used.
- ***e*** charge against **e** Euler's number: `e` italic for the charge, `\mathrm{e}` for the exponential.
- ***E*** energy against ***E*** cell potential (Part I): different parts.
- **The degree sign:** not needed (no angles, no °C: body temperature, if you use it, is stored as 37 °C;
  print it as 310 K beside the °C following `spec/formatting.md` §7, which keeps the decimal places:
  37 °C becomes 310 K).

**Terms** (`\term` once each): blackbody (and blackbody radiation), equipartition of energy (classical, said
to be so), Rayleigh–Jeans law, quantum (of energy; "quanta" in the plural) or quantization, Planck
distribution, Wien's displacement law, effective temperature (if used), cosmic microwave background,
photoelectric effect, work function, threshold frequency, photon. Do not `\term` the Planck constant (0.1
defines it as a defining constant) or the electronvolt (0.1); the "reduced Planck constant" *ħ* may be a
term if you use the name.

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; decide in your script how to handle any that touch you,
and say so in your note). **Yours:**

- **N1 (should-fix):** photon energies and frequencies need vacuum wavelengths; for the mercury lines,
  compute to three figures or add a sourced air–vacuum conversion (chapter rule above).
- **N3 (should-fix):** the per-frequency peak of the background is at 5.34 cm⁻¹ (160 GHz, 1.87 mm); 5.45 cm⁻¹
  is only the highest tabulated FIRAS point (the grid spacing is 0.45 cm⁻¹). Per unit wavelength the peak is
  at 1.063 mm ("near 1 mm"). Captions and text name the distribution they show; never call 5.45 cm⁻¹ the
  peak.
- **N4 (suggestion):** the FIRAS error bars are below 10⁻³ of the peak everywhere and about 5 × 10⁻⁵ near the
  maximum (not "below 10⁻⁴" everywhere); invisible on a linear plot, visible on a log axis. Say "error bars
  smaller than the symbols" only for a linear plot.
- **N5 (suggestion):** Millikan's threshold, *ν*<sub>0</sub> = 43.9 × 10¹³ s⁻¹ (*λ*<sub>0</sub> = 683 nm,
  *hν*<sub>0</sub> = 1.82 eV), is settled on his p. 380: he shifted the line of his Fig. 6 by the contact
  potential of 2.51 V to the copper collector, so it is the threshold for his sodium surface corrected for
  that contact field. Present it as "the threshold Millikan found for his sodium surface in 1916", never as
  "the work function of sodium" (no modern work function is in the registry).
- **N6 (suggestion):** his "4,339" is the Hg I line 4339.223 Å, taken as the shortest member of the
  4339–4358 group (p. 372); use that line if you list his six.
- **N7 (suggestion):** the Wien-constant symbol (above).

Your keys:

- **Constants:** `constants.h`, `constants.c`, `constants.k_B`, `constants.e` (exact); `constants.b_wien`
  (2.897771955 × 10⁻³ m K, exact as truncated) and `constants.b_wien_freq` (5.878925757 × 10¹⁰ Hz K⁻¹). Your
  Derivation finds the same constants from the root of the peak condition: the registry check gives
  *hc*/*λk*<sub>B</sub>*T* = 4.965114231744 at the peak per unit wavelength ((*x* − 5)e<sup>*x*</sup> + 5 = 0)
  and *hν*/*k*<sub>B</sub>*T* = 2.821439372122 per unit frequency ((*x* − 3)e<sup>*x*</sup> + 3 = 0). Compute
  both roots in the script by bisection (cite 1.4) and compare *hc*/(4.965 *k*<sub>B</sub>) with the stored *b*.
- **Stars:** `materials.sun.T_eff_prsa2016` (5772.0 K ± 0.8; IAU nominal 5772 K), `materials.betelgeuse.
  T_eff_levesque2020` (3600 K ± 25, the 2020 spectrum; flag N9 confirms an earlier 3650 K for 2004: use 3600 K
  and, if you mention variability, the two values with their years), `materials.rigel.T_eff_przybilla2006`
  (12,000 K ± 200). Registry derive: *λ*<sub>max</sub> = *b*/*T* = 502.0 nm (Sun), 805 nm (Betelgeuse), 241 nm
  (Rigel). Notice that the Sun's peak per unit wavelength lies in the green while the Sun looks white;
  per unit frequency its peak lies in the near infrared (script). Say this once, against the reading that
  the Sun "is green", or leave it out; do not leave the bare green number standing.
- **The background:** `materials.cosmic_microwave_background.T0_fixsen2009` (2.72548 K ± 0.00057; the FIRAS
  data alone give 2.7260 K ± 0.0013 with WMAP calibration) and `firas_monopole_spectrum` (43 points from 2.27
  to 21.33 cm⁻¹, 68–640 GHz; column I, in MJy sr⁻¹, is a 2.725 K blackbody plus the measured residual, as the
  data center built it; 1 MJy sr⁻¹ = 10⁻²⁰ W m⁻² Hz⁻¹ sr⁻¹). Registry derive: Planck's law per unit frequency
  at 2.725 K reproduces the column to 0.02 percent or better. History: `history.cmb-discovery-1965` (Penzias
  and Wilson, 4080 MHz, 1965; Nobel 1978; Mather and Smoot 2006 for the blackbody form, COBE). One or two
  sentences of history at most, in the text.
- **Photoelectric effect:** `history.einstein-light-quanta-1905` (Einstein 1905; Nobel 1921, motivation quoted
  from NobelPrize.org), `history.millikan-h-1916` (sodium in vacuum; mercury lines from 5461 to 2535 Å; Fig. 6
  slope 4.124 × 10⁻¹⁵ V s = *h*/*e*; Table II, nine more slopes, mean 4.131 × 10⁻¹⁵; adopted 4.128 × 10⁻¹⁵; his
  *e* = 4.774 × 10⁻¹⁰ esu gave *h* = 6.569 × 10⁻²⁷ erg s; the summary gives 6.57 × 10⁻²⁷ with a stated
  precision of about half a percent (paraphrase it; a direct quotation would print the British "per cent");
  *ν*<sub>0</sub> = 43.9 × 10¹³ s⁻¹). Registry check: with today's exact *e*, the adopted slope gives
  *h* = 6.614 × 10⁻³⁴ J s, 0.19 percent below today's exact value (the Fig. 6 slope alone gives 0.28 percent
  below; script); his own *h* was 0.86 percent low because his *e* was 0.61 percent low. Today *h*/*e* =
  4.13567 × 10⁻¹⁵ V s. `species.Hg.strong_lines_nist_handbook` (Hg I lines in air, including his six).
- **Planck:** `history.planck-radiation-law-1901` (his law in the Annalen of 1901; Nobel 1918, "by his
  discovery of energy quanta"). The December 1900 lecture in Berlin is not sourced: say "published in 1901"
  or "around 1900", not "on December 14, 1900".
- **A laser beam:** `species.Ne.line_6328_nist_handbook` (632.8 nm in air). Registry derive: 1.9592 eV per
  photon, 3.19 × 10¹⁵ photons per second in 1.0 mW (the power is chosen; say so). The photon momentum
  *p* = *h*/*λ* for the same line from the script.
- **Body temperature** (only for the optional In practice box): `materials.human_body.temperature_normal`
  (37 °C). Wien peak at 310 K from the script, about 9 µm.

**Missing.** No work function of any metal (no open primary source found; flag N12 names Derry, Kern and
Worth, J. Vac. Sci. Technol. A 33, 060801 (2015), open access unconfirmed): use Millikan's sodium threshold
as his, or add a sourced modern value first. Millikan's individual stopping potentials are not stored (only
the slopes, the threshold and his *e* and *h*): a figure of his line must be drawn from the stored slope and
threshold as a line, said so, not as data points. No filament or stove temperature (the classical-failure
figure uses a temperature you choose, or the Sun's). No radiance data for any star (the star figure is
computed from Planck's law at the stored temperatures). A value you need that is not there is proposed in
your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s132-…}` from
`compute/ch13/ch13_02.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **Limits of a function for small and large arguments**, where Planck's mean energy meets the classical
   value: for small *x*, e<sup>*x*</sup> − 1 ≈ *x* (cite Eq. 0.9 of 0.3 in a clause, do not re-derive), so
   *x*/(e<sup>*x*</sup> − 1) → 1 and Planck's mean energy becomes *k*<sub>B</sub>*T*, the classical value; for
   large *x*, the 1 is negligible beside e<sup>*x*</sup>, so the mean energy falls as *x* e<sup>−*x*</sup>, which
   vanishes faster than any power of 1/*x*. One to four sentences, with one pair of numbers from the script if
   it helps (at *x* = 0.1 and *x* = 10). 13.3 reuses the large-*x* behavior for heat capacities with its own
   numbers.
2. **Finding the maximum of a function numerically**, in the Wien Derivation: at the peak the derivative is
   zero (cite 1.2's Math note in a clause), here the condition becomes an equation in *x* with no closed-form
   solution, 5(1 − e<sup>−*x*</sup>) = *x*, and bisection (cite 1.4) halves an interval in which the two sides
   cross until the root is pinned to the digits we need. One to four sentences; the trivial root *x* = 0 is a
   minimum of nothing physical and is discarded (one clause).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch00_01.tex` (photon energies with units carried through, Example 0.1, which you must not repeat),
`book/src/ch01_02.tex` (a distribution with its peak, a figure with alt text and long description through
`\val`, the Math notes on a probability density and on a peak), `book/src/ch01_04.tex` (a Derivation that
sets a derivative to zero; bisection), `book/src/ch04_03.tex` (a Derivation box; a historical figure with
`\figphoto`), `book/src/ch12_02.tex` (a recent section in the current house style), their practice and
solution files, and `book/compute/ch12/ch12_02.py` and `book/compute/ch01/ch01_02.py` (compute scripts). The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong). Do not borrow the voice
sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch13_02.tex` | replace the placeholder; starts `\section{Light comes in packets}\label{sec-ch13-photons}` (numbers as 13.2) |
| `SB/src/ch13_02_practice.tex` | `\practicegroup{sec-ch13-photons}`, then `\practiceitem{prc-ch13-pho-…}{…}` and `\challengeitem{chl-ch13-pho-…}{…}` |
| `SB/src/ch13_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch13/ch13_02.py` | every number; writes `SB/compute/out/ch13_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch13_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch13/13-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P13.n and C13.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `pho-`: `eq-ch13-pho-…`, `fig-ch13-pho-…`, `tab-ch13-pho-…`,
`ex-ch13-pho-…`, `der-ch13-pho-…`, `prc-ch13-pho-…`, `chl-ch13-pho-…`. `\val` keys start with `s132-`. Suggested
equation labels (later sections may cite them): `eq-ch13-pho-rj` (Rayleigh–Jeans), `eq-ch13-pho-mean` (the
mean energy of an oscillator), `eq-ch13-pho-planck` (the Planck distribution), `eq-ch13-pho-wien`
(*λ*<sub>max</sub>*T* = *b*), `eq-ch13-pho-photon` (*E* = *hν* = *ħω*), `eq-ch13-pho-einstein` (*E*<sub>k,max</sub> =
*hν* − *Φ*), `eq-ch13-pho-momentum` (*p* = *h*/*λ*); the Derivation `der-ch13-pho-wien`; the Worked example
`ex-ch13-pho-millikan`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both
editions. Do not edit the chapter file `SB/src/ch13.tex`, the placeholders of other sections, the opener,
Chapters 0–12, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box environments
are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`),
`lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings; name in your
note where an interactive would help (a Planck curve with a temperature slider and the peak marked) and
which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s132/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch13\.S2|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s132/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s132/src/ch13_02.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the Planck distribution
(a fraction over a fraction with an exponential), the Derivation's derivative, the chain from Millikan's
slope to *h* with units; set them as `align` lines and check the 320 px reflow. Check that MathML reads *ħ*
(`\hbar`), *λ*<sub>max</sub>, *ν*<sub>0</sub>, *Φ*, *E*<sub>k,max</sub> and the exponential in the denominator
sensibly. Any table (for example the three stars: name, *T*<sub>eff</sub>/K, *λ*<sub>max</sub>/nm, color
seen) needs a marked header row, at most five or six columns, and quantity-calculus headings; check that its
numeric cells right-align in HTML. Wait for every build to finish before reporting. Render every figure and
look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in
this order:

- **Why hot things glow, and a prediction that runs away, as text with Math note 1.** The entry (§11), then
  the blackbody (a cavity with a small hole, or any body that absorbs all light that falls on it, whose
  glow depends only on its temperature). Classical physics: the radiation in a cavity is a set of standing
  waves (cite 13.1), and the number of them per unit volume in a range of wavelengths grows as 1/*λ*⁴ toward
  short wavelengths (stated, not derived; one clause on why: more short waves fit in the same box); the
  classical rule that gives every molecule ½*k*<sub>B</sub>*T* per direction of motion (1.2; equipartition, term)
  gives every standing wave *k*<sub>B</sub>*T*; together, the Rayleigh–Jeans law *ρ*(*λ*, *T*) =
  8π*k*<sub>B</sub>*T*/*λ*⁴ (`eq-ch13-pho-rj`), which grows without limit at short wavelengths: the energy in
  the cavity would be infinite. A number from the script: at a chosen wavelength in the visible and the
  Sun's temperature, the classical value exceeds the measured-shape Planck value by a stated factor.
- **Energy in steps of *hν*: Planck's distribution, as text with Figure 1.** Planck's assumption, in the
  form a student can use: an oscillator of frequency *ν* exchanges energy with the radiation only in steps of
  *hν*; weighting the steps by Boltzmann factors (cite 11.1 for the factor) gives the mean energy
  *hν*/(e<sup>*hν*/*k*<sub>B</sub>*T*</sup> − 1) (`eq-ch13-pho-mean`; stated, with the sum left to a Challenge);
  Math note 1's limits: *k*<sub>B</sub>*T* when *hν* ≪ *k*<sub>B</sub>*T* (classical recovered), exponentially
  small when *hν* ≫ *k*<sub>B</sub>*T* (the short waves are starved). Multiply by the number of standing waves:
  the Planck distribution (`eq-ch13-pho-planck`). Meaning: the classical law is right at long wavelengths and
  fails at short ones, where a single step *hν* is too large for thermal motion to supply often (an echo of
  0.1's comparison with *RT*, cited in a clause). History: Planck, published 1901 (registry), one sentence.
- a **Derivation** (`der-ch13-pho-wien`, "Where the glow peaks"; may be skipped on a first reading).
  Assumptions first: the Planck distribution per unit wavelength at a fixed temperature. Write *ρ* in terms of
  *x* = *hc*/*λk*<sub>B</sub>*T*; set d*ρ*/d*λ* = 0 (chain rule and quotient or product rule, named); obtain
  5(1 − e<sup>−*x*</sup>) = *x*; solve numerically (Math note 2), *x* = 4.965 (script); hence *λ*<sub>max</sub>*T* =
  *hc*/(4.965*k*<sub>B</sub>) = *b* (`eq-ch13-pho-wien`), compared with the stored CODATA value; units check at
  the end (m K). One sentence that the per-frequency peak follows in the same way from (*x* − 3)e<sup>*x*</sup> +
  3 = 0 with a different root, so the two peaks are not at the same wavelength (flag N3).
- **Starlight and the cold glow of space, as text with Figures 2 and 3.** Wien's displacement law read on
  three stars: Betelgeuse, red, 3600 K, peak in the near infrared (805 nm); the Sun, 5772 K, peak at 502 nm per
  unit wavelength (the "notice that" on white sunlight, §5); Rigel, blue-white, 12,000 K, peak in the
  ultraviolet (241 nm). Then the cosmic microwave background: a glow from every direction of the sky with the
  spectrum of a blackbody at 2.725 K (the FIRAS data lie on Planck's curve to a few parts in ten thousand near
  the peak; script), peak near 1 mm per unit wavelength (1.06 mm), at 160 GHz or 5.34 cm⁻¹ per unit frequency.
  One or two sentences of history (Penzias and Wilson 1965; COBE). Notice the reach of one formula: the same
  law fixes temperatures from 2.7 K to 12,000 K.
- **Light that knocks out electrons: the photoelectric effect and the photon, as text.** The observations,
  in order: below a threshold frequency no electrons leave a metal however bright the light; above it, the
  most energetic electrons gain energy in proportion to the frequency, and brightness changes only how many
  leave. Einstein's packet of light (1905, registry): each photon of energy *hν* (`eq-ch13-pho-photon`, here
  with *ħω* too) gives all its energy to one electron, which spends the work function *Φ* to escape:
  *E*<sub>k,max</sub> = *hν* − *Φ* (`eq-ch13-pho-einstein`), measured as *eV*<sub>s</sub> with the stopping
  potential. Meaning: a straight line in *ν* with slope *h*/*e* for every metal, whose intercept is the
  threshold. Term photon.
- a **Common misconception** worded as the wrong idea: "Some students expect brighter light to eject faster
  electrons, as a stronger wave hits harder." Reply: the intensity sets how many photons arrive per second
  and so how many electrons leave; the frequency sets the energy of each photon and so the fastest electron;
  number: red light at 700 nm (the end of the visible range, 0.1) carries less than the threshold energy
  Millikan found for his sodium (683 nm, 1.82 eV), so it ejects no electrons from that surface at any
  intensity (script; flag N5 wording). "Not X but rather Y" if it reads naturally.
- a **Worked example** (`ex-ch13-pho-millikan`): "What value of the Planck constant did Millikan's sodium
  give?" Data: his slope of the stopping potential against frequency (state which: the Fig. 6 slope or his
  adopted mean, said so), and today's exact *e*. Method: slope = *h*/*e*, so *h* = *e* × slope, units V s × C =
  J s. Answer: *h* from the script, the percent below today's exact value. Then his threshold frequency to
  *λ*<sub>0</sub> and *hν*<sub>0</sub> in eV (as his threshold for his surface). What a student would ask: why
  does the slope not depend on the metal? (Because it is *h*/*e*, a ratio of constants; only the intercept
  depends on the surface.) Your turn: the largest kinetic energy, in eV, of electrons ejected from his
  sodium by the mercury line at 253.7 nm (three figures; answer in brackets). Keep the history to what the
  entry says (sodium cut in vacuum, mercury lines); no anecdote about Millikan's doubts unless sourced.
- **The momentum of a photon, and *h* against *ħ*, as text.** A photon carries momentum *p* = *E*/*c* =
  *h*/*λ* (`eq-ch13-pho-momentum`; stated as a result of electromagnetism, not derived); number: a red He–Ne
  photon's momentum, and the photons per second in a 1.0 mW beam (chosen power), with the force they would
  exert if absorbed (script; a Quick example if it reads better). Then the convention, said once: the book
  writes *h* with *ν* and *λ* (*E* = *hν*, *p* = *h*/*λ*) and *ħ* = *h*/2π with *ω* and *k* (*E* = *ħω*), so
  that the 2π never appears twice (cite 13.1 for *ω*). Close the section on its own consequence (light
  delivers energy in packets of *hν*), not on matter waves.
- an optional **In practice** box (`\begin{practice}{…}`, for example "Warm bodies glow in the infrared"):
  at body temperature (37 °C, 310 K, registry) Wien's law puts the peak near 9 µm, far beyond the red end of
  the visible range, so warm bodies glow invisibly and cameras that see in the dark detect this infrared
  glow. Hedge: skin is cooler than the body's core, and skin is close to, not exactly, a blackbody. No device
  specifications unless sourced. Use it only if the section has room under the target and the box count
  allows.

Box count: Derivation, Common misconception, Worked example, optionally In practice, plus two Math notes;
no two of a type adjacent (the misconception and the Worked example both sit in the photoelectric
subsection: keep text between them, or place the misconception after the Worked example).

**History.** In the text, briefly, from the registry entries: Planck (1901; Nobel 1918), Einstein (1905;
Nobel 1921), Millikan (1916, in the Worked example), Penzias and Wilson (1965), COBE (Mather and Smoot, 2006).
At most one Nobel motivation quoted in the section. **No historical image**: none is proposed for this
section, and the chapter's one A look back is in 13.3.

Figures (three; two if you merge 1 and 2):

1. **Classical physics runs away at short wavelengths** (`fig-ch13-pho-classical`): *ρ*(*λ*, *T*) from the
   Rayleigh–Jeans law and from Planck's distribution at one temperature (the Sun's, or a chosen one, said
   so), against *λ* in nm over roughly 100–3000 nm, linear axes, the classical curve leaving the top of the
   plot; computed. Message: the two agree at long wavelengths, and the classical prediction diverges where
   Planck's curve turns over.
2. **The peak moves with temperature** (`fig-ch13-pho-stars`): Planck's distribution per unit wavelength for
   the three stars, each scaled to its own peak (say so), against *λ* in nm, with the visible band 380–700 nm
   marked (label, not a rainbow fill) and each peak marked; computed for the stored effective temperatures.
   Message: the hotter the star, the shorter the wavelength of its peak. Three series: the brand palette with
   fixed dash patterns (`spec/figures_and_accessibility.md` §3). Long description with the three peaks in
   words.
3. **The sky glows as a blackbody at 2.725 K** (`fig-ch13-pho-cmb`): the FIRAS spectrum (43 points, per unit
   frequency, against *ν̃* in cm⁻¹ with a top axis in GHz if it reads clearly) with Planck's law per unit
   frequency at 2.725 K as a line; linear axes, intensity either in 10⁻²⁰ W m⁻² Hz⁻¹ sr⁻¹ (explain sr, the
   steradian, in the caption in a clause) or scaled to the maximum of the Planck curve (simpler; say so).
   "Measured" for the points, "computed" for the line; the caption states that the curve is per unit
   frequency, peaking at 5.34 cm⁻¹, while the peak per unit wavelength lies at 1.06 mm (flag N3). Message:
   measurements and Planck's law agree to within the width of the symbols.

Each figure with caption (finding first), alt text and long description through `\val`, and CSV of the
plotted data (for Figure 3, the 43 measured points and the computed curve).

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)"
label only where it really helps), for example: the photon energy in eV and per mole (cite 0.1 for the
conversion) of the mercury line at 253.7 nm used in germicidal lamps (only if a source for that use is added;
otherwise simply "the strongest line of a mercury lamp"); the peak wavelength of a blackbody at a chosen
temperature, such as a tungsten filament or a lava flow (chosen and said so), and the region of the spectrum;
the temperature of a blackbody whose peak per unit wavelength lies at the red He–Ne line; whether the yellow
sodium light or the blue mercury line at 435.8 nm can eject electrons from Millikan's sodium, and the
largest kinetic energy (three figures); the number of photons per second in a laser of chosen power and
wavelength; the ratio of Planck's mean energy to *k*<sub>B</sub>*T* at *hν*/*k*<sub>B</sub>*T* = 0.1, 1 and 10 (Math
skill: the limits); the per-frequency peak of the background in GHz and in cm⁻¹ from *ν*<sub>max</sub> =
2.821*k*<sub>B</sub>*T*/*h*, and why it differs from *c*/*λ*<sub>max</sub>. Challenges 1–3, for example: derive
Planck's mean energy by summing the geometric series of Boltzmann-weighted steps *nhν* (Math skill: the sum
1 + *q* + *q*² + … = 1/(1 − *q*) for *q* < 1, and its derivative); show that the Planck distribution reduces to
the Rayleigh–Jeans law at long wavelengths and estimate where the two differ by 10 percent at the Sun's
temperature; derive the per-frequency peak condition (*x* − 3)e<sup>*x*</sup> + 3 = 0 and solve it by bisection,
then explain why "the peak wavelength" depends on how the spectrum is plotted. Each with a full worked
solution whose numbers come from the compute script. Vary contexts (astronomy, the laboratory, lighting,
the environment). Avoid line spectra and atomic levels (13.3), heat capacities (13.3) and matter waves (13.4).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** Why does a hot body glow with a color fixed by its temperature, and why does light free
  electrons from a metal only above a certain frequency, however bright it is?
- **Answer:** Light exchanges energy with matter only in packets of *hν*; Planck's steps starve the short
  wavelengths that classical physics overfeeds, which gives a spectrum peaking at *λ*<sub>max</sub> = *b*/*T*
  (stars, the cosmic background), and Einstein's photons, each acting alone on one electron, give
  *E*<sub>k,max</sub> = *hν* − *Φ*; each photon also carries momentum *h*/*λ*.
- **Steps (one per subsection):** (1) why hot things glow, and the classical prediction that runs away;
  (2) energy in steps of *hν*: Planck's distribution; (3) the peak moves with temperature: Wien's law
  (Derivation); (4) starlight and the cold glow of space; (5) light that knocks out electrons: the photon
  (misconception, Worked example); (6) the momentum of a photon, and *h* against *ħ*.
- **Entry: a puzzle.** Classical physics, applied honestly to the glow of any warm object, predicts that it
  radiates without limit at short wavelengths, so that a stove element (or the Sun) would pour out unbounded
  energy in the ultraviolet; every object in a room would be blinding. State the puzzle with a number from the
  script in the first paragraph and resolve it in the second subsection. The other sections of the chapter
  open differently (13.1 with an everyday observation, 13.3 with a striking number, 13.4 with a historical
  episode). By the end of the first printed page the reader should know that the section's answer is
  "energy in packets of *hν*", tested twice: on the glow of hot bodies and on electrons knocked out by light.
  (The name "ultraviolet catastrophe" is a borrowed label: in quotation marks on first use, or not at all.)

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.1** `sec-ch00-units`: *E* = *hc*/*λ* for one photon (in the passage on converting units) and Eq. 0.1
  `eq-ch00-uni-photon` (*E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ*), the electronvolt and its value per mole,
  *h* as the constant that defines the kilogram (Table 0.2 `tab-ch00-uni-constants`), Figure 0.1
  `fig-ch00-uni-energies` (thermal energy against bonds and the photons at the two ends of the visible
  range, as multiples of *RT*), Example 0.1 `ex-ch00-uni-photon` (can violet light break H–H? with a Your turn
  on the O–H bond). Cite 0.1 for the conversion of a photon energy to eV and to kJ mol⁻¹ and for the
  comparison with *RT*; **do not repeat Example 0.1, its violet and red photons or the O–H wavelength**.
- **0.3** `sec-ch00-estimates`: e<sup>*x*</sup> ≈ 1 + *x* (Eq. 0.9 `eq-ch00-est-exp`), the Taylor series (Eq. 0.11);
  cite for Math note 1.
- **1.2** `sec-ch01-speeds`: ½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T* (Eq. 1.11 `eq-ch01-spd-ke`), the
  Maxwell–Boltzmann distribution (Eq. 1.13) with its peak (Eq. 1.14, the Math note "at a peak of a smooth
  curve the tangent is horizontal") and its Math note on a probability density. Cite for equipartition's
  classical root and for Math note 2's first clause.
- **1.4** `sec-ch01-vdw`: the Math note on finding a root by bisection ("Section 1.4 found a root by
  bisection", as 8.4 cites it). Cite for Math note 2.
- **2.3** `sec-ch02-heatcap`: rotation adds *R*; Figure 2.7 `fig-ch02-cap-gases` ("a gas whose molecules vibrate
  easily has a heat capacity that grows steeply with temperature"), "molecular vibrations, which take up
  energy only once the temperature is high enough". That puzzle is 13.3's to resolve; you may note in one
  clause that Planck's steps are the reason, citing 2.3, but leave the heat capacity to 13.3.
- **11.1** `sec-ch11-collisions`: the Math note on the Boltzmann factor exp(−*E*<sub>min</sub>/*RT*) and the
  Eyring factor *k*<sub>B</sub>*T*/*h* (Eq. 11.5 `eq-ch11-cls-eyring`). Cite 11.1 for the Boltzmann factor in one
  clause.
- **Worked examples and data sets already used:** 0.1's violet and red photons and the H–H and O–H bonds;
  1.2's nitrogen speeds. The stars, the background, Millikan and the He–Ne line are unused.
- **Terms already defined** (do not `\term` again): defining constants (0.1), Maxwell–Boltzmann distribution
  (1.2), heat capacity (2.3), Eyring equation (11.1).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
