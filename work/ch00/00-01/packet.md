# Section packet: 0.1 Units, constants and the size of things

Chapter 0 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 (Part I) are merged in draft and Chapter 10 is being written; you work
only in your sandbox `sandboxes/s01/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 0.2 and 0.3 are written at the same time in `sandboxes/s02/` and `s03/`; the
orchestrator merges all three into `book/` afterward. In SB, `src/ch00.tex` inputs all three sections,
the other two as heading-only placeholders; Chapters 1–9 are real. Your prompt carries the common block
`work/prompts/writer_common_v4.md` if it exists when you start, otherwise `writer_common_v3.md`; where
this packet and the rule files differ, the rule files win.

## 1. Assignment

- **Section:** 0.1 *Units, constants and the size of things*, Chapter 0 *Foundations*, the first of
  three, and the first section of the book.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting practice items and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 550 words on powers of ten and SI prefixes with the table and a Quick example; 550 on the
  2019 SI and its history; 300 on converting units, with a 250-word In practice box; 350 on units in
  equations, tables and graphs, with a 250-word Common misconception; 200 on checking units; 300 on
  energy scales against *RT* with the figure; 400 on the Worked example.
- **Outline row, verbatim** (`outline/part0_foundations.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 0.1 | Units, constants and the size of things | 4 | Powers of ten taught through SI prefixes, with real scales: pm for bond lengths, nm for the wavelength of light, fs for laser pulses, MJ for the energy of a meal; the 2019 SI with a bit of history: seven fixed constants, the meter through *c*, the kilogram through *h* (the Paris cylinder retired), the mole as exactly 6.02214076 × 10<sup>23</sup> entities, no longer tied to 12 g of carbon-12; units in equations, tables and graphs, in plain words (a heading or axis label such as *p*/bar; logarithms only of pure numbers; do not use the term "quantity calculus"); checking the units of a result; energy scales compared with *RT* | Powers of ten and scientific notation; converting units by multiplying by one; checking the units of an equation |

  The title is the editor-in-chief's own (outline Title check). Keep subsection headings clear of
  commercial wording: avoid "Quantities and units" (Atkins, Resource section 2), "Units",
  "Physical quantities", "SI units" alone and "Dimensional analysis" as headings. Plain descriptive
  headings work, for example "Powers of ten and the SI prefixes", "Seven constants define the SI",
  "Units in tables and graphs", "Energy on the scale of *RT*".
- **Chapter idea** (the opener stub `SB/src/ch00_opener.tex`, written by the orchestrator; do not edit
  it): "A spoonful of oil spread on a pond, two measured numbers and one assumption give the size of a
  molecule. Physical chemistry runs on reasoning of this kind: units that check every result, a small
  set of mathematical tools, and estimates that tell us what size of answer to expect." Its "Before you
  start" reads "Students comfortable with units, logarithms, derivatives and integrals can skim this
  chapter and come back when a Math note sends them." This section supplies the first of the three:
  units that check every result, and a sense of scale, from a picometer bond to the megajoules of a
  meal, measured against the thermal energy *RT*.
