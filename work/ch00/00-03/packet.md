# Section packet: 0.3 Estimates and approximations

Chapter 0 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 (Part I) are merged in draft and Chapter 10 is being written; you work
only in your sandbox `sandboxes/s03/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 0.1 and 0.2 are written at the same time in `sandboxes/s01/` and `s02/`; the
orchestrator merges all three into `book/` afterward. In SB, `src/ch00.tex` inputs all three sections,
the other two as heading-only placeholders; Chapters 1–9 are real. Your prompt carries the common block
`work/prompts/writer_common_v4.md` if it exists when you start, otherwise `writer_common_v3.md`; where
this packet and the rule files differ, the rule files win.

## 1. Assignment

- **Section:** 0.3 *Estimates and approximations*, Chapter 0 *Foundations*, the last of three.
- **Length:** the outline gives 3 pages (the editor-in-chief's decision, below the usual 4–6); word
  target 3 × 800 = 2,400 words ± 20 percent (1,920–2,880) including boxes, not counting practice items
  and solutions (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says
  why in the writer note. The budget is tight for the scope, so every paragraph has one job. A fair
  split: about 350 words on why approximations are deliberate, 200 on the Common misconception, 550 on
  the Worked example (Franklin's oil film, with Your turn), 250 on the A look back box (Rayleigh and
  Pockels), 200 on Fermi problems, 850 on linear approximations, the Taylor series and the 1 percent
  limit, with the figure.
- **Outline row, verbatim** (`outline/part0_foundations.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 0.3 | Estimates and approximations | 3 | Why approximations are deliberate in physical chemistry, and why knowing when they hold is part of the answer (the ideal gas, the steady state, dilute solutions); a Worked example that estimates a molecular size or count from almost no information, for example Franklin's oil film, thickness *d* ≈ *V*/*A* ≈ 1 nm from a teaspoon (a few mL) spread over half an acre (about 2,000 m<sup>2</sup>), the one assumption being a film one molecule thick; Franklin did not make that inference, and Rayleigh (1890) and Agnes Pockels (1891) later turned it into measurement; Fermi problems in two or three sentences (for example, named after Fermi's estimate at the Trinity test, 1945: paper scraps, about 10 kt against an official yield of about 20 kt); Your turn estimates, for example Caesar's last breath, the water molecules in a glass, the mean free path in air; linear approximations e<sup>*x*</sup> ≈ 1 + *x* and ln(1 + *x*) ≈ *x* with physical cases (pressure against altitude near the ground, a small-angle pendulum), a short note on the Taylor series behind them, and how large *x* can be before the error exceeds 1 percent | Order-of-magnitude estimates; linear approximations near a point; the Taylor series, a short note |

  **The named examples are candidates, not requirements** (editor-in-chief, 2026-11-12, recorded in the
  outline and `spec/CHANGELOG.md`). Pick the strongest set: estimates that make a student say "you can
  figure that out with almost no information?", rooted in chemistry where possible, every number verified
  in the registry. The structure, scope and page count stand. **Two of the outline's numbers do not
  survive the registry check** (§5): the film is about 2.5 nm with a 5 mL teaspoon, not 1 nm, and the
  official Trinity yield in the registry is 21 kt. **The mean free path is Section 1.2's** (it defines and
  computes it); leave it out here.
- The title is the editor-in-chief's own (not title-checked in draft 0.1, a new section). Keep subsection
  headings plain and clear of commercial wording: avoid "Order-of-magnitude estimates" alone and
  "Approximations" alone if a commercial contents page uses them; descriptive headings work, for example
  "Approximations made on purpose", "A molecule from a pond", "Straight lines near a point".
- **Chapter idea** (the opener stub `SB/src/ch00_opener.tex`, written by the orchestrator; do not edit
  it): "A spoonful of oil spread on a pond, two measured numbers and one assumption give the size of a
  molecule. Physical chemistry runs on reasoning of this kind: units that check every result, a small
  set of mathematical tools, and estimates that tell us what size of answer to expect." Its "Before you
  start" reads "Students comfortable with units, logarithms, derivatives and integrals can skim this
  chapter and come back when a Math note sends them." **This section delivers the opener's hook:** the
  spoonful, the pond, the assumption and the size of a molecule must all appear in your Worked example.
  Notice that Franklin's two numbers are his own guesses ("not more than a tea spoonful", "perhaps half
  an acre"), not measurements: write them as estimates, and say in your note that the opener's word
  "measured" needs the chapter editor's attention (do not edit the opener).
