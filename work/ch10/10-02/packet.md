# Section packet: 10.2 Concentration as a function of time

Chapter 10 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapter 0 is being
written at the same time as Chapter 10. You work only in your sandbox `sandboxes/s102/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 10.1 and 10.3–10.5 are written at the
same time in `sandboxes/s101/`, `s103/` … `s105/`; the orchestrator merges all five into `book/`
afterward. In SB, Chapters 1–9 are real; Chapter 0 and the other four Chapter 10 sections are
heading-only placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md` if
it exists, otherwise `writer_common_v3.md`; where this packet and the rule files differ, the rule files
win. Part II belongs to semester 1, and quantum mechanics stays out (outline header).

## 1. Assignment

- **Section:** 10.2 *Concentration as a function of time*, Chapter 10 *Reaction rates and the steps
  behind them*, the second of five.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 900 words on first-order decay (separating variables, the two
  integrals, the exponential, the half-life, with their Math notes and one chemical number); 500 on the
  semi-log plot and drug elimination; 550 on the radiocarbon Worked example; 650 on second order (2A and
  A + B, the factor 2); 300 on the misconception; 550 on zero order with the ethanol In practice box;
  550 on telling the order from linear plots.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 10.2 | Concentration as a function of time | 5 | First-order reactions: exponential decay, half-life independent of the starting concentration, the semi-log plot; second-order reactions (2A → products, with a note on A + B); zero-order reactions (a saturated enzyme or catalyst surface); telling the order from linear plots; drug elimination and radioactive dating as applications | Separating variables; ∫d*x*/*x* = ln *x* and ∫d*x*/*x*<sup>2</sup> = −1/*x*; the exponential as the solution of d*x*/d*t* = −*kx*; reading a semi-log plot |

  The title was renamed by the title check (the usual name, "Integrated rate laws", is Atkins Topic
  17B). Do not use "Integrated rate laws" as a heading anywhere; the phrase "integrated rate law" may
  appear once in the text as a term students will meet elsewhere. Avoid also the Atkins subsection
  headings "Zeroth-order reactions", "First-order reactions", "Second-order reactions" and "Half-lives
  and time constants" (from memory, not from a checked contents page; the style checker checks).
  Headings that state the physics are better ("Decay at a fixed fraction per unit time", "When the rate
  does not depend on concentration"); a standard name alone is acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12).
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch10_opener.tex` is the
  orchestrator's, do not edit it): "thermodynamics says diamond should turn into graphite and a sugar
  cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
  drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate question
  with its own laws." This section turns a rate law into a prediction of composition at any time, and
  the half-life it defines is the number a pharmacist, an archaeologist and an atmospheric chemist
  quote.

## 2. Neighbors

**Who owns what in Chapter 10.** All five sections are written at the same time. In SB the other four
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch10-rates}`, `Section~\ref{sec-ch10-sequence}`,
`Section~\ref{sec-ch10-arrhenius}` and `Section~\ref{sec-ch10-mechanisms}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Rate of reaction *v* = (1/*ν*<sub>J</sub>) d[J]/d*t* (with Section 3.1's extent), the same for every species; rate laws, partial and overall orders, *k* and its units by dimensional analysis (including the molecule-unit conversion); orders come from experiment (misconception); following a reaction; stopped flow and flash photolysis; the method of initial rates (2 NO + O<sub>2</sub>); the log–log plot and the Math note on logarithms of products and powers; isolation, pseudo-first-order conditions and *k*<sub>obs</sub> (OH + CH<sub>4</sub>) | 10.1 |
| **First-order decay: separating variables (Math note), ∫d*x*/*x* = ln *x* and ∫d*x*/*x*² = −1/*x* (Math note), the exponential as the solution of d*x*/d*t* = −*kx* (Math note), [A] = [A]<sub>0</sub>e<sup>−*kt*</sup>; the half-life ln 2/*k*, independent of [A]<sub>0</sub>; the semi-log plot (Math note, including ln of an exponential); radioactive decay as first order, in words; radiocarbon dating (Worked example); drug elimination (amoxicillin); N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub> with NO<sub>3</sub> removed, as the chemical first-order case; second order 2A → products with 1/[A] = 1/[A]<sub>0</sub> + 2*kt* and *t*<sub>1/2</sub> = 1/(2*k*[A]<sub>0</sub>); A + B (equal starting concentrations, NO + O<sub>3</sub>; a large excess of B as 10.1's pseudo-first-order case, now integrated); zero order (a saturated enzyme or catalyst surface, in words; ethanol, In practice); a half-life is not a fixed time for every order (misconception); telling the order from linear plots** | **10.2** |
| A ⇌ B (trial exponential, relaxation, *τ*), *K* = *k*<sub>f</sub>/*k*<sub>r</sub>; temperature jump in words; consecutive A → B → C, *t*<sub>max</sub>; the rate-determining step; the Euler method; the <sup>99</sup>Mo → <sup>99m</sup>Tc generator (so <sup>99</sup>Mo, <sup>99m</sup>Tc and <sup>99</sup>Tc are 10.3's, even as single decays) | 10.3 |
| The Arrhenius equation and plot, *E*<sub>a</sub> and *A*; *E*<sub>a,f</sub> − *E*<sub>a,r</sub>; "rates double every 10 K"; curved plots and negative *E*<sub>a</sub> (including how N<sub>2</sub>O<sub>5</sub>'s *k* depends on temperature) | 10.4 |
| Elementary steps, molecularity, mechanisms, pre-equilibrium, the steady-state approximation, H<sub>2</sub> + Br<sub>2</sub>, Lindemann–Hinshelwood: why the first-order rate constant of a gas-phase dissociation such as N<sub>2</sub>O<sub>5</sub>'s depends on pressure (falloff) | 10.5 |

So in this section: cite 10.1 for *v*, orders, units and pseudo-first-order conditions (one clause
each, do not re-teach them), and display the definition *v* = (1/*ν*<sub>J</sub>) d[J]/d*t* once,
unnumbered, where you write the first-order rate equation. Number the first-order solution (suggested
`eq-ch10-tim-first`), its half-life (`eq-ch10-tim-half1`), the second-order solution
(`eq-ch10-tim-second`) and half-life (`eq-ch10-tim-half2`), and the zero-order solution
(`eq-ch10-tim-zero`); a small table of the three orders (`tab-ch10-tim-orders`: what to plot to get a
straight line, its slope, the half-life) is welcome if it carries the "telling the order" subsection,
but it is not a list of key equations, so keep it to those columns. The other sections will cite these
after the merge. Do not write mechanisms for zero order (11.2 owns enzymes and surfaces); say in words
that the enzyme or surface is saturated, so adding reactant cannot speed it up.

**Chapter 10's shared examples, so that no calculation is done twice.** Yours: carbon-14 and
radiocarbon dating; amoxicillin elimination; ethanol elimination (zero order with its switch to first
order); NO + O<sub>3</sub> → NO<sub>2</sub> + O<sub>2</sub> as the second-order case (10.4 owns its
temperature dependence; 10.1 may use its rate law for a Practice item on initial rates);
N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub> with NO<sub>3</sub> removed, as a first-order
gas reaction at 298 K (10.4 owns its activation energy, 10.5 its pressure dependence). Others':
2 NO + O<sub>2</sub> and OH + CH<sub>4</sub> (10.1, 10.4, 10.5); lactose, H⁺ + OH⁻, N<sub>2</sub>O<sub>4</sub>
and the technetium nuclides (10.3); H<sub>2</sub> + Br<sub>2</sub> (10.5). **Chapter 0** (written in
parallel) uses carbon-14, iodine-131 and ibuprofen to illustrate exponentials and semi-log plots
(registry `nuclides.C-14`, `nuclides.I-131`, `materials.ibuprofen`): use carbon-14 for dating, but do
not use iodine-131 or ibuprofen.

**One set of rules for the whole chapter** (all five packets carry them):

- **Rate convention.** *k* always refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, never to the rate of
  change of one species. For 2A → products, *v* = −½ d[A]/d*t* = *k*[A]², hence the 2 in
  1/[A] = 1/[A]<sub>0</sub> + 2*kt* and *t*<sub>1/2</sub> = 1/(2*k*[A]<sub>0</sub>). The registry's rate
  constants follow the same IUPAC convention (`work/ch10/registry_values.md`, "Rate convention"). Say in
  one sentence that some tables define *k* through d[A]/d*t* and then have no 2; every *k* is printed
  with its reaction written out.
- **Units.** Concentrations in mol L⁻¹; first-order *k* in s⁻¹ (or min⁻¹, h⁻¹, or per year where the
  time scale calls for it); second-order in L mol⁻¹ s⁻¹. Gas-phase atmospheric rate constants are stored
  in cm³ molecule⁻¹ s⁻¹ and may be printed in it (math mode, `$\mathrm{cm^3\,molecule^{-1}\,s^{-1}}$`),
  with the mol L⁻¹ value beside it at first use, citing 10.1 for the conversion. Never "M" as a unit.
  Blood alcohol is reported in mg dL⁻¹ (the clinical unit; give the g L⁻¹ or mol L⁻¹ value once). For
  years, write "years" in words in prose; if you need a unit symbol, use a⁻¹ with "a" named once as the
  symbol for the year, and say in your note what you chose (Chapter 0 meets the same choice).
- **Values at 298 K** are the stored preferred values (`*.k_298_iupac`, or the 298 K value printed in a
  stored expression's entry) where they exist; the Arrhenius expressions are 10.4's tool for other
  temperatures. IUPAC values are for "298 K": write 298 K, not 298.15 K.
- **Generated data.** No open concentration–time data set is in the registry (none was found for
  N<sub>2</sub>O<sub>5</sub>, azomethane or cyclopropane). Curves and "data" you plot are computed from
  the rate law and the registry *k*, and the caption and text say so ("computed from the measured rate
  constant"); never call them measured, and add no noise.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs (compute an age from the printed half-life and the printed fraction); large and small values go
  into scientific notation in math mode with the mantissa and exponent as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **2.4** (`sec-ch02-adiabatic`) and **6.3** (`sec-ch06-boundaries`) separated variables and integrated
  1/*x* (6.3's Math note says "This step is called separating the variables; Section 2.4 did the same").
  Math notes are per chapter, so you explain separation again in Chapter 10, briefly (one to four
  sentences), and may cite 6.3 in a clause.
- **6.3** shows ln *p** falling linearly with 1/*T* (`fig-ch06-bnd-vapor`); your semi-log plot is the
  same idea with time on the axis. One clause of analogy at most.
- **8.1** (`sec-ch08-constant`) has the Math note on the exponential and the logarithm as inverses;
  your Math note on reading a semi-log plot may cite it in a clause.
- **8.3** (`sec-ch08-solution`) has the Math note on base-10 and natural logarithms; if your semi-log
  figure uses a base-10 axis, one clause citing it.
- **3.1** (`sec-ch03-transitions`) owns stoichiometric numbers.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) is
planned to treat exponentials and logarithms with radioactive decay and drug elimination as pictures,
the integral ∫d*x*/*x*, and half-lives on a semi-log plot. Your Math notes stand on their own; you may
add "(Section~\ref{sec-ch00-calculus} reviews integrals)" once. Never cite its content, figures or
numbers, and avoid its examples (above).

**What Section 10.1 will establish** (written in parallel; cite only `Section~\ref{sec-ch10-rates}`):
*v* defined through the stoichiometric numbers and the extent; the rate law *v* = *k*[A]<sup>*α*</sup>[B]<sup>*β*</sup>
with partial orders *α*, *β*; units of *k*; the molecule-unit conversion; the Math note on logarithms of
products and powers; isolation and *k*<sub>obs</sub> = *k*[B] when B is in excess (it says that the
experiment measures *k*<sub>obs</sub> and leaves the shape of the decay to you).

**Key ideas you build on, verbatim:**

- 6.3 (`sec-ch06-boundaries`): "The slope of a coexistence line is the enthalpy of transition divided by
  the temperature and the volume of transition; the logarithm of a vapor pressure falls almost linearly
  with $1/T$."
- 8.1 (`sec-ch08-constant`): "A reacting mixture moves downhill in Gibbs energy until the slope
  $\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ vanishes, so the standard reaction Gibbs energy
  fixes the equilibrium constant, $K=\exp(-\Delta_\mathrm{r}G^\circ/RT)$."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, delivered by its target, and prefer none. If you use N<sub>2</sub>O<sub>5</sub>,
the natural one is that its rate constant depends on the pressure of the surrounding gas, which
Section~\ref{sec-ch10-mechanisms} explains (10.5 delivers it with the Lindemann–Hinshelwood mechanism).
Otherwise state the conditions ("in nitrogen at high pressure") and point nowhere. Nothing beyond
Chapter 10 (enzymes are 11.2's; do not promise Michaelis–Menten).

**Later chapters** (no pointers): 11.2 owns enzymes, Michaelis–Menten and surfaces (Langmuir); 12.2
diffusion. Nuclear physics stays out: radioactive decay is first order because each nucleus decays
independently of the others, with a fixed chance per unit time unaffected by temperature or
chemistry; say that in plain words, with no energy levels.

## 3. Prerequisites the reader brings

General chemistry: first-order half-life *t*<sub>1/2</sub> = 0.693/*k*, the three linear plots, carbon
dating as a story. Calculus: derivatives and integrals (two semesters; Chapter 0 is the refresher; the Math notes are real explanations). Chapter 6:
separating variables, ln against 1/*T* (6.3). Chapter 8: exponential and logarithm as inverses (8.1),
ln and log₁₀ (8.3). Section 10.1 (parallel): *v*, rate laws, orders, units of *k*, pseudo-first-order
conditions.

## 4. Notation (`spec/notation.md`)

**Listed:** ***v***, ***k***, ***t*<sub>1/2</sub>** (§4; write `t_{1/2}`), ***c*<sub>B</sub> or
[B]** (§3), ***ν*<sub>B</sub>** (§3), ***R***, ***T***.

**Not in notation.md; use these forms and list them in your note** (all five Chapter 10 writers use
the same forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- **[J]** amount concentration of species J in mol L⁻¹, the label upright (`[\mathrm{A}]`,
  `[\mathrm{N_2O_5}]`); ***ν*<sub>J</sub>** with J as the generic label (`\nu_\mathrm{J}`).
- **[J]<sub>0</sub>** initial concentration (subscript zero).
- ***k*<sub>obs</sub>** for the pseudo-first-order constant *k*[B] when B is in excess (10.1's form).
- **Amount or number of nuclei.** For radioactive decay write the number of nuclei *N* with a label
  (`N_{\mathrm{^{14}C}}`, or *N* and *N*<sub>0</sub> in a single-nuclide context), or the fraction
  remaining *N*/*N*<sub>0</sub>; do not write *A* for activity (*A* is the pre-exponential factor in
  10.4 and a species label here). Activity in words.
- **Drug amount or plasma concentration**: [amoxicillin] reads badly; write *c* with a descriptive
  label (`c_\mathrm{p}` for plasma concentration, defined once) or the fraction of the dose remaining.
  Propose the form you use.
- **Mean lifetime.** If you mention 1/*k* as a lifetime, write it 1/*k* in words ("the lifetime 1/*k*");
  do not use *τ*, which 10.3 uses for the relaxation time.

**Collisions:**

- ***k* against *k*<sub>B</sub>:** Boltzmann always *k*<sub>B</sub>.
- **Species A upright against quantity *A* italic:** the generic reactant is `\mathrm{A}`; never write
  an italic *A* in this section.
- **e** upright for Euler's number (`\mathrm{e}^{-kt}`), or `\exp`; *e* italic is the elementary charge.
- **Subscript 0** means initial ([A]<sub>0</sub>, *N*<sub>0</sub>); never a low-pressure limit here.
- ***t*** time, ***T*** temperature; ***v*** rate, never a speed.
- ***τ*** not used here (10.3's relaxation time).
- **½** in 2A → products: write the factor 2 explicitly in the integrated form and explain it once.

**Terms** (`\term` once each): first-order reaction (if it reads well as a term), half-life,
semi-log plot (or "semilogarithmic plot"), second-order reaction, zero-order reaction, radiocarbon
dating, elimination half-life (only if it reads well; otherwise half-life covers it). Do not `\term`
rate of reaction, rate law, rate constant, order, pseudo-first-order (10.1), relaxation time,
intermediate, rate-determining step (10.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 10 values are in the registry (merged 2026-11-13) under the new top-level group
`kinetics`. Read **in full** `work/ch10/registry_values.md` (the keys and the derivations the registry
agent checked) and the registry numbers check `work/ch10/flags_registry.json` (0 errors, 5 should-fix,
3 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). Three of the five should-fix findings are yours:

- **N2, N<sub>2</sub>O<sub>5</sub>:** the stored *k* is the unimolecular dissociation
  N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub>, which NO<sub>2</sub> + NO<sub>3</sub>
  recombination reverses quickly. An exponential decay with a half-life of seconds holds only when
  NO<sub>3</sub> is removed as fast as it forms (by an excess of NO, as in the experiments behind the
  preferred values). Say so where you use it, and never call it the half-life of
  2 N<sub>2</sub>O<sub>5</sub> → 4 NO<sub>2</sub> + O<sub>2</sub> (that overall decomposition is far
  slower; give it no number). Use the high-pressure value at 298 K
  (`kinetics.N2O5_dissociation.kinf_iupac`, its 298 K value 6.9 × 10⁻² s⁻¹), described as "in nitrogen
  at high pressure"; the value at 1 bar needs the falloff formula and is 10.5's.
- **N3, NO<sub>2</sub> dimerization:** do not use 2 NO<sub>2</sub> → N<sub>2</sub>O<sub>4</sub> as your
  integrated second-order example: the reverse dissociation is fast at 298 K, so the mixture relaxes to
  equilibrium in microseconds and 1/(2*k*[NO<sub>2</sub>]<sub>0</sub>) is never reached at ordinary
  pressures. Present 2A → products with symbols, and take the numbers for second order from
  NO + O<sub>3</sub> (no fast reverse reaction).
- **N4, carbon-14:** use `nuclides.C-14.half_life` (5700 ± 30 years; the Chapter 0 key, read as
  `DATA["nuclides"]["C-14"]["half_life"]`), not `kinetics.C14_decay.half_life`.

Your keys:

- `nuclides.C-14.half_life` (radiocarbon). The conventional half-life used to report radiocarbon ages
  (5568 years) is **not** stored: do not mention it unless you add it with a source. Calibration
  curves are not stored either: state the Worked example's assumption (the sample began with the
  carbon-14 fraction of living matter today) and, at most, one clause that real dates are corrected for
  past changes of atmospheric carbon-14, without numbers.
- `kinetics.amoxicillin_elimination.half_life` (61.3 min, adults, oral doses; the FDA label gives no
  conditions; say "in adults"). Registry derive: *k* = 0.01131 min⁻¹; after 8 h, 4.39 × 10⁻³ of a dose
  remains (recompute).
- `kinetics.ethanol_elimination.zero_order_rate_adult` (about 20 mg dL⁻¹ h⁻¹), `…_nontolerant`
  (10–25), `…_habitual` (30 or more), `…_first_order_switch_concentration` (1–3 mmol L⁻¹, 4.6–13.8
  mg dL⁻¹), and `species.C2H5OH.molar_mass` for the conversion. These are typical values from a review;
  individual rates vary widely (one clause). The starting blood level in any example is a chosen value
  (stated as illustrative); do not print legal limits (not stored).
- `kinetics.N2O5_dissociation.kinf_iupac` (above).
- `kinetics.NO_O3.k_298_iupac` (1.8 × 10⁻¹⁴ cm³ molecule⁻¹ s⁻¹; convert to L mol⁻¹ s⁻¹ in the script);
  `constants.N_A`, `constants.k_B` for number densities if you set the example in air (mixing ratios in
  ppb are chosen values, stated as illustrative of a city at night; no ozone or NO levels are stored).

**Missing.** No concentration–time data; no surface zero-order reaction (NH<sub>3</sub> on tungsten is
not stored), so zero order rests on ethanol, with the catalyst surface named in words only; no drug with
an active metabolite. A value you need that is not there is proposed in your note with its source, never
typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s102-…}` from `compute/ch10/ch10_02.py`. Values earlier chapters printed are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and
* as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Separating variables**, where the first-order rate equation d[A]/d*t* = −*k*[A] is first solved:
   gather everything containing [A] on one side and *t* on the other, d[A]/[A] = −*k* d*t*, then integrate
   each side between matching limits (0 to *t*, [A]<sub>0</sub> to [A]). One to four sentences; cite 6.3
   in a clause.
2. **∫d*x*/*x* = ln *x* and ∫d*x*/*x*² = −1/*x***, the first where the first-order equation is
   integrated (the definite integral from *x*<sub>0</sub> to *x* is ln(*x*/*x*<sub>0</sub>), using the
   rule for the logarithm of a quotient), the second where the second-order equation is integrated
   (−1/*x* differentiates back to 1/*x*²; check by differentiating). Two short notes or one, at the two
   places.
3. **The exponential as the solution of d*x*/d*t* = −*kx***, right after [A] = [A]<sub>0</sub>e<sup>−*kt*</sup>:
   differentiating e<sup>−*kt*</sup> gives −*k*e<sup>−*kt*</sup> (chain rule), so the function whose slope
   is −*k* times itself is the exponential; the constant in front is fixed by the value at *t* = 0. This is
   the note Section 10.3 builds its trial exponential on.
4. **Reading a semi-log plot**, at the first semi-log figure: ln[A] = ln[A]<sub>0</sub> − *kt* (the
   logarithm undoes the exponential, Section 8.1's note), so ln[A] against *t* is a straight line of
   slope −*k*; on a logarithmic axis equal vertical steps are equal factors, so every halving takes the
   same horizontal distance, the half-life. Section 10.4 cites this note for "ln of an exponential".

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch06_03.tex` (separating variables and integrating 1/*x* in a Math note; the straight line
of a logarithm, `fig-ch06-bnd-vapor`), `book/src/ch08_01.tex` (the Math note on exponentials and
logarithms), `book/src/ch02_04.tex` (an integration done step by step), `book/src/ch05_04.tex` (a
Common misconception answered with a number; an In practice box), their practice and solution files,
and `book/compute/ch06/ch06_03.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–9. The voice file's §5 sample includes a cooking story and the
Everest egg; do not borrow them or their settings.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch10_02.tex` | replace the placeholder; starts `\section{Concentration as a function of time}\label{sec-ch10-time}` (numbers as 10.2) |
| `SB/src/ch10_02_…` (Practice and Challenges; see below) | the section's Practice items and Challenges |
| `SB/src/ch10_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch10/ch10_02.py` | every number; writes `SB/compute/out/ch10_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch10_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch10/10-02/draft/writer_note.md` | your note |

**Practice items and Challenges.** The editor-in-chief renamed the end-of-chapter sets on 2026-11-12:
exercises are now **Practice** items (printed P10.n) and problems **Challenges** (printed C10.n). A
conversion of macros, file names and label prefixes is being made in `book/` now; its record will be
`work/practice_challenges_conversion.md`. Read it before you write your set. If it exists, use exactly
the file name, macros and label prefixes it names (seen in `book/src` mid-conversion on 2026-11-13:
file `ch09_02_practice.tex`, `\practicegroup{sec-…}`, `\practiceitem{prc-ch09-nrn-…}{…}`,
`\challengeitem{chl-ch09-nrn-…}{…}`; the record, not this list, is authoritative). If it does not exist
when you start, write the old forms (`SB/src/ch10_02_exercises.tex`, `\exgroup{sec-ch10-time}`,
`\exercise{exr-ch10-tim-…}`, `\problem{exr-ch10-tim-…}`); they are converted afterward. Say in your
note which you used. In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `tim-`: `eq-ch10-tim-…`, `fig-ch10-tim-…`,
`tab-ch10-tim-…`, `ex-ch10-tim-…`, `der-ch10-tim-…`, and the Practice and Challenge labels with the
prefixes above. `\val` keys start with `s102-`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch10.tex`, the placeholders
for 10.1 and 10.3–10.5, the opener, Chapters 0–9, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s102/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch10\.S2|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
practice and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s102/book_print.pdf --pages
a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of
the text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s102/src/ch10_02.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the
Write and Edit tools. The separated and integrated forms (∫ from [A]<sub>0</sub> to [A] … = −*k*∫ from 0
to *t* …), the second-order integration and the radiocarbon age formula with numbers are wide: set them
as `align` lines and check the 320 px reflow. A table needs a marked header row; check that its numeric
cells right-align in HTML. Check that MathML reads [A]<sub>0</sub>, e<sup>−*kt*</sup>, *t*<sub>1/2</sub>
and the superscript 14 of carbon-14 sensibly (write the nuclide as `$^{14}\mathrm{C}$` and say
"carbon-14" in prose and alt text). Wait for every build to finish before reporting. Render every figure
and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **First-order decay, as text with Math notes 1–3.** Lead with a concrete case and a number: after an
  oral dose of amoxicillin, half of what is in the body is gone in 61.3 min, and half of the rest in the
  next 61.3 min (from the registry). Then the rate equation for A → products, *v* = −d[A]/d*t* = *k*[A]
  (the unnumbered definition of *v* from 10.1); separating variables; the integral; [A] =
  [A]<sub>0</sub>e<sup>−*kt*</sup> (`eq-ch10-tim-first`); the half-life *t*<sub>1/2</sub> = ln 2/*k*
  (`eq-ch10-tim-half1`), independent of [A]<sub>0</sub>; the fraction left after *n* half-lives is
  (½)<sup>*n*</sup>. Limiting cases: at *t* ≪ 1/*k* the decay is nearly linear with slope −*k*[A]<sub>0</sub>
  (10.1's initial rate). Radioactive decay is first order for the plain-words reason in §2. One chemical
  number: N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub> at 298 K in nitrogen at high
  pressure, with NO<sub>3</sub> removed by excess NO, has *t*<sub>1/2</sub> of about ten seconds (from
  the script), the condition stated (flag N2).
- **The semi-log plot and drug elimination, as text with Math note 4 and Figure 1.** Plotting ln[A]
  against *t* gives a straight line of slope −*k*; on a logarithmic axis the half-lives are equal steps.
  Drug elimination: the plasma concentration of amoxicillin after a dose falls along such a line once
  absorption is over (one clause: the early rise is absorption and is left out); what fraction is left
  at the next dose 8 h later (number from the script, or keep it for Your turn). Pharmacology's word for
  this is the elimination half-life (named once).
- a **Worked example**: how old is a piece of charcoal? A sample from an archaeological hearth holds a
  stated fraction of the carbon-14 of living wood (a chosen value, stated as illustrative). Method:
  first-order decay of the nuclei, *k* = ln 2/*t*<sub>1/2</sub>, *t* = ln(*N*<sub>0</sub>/*N*)/*k*; the
  assumption that the wood began with today's carbon-14 fraction (stated, with at most one clause on
  calibration, flag N4's key). What the student would ask: why does the age not depend on how much
  charcoal we have? Your turn: the fraction of an amoxicillin dose left after 8 h, and how many
  half-lives that is (answer in brackets).
- **Second order, as text.** For 2A → products, *v* = −½ d[A]/d*t* = *k*[A]²; separating, ∫d*x*/*x*²
  (Math note 2), 1/[A] = 1/[A]<sub>0</sub> + 2*kt* (`eq-ch10-tim-second`); *t*<sub>1/2</sub> =
  1/(2*k*[A]<sub>0</sub>) (`eq-ch10-tim-half2`); 1/[A] against *t* is straight with slope 2*k*. The 2
  comes from *v* (10.1); one sentence that tables defining *k* through d[A]/d*t* drop it. No numbers for
  a 2A reaction (flag N3). **A note on A + B:** with *v* = *k*[A][B] and equal starting concentrations,
  [A] = [B] throughout, so −d[A]/d*t* = *k*[A]² and 1/[A] = 1/[A]<sub>0</sub> + *kt* (no 2, because one A
  is used per reaction event); the number: NO + O<sub>3</sub> → NO<sub>2</sub> + O<sub>2</sub> at 298 K
  with equal mixing ratios typical of city air at night (chosen, stated as illustrative), *t*<sub>1/2</sub>
  of about a minute (from the script). With a large excess of B it becomes 10.1's pseudo-first-order case
  and decays exponentially with *k*<sub>obs</sub> = *k*[B]<sub>0</sub> (one sentence, cite 10.1). The
  general unequal case only in a Challenge.
- a **Common misconception**, worded as the wrong idea: "Many students expect every reaction to have
  a half-life, a fixed time in which half of whatever is left disappears." Reply: only first order has
  one. For second order *t*<sub>1/2</sub> = 1/(2*k*[A]<sub>0</sub>) (or 1/(*k*[A]<sub>0</sub>) for A + B),
  so each successive half-life is twice the one before (numbers from the script for the NO + O<sub>3</sub>
  case: first, second and third half-lives); for zero order each is half the one before (ethanol,
  numbers from the script). A drug label's half-life is meaningful because elimination is first order;
  ethanol's is not quoted, because it has none (one clause).
- **Zero order, as text before the box.** *v* = *k*: the rate does not depend on [A], so [A] =
  [A]<sub>0</sub> − *kt* (`eq-ch10-tim-zero`) falls in a straight line and reaches zero at
  [A]<sub>0</sub>/*k*; units of *k* are those of *v*. Physical picture in words: every molecule of enzyme
  (or every site on a catalyst surface) is busy, so adding reactant cannot speed the reaction; once the
  reactant runs low the enzyme is no longer saturated and the order rises toward one (no mechanism, no
  Michaelis–Menten: 11.2's).
- an **In practice** box (`\begin{practice}{…}`): why blood alcohol falls at a steady rate. The liver
  removes ethanol at about 20 mg dL⁻¹ h⁻¹ in adults (registry; convert once to mol L⁻¹ h⁻¹ with the
  molar mass), so a chosen starting level falls in a straight line, and it takes a computed number of
  hours to fall to the 1–3 mmol L⁻¹ range where elimination turns first order (registry). The ranges for
  nontolerant and habitual drinkers (registry) show how much individuals differ (one sentence). No legal
  limits and no advice.
- **Telling the order from linear plots, as text with Figure 2.** Plot [A], ln[A] and 1/[A] against
  *t*; only the plot that matches the order is straight. Figure 2 shows one data set computed from the
  NO + O<sub>3</sub> second-order law (equal concentrations), said so in the caption, on the three axes.
  One sentence of candor: over less than one half-life all three plots look nearly straight, so data
  should run over several half-lives (number from the script: the curvature after one half-life, or the
  correlation of the wrong plots). The table `tab-ch10-tim-orders`, if you use it, goes here.

Box count: Worked example, Common misconception, In practice, plus four Math notes; no two of a type
adjacent (keep the misconception and the In practice box apart by the zero-order text).

**History.** None needed, and no historical image: the section tells no history (Libby and the
origins of radiocarbon dating would need a checked registry source; leave them out).

Figures (two):

1. **First-order decay on two kinds of axes** (`fig-ch10-tim-first`), two panels compared directly:
   (a) the fraction of an amoxicillin dose remaining against time on linear axes, with the first three
   half-lives marked; (b) the same on a semi-log axis, a straight line. Message: first-order decay halves
   in equal times, so on a logarithmic axis it is a straight line. Computed from the elimination
   half-life (caption says so). Axes "Time, *t*/h" and "Fraction remaining"; brand colors, labels on the
   plot, panels labeled (a), (b).
2. **Which plot is straight** (`fig-ch10-tim-orders`): one computed NO + O<sub>3</sub> data set (equal
   starting concentrations, markers at regular times over several half-lives) plotted as [O<sub>3</sub>],
   ln[O<sub>3</sub>] and 1/[O<sub>3</sub>] against *t* in three small panels. Message: only 1/[A] against
   *t* is straight, which identifies second order. Computed from the measured rate constant (caption).

Each figure with caption (finding first), alt text and long description through `\val`, and CSV of the
plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the fraction of carbon-14 left after a stated number of years,
and the age of a sample with a stated fraction (a second case beside the Worked example, say a linen
textile or a bone collagen sample, the fraction chosen); the time for the amoxicillin in the body to
fall to 10 percent of a dose, and the dosing interval that keeps the trough above a stated fraction of
the peak (chosen); the time for 90 percent of N<sub>2</sub>O<sub>5</sub> to dissociate at 298 K with
NO<sub>3</sub> removed (the condition stated in the question); the half-life of NO with ozone in
large excess at a stated O<sub>3</sub> mixing ratio (pseudo-first-order, integrated); the time for blood
alcohol to fall from a chosen level to the start of the first-order range at the adult rate, and at the
nontolerant and habitual rates; from a short computed data table, which plot is straight and the rate
constant from its slope (Math skill: logarithms and slopes); ∫d*x*/*x*² carried out for a second-order
decay from a stated [A]<sub>0</sub> to [A]<sub>0</sub>/4 (Math skill, if it helps). Challenges 1–3, for
example: A + B with unequal starting concentrations (NO + O<sub>3</sub> with chosen mixing ratios): the
integrated law by partial fractions, given as a guided derivation, and the comparison with the
pseudo-first-order approximation at a 10-to-1 ratio; how the stated uncertainty of the carbon-14
half-life (30 years) changes an age near 10,000 years, done by computing the age with the two ends of
the half-life range (no error-propagation formulas, which stay out of the book); ethanol elimination
from a chosen high level with zero order down to the switch concentration and first order below it, the
first-order *k* chosen so the rate is continuous at the switch, and the total time to fall to a stated
low level. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(medicine and pharmacy, archaeology and earth science, the atmosphere, the laboratory). Avoid
2 NO<sub>2</sub> → N<sub>2</sub>O<sub>4</sub> as a decay (flag N3), the overall decomposition of
N<sub>2</sub>O<sub>5</sub> (flag N2), iodine-131 and ibuprofen (Chapter 0), the technetium nuclides and
lactose (10.3), and temperature dependence (10.4).

**Orchestrator note (2026-11-13):** formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and tables, with more digits only where a calculation needs them, and the text says so where it happens (formatting §7, editor-in-chief 2026-11-13).
