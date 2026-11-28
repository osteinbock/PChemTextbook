# Section packet: 13.3 Discrete energies in atoms and solids

Chapter 13 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s133/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1, 13.2,
13.4 and 14.1–14.4 are written at the same time in their own sandboxes; in SB they are heading-only
placeholders, and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section takes the quantum of 13.2 from light to matter: atoms and
solids, too, hold energy only in fixed amounts.

## 1. Assignment

- **Section:** 13.3 *Discrete energies in atoms and solids*, Chapter 13 *The evidence for quanta*, the
  third of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target). A fair split: 250 words on the entry and the
  lead; 450 on sharp lines in emission and absorption (sodium); 450 on the A look back box (Fraunhofer,
  Kirchhoff and Bunsen, with the plate); 600 on hydrogen's lines and the Balmer formula as data (Math note 1,
  the table or figure); 500 on lines as jumps between levels (the level figure, the one forward pointer);
  450 on solids that hold less heat than the classical rule allows (the misconception); 700 on Einstein's
  quantized vibrations (Math note 2, the heat-capacity figure); 400 on the Worked example; 250 on the link to
  the Debye *T*³ law of 4.4.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 13.3 | Discrete energies in atoms and solids | 5 | Fraunhofer's dark lines in sunlight, briefly (absorption by atoms in the Sun's atmosphere; candidate image: Fraunhofer's own plate of the solar spectrum, decision 2); emission line spectra and the Balmer formula as data (explained in Section 17.1); line spectra as evidence of discrete energy levels; heat capacities of solids at low temperature: Einstein's model in outline, linking to the Debye *T*<sup>3</sup> law of Section 4.4 | A formula as a difference of two terms, 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T* |

  **Decision 2 (image):** Fraunhofer's solar spectrum is usable. Fraunhofer died in 1826, so the work is in
  the public domain everywhere. Cleanest file: "Fraunhofer solar spectrum with sodium D line, 1817" on
  Wikimedia Commons (black and white, the region around the sodium D lines, from his 1817 paper; tagged
  public domain in the US and in the country of origin). The hand-colored original etching with his
  eye-sensitivity curve (Deutsches Museum, also on Commons) is tagged CC BY-SA 4.0: a case-by-case choice,
  not the first one. The Commons file "Fraunhofer lines.jpg" is a modern diagram, not his drawing; do not use
  it. You check the license on the file page, look at the image, record it in `SB/registry/images.json` and
  use `\figphoto` (`spec/figures_and_accessibility.md` §1a); if you cannot verify the license, propose the
  image in your note instead.

  The title passed the title check (closest found: "Cohesive Energies of Solids", Levine, unrelated). Avoid
  subsection headings that copy commercial texts: "Atomic spectra" alone, "The spectrum of atomic hydrogen",
  "Heat capacities" alone, "The Einstein solid"/"The Einstein model" alone (the model's name is fine inside a
  heading that states the physics), "Atomic and molecular spectra". Suggestions: "Light at only certain
  wavelengths", "Hydrogen's lines follow one formula", "Each line is a jump between two levels", "Solids that
  hold less heat than they should", "Vibrations that take energy in steps".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch13_opener.tex` is the
  orchestrator's, do not edit it): "the color of a star gives its surface temperature, the faint microwave
  glow left over from the early universe gives the temperature of space, and the dark lines in sunlight name
  the elements of the Sun; classical physics explains none of these readings, and one idea, that energy
  comes in quanta, explains all of them." **You deliver the third reading** (the dark lines name the
  elements). Only sodium is sourced as an element identified by a dark line (Kirchhoff and Bunsen's D); see §5.

## 2. Neighbors

**Who owns what in Chapter 13.** All four sections are written at the same time. In SB, Sections 13.1,
13.2 and 13.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch13-waves}`, `Section~\ref{sec-ch13-photons}`, `Section~\ref{sec-ch13-matterwaves}`, never to
their equations, figures or boxes. Chapter 14 is written in parallel as well (labels `sec-ch14-schrodinger`,
`sec-ch14-born`, `sec-ch14-operators`, `sec-ch14-uncertainty`).

| Topic | Owner |
| --- | --- |
| *E* = *hc*/*λ* and Eq. 0.1, the electronvolt, the visible range 380–700 nm, energies against *RT* (Figure 0.1), Example 0.1 | 0.1 |
| ½*k*<sub>B</sub>*T* per direction of motion (½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T*) | 1.2 |
| Heat capacity; rotation adds *R*; "molecular vibrations, which take up energy only once the temperature is high enough" (Figure 2.7) | 2.3 |
| The Debye *T*³ law (term, Eq. 4.20) with "its explanation needs quantum mechanics"; diamond's small entropy because "many of diamond's vibrations still cannot take up energy" at room temperature; soft and heavy solids against hard and light ones | 4.4 |
| The Boltzmann factor exp(−*E*/*RT*) (Math note) | 11.1 |
| Waves: *λ*, *ν*, *c* = *λν*, *ν̃* = 1/*λ* in cm⁻¹, the spectrum | 13.1 |
| Blackbody radiation; equipartition of energy (term); Planck's steps of *hν* and the mean energy of an oscillator, *hν*/(e<sup>*hν*/*k*<sub>B</sub>*T*</sup> − 1), with its limits (Math note on small and large arguments); Wien's law; the photoelectric effect; the photon *E* = *hν* | 13.2 |
| **Sharp lines in emission and absorption (sodium's yellow doublet in a flame and as Fraunhofer's D); Fraunhofer's dark lines and Kirchhoff and Bunsen's reading of them (A look back, with the plate: the chapter's one A look back); hydrogen's lines n = 3–9 and the Balmer formula as data, with its series limit (Math note on a difference of two terms); lines as evidence of discrete energy levels, photon energy = difference of two levels; the classical heat capacity 3*R* of a solid (Dulong–Petit law, term) and its failure (graphite, copper, lead; Common misconception); Einstein's model in outline (Math note on exponential suppression; Worked example); the link to the Debye *T*³ law** | **13.3** |
| The de Broglie relation, electron diffraction, the double slit, the baseball | 13.4 |
| The hydrogen atom: energies ∝ −1/*n*², the Rydberg constant *R*<sub>∞</sub>, the Lyman and Balmer series explained, ionization energy, the reduced-mass correction | 17.1 |
| Zero-point energy and the quantum oscillator (½*hν*), molecular vibrations | 15.1, 15.3 |

So in this section: cite 13.2 for the photon and *E* = *hν* (one clause) and for Planck's mean oscillator
energy, which you **restate unnumbered** ("Planck's mean energy of an oscillator, Section 13.2, …"; you cannot
cite its equation number while both of you write). Cite 13.1 for wavenumbers. Present the Balmer formula
**as data**: an empirical fit with one constant, not derived, and **not explained by a Bohr model** (no
orbits, no radii, no angular momentum *nħ*: "electrons move in orbits like planets" is a misconception the
book must never imply, `spec/style_guide.md` §9; 17.2 owns that box). Do not name or print the Rydberg
constant *R*<sub>∞</sub> (17.1's); say that the fitted constant turns out to be a constant of nature, explained
with the hydrogen atom in Section 17.1: **that is your one forward pointer**, required by the outline and
delivered by 17.1 (its scope: "the Balmer formula of Section 13.3 explained"). Einstein's oscillators take
energy in steps of *hν* above their lowest level: **do not say the lowest energy is zero** or that vibration
stops at absolute zero (15.1 and 15.3 own zero-point energy and that misconception).

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.2 | Light comes in packets | 5 | Blackbody radiation; the classical prediction and its failure at short wavelengths; Planck's quantization and his distribution; Wien's displacement law, read on the colors of stars (the Sun, a red and a blue star) and on the cosmic microwave background (about 2.7 K, peak near 1 mm); the photoelectric effect and the photon, *E* = *hν* = *ħω*; photon momentum; *h* and *ħ* = *h*/2π, and why the book writes each where it does | Limits of a function for small and large arguments (e<sup>*x*</sup> − 1 ≈ *x* recovers the classical result); finding the maximum of a function, solved numerically for Wien's law |

After:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.4 | Electrons as waves | 5 | The de Broglie relation, *p* = *h*/*λ* = *ħk*; electron diffraction (Davisson and Germer, G. P. Thomson); the double-slit experiment with single electrons, the pattern built up one dot at a time; wave–particle duality and complementarity; why a baseball shows no diffraction, with numbers | Orders of magnitude from *λ* = *h*/*p*; interference from a path difference (Section 13.1), with sin *θ* ≈ *θ* for small angles |

13.2 will establish (cite by section label only): the photon, *E* = *hν* = *ħω*; equipartition (term); Planck's
mean oscillator energy and its two limits in a Math note (small argument: *k*<sub>B</sub>*T*; large argument:
exponentially small). Your Math note 2 therefore does not re-derive the limit; it reads it with numbers for
a solid (§6).

**Chapter 13's shared examples, so that no calculation is done twice.** Yours: the sodium D lines as
Fraunhofer's D and their photon energies and splitting, the hydrogen lines n = 3–9 and the Balmer fit,
graphite, copper and lead heat capacities (JANAF) with fitted Einstein temperatures. 13.1's: the cesium
microwave (Worked example), the He–Ne and sodium lines as wavelengths and frequencies only (no photon
energies), Cu Kα1. 13.2's: stars, the cosmic background, Millikan's sodium and mercury lines, laser photons.
13.4's: Davisson and Germer, the single-electron double slit, Cu Kα1 against an electron, the baseball.

**One set of rules for the whole chapter** (all four packets carry them):

- **Units.** Wavelengths in nm for visible and ultraviolet light; the registry stores atomic lines in
  ångström: convert in the script, and print Å at most once per section, only where a historical number is
  quoted as printed, with nm beside it. Frequencies in Hz with prefixes (THz for vibrations of solids);
  wavenumbers in cm⁻¹. Energies of photons in eV (0.1 defined the eV), J where a calculation needs SI; molar
  heat capacities in J K⁻¹ mol⁻¹ as JANAF prints them. Temperatures in K.
- **Air and vacuum wavelengths** (registry check, flags N1 and N8). The NIST Handbook tables store
  wavelengths measured in standard air; *ν* = *c*/*λ*, *ν̃* = 1/*λ* and *E* = *hc*/*λ* need the vacuum wavelength,
  about 0.03 percent longer, which changes the fourth figure: the sodium D2 photon has 2.1044 eV, not the
  2.1050 eV that the registry's own derive string gives from the air value (N1). For sodium, take the vacuum
  wavenumbers as differences of the NIST ASD levels in the registry (`species.Na.energy_levels_asd`: the 3p
  ²P<sub>3/2</sub> and ²P<sub>1/2</sub> levels at 16973.36619 and 16956.17025 cm⁻¹ above the ground level give D2
  and D1 directly, and their difference, 17.196 cm⁻¹, the splitting; these are 17.3's data, usable for this);
  or print photon energies to three figures. For hydrogen, **fit the Balmer formula to the air wavelengths
  as they are stored** (an empirical formula fitted to the data in hand; say once that the wavelengths are
  measured in air) and do not convert. Print a line wavelength with the decimals NIST prints (the JSON
  drops trailing zeros: 5889.950 Å is stored as 5889.95; N8).
- **Measured against computed.** Line wavelengths and JANAF heat capacities are measured; the Balmer fit,
  level energies, photon energies, Einstein temperatures and Einstein curves are computed; captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values in scientific notation in math mode with the mantissa and exponent as two
  keys.
- **History** only with a checked `history` entry (yours are listed in §5).
- **Misconception openers vary across the chapter:** 13.1 "It is tempting to think that …", 13.2 "Some
  students expect …", 13.3 "A common reading of … is …", 13.4 "A natural first guess is that …". Never
  "Many students" (`spec/style_guide.md` §9).
- **One A look back in the chapter: yours** (Fraunhofer's lines, with his plate).
- **Forward pointers**: at most one per section, delivered by its target. Yours is the clause to 17.1 (above).

## 3. Prerequisites the reader brings

General chemistry: line spectra and flame tests (sodium yellow), the Bohr model of hydrogen with its
1/*n*² energies (the reader may expect it; do not teach it, and do not contradict it beyond the warning about
orbits that 17.2 gives), the idea of energy levels in words. From the book: 0.1 (the eV, *E* = *hc*/*λ*),
1.2 (½*k*<sub>B</sub>*T* per direction of motion), 2.3 (heat capacity; vibrations that take up energy only when
the temperature is high enough), 4.4 (the Debye *T*³ law, whose explanation 4.4 left to quantum mechanics;
soft and heavy solids against hard and light ones), 11.1 (the Boltzmann factor), and in parallel 13.1 (wave
quantities, cm⁻¹) and 13.2 (the photon, Planck's mean energy, equipartition).

## 4. Notation (`spec/notation.md`)

**Listed:** ***λ***, ***ν*** (§5); ***ν̃*** in cm⁻¹ (§6); ***h***, ***c***, ***k*<sub>B</sub>**, ***R***, ***N*<sub>A</sub>**
(§2); ***E*** energy (§5); ***C*<sub>*p*,m</sub>**, ***C*<sub>*V*,m</sub>** molar heat capacities (§1, §3; JANAF gives
*C*<sub>*p*,m</sub>, Einstein's model gives *C*<sub>*V*,m</sub>: say once that for a solid the two differ by a few
percent near room temperature and more near melting, hedged); ***T*** temperature; ***Θ*<sub>V</sub>** is Part
V's characteristic vibrational temperature (§7), the model for the symbol below.

**Not in notation.md; use these forms and list them in your note** (Chapter 13's writers use the same
forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***n*<sub>1</sub>, *n*<sub>2</sub>, integers** in the Math note's general form (the outline's), and in the
  Balmer formula ***n* = 3, 4, 5, …** for the upper term with 2 for the lower. Call *n* "a whole number that
  labels the line" here, not a quantum number (that word and its meaning come in Chapters 15 and 17); the
  amount *n* does not appear.
- ***λ*<sub>∞</sub>, the series limit** (propose): Balmer's own form is *λ* = *λ*<sub>∞</sub>*n*²/(*n*² − 4), and
  the lines crowd toward *λ*<sub>∞</sub> as *n* grows; rewritten, 1/*λ* = (4/*λ*<sub>∞</sub>)(1/2² − 1/*n*²), the
  difference of two terms. This avoids a new letter (Balmer's *B* is the second virial coefficient of Part I)
  and keeps *R* (the gas constant) and *R*<sub>∞</sub> (17.1's) out of the section. The fitted constant 4/*λ*<sub>∞</sub>
  may be written as a number in m⁻¹ or cm⁻¹ without its own symbol.
- **Δ*E* for the energy difference of two levels**, *hν* = *hc*/*λ* = Δ*E* (as a difference, the book's usual Δ;
  never a process subscript). Level energies as *E*<sub>*n*</sub> (*n* the same label as above), measured from
  a common zero you state (for example from the level of *n* = 2, since the Balmer lines alone do not fix the
  zero; 17.1 sets it at ionization).
- ***Θ*<sub>E</sub>, the Einstein temperature** (propose; upright E), *Θ*<sub>E</sub> = *hν*/*k*<sub>B</sub>, in analogy
  to Part V's *Θ*<sub>V</sub>; and ***ν*** for the single vibration frequency of Einstein's model (or
  *ν*<sub>E</sub> if you need to distinguish it from a line frequency in the same paragraph; propose it then).
  The ratio *Θ*<sub>E</sub>/*T* = *hν*/*k*<sub>B</sub>*T* may be written *x* inside Math note 2 only, said so.
- Einstein's heat capacity in the standard form *C*<sub>*V*,m</sub> = 3*R* (*Θ*<sub>E</sub>/*T*)² e<sup>*Θ*<sub>E</sub>/*T*</sup>/
  (e<sup>*Θ*<sub>E</sub>/*T*</sup> − 1)² (stated; its derivative from 3*N*<sub>A</sub> times Planck's mean energy is a
  Challenge or a few displayed lines).

**Collisions:**

- ***R* gas constant against the Rydberg constant:** keep *R*<sub>∞</sub> out (above); *R* in this section is
  the gas constant only (3*R*).
- ***n* label against *n* amount:** the amount does not appear; molar quantities carry the subscript m.
- ***Θ*<sub>E</sub>** against Part V's *Θ*<sub>V</sub>: same kind of quantity, different part.
- ***T*** is the temperature; the period of 13.1 does not appear.
- **Species labels upright** (Na, H, Cu, Pb, C); "Na I", "H I" and "Ca II" spectroscopic notation, if you use it,
  explained in a clause (neutral atom, singly charged ion) or avoided.
- **°** only for standard states; JANAF's *C*<sub>*p*,m</sub>° at 1 bar may be written *C*<sub>*p*,m</sub> with "at
  1 bar" in words, since pressure hardly affects a solid.

**Terms** (`\term` once each): line spectrum (emission and absorption spectrum), Fraunhofer lines, series
limit (if used), energy level, Dulong–Petit law, Einstein model (or Einstein solid), Einstein temperature
(if used). "Frozen out" for a vibration that cannot take up energy may appear as a borrowed label in
quotation marks on first use, then bare (`spec/voice_textbook.md` §1.11). Do not `\term` heat capacity (2.3),
Debye *T*³ law (4.4), photon or equipartition of energy (13.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings: 0 errors, 3 should-fix, 9
suggestions; every finding concerns every section; decide in your script how to handle any that touch you,
and say so in your note). **Yours:**

- **N1 (should-fix):** the sodium D photon energies need vacuum wavelengths (2.1044 and 2.1023 eV; chapter
  rule above).
- **N8 (suggestion):** print wavelengths with NIST's printed decimals.
- **N10 (suggestion):** the Kirchhoff–Bunsen citation lacks a page range; the statement and the quotation
  were confirmed in the Brace translation (printed pp. 122–124). No action in the text (no citations); add
  the page range to SB's registry entry only if you check it.
- **N11 (suggestion):** Einstein's 1907 paper is public domain and open on Wikimedia Commons
  ("File:Einstein1906.pdf"); Einstein compared his model with H. F. Weber's heat capacities of diamond. The
  data were not read or stored. Optional: read the Commons PDF, store Einstein's diamond table as historical
  data with page locators in SB's registry (labeled as 1907 data from Weber's measurements), and use diamond
  as the classic case beside the modern JANAF data; say in your note what you did. Otherwise graphite stands
  in for diamond (both stiff and light; 4.4 discussed both).

Your keys:

- **Fraunhofer and Kirchhoff–Bunsen:** `history.fraunhofer-solar-lines-1817` (while measuring the refraction of
  glass for telescopes, Fraunhofer found the solar spectrum crossed by dark lines; labeled the strongest A to
  I; D "consists of two strong lines"; about 574 lines between B and H; a lamp flame gives a bright line at
  exactly the place of D; presented to the Bavarian Academy in 1814 and 1815, published 1817; cite the Ames
  translation's statement, not a page range of the Denkschriften),
  `history.kirchhoff-bunsen-solar-sodium-1860` (a sodium flame placed in full sunlight darkens D, so the dark
  lines are the "reversal" of the bright lines the gases of the Sun's atmosphere would emit, and the chemical
  analysis of the Sun's atmosphere needs only the substances whose bright flame lines coincide with the dark
  solar lines).
- **Sodium:** `species.Na.D_lines_nist_handbook` (D2 5889.950 Å and D1 5895.924 Å in air, the yellow doublet;
  "Fraunhofer's dark line D in sunlight is this pair", sourced through Kirchhoff and Bunsen);
  `species.Na.energy_levels_asd` (vacuum route, above).
- **Calcium ions:** `species.Ca+.H_K_lines_nist_handbook` (3968.4673 and 3933.6614 Å). The registry note warns
  that their identification with Fraunhofer's H and K is standard but **not printed in the NIST tables**; only
  D is sourced. Do not call them H and K, and do not say the Sun shows them, unless you add a source. You may
  leave calcium out.
- **Hydrogen:** `species.H.balmer_lines_nist_handbook` (H I lines from *n* = 3–9 to 2 in air; Hα and Hβ each as
  three fine-structure components: fit the strongest component of each, as the registry check did). The
  registry's labels "(Fraunhofer C)" and "(Fraunhofer F)" are the agent's and **not sourced**: do not print
  them. Registry check: least squares of *λ* = *λ*<sub>∞</sub>*n*²/(*n*² − 4) on the strongest components gives
  *λ*<sub>∞</sub> = 3646.00 Å (in air), residuals at most 0.04 Å; 4/*λ*<sub>∞</sub> = 1.097091 × 10⁷ m⁻¹. Notice that the
  stored range 380–700 nm (NASA) counts all seven lines (Hα 656 nm to H9 383.5 nm) as visible, so do not say
  "hydrogen has four visible lines"; say how many lines the table holds, or that the lines crowd together
  toward the violet end. Do not use 17.1's tables (`species.H.balmer_lines_asd`, `species.H.energy_levels_asd`,
  `species.H.lyman_lines_asd`): they are its data for the explained spectrum.
- **History of the formula:** `history.balmer-hydrogen-lines-1885` (Balmer published a formula for the
  wavelengths of the visible lines of hydrogen in 1885; bibliographic only: his own constant and the lines he
  fitted are not stored, so present the fit as yours, made to today's data, not as his numbers).
- **Solids:** `species.C.janaf_table_graphite` (*C*<sub>*p*,m</sub> and *S* from 100 to 2000 K, 12 rows; 8.517
  J K⁻¹ mol⁻¹ at 298.15 K), `species.Cu.janaf_table` (100–500 K; 24.442 at 298.15 K; existing, used by 4.2 for
  a Practice item at 298 K), `species.Pb.janaf_table` (100–500 K; 26.836 at 298.15 K; lead melts at 600.6 K).
  Registry check: *C*<sub>*p*,m</sub>/3*R* = 0.067 (graphite, 100 K), 0.341 (298.15 K), 0.866 (1000 K), 1.006 (2000 K);
  copper 0.642 (100 K), 0.980 (298.15 K); lead 0.979 (100 K), 1.076 (298.15 K). An orchestrator trial fit of
  Einstein's curve (least squares, rows up to 400 K) gave about 230 K for copper, which follows the data within
  a few percent from 100 to 500 K, and about 1100 K for graphite, which matches near room temperature but
  falls far below the data at 100 K (Einstein's curve falls exponentially; the real heat capacity falls more
  slowly, as the Debye *T*³ law of 4.4 describes). Lead has no row below 100 K and lies at or above 3*R* in every
  row, so it fixes no Einstein temperature: show it as data, a heavy, soft solid already classical at 100 K
  (4.4's reasoning). **Your script does its own fit; state the rows and the method in the caption and the
  text.** Above 3*R* (lead, copper at 400–500 K, graphite at 2000 K) the excess comes from effects outside the
  model (the difference between *C*<sub>*p*</sub> and *C*<sub>*V*</sub>, anharmonic vibrations, and in metals the
  electrons): hedge in one sentence, no numbers the registry lacks.
- **Debye link:** `species.C7H16.debye_low_T` (4.4's Worked example data: do not reuse; cite 4.4 for the law).
- **Einstein:** `history.einstein-heat-capacity-1907` (in 1907 Einstein applied Planck's quantum theory to the
  vibrations of atoms in a solid, the first quantum theory of heat capacity; bibliographic only).
- **Constants:** `constants.h`, `constants.c`, `constants.k_B`, `constants.e`, `constants.N_A` (*R* =
  *k*<sub>B</sub>*N*<sub>A</sub>).

**Missing.** No diamond heat capacities (N11's optional route). No Einstein or Debye temperatures from a
source (fit them). No low-temperature data below 100 K for these three solids (the *T*³ region is shown by
4.4's heptane, cited, not by a new data set). No identification of any Fraunhofer letter other than D. No
solar spectrum data (the figure is Fraunhofer's plate, or none). No emission spectrum image of a hydrogen lamp
(draw the lines from the table if you want a spectrum strip). A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s133-…}` from
`compute/ch13/ch13_03.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **A formula as a difference of two terms**, at the rewritten Balmer formula: 1/*n*<sub>1</sub>² − 1/*n*<sub>2</sub>²
   is positive when *n*<sub>2</sub> > *n*<sub>1</sub>; each term depends on one whole number only, so a table of
   the terms (1/4, 1/9, 1/16, …) generates every line by subtraction; as *n*<sub>2</sub> grows, 1/*n*<sub>2</sub>² shrinks
   toward zero and the lines crowd toward the limit set by 1/*n*<sub>1</sub>² alone. One to four sentences, with
   the first two terms as numbers if it helps. This is the hinge of the argument for levels: a difference of
   two terms is what a difference of two energies looks like.
2. **Exponential suppression when *hν* ≫ *k*<sub>B</sub>*T***, at Einstein's heat capacity: the factor e<sup>−*hν*/*k*<sub>B</sub>*T*</sup>
   (a Boltzmann factor, cite 11.1 in a clause) measures how often thermal motion supplies a whole step *hν*; it
   is about 7 × 10⁻³ when the step is five times *k*<sub>B</sub>*T*, about 5 × 10⁻⁵ at ten times, and 2 × 10⁻⁹ at
   twenty (script), so a vibration whose step is many times *k*<sub>B</sub>*T* is "frozen out". Cite in a clause
   13.2's Math note on the large-argument limit of Planck's mean energy; do not re-derive it. One to four
   sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch00_03.tex` (an A look back box), `book/src/ch04_03.tex` and `book/src/ch01_04.tex` (a historical
image with `\figphoto`, its alt text and long description, and its `registry/images.json` entry; read the
entries in `book/registry/images.json`), `book/src/ch04_04.tex` (the Debye *T*³ law and heat capacities with
JANAF-style data), `book/src/ch02_03.tex` (heat capacity curves against temperature), `book/src/ch12_02.tex`
(a recent section in the current house style), their practice and solution files, and
`book/compute/ch04/ch04_04.py` and `book/compute/ch12/ch12_02.py` (compute scripts, a least-squares or
tabulated-data figure). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong). Do
not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch13_03.tex` | replace the placeholder; starts `\section{Discrete energies in atoms and solids}\label{sec-ch13-discrete}` (numbers as 13.3) |
| `SB/src/ch13_03_practice.tex` | `\practicegroup{sec-ch13-discrete}`, then `\practiceitem{prc-ch13-dis-…}{…}` and `\challengeitem{chl-ch13-dis-…}{…}` |
| `SB/src/ch13_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch13/ch13_03.py` | every number; writes `SB/compute/out/ch13_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch13_03_*`; TikZ sources (if any) in `SB/figures/src/`; the Fraunhofer plate in `SB/figures/thirdparty/` |
| `SB/registry/images.json` | the plate's entry (file, source URL, title, creator, date, license, license URL, date checked, modifications, release blockers) |
| `work/ch13/13-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P13.n and C13.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `dis-`: `eq-ch13-dis-…`, `fig-ch13-dis-…`, `tab-ch13-dis-…`,
`ex-ch13-dis-…`, `der-ch13-dis-…`, `prc-ch13-dis-…`, `chl-ch13-dis-…`. `\val` keys start with `s133-`. Suggested
labels: `eq-ch13-dis-balmer` (Balmer's form with *λ*<sub>∞</sub>), `eq-ch13-dis-terms` (1/*λ* as a difference of
two terms), `eq-ch13-dis-levels` (*hν* = Δ*E*), `eq-ch13-dis-dulong` (3*R*), `eq-ch13-dis-einstein` (Einstein's
*C*<sub>*V*,m</sub>), `tab-ch13-dis-balmer`, `fig-ch13-dis-fraunhofer`, `fig-ch13-dis-levels`, `fig-ch13-dis-solids`,
`ex-ch13-dis-…`. **The pointer to 17.1:** its label is set by the Chapter 17 packets. If SB contains a Chapter
17 placeholder, cite its label (look in `SB/src/ch17_01.tex`); if not, write "Section 17.1" as plain text and
list it in your note for the chapter reader to convert. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch13.tex`, the placeholders of other
sections, the opener, Chapters 0–12, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command,
ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no
`\tryit`, no code listings; name in your note where an interactive would help (an Einstein curve with a slider
for *Θ*<sub>E</sub> over the three data sets) and which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s133/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch13\.S3|Ch13|Ch13\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s133/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content (the photo and the A look back box are the likely causes). Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s133/src/ch13_03.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener,
about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. Wide displays: Einstein's heat capacity (a squared exponential fraction), the Balmer formula with
numbers; set them as `align` lines and check the 320 px reflow. The Balmer table (*n*, *λ* measured in air/nm,
*λ* from the formula/nm, difference/pm) needs a marked header row, at most five or six columns, and
quantity-calculus headings; check that its numeric cells right-align in HTML. Check that the photo's long
description appears in a details element in HTML and that MathML reads *Θ*<sub>E</sub>, *λ*<sub>∞</sub> and the
fractions sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces the quantitative relations *hν* = Δ*E* and Einstein's heat capacity). Likely, in this order:

- **Light at only certain wavelengths, as text.** The entry (§11). A sodium flame glows yellow at two sharp
  wavelengths and nowhere else in between (the D doublet, measured; their photon energies, 2.104 and 2.102 eV
  to four figures from vacuum wavenumbers, and the splitting); the same two wavelengths appear dark in
  sunlight. Contrast in one clause with the smooth spectrum of a hot solid (13.2, cite). Emission and
  absorption spectra (terms).
- an **A look back** box ("Dark lines in sunlight", or a title of your own), with the plate as a numbered
  figure placed beside the box (`fig-ch13-dis-fraunhofer`, `\figphoto`): Fraunhofer's dark lines while he
  measured glass for telescopes, the letters A to I, D double, the lamp flame bright at D; Kirchhoff and
  Bunsen's sodium flame in sunlight darkening D, the "reversal", and the chemical analysis of the Sun's
  atmosphere (all from the two entries; quotation marks for "reversal"). The physics in one sentence:
  atoms in the cooler gas of the Sun's atmosphere absorb, at the same sharp wavelengths, the light that the
  same atoms emit in a flame. Keep the box to the history; the physics belongs in the text.
- **Hydrogen's lines follow one formula, as text with Table 1 and Math note 1.** The seven lines from the
  registry; Balmer's form *λ* = *λ*<sub>∞</sub>*n*²/(*n*² − 4) (`eq-ch13-dis-balmer`), fitted by the script (least
  squares, said so) with one constant; the table compares measured and fitted wavelengths, and the
  differences are below 0.04 Å (4 pm), parts in 10⁵ (script). Rewritten in wavenumbers: 1/*λ* =
  (4/*λ*<sub>∞</sub>)(1/2² − 1/*n*²) (`eq-ch13-dis-terms`), the difference of two terms (Math note 1). History in
  one clause: Balmer published a formula of this form in 1885. The pointer: the constant 4/*λ*<sub>∞</sub>
  turns out to be a constant of nature, explained with the hydrogen atom in Section 17.1 (one clause; no
  *R*<sub>∞</sub>).
- **Each line is a jump between two levels, as text with Figure 2.** The argument: an atom that could hold any
  energy could emit photons of any energy, and its spectrum would be smooth; sharp lines mean that the atom's
  energy takes only certain values, and a photon carries away exactly the difference, *hν* = *hc*/*λ* = Δ*E*
  (`eq-ch13-dis-levels`, citing 13.2 for the photon). The difference-of-terms form now reads as a difference of
  energies: each term times *hc* is a level energy, measured from a zero the Balmer lines alone cannot fix
  (say which zero your figure uses). Absorption runs the same jump upward, which is why the dark solar line and
  the bright flame line coincide. Numbers: the energy of the Hα photon and of the series limit in eV, from
  the fit (script; air wavelengths, three or four figures as justified).
- **Solids that hold less heat than they should, as text with Figure 3.** The classical expectation, cited:
  equipartition (13.2) gives each atom of a solid ½*k*<sub>B</sub>*T* for each of its three directions of motion
  and as much again for the potential energy of its vibration, so 3*k*<sub>B</sub>*T* per atom and
  *C*<sub>*V*,m</sub> = 3*R* (`eq-ch13-dis-dulong`; the Dulong–Petit law, term; 3*R* = 24.9 J K⁻¹ mol⁻¹, script).
  The data: lead is near 3*R* already at 100 K, copper at room temperature, graphite reaches only a third of it
  at 298 K and approaches it near 2000 K (JANAF). The puzzle 2.3 and 4.4 left open, cited.
- a **Common misconception** worded as the wrong idea: "A common reading of the classical rule is that every
  solid at room temperature holds 3*R* per mole of atoms, since room temperature seems hot enough for any
  vibration." Reply with the graphite number against copper and lead at 298.15 K, and the reason in one
  sentence: whether a vibration takes up energy depends on its step *hν* against *k*<sub>B</sub>*T*, and light
  atoms in stiff bonds vibrate fast (large *hν*), heavy atoms in soft solids slowly (4.4's ordering, cited).
- **Vibrations that take energy in steps: Einstein's model in outline, as text with Math note 2.** Each
  atom vibrates about its place with one frequency *ν* in each of three directions; each vibration takes
  energy only in steps of *hν*, with Planck's mean energy (restated from 13.2, unnumbered); three per atom,
  *N*<sub>A</sub> atoms per mole, and the temperature derivative give Einstein's *C*<sub>*V*,m</sub>
  (`eq-ch13-dis-einstein`; the derivative in a few lines or in a Challenge). Limits: *T* ≫ *Θ*<sub>E</sub> gives
  3*R* (13.2's small-argument limit, cited); *T* ≪ *Θ*<sub>E</sub> gives an exponential fall (Math note 2).
  Meaning: one number per solid, *Θ*<sub>E</sub>, sets where the heat capacity rises. History in one clause:
  Einstein, 1907.
- a **Worked example** (`ex-ch13-dis-copper` or `ex-ch13-dis-graphite`): for example "How far below the classical
  value does copper's heat capacity fall at 100 K?" With *Θ*<sub>E</sub> from the script's fit (said so), compute
  *Θ*<sub>E</sub>/*T*, the Einstein heat capacity and its ratio to 3*R*, and compare with the measured JANAF value;
  then the vibration frequency *ν* = *k*<sub>B</sub>*Θ*<sub>E</sub>/*h* in THz and as a wavenumber in cm⁻¹ (cite 13.1),
  in the far infrared. What a student would ask: is one frequency for all atoms realistic? (No: the model
  takes the simplest assumption; it gets the shape right above about a third of *Θ*<sub>E</sub> and fails at the
  lowest temperatures, next paragraph.) Your turn: graphite at 1000 K with its fitted *Θ*<sub>E</sub> (answer in
  brackets). Choose fit rows and the example temperature so that the example is not circular (the compared
  point should not dominate the fit; say which rows the fit used).
- **The link to the Debye *T*³ law, as text** (one or two paragraphs): at the lowest temperatures Einstein's
  curve falls too fast (graphite at 100 K in the figure: the model far below the data, script numbers); a real
  crystal has a range of vibration frequencies down to very slow ones, which still take up energy when the
  fast ones are frozen out, and their sum gives the *T*³ law that 4.4 used to start its entropies (cite
  `eq-ch04-thl-debye`). No Debye model, no Debye temperature. Close on the section's own consequence: atoms
  and solids, like light, hold energy only in fixed amounts.

Box count: A look back, Common misconception, Worked example, plus two Math notes (optionally one Quick
example, for instance the D-line photon energies; no In practice box is needed, and atomic emission and
absorption spectrometry in analysis is 18.4's application, so do not use it here). Keep boxes of a type apart
(the misconception and the Worked example are in different subsections).

**History.** The A look back box (Fraunhofer, Kirchhoff and Bunsen) and one clause each for Balmer (1885)
and Einstein (1907), all from the registry. **The section's one historical image is Fraunhofer's plate**
(decision 2, §1).

Figures (three, plus the table):

1. **Fraunhofer's plate** (`fig-ch13-dis-fraunhofer`, `\figphoto`): the 1817 drawing of the solar spectrum
   with the D line. Caption finding first ("Fraunhofer drew the dark lines of sunlight in 1817, with D marked
   as …"); alt text; long description of what the image shows (the band, the dark lines, the letters as they
   appear on the plate, described from the image itself). Record in `SB/registry/images.json`.
2. **Each line is a jump between two levels** (`fig-ch13-dis-levels`): a level ladder computed from the fit
   (levels for *n* = 2 to 9 and the limit, at energies from the fitted terms, with your stated zero) and
   downward arrows from each upper level to *n* = 2, labeled with the measured wavelength in nm; or the measured
   lines as a spectrum strip beneath the ladder. TikZ or matplotlib; every position from the script. Message:
   every line ends on the same level, and the levels crowd toward a limit. Long description with the
   wavelengths in words.
3. **Light, stiff solids fall far below 3*R*** (`fig-ch13-dis-solids`): *C*<sub>*p*,m</sub>/3*R* against *T* (100–2000 K,
   linear or logarithmic temperature axis, said so) for graphite, copper and lead as measured points (JANAF), and
   Einstein curves for copper and graphite with the fitted *Θ*<sub>E</sub> (computed lines), a dotted line at 1.
   Message: the heavier and softer the solid, the lower the temperature at which it reaches the classical
   value, as Einstein's model describes. Three series in the brand palette with fixed markers and dash patterns.

Table 1 (`tab-ch13-dis-balmer`): the seven lines, measured (in air) against the fitted formula. Each figure and
table with caption (finding first; "measured" and "computed" said), alt text and long description through
`\val`, and CSV for the data plots (Figures 2 and 3).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where
it really helps), for example: the wavelength the fitted formula predicts for *n* = 10 and how close it lies to
the limit (Math skill: a difference of two terms); the photon energies of the two sodium D lines in eV from
the vacuum wavenumbers, and their difference in cm⁻¹ and in eV; the energy difference between the levels of Hα,
in eV and in kJ mol⁻¹ (cite 0.1), compared with *RT* at 298 K; the Einstein heat capacity of copper at 200 K and
at 500 K with the fitted *Θ*<sub>E</sub>, against JANAF; the ratio *hν*/*k*<sub>B</sub>*T* at which an Einstein solid
reaches half of 3*R* (numerical; Math skill: solving an equation by bisection, citing 1.4); why lead's heat
capacity exceeds 3*R* at 298 K while copper's does not (one or two sentences, with the numbers); the vibration
frequency and wavenumber of graphite's fitted *Θ*<sub>E</sub>, and where it lies in the spectrum (cite 13.1).
Challenges 1–3, for example: derive Einstein's *C*<sub>*V*,m</sub> by differentiating 3*N*<sub>A</sub> times Planck's mean
energy with respect to *T* (Math skill: the chain rule and the quotient rule), and show both limits; fit the
Balmer form yourself to three of the lines and predict a fourth; show that if line wavenumbers are differences
of terms, the difference between the wavenumbers of two Balmer lines (from *n* = 4 and from *n* = 3) is the
wavenumber of a jump from level 4 to level 3 that the Balmer series does not contain, and compute that
predicted line's wavelength and the region of the spectrum it falls in (cite 13.1; call it a prediction, since
no measured value is stored). Each with a full
worked solution whose numbers come from the compute script. Vary contexts (astronomy, the laboratory,
materials). Avoid photoelectric and blackbody calculations (13.2), atomic structure (Chapters 17–18) and
analytical spectrometry (18.4).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** If light carries energy in packets, what shows that matter itself, atoms and solids, holds
  energy only in fixed amounts?
- **Answer:** Atoms emit and absorb only sharp wavelengths, and hydrogen's line wavenumbers are differences
  of terms, 1/2² − 1/*n*², so each line is a jump between two fixed energy levels, *hν* = Δ*E*; and the heat
  capacity of a solid falls below the classical 3*R* because its vibrations take energy only in steps *hν*,
  which thermal motion rarely supplies when *hν* ≫ *k*<sub>B</sub>*T* (Einstein), with the Debye *T*³ law of 4.4
  taking over at the lowest temperatures.
- **Steps (one per subsection):** (1) light at only certain wavelengths: emission and absorption, with the
  A look back on Fraunhofer and Kirchhoff and Bunsen; (2) hydrogen's lines follow one formula; (3) each line
  is a jump between two levels; (4) solids that hold less heat than they should; (5) vibrations that take
  energy in steps: Einstein's model, and the Debye link.
- **Entry: a striking number.** Seven measured lines of hydrogen, spread from the red to the violet, fit a
  formula with a single adjustable constant to within a few picometers, a few parts in a hundred thousand
  (script); no smooth classical glow does anything of the kind. State the number in the first paragraph and
  turn it into the question of why atoms emit at only certain wavelengths. The other sections of the chapter
  open differently (13.1 with an everyday observation, 13.2 with a puzzle, 13.4 with a historical episode). By
  the end of the first printed page the reader should know that the section reads two kinds of evidence,
  sharp lines and cold solids, as fixed energy levels.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.1** `sec-ch00-units`: *E* = *hc*/*λ*, Eq. 0.1 `eq-ch00-uni-photon`, the eV and its value per mole,
  Figure 0.1 `fig-ch00-uni-energies` (energies against *RT*), Example 0.1 `ex-ch00-uni-photon`. Cite for
  converting a photon energy to eV and kJ mol⁻¹; do not repeat its violet and red photons.
- **1.2** `sec-ch01-speeds`: ½*m*⟨*v*²⟩ = 3/2 *k*<sub>B</sub>*T* (Eq. 1.11 `eq-ch01-spd-ke`), the root of the classical
  share per direction of motion.
- **2.3** `sec-ch02-heatcap`: heat capacity (term), *C*<sub>*V*</sub> as a slope (Eq. 2.7), rotation adds *R*,
  Figure 2.7 `fig-ch02-cap-gases` and the sentence "molecular vibrations, which take up energy only once the
  temperature is high enough"; the bending vibration of CO<sub>2</sub> "needs much less energy" than the N<sub>2</sub>
  stretch. Cite 2.3 in a clause: you give the reason it stated without explanation.
- **4.4** `sec-ch04-thirdlaw`: the Debye *T*³ law (term; Eq. 4.20 `eq-ch04-thl-debye`), "Its explanation needs
  quantum mechanics, but the calculation needs only its form" (you deliver that explanation in outline),
  Example 4.4 `ex-ch04-thl-heptane` (heptane's entropy from its low-temperature heat capacity: do not reuse),
  Table 4.2 `tab-ch04-thl-entropies` (diamond against graphite), the paragraphs on stiff, light solids (diamond)
  against soft, heavy ones (sodium, potassium; aluminum and copper), "Loosely bound atoms vibrate slowly … heavy
  atoms vibrate more slowly still." Cite 4.4 for the ordering and for the *T*³ law.
- **4.2** `sec-ch04-entropy`: copper's heat capacity at 298 K in a Practice item (not an example to avoid, but do
  not repeat that calculation).
- **11.1** `sec-ch11-collisions`: the Math note on the Boltzmann factor exp(−*E*<sub>min</sub>/*RT*) (each additional
  *RT* divides by e). Cite in Math note 2.
- **Worked examples and data sets already used:** 0.1's photons; 4.4's heptane; 4.2's copper Practice item; the
  JANAF tables of graphite and lead, the Balmer lines, the sodium D lines and the Fraunhofer history are unused.
- **Terms already defined** (do not `\term` again): heat capacity, molar heat capacity (2.3), Debye *T*³ law,
  perfect crystal, absolute entropy (4.4); photon and equipartition of energy (13.2, parallel).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