- **What "refresher" means here.** Chapter 0 is where later Math notes point when a technique needs more
  than four sentences (`spec/formatting.md` §5a). For this section: order-of-magnitude estimates, the
  linear approximation near a point (the tangent line), and the Taylor series. Part I already relies on
  them: Section 1.3's Math note introduces a series expansion with the geometric series, Section 7.3's
  Math note writes ln(1 − *x*) ≈ −*x* as a tangent line with a relative error of about *x*/2, and Section
  7.2 uses Stirling's approximation. A student sent back from those notes must find here the general rule
  they are cases of: *f*(*x*<sub>0</sub> + Δ*x*) ≈ *f*(*x*<sub>0</sub>) + *f*′(*x*<sub>0</sub>)Δ*x*, the
  next term, and how to judge the error. Teach in the running text; Chapter 0 teaches its techniques in
  the prose, so a `mathnote` box is needed only for a side technique you use but do not teach.
- **No bare math examples.** Each approximation is introduced on a physical quantity (outline,
  "Throughout the chapter"); the general form follows the physical case.

## 2. Neighbors

**Who owns what in Chapter 0.** All three sections are written at the same time. In SB, Sections 0.1
and 0.2 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch00-units}` and `Section~\ref{sec-ch00-calculus}`, never to their equations, figures
or boxes. Both come before you, so citing them is a backward reference, not a forward pointer.

| Topic | Owner |
| --- | --- |
| Powers of ten and scientific notation; SI prefixes; converting units by multiplying by one; logarithms only of pure numbers; checking units; energy scales against *RT* | 0.1 |
| Exponentials and logarithms and their rules; ln against log<sub>10</sub>; derivatives (slope, rules, the derivatives of e<sup>*ax*</sup> and ln *x*); integrals; partial derivatives; semi-log plots | 0.2 |
| **Why approximations are deliberate and when they hold (the ideal gas, the steady state, dilute solutions); order-of-magnitude estimates (Franklin's oil film as the Worked example; Rayleigh and Pockels; Fermi problems; Your turn estimates); linear approximations near a point, e<sup>*x*</sup> ≈ 1 + *x*, ln(1 + *x*) ≈ *x*, sin *θ* ≈ *θ*; the Taylor series, a short note; the size of *x* at which the error reaches 1 percent** | **0.3** |

So in this section: use scientific notation and unit conversions (acre and teaspoon to SI) without
re-teaching them, citing `Section~\ref{sec-ch00-units}` once if needed; use the derivatives of
e<sup>*x*</sup> and ln *x* in the Taylor series, citing `Section~\ref{sec-ch00-calculus}` in a clause. Do
not re-teach the logarithm rules.

**Chapter 0's shared examples, so that no calculation is done twice.** Yours: Franklin's pond, Rayleigh's
oil film, Pockels's trough, the Trinity test, a breath of air and the atmosphere, a glass of water, the
ideal-gas error of nitrogen at 1 bar, pressure against altitude near the ground, a pendulum. The acre,
teaspoon, cup, ton of TNT and the mass of the atmosphere are yours alone. 0.1 uses bond lengths, light,
femtoseconds, food energy, *RT* against bonds and photons; 0.2 uses iodine-131, ibuprofen, blood pH, the
chain rule on a warmed gas, a gas whose volume doubles, and the nitrogen isochore at 1 mol L⁻¹ for a
partial derivative. If you print *RT* at 298.15 K or another shared constant, compute it from the same
registry keys, so the same value prints everywhere.

**Overlap with Chapters 1–9 to avoid.** These chapters come after Chapter 0 in the book but are already
written. A reference from Chapter 0 to them is a forward pointer: prefer none in this section (at most
one, `spec/voice_textbook.md` §6 item 4). Mention the ideal gas, the steady state and dilute solutions in
plain general-chemistry words with their condition, without citing Chapters 1, 7 or 10. Their examples you
must not repeat:

- 1.2 (`sec-ch01-speeds`) defines and computes the mean free path (`\term`ed there): not here, not as a
  practice item.
- 1.3 (`sec-ch01-real`) has the geometric series as its Math note and the virial expansion; 1.1 the ideal
  gas law. One number for the ideal gas's error at ordinary conditions is yours (nitrogen at 1 bar,
  §5); do not discuss *Z* or virial coefficients.
- 6.3 (`sec-ch06-boundaries`) uses pressure at altitude (`materials.us_standard_atmosphere.pressure_at_altitude`)
  for boiling in the mountains, and 2.4 has a quick example at altitude. Your use is the linear
  approximation of the exponential near the ground; do not compute a boiling point.
- 7.3 (`sec-ch07-colligative`) owns ln(1 − *x*) ≈ −*x* for a mole fraction (dilute solutions); give the
  general rule and a different physical case.
- 7.2 (`sec-ch07-ideal`) owns Stirling's approximation: not here.
- 6.4 (`sec-ch06-surfaces`) owns surface tension: Pockels measured it, but say only what her trough did
  (§10), and do not define surface tension.

**Chapter 10** (Part II, being written in parallel; do not cite it) owns the steady-state approximation
and pseudo-first-order conditions. Your sentence on the steady state is one plain sentence with its
condition (an intermediate that is used up as fast as it forms stays at a small, nearly constant
concentration), no equation, no `\term`.

**Key ideas you build on:** none written yet in Chapter 0. Section 0.1 (parallel) will cover units and
scientific notation, Section 0.2 (parallel) exponentials, logarithms and derivatives.

**After this section (forward links).** Prefer none. If you keep one, it is the only one, to the next few
sections (Chapter 1), and only if the student can use it now; nothing beyond.

## 3. Prerequisites the reader brings

General chemistry: the mole and *N*<sub>A</sub>, molar mass, density, the ideal gas law, molar volumes.
Introductory physics: weight and pressure, a pendulum. Calculus: derivatives of e<sup>*x*</sup>, ln *x* and
sin *x* (Section 0.2 reviews the first two). From Sections 0.1 and 0.2 (parallel): scientific notation,
unit conversion, the rules for logarithms.

## 4. Notation (`spec/notation.md`)

**Listed:** *V*, *p*, *T*, *n*, *R*, *k*<sub>B</sub>, *N*<sub>A</sub> (§2–3); *p*° = 1 bar; *M* molar
mass and *m* mass as Section 1.2 writes them; ln, e upright.

**Not in notation.md; use these forms and mention them in your note** (the chapter reader collects one
batch for Chapter 0):

- ***d*** the thickness of a film (italic). The outline writes *d* ≈ *V*/*A*; see the area below.
- **The area of the film *A*<sub>s</sub>**, as Section 6.4 writes a surface area (`A_\mathrm{s}`), because
  bare *A* is the Helmholtz energy in Part I; or write "the area" in words.
- ***h*** the altitude above the ground (italic). In Section 0.1, *h* is the Planck constant; the two never
  meet in one section, which notation.md §8 allows. Do not write the Planck constant here.
- **The quantity *Mgh*/*RT*** as the small *x* of the altitude case, with *g* the acceleration of gravity
  (from `standards.g_n` or the USSA `g0_prime`); write the characteristic height *RT*/(*Mg*) out or in words
  ("about 8 km"), **not as *H*, which is the enthalpy.**
- ***θ*** for the angle of a pendulum, in radians. notation.md lists *θ* as the Celsius temperature
  (provisional); no Celsius temperature appears in this section, so the two never meet, but say so in your
  note. The period of the pendulum, if you write it, in words or as a symbol not used for temperature (not
  *T*, not *τ*, which is proposed for a reduced temperature).
- ***x*** the small dimensionless quantity of a linear approximation; ***f*(*x*), *f*′(*x*), *f*″(*x*)** in
  the Taylor series; Δ*x* for a step from *x*<sub>0</sub>.
- **≈** for "approximately equal", ~ or "about" for an order of magnitude in prose (decide one and keep it;
  ≪ for "much smaller than", as `spec/style_guide.md` §4 writes conditions).

**Collisions:**

- ***A*** bare is the Helmholtz energy elsewhere: the film area carries a subscript or is written in words.
- ***H*** is the enthalpy: never for a scale height.
- ***h*** is an altitude here only.
- ***g*** is the acceleration of gravity here; notation.md reserves *g* for degeneracy (Part V) and the
  *g*-factor (Part IV), different parts.
- ***T*** is the temperature only, never a period.
- ***d*** here is a film thickness; it is not the differential d (upright).
- **° only for standard states.** An angle in degrees, if you give one alongside radians, uses the degree
  sign of an angle, which is not a standard-state mark; prefer radians in the equations and give degrees in
  words or with `\SI{…}{\degree}`. Body temperature, if used for the breath, is "37 °C (310 K)"
  (`spec/formatting.md` §7: a converted temperature keeps the decimals of its input).

**Terms** (`\term` once each): order-of-magnitude estimate (or estimate), Fermi problem, linear
approximation, Taylor series. Do not `\term` mean free path (1.2), ideal gas (1.1), steady-state
approximation (Chapter 10), surface tension (6.4).

## 5. Registry values (`SB/registry/data.json`)

The registry agent filled Chapter 0's values on 2026-11-13; they are merged into `book/registry/data.json`
and copied into SB. The keys for each section are listed in `work/ch00/registry_values.md`, and the
registry agent's numbers check is `work/ch00/flags_registry.json` (0 errors, 5 should-fix). Read **both
in full**: a finding there may concern every section. Findings that touch this section:

- **N1, Franklin's teaspoon (should-fix):** no source gives the volume of a 1773 English teaspoon.
  Half an acre is 2,023 m²; a 5 mL teaspoon (`standards.teaspoon_nutrition_label`, the US food-label
  teaspoon) gives a film about 2.5 nm thick, the US teaspoon of 4.93 mL (`standards.teaspoon_us`) about
  2.4 nm; the outline's "about 1 nm" needs an unsourced 2 mL teaspoon and appears to come from teaching
  material. **The text names the teaspoon volume it assumes and says "a few nanometers"** (the length of a
  molecule), never 1 nm. Franklin's "not more than" and "perhaps" make it an upper-bound,
  order-of-magnitude estimate: say so.
- **N9, the atmosphere:** the total mass (with water vapor) divided by the dry-air molar mass is harmless
  at two or three figures; print at most three figures (1.78 × 10²⁰ mol), or use
  `earth_atmosphere.dry_mass_trenberth` with the dry-air molar mass.
- **N4, the characteristic height:** *RT*₀/(*M*₀*g*) with the USSA constants is 8.435 km (the registry note's
  "8.434 km" is a rounding slip; NASA rounds to 8.5 km). Your script computes its own value.
- **N10, Rayleigh's table:** recomputing his thicknesses from his masses gives values 0.4–1.6 percent below
  those printed (his factor is about 2.02 nm per mg). Use his printed thickness (1.6 nm) as his result; if
  a practice item recomputes his worked case (0.81 mg of oil, specific gravity 0.9, a water surface 84 cm
  across), the answer is 1.62 × 10⁻⁷ cm against his printed 1.63, and the solution says so in one clause.
- **N11, Trinity:** the 24.8 ± 2 kt reassessment is confirmed in the published abstract; the official
  table value is 21 kt (DOE/NV-209, listed as a "Yield Range" entry).
- **N8:** the registry's acre note claims that Franklin's acre equals the modern one "to better than 1 part
  in 10⁵" without a source; do not print that claim (it does not matter next to "perhaps").

Available for this section (wording and pages checked by the numbers checker):

- **Franklin:** `history.franklin-oil-pond-1774` (exact wording, p. 449; the letter to Brownrigg dated
  London, November 7, 1773, printed in Phil. Trans. 64 in 1774; a pond on Clapham Common; the statement
  "Franklin did not infer a molecular size"), `materials.franklin_pond_1774.oil_volume_statement`
  ("not more than a tea spoonful"), `materials.franklin_pond_1774.calmed_area` (half an acre),
  `standards.acre`, `standards.teaspoon_us`, `standards.teaspoon_nutrition_label`.
- **Rayleigh:** `history.rayleigh-oil-film-1890` (olive oil weighed on a platinum wire, spread on water
  84 cm across; a film about 1.6 nm thick, calculated as bulk oil, stops the motions of camphor scrapings;
  p. 366), `materials.rayleigh_oil_film_1890.film_thickness_estimate` (1.6 × 10⁻⁹ m), `.worked_case`,
  `.table` (13 rows), `.black_soap_film_thickness_reinold_rucker` (12 nm, a comparison Rayleigh quotes).
  His thickness assumes the density of bulk oil; he says so.
- **Pockels:** `history.pockels-trough-1891` (a letter from Brunswick dated January 10, 1891, describing
  a tin trough with a sliding tin strip that changes the area of a water surface, the surface tension
  measured with a 6 mm disk on a balance; translated and printed in Nature on March 12, 1891, at Rayleigh's
  request; "not a professional physicist"), `materials.pockels_trough_1891.trough_dimensions`
  (70 × 5 × 2 cm, strip about 1.5 cm wide), `.disk_diameter`, `.tension_min_to_max_ratio` (52 : 100).
  **Her 1891 letter gives no molecular size or area per molecule**; the later "Pockels point" comes from a
  Rayleigh paper of 1899 that is not in the registry. Do not attribute a molecular size to her.
- **Trinity:** `history.fermi-trinity-1945` (the paper-scrap paragraph of Fermi's memo of July 16, 1945,
  read from the scan in Katz, arXiv 2021), `materials.trinity_test.fermi_paper_displacement` (2.5 m;
  "2½ meters" in the memo; a secondary source gives feet, the memo says meters),
  `.fermi_yield_estimate` (10,000 tons of TNT), `.fermi_distance` (about ten miles),
  `.fermi_drop_height` (about six feet), `.fermi_blast_arrival_time` (about 40 s), `.yield_doe_nv209`
  (21 kt), `.yield_selby_2021` (24.8 ± 2 kt); `standards.ton_TNT` (4.184 × 10⁹ J, defined), `standards.foot`,
  `standards.mile`.
- **Breath, glass, atmosphere:** `materials.human_breathing.tidal_volume_openstax` (about 500 mL per quiet
  breath; OpenStax, CC BY-NC-SA: only the number is used), `.respiratory_rate_openstax`;
  `materials.earth_atmosphere.*` (total mass 5.1480 × 10¹⁸ kg, dry mass, mean surface pressure 985.50 hPa,
  NASA's 5.1 × 10¹⁸ kg and 8.5 km scale height); `materials.earth.mean_radius_nasa`;
  `materials.dry_air.molar_mass`; `standards.cup_nutrition_label` (240 mL);
  `species.H2O.liquid_density_isotherm_298K` (mol L⁻¹), `species.H2O.molar_mass`.
- **Altitude:** `materials.us_standard_atmosphere` (`T0` 288.15 K, `p0` 101,325 Pa, `R_star`, `g0_prime`,
  `lapse_rate_0_11km`, and `pressure_at_altitude` at 1,600, 3,650 and 8,850 m), `standards.g_n`.
- **Ideal gas at ordinary conditions:** `species.N2.isotherm_300K` (at 1 bar and 300 K the amount density
  gives a compression factor within about 0.02 percent of 1; compute it, do not print *Z* as a named
  quantity).
- `constants.k_B`, `constants.N_A` (*R* = *k*<sub>B</sub>*N*<sub>A</sub>; there is no `constants.R`).

Orders of magnitude for planning (from the registry note and a trial run, not numbers to type): Franklin's
film about 2.5 nm (5 mL on 2,023 m²); Rayleigh's 1.6 nm; one breath about 0.02 mol, 1.2 × 10²² molecules,
against 1.1 × 10⁴⁴ in the atmosphere, so a fully mixed breath today holds about one of the molecules of any
single breath long ago (1.3 at 310 K, 1.4 at 298.15 K); a 240 mL glass of water about 13 mol, 8 × 10²⁴
molecules; Fermi's 10 kt is 4.2 × 10¹³ J, about half the official 21 kt; the characteristic height
*RT*₀/(*M*g) about 8.4 km.

Every number, including years, temperatures, alt text and solutions, reaches the text through
`\val{s03-…}` from `compute/ch00/ch00_03.py`. Round with the shared `sig()` in `SB/compute/registry.py`;
printed results follow from printed inputs. Large and small numbers go into scientific notation in math
mode as two keys, mantissa and exponent. Numbers of 10,000 or more in prose carry thousands commas; never
pass a comma-grouped string to `\SI` (siunitx reads the comma as a decimal marker): pass plain digits to
`\SI` or print a comma-grouped `\val` outside it. Historical numbers in old units (acre, teaspoon, mile,
foot, ton of TNT) are converted in the script with the exact registry factors; quote at most a few words of
old wording, in double quotation marks; a quotation keeps its original spelling, so where the original has a
British form (Rayleigh writes "millimetre"), paraphrase instead. A needed value not in the registry is proposed with its source in
your note and added by you with a full source entry, never typed into the text.

## 6. Math to explain at first use

The outline's Math-notes column lists what this section **teaches**, in the running text:

1. **Order-of-magnitude estimates.** Replace what you do not know by a round value you can defend, keep one
   or two significant figures, carry the units, and judge the answer by its power of ten; one stated
   assumption at a time, each visible. Show it in the Worked example.
2. **Linear approximations near a point.** Close to a point, a smooth curve stays near its tangent line
   (Section 0.2's slope): e<sup>*x*</sup> ≈ 1 + *x* and ln(1 + *x*) ≈ *x* for |*x*| ≪ 1, and sin *θ* ≈ *θ*
   for a small angle in radians; each on its physical case (the pressure of the air a short distance above
   the ground, *p* = *p*<sub>0</sub>e<sup>−*Mgh*/*RT*</sup> ≈ *p*<sub>0</sub>(1 − *Mgh*/*RT*), at constant
   temperature; the altitude gained for a small fractional drop in pressure, ln(1 + *x*) with *x* negative;
   the pendulum's restoring force).
3. **The Taylor series, a short note.** *f*(*x*<sub>0</sub> + Δ*x*) = *f*(*x*<sub>0</sub>) +
   *f*′(*x*<sub>0</sub>)Δ*x* + ½*f*″(*x*<sub>0</sub>)Δ*x*² + …; e<sup>*x*</sup> = 1 + *x* + *x*²/2 + … and
   ln(1 + *x*) = *x* − *x*²/2 + …; the first term dropped sets the error.
4. **How large *x* can be before the error exceeds 1 percent.** **A writer will trip here: the two
   approximations have very different limits, because the error is compared with values of different
   size.** For e<sup>*x*</sup> ≈ 1 + *x*, the error is about *x*²/2 on a value near 1, so the relative error
   reaches 1 percent near |*x*| ≈ 0.14 (about 0.149 for positive *x*, 0.135 for negative *x*, from a trial
   run; compute them). For ln(1 + *x*) ≈ *x*, the error *x*²/2 sits on a value near *x*, so the relative error
   is about |*x*|/2 and reaches 1 percent already near |*x*| ≈ 0.02. For sin *θ* ≈ *θ*, the relative error is
   about *θ*²/6 and reaches 1 percent near 0.24 rad (about 14°). State plainly which error is meant (relative
   to the exact value), and give the physical meaning: the straight line for the air pressure is good to
   1 percent up to roughly a kilometer (about 1.1 km), and 2 percent low at Denver's 1,600 m; the
   altitude-from-pressure rule is good to 1 percent only for pressure drops up to about 2 percent (roughly
   170 m). Every one of these numbers comes from the script. Notice also that the exponential itself is an
   approximation (constant temperature); against the standard atmosphere's table at 1,600 m it is off by a
   few tenths of a percent, a nice second layer if words allow (one sentence).

These four are the section's subject, so they are not Math notes; a step explained once is not explained
again (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch07_03.tex` (the Math note on ln(1 − *x*) ≈ −*x* as a tangent line, with its percent error from the
script), `book/src/ch01_03.tex` (the geometric-series Math note), `book/src/ch01_04.tex` (an A look back box
with a `\figphoto` historical image, its alt text, long description and `registry/images.json` entry),
`book/src/ch05_04.tex` (a Common misconception answered with a number), their `_practice.tex` and
`_solutions.tex`, and `book/compute/ch05/ch05_01.py` (a compute script). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9. The voice file's §5
sample includes an egg on Everest; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch00_03.tex` | replace the placeholder; starts `\section{Estimates and approximations}\label{sec-ch00-estimates}` (numbers as 0.3) |
| `SB/src/ch00_03_practice.tex` | replace the placeholder; Practice items, then Challenges, for this section |
| `SB/src/ch00_03_solutions.tex` | replace the placeholder; `\solution{…}{…}` entries |
| `SB/compute/ch00/ch00_03.py` | every number; writes `SB/compute/out/ch00_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch00_03_*`; TikZ sources in `SB/figures/src/`; a historical raster image in `SB/figures/thirdparty/` with its `SB/registry/images.json` entry |
| `work/ch00/00-03/draft/writer_note.md` | your note |

**Practice items and Challenges.** The end-of-chapter sets were renamed on 2026-11-12: "Practice" items
(printed P0.1, P0.2, …) and "Challenges" (C0.1, …). A conversion of macros and label prefixes is being
made in the book now; its record is `work/practice_challenges_conversion.md`. **Use the macros and label
prefixes that record names.** In `book/` on 2026-11-13 the converted chapters use `\practicegroup{sec-…}`
at the top of the file, `\practiceitem{prc-ch01-ide-…}{…}` for a Practice item,
`\challengeitem{chl-ch01-ide-…}{…}` for a Challenge, and `\solution{label}{…}` in the solutions file; if
the record says the same, your labels are `prc-ch00-est-…` and `chl-ch00-est-…`. If the record is
missing when you start, use these book forms and say so in your note. Cross-reference an item with
`\ref{…}` (prints P0.n or C0.n; it works in both editions). If SB's `src/ch00.tex` or
`src/solutions.tex` does not yet input the Chapter 0 practice and solutions files (the scaffolding was
still in progress on 2026-11-13), do not edit them: report it in your note and to the orchestrator.

Labels, hyphens only, free part starting with `est-`: `eq-ch00-est-…`, `fig-ch00-est-…`,
`tab-ch00-est-…`, `ex-ch00-est-…`, and the Practice and Challenge prefixes above. Number only equations a
later section will cite: likely the Taylor series (`eq-ch00-est-taylor`) and the two linear approximations
(`eq-ch00-est-exp`, `eq-ch00-est-ln`). `\val` keys start with `s03-`. Do not edit the chapter file
`SB/src/ch00.tex`, the opener, the placeholders for 0.1 and 0.2, Chapters 1–9, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the
build scripts; if you need a new command, ask in your note. The box environments are those the style files
define: `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s03/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch0\.S3|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the practice
and solution pages, the index), unless `work/practice_challenges_conversion.md` gives other HTML file
names for Chapter 0 (the scaffolding pass is settling them; look in `SB/html/` for the names actually
built). Read `window.__axeResult` when it is done, and remove `axe.min.js` afterward
(`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves
ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s03/book_print.pdf --pages a-b` from ROOT on your section's
printed pages and fix any column that ends more than 10 percent above the bottom (the A look back box with
a photograph is the likeliest cause). Run `python -X utf8 -I tools/prose_stats.py sandboxes/s03/src/ch00_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per
1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.

Check that the chapter numbers print as 0 (Eq. 0.1, Figure 0.1, Example 0.1, P0.1) in both editions; if
they do not, report it rather than patching the style files. Wide displays: the Taylor series with three
terms, the film thickness with the acre and teaspoon converted, and *p* = *p*<sub>0</sub>e<sup>−*Mgh*/*RT*</sup>
≈ *p*<sub>0</sub>(1 − *Mgh*/*RT*): set them as `align*` lines and check the 320 px reflow. Check that MathML
reads ≈, ≪, the upright e, *f*′ and *f*″, and the exponent −*Mgh*/*RT* sensibly. Wait for every build to
finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and practice items

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Approximations made on purpose, as text.** Physical chemistry works with models that are wrong in a
  known direction and by a known amount, and the condition under which a model holds is part of the answer
  (`spec/style_guide.md` §4: state the condition). Three cases, one sentence each in general-chemistry
  words, each with its condition: the ideal gas at low pressure (one number: nitrogen at 1 bar and 300 K
  departs from it by about 0.02 percent, from the script); dilute solutions, where concentrations stand in
  for the effective concentrations; a short-lived intermediate held at a small, nearly constant
  concentration (the steady state). No forward pointers.
- a **Common misconception**, worded as the wrong idea: "Many students regard an approximation as an error,
  something a careful calculation would remove." The reply: an approximation with its condition stated is
  a result; the exact treatment often needs data that are not available, and the approximate one shows
  which quantity matters. A number from the script: the ideal gas law misses the pressure of nitrogen
  at 1 bar and 300 K by about 0.02 percent, so for air in a laboratory the "error" is smaller than
  anything else in a typical calculation (do not invent an instrument accuracy to compare with; if you
  want a comparison, use another number of this section, such as the straight-line air pressure's
  2 percent at 1,600 m). Use "not X but rather Y" if it fits
  (`spec/voice_textbook.md` §1 rule 3).
- a **Worked example**: how thick is a film of oil on a pond? Franklin's report (the registry's wording,
  quoted in a few words at most): not more than a teaspoon calmed perhaps half an acre. Method: convert
  both to SI (the teaspoon volume assumed, named: 5 mL; half an acre in m²), assume the oil spreads until
  it is one molecule thick, *d* = *V*/*A*<sub>s</sub>. Answer: a few nanometers, an upper bound because
  of "not more than" and "perhaps", and close to the 1.6 nm that Rayleigh later measured (do not state the
  length of an oil molecule unless you add a sourced value to the registry). One
  clause that Franklin did not draw this conclusion (registry statement). What the student would ask: can
  a spoonful and a pond really give a molecular size? Your turn: Caesar's last breath (how many of the
  molecules in one of his breaths are in each breath you take now, assuming the atmosphere has mixed them
  evenly and the molecules survive; about one, from the script), or the molecules in a glass of water;
  answer in brackets. Name no date for Caesar unless you add a registry source.
- an **A look back** box (`\begin{lookback}{…}`): from the pond to the trough. Rayleigh, in 1890, weighed
  olive oil, spread it on water 84 cm across, and found that a film about 1.6 nm thick stops the motion of
  camphor scrapings (calculated as bulk oil); Agnes Pockels, writing to him from Brunswick in 1891, described
  a trough with a sliding strip that changes the area of a water surface and measures its tension, the
  ancestor of the troughs used for monolayers (that last clause only if you add a source; otherwise stop at
  what her letter describes). Every name, date and number from the registry's `history` entries. This is the
  section's home for the historical image (below). Place it after the Worked example, never next to another
  A look back.
- **Fermi problems, as text, two or three sentences.** Fermi, at the Trinity test in 1945, dropped scraps
  of paper as the blast wave passed, saw them move about 2.5 m, and estimated about 10,000 tons of TNT, half
  the official 21 kt (registry; one clause on the reassessment's 24.8 kt is optional). Estimates of this kind
  carry his name (`\term` Fermi problem). Do not reconstruct his calculation (the memo does not give it).
- **Straight lines near a point, as text with the figure.** §6.2–§6.4: the pressure of the air near the
  ground, the linear form and its 1 percent limit; the altitude for a small pressure drop with
  ln(1 + *x*) ≈ *x* and its much smaller limit; the Taylor series behind both (§6.3); the pendulum in one or
  two sentences with its 1 percent angle. The meaning in one sentence: the useful range of an approximation
  is part of its statement.

Box count: Common misconception, Worked example, A look back; three, no two of a type adjacent. A fourth
(a Quick example on the pendulum or on Fermi's energy in joules) only if the words allow.

**History.** The section tells the history of Franklin, Rayleigh and Pockels, so one historical image is
welcome, inside or next to the A look back box: a page of Franklin's 1774 letter showing the teaspoon
passage (p. 449), or a page of Pockels's 1891 letter in Nature describing her trough. The registry lists open
scans on archive.org for both (Franklin: JSTOR Early Journal Content, `archive.org/details/jstor-106023`;
Pockels: `archive.org/details/paper-doi-10_1038_043437c0`); Wikimedia Commons may hold the same pages. Both
were published before 1931 and their authors died more than 70 years ago, but **read the license or rights
statement on the file or item page itself** (`spec/figures_and_accessibility.md` §1a), check the scan for
watermarks, record it in `SB/registry/images.json`, and use `\figphoto{file}{alt}{long}` with a long
description that transcribes the relevant lines (modern s for the long s). A page of printed text is a
historical result, not a portrait, so it qualifies. If you cannot verify the license, propose the image in
your note instead. At most one image. Do not draw Pockels's trough as a schematic unless words and the
four-box limit allow; a schematic needs a human editor's review (§1).

Figures (one, plus the historical image): (1) the pressure of the air against altitude from the ground to
about 2–3 km: the exponential at constant temperature as a line, its straight-line approximation as a
dashed line, the standard atmosphere's value at 1,600 m as a marker if it reads well, and the altitude where
the straight line falls 1 percent below the exponential marked. Message: near the ground the exponential is
a straight line, good to 1 percent up to about a kilometer. Computed (said so in the caption; the
standard-atmosphere point is a tabulated model value, not a measurement), labels on the plot, brand colors
with distinct dash patterns (`spec/figures_and_accessibility.md` §3), axis "Altitude, *h*/km" and
"Pressure, *p*/bar" (or *p*/*p*<sub>0</sub>). Caption, alt text and long description through `\val`, and CSV
of the plotted data.

Practice items 4–8 (aim for the lower end; the chapter's page budget is tight, `work/os_queue.md`
item 7), practicing the section's math inside physical questions (a "(Math skill)" label only where it
really helps), for example: the number of water molecules in a glass (cup on a food label, density at
298 K); the film thickness with the US teaspoon against the food-label teaspoon, and why the difference does
not matter; Rayleigh's worked case recomputed from his mass, specific gravity and dish (N10); Fermi's
estimate and the official yield in joules (ton of TNT, defined) and their ratio; the mass of the atmosphere
from the surface pressure, the area of the Earth and *g* (a cross-check against the registry's mass, a
few percent high because mountains and the mean surface pressure are ignored; from the script), then the
amount of air; the largest pendulum angle for 1 percent; the pressure a stated small height above the ground
by the linear form, and the exact one. Challenges 1–3, for example: Caesar's last breath in full, with every
assumption stated (if not used as Your turn); the altitude change for a stated small pressure drop on a
barometer, by the logarithm and by its linear approximation, and the pressure drop at which the two differ
by 1 percent. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(the atmosphere, the laboratory, history of science, everyday physics). Avoid the mean free path (1.2), the
boiling point at altitude (6.3), Stirling (7.2), ln(1 − *x*) for a mole fraction (7.3), and SI history,
food energy and bond energies (0.1).

**Orchestrator note (2026-11-13):** the editor-in-chief raised Chapter 0 to 15 pages: the opener, summary and Practice and Challenges now have about 3 pages, as in other chapters; write 4–6 Practice items and 1–2 Challenges per section, not the low end this packet asked for. Formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol (formatting §7, 2026-11-13).