- **What "refresher" means here.** Chapter 0 is the place later Math notes send students to when a
  technique needs more than four sentences (`spec/formatting.md` §5a). For this section that means:
  powers of ten and scientific notation, converting units, the rule that the argument of a logarithm
  or an exponential is a pure number, units in table headings and axis labels, and checking the units
  of a result. Part I already relies on these (Section 1.1 converts liter-bar to joules and checks the
  units of *n* = *pV*/*RT*; Section 1.2 and Section 2.4 say that an exponent must be a pure number;
  every table and plot uses headings such as *T*/K and ln(*p*\*/*p*°)); a student sent back here
  must find each of them stated plainly, with a physical case. Teach these in the running text, under
  headings a student can find; Chapter 0 teaches its techniques in the prose, so a `mathnote` is
  needed only for a side technique the section uses but does not teach (probably none here).
- **No bare math examples.** Every example, Quick example, Worked example and practice item is a
  physical chemistry, physics or science situation (outline, "Throughout the chapter").

## 2. Neighbors

**Who owns what in Chapter 0.** All three sections are written at the same time. In SB, Sections 0.2
and 0.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch00-calculus}` and `Section~\ref{sec-ch00-estimates}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| **Powers of ten and scientific notation (multiplying and dividing powers of ten by adding and subtracting exponents, written for base 10 only); the SI base units and the SI prefixes with real scales (pm, nm, fs, MJ); the 2019 SI: the seven defining constants, the meter through *c*, the kilogram through *h*, the retired prototype, the mole through *N*<sub>A</sub>; converting units by multiplying by one; units in equations, table headings and axis labels (*p*/bar, *T*/K, 1000 K/*T*, ln(*p*/*p*°)); logarithms and exponentials only of pure numbers (the misconception); checking the units of an equation and of a result; energy scales against *RT* (bonds, hydrogen bonds, photons of visible light, a combustion, a meal)** | **0.1** |
| The rules for exponents and logarithms in general (e<sup>*a*</sup>e<sup>*b*</sup>, ln *xy*, ln *x*<sup>*n*</sup>), ln against log<sub>10</sub> and the factor 2.303; derivatives, integrals, partial derivatives (a first look), straight-line plots | 0.2 |
| Why approximations are deliberate; order-of-magnitude estimates (Franklin's oil film and others, Fermi problems); linear approximations and the Taylor series | 0.3 |

So in this section: state that a logarithm or an exponential needs a pure number and show it with
numbers, but do not teach the logarithm rules (0.2 owns them; show the misconception numerically, as in
§10, so that no rule is needed). Do not teach estimation as a method (0.3), although a size comparison
is fine. Do not use the acre, the teaspoon, the cup, the ton of TNT or the mass of the atmosphere:
those conversions are 0.3's examples.

**Chapter 0's shared examples, so that no calculation is done twice.** Yours: the SI prefixes and their
scales (the C–C bond of ethane in pm, the visible range in nm, molecular vibrations and the distance light
travels in 100 fs, the energy of a banana and of a cheeseburger, the reference daily intake); the seven
defining constants and their history; *RT* at 298.15 K against the hydrogen bond of the water dimer,
the H–H bond and the mean O–H bond of water, photons of red and violet light, and the combustion of
methane; kcal to kJ and eV to kJ mol⁻¹. 0.2 uses iodine-131, ibuprofen, blood pH, the isochore of
nitrogen and a gas whose volume doubles; 0.3 uses Franklin's oil film, Rayleigh and Pockels, the
Trinity test, a breath of air and the atmosphere, a glass of water, pressure against altitude and a
pendulum. If 0.2 or 0.3 prints *RT* at 298.15 K, it computes it from the same registry keys, so the same
value prints everywhere.

**Overlap with Chapters 1–9 to avoid.** These chapters come after Chapter 0 in the book but are already
written. A reference from Chapter 0 to them is a forward pointer: prefer none in this section (§6 of
`spec/voice_textbook.md` allows at most one; the outline's single planned pointer belongs to 0.2). Do not
re-teach what they own and do not repeat their examples:

- 1.1 (`sec-ch01-ideal`) gives the pascal, the bar (exactly 10⁵ Pa), the standard atmosphere and
  von Guericke's Magdeburg hemispheres; *R* = *k*<sub>B</sub>*N*<sub>A</sub>, exact because both
  constants are fixed; the liter-bar as 100 J and *R* in L bar K⁻¹ mol⁻¹; the Celsius temperature
  *θ* (`\term`ed there). So: no pressure-unit conversions (bar, atm, Torr) as your examples, no
  liter-bar, no Celsius. You may say in one clause that *R* is the product of two defining constants,
  without `\term`ing the gas constant.
- 1.2 (`sec-ch01-speeds`) checks the units of the rms speed (3*RT*/*M*)<sup>1/2</sup> and of
  *Mv*²/2*RT*; do not use these for your units check.
- 6.1 (`sec-ch06-diagrams`) has a Math note on reading a logarithmic axis (decades, half a decade);
  your figure has a logarithmic axis: say in one sentence that each labeled tick is ten times the one
  below it, no more.
- 4.1–4.4, 8.1, 8.3 compare energies with *RT* in passing (for example 8.1: a change of *RT* in
  Δ<sub>r</sub>*G*° multiplies *K* by e). Your comparison is the general one, with physical energies,
  not equilibria.

**Chapter 10** (Part II, being written in parallel; do not cite it): it uses molecule units for rate
constants (cm³ molecule⁻¹ s⁻¹) and converts with *N*<sub>A</sub>. Nothing for you to deliver, but your
"per molecule against per mole" sentence (*k*<sub>B</sub> against *R*, *e* against *F* is Chapter 9's)
should make that conversion obvious.

**Key ideas you build on:** none; this is the first section of the book. Students arrive from general
chemistry (§3).

**After this section (forward links).** At most one, and prefer none (`spec/voice_textbook.md` §6 item
4; the editor-in-chief asked for very sparing forward pointers). If you keep one, it goes to Section 0.2
or 0.3 and must be something those sections deliver as their owner rows above describe (for example,
"Section 0.2 gives the rules for logarithms"). Nothing beyond Chapter 0.

## 3. Prerequisites the reader brings

General chemistry: the SI base units, scientific notation in a calculator, the mole and molar mass,
*pV* = *nRT*, bond enthalpies from a table, the energy of a photon *E* = *hν* = *hc*/*λ*, the food
Calorie. Introductory physics: energy and power, the joule and the watt. No calculus is needed in this
section. The reader is a second- or third-year chemistry major (`spec/style_guide.md` §1); many have not
used units carefully since their first year, so do not assume the habit.

## 4. Notation (`spec/notation.md`)

**Listed:** *c* the speed of light (§2; a concentration is always *c*<sub>B</sub> with a label),
*h* (§2), *e* the elementary charge (italic; Euler's number is upright e), *k*<sub>B</sub> (always with
the subscript), *N*<sub>A</sub>, *R*, *p*, *V*, *T*, *n* (§3), *p*° = 1 bar (§1), *λ* and *ν* for
wavelength and frequency (§5), *E* for an energy (§5), molar quantities with subscript m (§1): the energy
of a mole of photons is *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ*.

**Not in notation.md; use these forms and mention them in your note** (the chapter reader collects one
batch for Chapter 0):

- **The SI symbols of the two defining constants the book has no symbol for:** the cesium frequency
  Δ*ν*<sub>Cs</sub> (`\Delta\nu_\mathrm{Cs}`) and the luminous efficacy *K*<sub>cd</sub>
  (`K_\mathrm{cd}`), as the SI Brochure writes them, each used only in the table or sentence that lists
  the seven constants. **The SI Brochure writes the Boltzmann constant as *k*; the book always writes
  *k*<sub>B</sub>**, also in that list.
- **Molar mass *M*** (italic), as Section 1.2 writes it; mass *m*.
- **Units** upright, with a space before them; units with exponents in math mode
  (`$\mathrm{kJ\,mol^{-1}}$`) or `\SI` (`spec/formatting.md` §7). Bond lengths in pm; the ångström is
  not used (the registry stores the CCCBDB lengths in Å: convert in the script). The electronvolt (eV)
  and the kilocalorie (kcal) are named where used and converted.

**Collisions:**

- ***ν*** bare is a frequency here; the stoichiometric number *ν*<sub>B</sub> always carries a label.
- ***e*** italic is the elementary charge, upright e is Euler's number; this section needs only the
  first.
- ***c*** bare is the speed of light only.
- ***h*** is the Planck constant here; Section 0.3 uses *h* for an altitude, which is allowed because
  the two never meet in one section. Do not write an altitude or a height in this section.
- ***E*** is an energy here; in Chapter 9 it is a cell potential (different sections).
- ***K*<sub>cd</sub> against K the kelvin:** the kelvin is upright inside `\SI`; in alt text and long
  descriptions write "kelvin" and "luminous efficacy" in words.
- **° only for standard states** (*p*°); temperatures in kelvin. Write 298.15 K only where the exact
  standard temperature is meant (`spec/formatting.md` §7).
- **Numbers of 10,000 or more** carry thousands commas in prose (`spec/formatting.md` §7):
  299,792,458 m s⁻¹. **Never pass a comma-grouped string to `\SI` or `\num`**, because siunitx reads a
  comma as a decimal marker: pass plain digits to `\SI` (the book's `\sisetup` groups them with commas
  itself), or print a comma-grouped `\val` outside `\SI`, as Section 1.1 does (`\val{s11-bar-pa}~Pa`).

**Terms** (`\term` once each, in the book's first section, so they are the index entries):
scientific notation, SI prefix, defining constant (or "defining constants of the SI"), mole,
Avogadro constant, perhaps conversion factor. Do not `\term` gas constant or Celsius temperature
(Section 1.1), or any calculus term (0.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent filled Chapter 0's values on 2026-11-13; they are merged into `book/registry/data.json`
and copied into SB. The keys for each section are listed in `work/ch00/registry_values.md`, and the
registry agent's numbers check is `work/ch00/flags_registry.json` (0 errors, 5 should-fix). Read **both
in full**: a finding there may concern every section. Findings that touch this section:

- **Bond lengths (flag status line):** CCCBDB was down during the check. Ethane's C–C (1.536 Å) and C–H
  (1.091 Å) were confirmed on an archived CCCBDB page; H₂ (0.741 Å), water's O–H (0.958 Å) and angle, and
  benzene's C–C (1.397 Å) were not checked against the source. Prefer ethane for "pm for bond lengths";
  if you use another, say in your note that it is unverified.
- **US English in the registry's own text (N5–N7):** "metre", "travelled" and "artefact" stand in some
  `conditions` and `statement` fields. Do not copy them; quoted BIPM wording (`exact_wording`) keeps its
  spelling only inside quotation marks, and you need not quote it at all.

Available for this section (all checked by the numbers checker except where noted):

- **Defining constants:** `constants.Delta_nu_Cs`, `constants.c`, `constants.h`, `constants.e`,
  `constants.k_B`, `constants.N_A`, `constants.K_cd` (all exact). There is no `constants.R`: compute
  *R* = *k*<sub>B</sub>*N*<sub>A</sub> in the script, as the rest of the book does.
- **Prefixes:** `standards.si_prefixes` (all 24, deca to quetta and deci to quecto, with name, symbol
  and exponent).
- **History:** `history.si-2019-defining-constants` (the 26th CGPM, 2018, fixed seven constants; in force
  May 20, 2019), `history.kilogram-prototype-1889` (the platinum–iridium prototype sanctioned in 1889,
  abrogated 2018, still kept at the BIPM near Paris), `history.kilogram-prototype-drift` (national copies
  diverged from it by a median of about 25 µg, verification of 1989–1991),
  `history.kilogram-h-continuity-2019` (the new kilogram equaled the prototype within a relative standard
  uncertainty of 10⁻⁸), `history.mole-1971-definition` (the mole as the entities in 0.012 kg of
  carbon-12, 1971–2019; *M*(¹²C) is still 0.012 kg mol⁻¹ within 4.5 × 10⁻¹⁰),
  `history.meter-1983-definition` (the meter through light since 1983; prototype bar 1889; krypton-86
  1960).
- **Scales:** `species.C2H6.bond_length_CC_cccbdb`, `bond_length_CH_cccbdb` (verified);
  `species.H2.bond_length_HH_cccbdb`, `species.H2O.bond_length_OH_cccbdb`,
  `species.C6H6.bond_length_CC_cccbdb` (not source-checked); `materials.visible_light.wavelength_range_nasa`
  (380–700 nm, "typically"); `materials.femtochemistry.*` (Zewail's flashes "some tens of femtoseconds",
  a statement with no single number; a molecular vibration "typically 10-100 fs"; ICN → I + CN in 200 fs;
  light travels "0.03 mm in 100 fs");
  `materials.food_energy.*` (banana 371 kJ per 100 g, medium banana 118 g; cheeseburger 296 kcal per
  100 g, 165 g; reference daily intake 2000 kcal per day); `standards.cal_th` (1 kcal = 4.184 kJ).
- **Energies:** `materials.water_dimer.dissociation_energy_D0` (13.2 kJ mol⁻¹, from an abstract);
  `species.H.dHf_298_g`, `species.O.dHf_298_g`, `species.H2O.dHf_298_g` (bond enthalpies from atomization:
  *D*(H–H) = 2Δ<sub>f</sub>*H*°(H, g); mean O–H of water = [2Δ<sub>f</sub>*H*°(H) + Δ<sub>f</sub>*H*°(O) −
  Δ<sub>f</sub>*H*°(H₂O, g)]/2); `species.CH4.dHc_298_g_measured` (−890.7 kJ mol⁻¹).

Orders of magnitude for planning (from the registry note, not numbers to type): *RT* at 298.15 K is
about 2.48 kJ mol⁻¹; the water-dimer hydrogen bond is about 5 *RT*, a mole of red or violet photons about
70 or 130 *RT*, the H–H and mean O–H bond enthalpies about 176 and 187 *RT*, the combustion of methane
about 360 *RT*; one medium banana about 440 kJ, one cheeseburger about 2.0 MJ, the reference day about
8.4 MJ, a mean power near 97 W.

Every number, including years, temperatures, alt text and solutions, reaches the text through
`\val{s01-…}` from `compute/ch00/ch00_01.py`. Round with the shared `sig()` in `SB/compute/registry.py`;
printed results follow from printed inputs. **Exact defining constants are printed with all their
digits** (write the registry value as a string; do not round an exact constant with `sig()`), and
*N*<sub>A</sub> goes into math mode as two keys, mantissa and exponent, because `sig()` returns plain
decimals. A conversion that is exact by definition (1 kcal = 4.184 kJ, 1 eV = *e* × 1 V) stays exact;
say so where it matters. Bond enthalpies from Δ<sub>f</sub>*H*° are printed to 0.1 kJ mol⁻¹ or as
the inputs justify. A needed value not in the registry is proposed with its source in your note and added
by you with a full source entry, never typed into the text.

## 6. Math to explain at first use

The outline's Math-notes column lists what this section **teaches**, in the running text:

1. **Powers of ten and scientific notation.** A number as a mantissa between 1 and 10 times a power of
   ten; multiplying multiplies the mantissas and adds the exponents, dividing subtracts them
   (10<sup>*a*</sup> × 10<sup>*b*</sup> = 10<sup>*a*+*b*</sup>, 10⁰ = 1, 10<sup>−*a*</sup> =
   1/10<sup>*a*</sup>); each SI prefix is a named power of ten, and a prefix attached to a unit raised to
   a power is raised with it (1 nm³ = 10⁻²⁷ m³; 1 cm³ = 1 mL). State base-10 rules here only; the
   general rules for exponents and logarithms are 0.2's. Taught through the prefixes table and real
   scales, never as bare arithmetic.
2. **Converting units by multiplying by one.** A ratio of equal quantities, such as
   4.184 kJ/(1 kcal) or (10⁻¹² m)/(1 pm), equals one, so multiplying by it changes the unit and not the
   quantity; units cancel like algebraic symbols, and the arrangement that cancels the unwanted unit is
   the right one. Show it on a meal (kcal to MJ), on a photon (J per photon to kJ mol⁻¹, multiplying by
   *N*<sub>A</sub>), and on eV to kJ mol⁻¹ if you use eV.
3. **Checking the units of an equation and of a result.** Both sides of an equation carry the same units;
   terms that are added carry the same units; the argument of ln, log<sub>10</sub>, exp or a power with a
   non-integer exponent is a pure number. Show it on *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* (J s ×
   m s⁻¹ × mol⁻¹ / m = J mol⁻¹), and on the ratio *E*/*RT*, which is a pure number only when kJ is
   converted to J (a real slip, a factor of 1000; it is a good place for "Notice that").
4. **Units in table headings and axis labels, in plain words** (no "quantity calculus", the outline is
   explicit, although `spec/formatting.md` §1 and §7 use that term internally): a heading *p*/bar means
   that the entries are the pressure divided by one bar, so they are pure numbers, and a heading
   1000 K/*T* means the entries are 1000 K divided by the temperature; the book's figure labels read
   "Temperature, *T*/K" and "Vapor pressure, ln(*p*\*/*p*°)" (Sections 6.3 and 8.2), so explain
   exactly these forms. A logarithm is taken of a ratio such as *p*/*p*° (the misconception).

These four are the section's subject, so they are not Math notes; there should be no `mathnote` box in
this section unless you use a side technique you do not teach. A step explained once is not explained
again (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_01.tex` (units in the running text; a conversion with `\val` inside and outside `\SI`;
a `\figphoto` historical image with alt text and long description), `book/src/ch04_04.tex` (a table of
tabulated values with a marked header, `tab-ch04-thl-entropies`), `book/src/ch06_01.tex` (a figure with a
logarithmic axis and its Math note), `book/src/ch05_04.tex` (a Common misconception answered with a
number, an In practice box), their `_practice.tex` and `_solutions.tex`, and `book/compute/ch05/ch05_01.py`
(a compute script). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not
from Chapters 1–9. The voice file's §5 sample includes an egg on Everest; do not borrow it or its
setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch00_01.tex` | replace the placeholder; starts `\section{Units, constants and the size of things}\label{sec-ch00-units}` (numbers as 0.1) |
| `SB/src/ch00_01_practice.tex` | replace the placeholder; Practice items, then Challenges, for this section |
| `SB/src/ch00_01_solutions.tex` | replace the placeholder; `\solution{…}{…}` entries |
| `SB/compute/ch00/ch00_01.py` | every number; writes `SB/compute/out/ch00_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch00_01_*`; TikZ sources in `SB/figures/src/`; a historical raster image in `SB/figures/thirdparty/` |
| `work/ch00/00-01/draft/writer_note.md` | your note |

**Practice items and Challenges.** The end-of-chapter sets were renamed on 2026-11-12: "Practice" items
(printed P0.1, P0.2, …) and "Challenges" (C0.1, …). A conversion of macros and label prefixes is being
made in the book now; its record is `work/practice_challenges_conversion.md`. **Use the macros and label
prefixes that record names.** In `book/` on 2026-11-13 the converted chapters use `\practicegroup{sec-…}`
at the top of the file, `\practiceitem{prc-ch01-ide-…}{…}` for a Practice item,
`\challengeitem{chl-ch01-ide-…}{…}` for a Challenge, and `\solution{label}{…}` in the solutions file; if
the record says the same, your labels are `prc-ch00-uni-…` and `chl-ch00-uni-…`. If the record is
missing when you start, use these book forms and say so in your note. Cross-reference an item with
`\ref{…}` (prints P0.n or C0.n; it works in both editions). If SB's `src/ch00.tex` or
`src/solutions.tex` does not yet input the Chapter 0 practice and solutions files (the scaffolding was
still in progress on 2026-11-13), do not edit them: report it in your note and to the orchestrator.

Labels, hyphens only, free part starting with `uni-`: `eq-ch00-uni-…`, `fig-ch00-uni-…`,
`tab-ch00-uni-…`, `ex-ch00-uni-…`, and the Practice and Challenge prefixes above. `\val` keys start with
`s01-` (not `s11-`, which is Section 1.1's). Do not edit the chapter file `SB/src/ch00.tex`, the opener,
the placeholders for 0.2 and 0.3, Chapters 1–9, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are those the style files define: `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and
`mathnote`. No interactive elements: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s01/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch0\.S1|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the practice
and solution pages, the index), unless `work/practice_challenges_conversion.md` gives other HTML file
names for Chapter 0 (the scaffolding pass is settling them; look in `SB/html/` for the names actually
built). Read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves
ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s01/book_print.pdf --pages a-b` from ROOT on your section's
printed pages and fix any column that ends more than 10 percent above the bottom (move a float, shorten a
box). Run `python -X utf8 -I tools/prose_stats.py sandboxes/s01/src/ch00_01.tex` from ROOT and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run
Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.

Check that the chapter numbers print as 0 (Eq. 0.1, Figure 0.1, Table 0.1, Example 0.1, P0.1) in both
editions; if they do not, report it rather than patching the style files. The list of seven constants with
their values is wide: set it as a table (three columns at most: constant, symbol, exact value) rather than
a display, and check the 320 px reflow; the prefixes table likewise (prefix and symbol, power of ten, an
example). Both need a marked header row; check that numeric cells right-align in HTML. Check that MathML
reads *N*<sub>A</sub> = 6.02214076 × 10²³ mol⁻¹, Δ*ν*<sub>Cs</sub>, *k*<sub>B</sub> and the units with
negative exponents sensibly, and that a heading such as *p*/bar is read as "p over bar" or similar, not
dropped. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and practice items

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Powers of ten and the SI prefixes, as text with the table.** Lead with the size of things: a C–C
  bond in ethane (pm, from Å in the script), the visible range (nm), one molecular vibration and the
  distance light travels in 100 fs (fs; the registry gives 10–100 fs for a vibration and the light path,
  not a single pulse length: write "laser flashes of some tens of femtoseconds" in words, as the source
  does, or use the computed light path), the energy of a meal (MJ). Then scientific notation and the
  base-10 exponent rules (§6.1), then the table (`tab-ch00-uni-prefixes`, about 8–12 rows from
  `standards.si_prefixes`, from femto (or atto) to giga (or tera), each with a real example from the
  registry where one exists; caption states the point, for example that each step of three in the
  exponent has its own prefix). Name the 2022 prefixes ronna and quetta at most in one clause.
- a **Quick example** (`\begin{quick}`, 3–5 lines): one prefix conversion of a real scale, for example
  the C–C bond length of ethane in pm and in m in scientific notation, or how many C–C bond lengths fit in
  one wavelength of green light (the 555 nm reference radiation of *K*<sub>cd</sub>, computed from
  *c*/540 THz, is a pleasing choice).
- **The 2019 SI, as text with a bit of history.** The SI now rests on seven constants whose values are
  fixed exactly (the table of seven, from the registry; `\term` defining constant); every unit follows
  from them. The meter through *c* (since 1983, carried into 2019; **the meter did not change in 2019**),
  the second through the cesium frequency, the kilogram through *h* (the platinum–iridium prototype of
  1889, kept at the BIPM near Paris, retired; its national copies had drifted by a median of about 25 µg,
  and the new kilogram matched it to 10⁻⁸ at the switch), the mole as exactly
  6.02214076 × 10²³ entities (`\term` mole, `\term` Avogadro constant), no longer tied to 12 g of
  carbon-12, while *M*(¹²C) is still 12 g mol⁻¹ to within 4.5 × 10⁻¹⁰ (so nothing changes in a
  laboratory); one clause that *R* = *k*<sub>B</sub>*N*<sub>A</sub> is exact for the same reason (Section
  1.1 says so too; do not re-derive). Keep the history to about two paragraphs; every date and person
  from the registry's `history` entries. Notice that the outline's "12 g of carbon-12" is the
  1971 definition's 0.012 kg.
- **Converting units, as text with the In practice box.** Multiplying by one (§6.2), shown on energy:
  a photon's energy per molecule to per mole (×*N*<sub>A</sub>; one sentence that *k*<sub>B</sub> and
  *R* are the same constant per molecule and per mole), and kcal to kJ.
- an **In practice** box (`\begin{practice}{…}`): the food label. US labels count energy in Calories,
  which are kilocalories; one medium banana and one cheeseburger in kJ and MJ, and the reference daily
  intake of 2000 kcal as megajoules per day and as a mean power in watts (from the script; "about the
  power of …" comparisons only if sourced). Numbers from the script; sources are in the registry.
- **Units in equations, tables and graphs, as text with the misconception.** §6.4: a heading is a
  quantity divided by a unit, so the entries are pure numbers; the axis label of a plot follows the
  book's form "Name, symbol/unit". A logarithm or an exponential needs a pure number.
- a **Common misconception**, worded as the wrong idea: "Many students take the logarithm of a pressure
  or a concentration as it stands, as if ln *p* had a meaning of its own." The reply, with numbers from
  the script and no logarithm rules: the same pressure, 2 bar, gives ln(2) when written in bar and
  ln(200,000) when written in pascals, two different numbers for one physical state (about 0.69 against
  12.2), so ln *p* depends on an arbitrary choice; ln(*p*/*p*°) does not, because the ratio is the same in
  every unit. The book therefore writes ln(*p*/*p*°), ln(*p*\*/*p*°) and log<sub>10</sub>(*a*) of pure
  numbers. Do not cite Chapters 5–8 for these forms (forward pointers). Place it right after the table
  and graph paragraph, never next to the Quick example.
- **Checking units, and energy on the scale of *RT*, as text with the figure.** §6.3 on an equation:
  *RT* at 298.15 K in kJ mol⁻¹ (from *k*<sub>B</sub>*N*<sub>A</sub>), and the ratio *E*/*RT*, a pure
  number only after kJ is turned into J. Then the comparison (the figure): the water-dimer hydrogen bond
  is a few *RT*, a mole of visible photons around a hundred, covalent bonds nearly two hundred, a
  combustion several hundred. The meaning in one or two sentences: thermal motion at room temperature
  breaks hydrogen bonds but leaves covalent bonds intact (hedge any statement about rates, which are
  Chapter 10's).
- a **Worked example**: can one photon of visible light break the bond in a hydrogen molecule? Method:
  *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* at the violet end of the visible range (registry), with the
  units checked step by step; compare with *D*(H–H) from 2Δ<sub>f</sub>*H*°(H, g); then the longest
  wavelength whose photons carry that energy (in the ultraviolet). Say plainly that enough energy is a
  necessary condition only, since a molecule must also absorb the light (one clause, no spectroscopy).
  What the student would ask: why sunlight bleaches dyes but does not tear water apart, or similar; keep
  the claim to energy. Your turn: the same for the mean O–H bond of water, or *E*<sub>m</sub>/*RT* for
  red light; answer in brackets.

Box count: Quick example, In practice, Common misconception, Worked example; four, no two of a type
adjacent.

**History.** The section tells the history of the kilogram and the mole in text. A historical image is
optional and only one: a photograph of a national copy of the kilogram prototype (for example NIST's
K20, if its file page shows public domain or CC BY; BIPM photographs are usually not free). Follow
`spec/figures_and_accessibility.md` §1a (license read on the file page, no watermark, `registry/images.json`
entry, `\figphoto`, alt text and long description); if you cannot verify the license, propose the image
in your note instead. Never a bare portrait.

Figures (one, or two at most): (1) energies per mole on a logarithmic axis with *RT* at 298.15 K marked:
the water-dimer hydrogen bond, red and violet photons, the H–H and mean O–H bond enthalpies, the
combustion of methane. Message: thermal energy at room temperature is a few times smaller than a
hydrogen bond and about two hundred times smaller than a covalent bond. Points as markers with labels next
to them, a secondary scale or a note in multiples of *RT* if it reads well, brand colors
(`spec/figures_and_accessibility.md` §3), axis "Energy per mole, *E*/(kJ mol⁻¹)" in the book's form.
(2) Optional, if words allow: a powers-of-ten ladder of lengths (bond, wavelength, …) is tempting but
duplicates the table; prefer the table. Each figure with caption (finding first), alt text and long
description through `\val`, and CSV of the plotted data.

Practice items 4–8 (aim for the lower end; the chapter's page budget is tight, `work/os_queue.md`
item 7), practicing the section's math inside physical questions (a "(Math skill)" label only where it
really helps), for example: express a stated wavelength, a bond length and a vibration period in SI base
units with scientific notation; how many molecules in a stated mass (exact *N*<sub>A</sub>); convert a
meal or a day's intake between kcal, kJ and MJ, and a mean power in W; the energy of a mole of photons
of a stated wavelength in kJ mol⁻¹ and in multiples of *RT*; check the units of a stated equation and
find the one that is wrong (for example a term that adds a pressure to a pressure per mole); rewrite a
table heading or an axis label in the book's form and say what the entries mean; say which of several
expressions (ln *V*, ln(*V*/*V*<sub>i</sub>), exp(−*E*/*RT*) with *E* in kJ mol⁻¹ and *R* in J) are
meaningful as written. Challenges 1–3, for example: the drift of the kilogram copies (25 µg) as a relative
change in scientific notation, against the 10⁻⁸ continuity of 2019, and what each means for a balance that
reads to a stated number of digits (no new data needed); the fraction of a day's
food energy that a person spends as heat at a stated mean power, with every unit carried through.
Each with a full worked solution whose numbers come from the compute script. Vary contexts (the laboratory,
biology and nutrition, light and lasers, materials). Avoid pressure-unit conversions and the liter-bar
(1.1), rms speeds (1.2), and the acre, teaspoon, cup, TNT and atmosphere (0.3).

**Orchestrator note (2026-11-13):** the editor-in-chief raised Chapter 0 to 15 pages: the opener, summary and Practice and Challenges now have about 3 pages, as in other chapters; write 4–6 Practice items and 1–2 Challenges per section, not the low end this packet asked for. Formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol (formatting §7, 2026-11-13).
