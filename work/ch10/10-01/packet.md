# Section packet: 10.1 Measuring how fast a reaction runs

Chapter 10 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapter 0 is being
written at the same time as Chapter 10. You work only in your sandbox `sandboxes/s101/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 10.2–10.5 are written at the same
time in `sandboxes/s102/` … `s105/`; the orchestrator merges all five into `book/` afterward. In SB,
Chapters 1–9 are real; Chapter 0 and the other four Chapter 10 sections are heading-only
placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md` if it exists,
otherwise `writer_common_v3.md`; where this packet and the rule files differ, the rule files win.
Part II belongs to semester 1, and quantum mechanics stays out (outline header).

## 1. Assignment

- **Section:** 10.1 *Measuring how fast a reaction runs*, Chapter 10 *Reaction rates and the steps
  behind them*, the first of five.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 550 words on the rate of reaction and its definition through the
  stoichiometric numbers (with the tangent and its Math note); 450 on rate laws, orders and the rate
  constant; 300 on the misconception; 350 on units of *k* (Math note, molecule units); 450 on following
  a reaction and on fast reactions; 650 on the method of initial rates with the log–log plot and the
  Worked example; 450 on isolation and pseudo-first-order conditions with the In practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 10.1 | Measuring how fast a reaction runs | 4 | Rate of reaction *v* defined through the stoichiometric numbers, so it is the same for every species; rate laws, partial and overall orders, the rate constant and its units; orders come from experiment, not from the balanced equation; following a reaction (absorbance, pressure, conductivity); fast reactions by stopped flow and flash photolysis, in words; method of initial rates; isolation and pseudo-first-order conditions | The derivative as the slope of a tangent (instantaneous rate); units of *k* by dimensional analysis; order as the slope of a log–log plot |

  The title was renamed by the title check (it was "How fast a reaction runs: rates and rate laws",
  close to Atkins 17A "Rate laws and rate constants" and Engel & Reid 18.3 "Rate Laws"). Keep the
  subsection headings clear of commercial wording: avoid "Rate laws and rate constants", "Rate
  laws", "The rates of chemical reactions", "Monitoring the progress of a reaction", "The rates of
  reactions", "Reaction order", "The determination of the rate law" (Atkins and Engel & Reid headings,
  from memory, not from a checked contents page; the style checker checks). Standard names alone
  ("The method of initial rates", "Flash photolysis") are fine under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better.
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch10_opener.tex` is the
  orchestrator's, do not edit it): "thermodynamics says diamond should turn into graphite and a sugar
  cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
  drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate question
  with its own laws." This section supplies the vocabulary and the measurements every later section
  uses: one rate for a reaction, a rate law with orders and a rate constant found by experiment, and
  the experimental tricks (initial rates, isolation) that pull orders out of data.

## 2. Neighbors

**Who owns what in Chapter 10.** All five sections are written at the same time. In SB the other four
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch10-time}`, `Section~\ref{sec-ch10-sequence}`, `Section~\ref{sec-ch10-arrhenius}`
and `Section~\ref{sec-ch10-mechanisms}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| **Rate of reaction *v* = (1/*ν*<sub>J</sub>) d[J]/d*t* at constant volume, tied to the extent of reaction of Section 3.1 (*v* = (1/*V*) d*ξ*/d*t*), the same for every species; that *v* and *k* depend on how the equation is written (one sentence: halving the coefficients doubles *v*); the instantaneous rate as the slope of a tangent (Math note) and the initial rate; rate laws *v* = *k*[A]<sup>*α*</sup>[B]<sup>*β*</sup>…, partial and overall orders, the rate constant; orders come from experiment (the misconception); units of *k* by dimensional analysis (Math note), including the conversion between molecule cm⁻³ units and mol L⁻¹ units, which the other sections cite; following a reaction by absorbance, pressure and conductivity; fast reactions by flow mixing (stopped flow) and flash photolysis, in words, with their time scales; the method of initial rates (2 NO + O<sub>2</sub>, rates computed from its rate law); order as the slope of a log–log plot (Math note on logarithms of products and powers); isolation and pseudo-first-order conditions, *k*<sub>obs</sub> (OH + CH<sub>4</sub> in excess methane, In practice)** | **10.1** |
| First-order decay, separating variables (Math note), ∫d*x*/*x* and ∫d*x*/*x*², the exponential as the solution, half-life ln 2/*k*, the semi-log plot (Math note; ln of an exponential); second order 2A → products (the factor 2 from *v*) and A + B; zero order (a saturated enzyme or surface, in words; ethanol); telling the order from linear plots; the half-life misconception; radiocarbon dating, drug elimination (amoxicillin); N<sub>2</sub>O<sub>5</sub> dissociation with NO<sub>3</sub> removed; NO + O<sub>3</sub> as the second-order case. The integrated form of the pseudo-first-order decay (the exponential) is 10.2's | 10.2 |
| A ⇌ B first order both ways (trial exponential), relaxation with *k*<sub>f</sub> + *k*<sub>r</sub>, relaxation time *τ*; *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and the link to Section 8.1 (lactose mutarotation; N<sub>2</sub>O<sub>4</sub>); temperature-jump relaxation in words (Eigen's time resolution; water's H⁺ + OH⁻ relaxation); consecutive A → B → C, *t*<sub>max</sub>; the rate-determining step (term); the Euler method; the <sup>99</sup>Mo → <sup>99m</sup>Tc generator | 10.3 |
| The Arrhenius equation, *E*<sub>a</sub> and *A*, the Arrhenius plot (OH + CH<sub>4</sub> data of Berg et al.), *E*<sub>a</sub> from two temperatures; the energy profile in words; *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy; "rates double every 10 K" (misconception); curved plots and negative activation energies (2 NO + O<sub>2</sub>) | 10.4 |
| Elementary reactions and molecularity, the rate law of an elementary step (the one case where orders follow from coefficients); mechanisms and intermediates; pre-equilibrium (2 NO + O<sub>2</sub>); the steady-state approximation; the H<sub>2</sub> + Br<sub>2</sub> chain (Worked example: where its half order comes from); Lindemann–Hinshelwood (N<sub>2</sub>O<sub>5</sub> falloff); agreement with a rate law does not prove a mechanism (misconception) | 10.5 |

So in this section: own the definitions; do not integrate any rate law (10.2), do not treat temperature
(10.4) or mechanisms (10.5). When you need "the concentration falls as the reaction runs", show it in
the tangent figure from a curve the script computes, and say only that it is computed from the rate law.
Number the definition of *v* (suggested `eq-ch10-rat-rate`), the general rate law (`eq-ch10-rat-law`),
the log form used for the log–log plot (`eq-ch10-rat-log`) and the pseudo-first-order rate constant
(`eq-ch10-rat-pseudo`); the other sections will cite them after the merge.

**Chapter 10's shared examples, so that no calculation is done twice.** Yours: 2 NO + O<sub>2</sub> →
2 NO<sub>2</sub> for *v* of each species, the initial rates, the log–log plot and the units of a
third-order *k* (10.4 owns its negative activation energy, 10.5 its mechanisms; you state only its
measured rate law and 298 K constant); OH + CH<sub>4</sub> under pseudo-first-order conditions in the
flow tube of Berg et al. (10.4 owns its Arrhenius plot and temperature dependence); the time scales of
flow mixing and flash photolysis (Eigen and Porter; the relaxation-method time scale is 10.3's); the
**form** of the H<sub>2</sub> + Br<sub>2</sub> rate law in the misconception (no rate constants: 10.5
computes them). Others': NO + O<sub>3</sub>, N<sub>2</sub>O<sub>5</sub>, ethanol, amoxicillin and
carbon-14 (10.2); lactose, H⁺ + OH⁻, N<sub>2</sub>O<sub>4</sub> and the technetium generator (10.3).

**One set of rules for the whole chapter** (all five packets carry them):

- **Rate convention.** *k* always refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, never to the rate of
  change of one species. For 2A → products, *v* = −½ d[A]/d*t* = *k*[A]². The registry's rate
  constants follow the same IUPAC convention (`work/ch10/registry_values.md`, "Rate convention"). Every
  *k* is printed with its reaction written out.
- **Units.** Concentrations in mol L⁻¹; first-order *k* in s⁻¹ (or min⁻¹, h⁻¹ where the time scale
  calls for it); second-order in L mol⁻¹ s⁻¹. Gas-phase atmospheric rate constants are stored and may
  be printed in the atmospheric chemists' unit cm³ molecule⁻¹ s⁻¹ (cm⁶ molecule⁻² s⁻¹ for third order),
  written in math mode (`$\mathrm{cm^3\,molecule^{-1}\,s^{-1}}$`, there is no siunitx unit for
  molecule), always with the reaction and, at first use in a section, the mol L⁻¹ value beside it.
  This section explains the conversion, *k*(L mol⁻¹ s⁻¹) = *k*(cm³ molecule⁻¹ s⁻¹) × *N*<sub>A</sub>/(1000
  cm³ L⁻¹), and the others cite it in a clause. Never "M" as a unit.
- **Values at 298 K** are the stored preferred values (`*.k_298_iupac`) where they exist; the Arrhenius
  expressions are 10.4's tool for other temperatures. (For 2 NO + O<sub>2</sub> the stored
  2.0 × 10⁻³⁸ and the expression's 1.95 × 10⁻³⁸ differ within the evaluation's reliability; you use
  the stored 298 K value.) IUPAC values are for "298 K": write 298 K, not 298.15 K.
- **Generated data.** No open concentration–time points or initial-rate data sets exist in the
  registry. Curves and rates computed from a measured rate law and a registry *k* are labeled so in the
  caption and text ("computed from the measured rate law"), never "measured"; no added noise.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; rate constants keep the figures the source gives (mostly two); large and small values go into
  scientific notation in math mode with the mantissa and exponent as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **3.1** (`sec-ch03-transitions`) defines and `\term`s the **stoichiometric number** *ν*<sub>B</sub>
  (negative for reactants) and the **extent of reaction** *ξ* with Δ*n*<sub>B</sub> =
  *ν*<sub>B</sub>Δ*ξ*. Your definition *v* = (1/*V*) d*ξ*/d*t* = (1/*ν*<sub>J</sub>) d[J]/d*t* builds on
  it: cite 3.1, do not `\term` either again. 8.1 (`sec-ch08-constant`) uses the same *ξ*.
- **5.1** (`sec-ch05-gibbs`) has the Common misconception that a negative Δ<sub>r</sub>*G*° promises a
  fast reaction, with diamond and nitric oxide as its cases. The chapter opener carries diamond; do not
  repeat 5.1's argument or its numbers. One clause citing 5.1 is the most you need.
- **8.2** (`sec-ch08-shifting`) says in passing that a catalyst speeds the forward and reverse
  reactions alike and that for one elementary step the concentration equilibrium constant is the ratio
  of the rate constants. That is 10.3's to deliver; leave it alone.
- **1.1** (`sec-ch01-ideal`) owns *pV* = *nRT* and partial pressures, which you need for following a
  gas reaction by its pressure (cite, one clause).
- **8.3** (`sec-ch08-solution`) has the Math note on base-10 and natural logarithms. For the log–log
  plot either base works; say once that the base does not change the slope.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) is
planned to review the derivative as a slope "and a rate" with "a reaction rate from a concentration
curve" as its picture, and logarithm rules. Your Math notes stand on their own (one to four sentences
each); you may add "(Section~\ref{sec-ch00-calculus} reviews derivatives)" once. Never cite its
content, figures or numbers.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard states;
  because enthalpy is a state function, they change sign when a process is reversed and add as their
  equations add."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 8.1 (`sec-ch08-constant`): "A reacting mixture moves downhill in Gibbs energy until the slope
  $\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ vanishes, so the standard reaction Gibbs energy
  fixes the equilibrium constant, $K=\exp(-\Delta_\mathrm{r}G^\circ/RT)$."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, delivered by its target: the natural one is in the misconception, that
Section~\ref{sec-ch10-mechanisms} derives the half order of H<sub>2</sub> + Br<sub>2</sub> from its
steps (10.5's Worked example delivers it). Do not also point to 10.2 for the exponential decay of OH:
say that the experiment measures the rate constant *k*<sub>obs</sub> of the OH decay and leave the
shape of the curve unstated. Nothing beyond Chapter 10.

**Later chapters** (no pointers): 11.1 collision theory and the activated complex; 11.2 catalysts and
Michaelis–Menten; 11.3 oscillating reactions; 12.2 diffusion-controlled rate constants. Photochemistry
(quantum yields) is Chapter 21's: describe flash photolysis by what it does (a short, intense flash
makes a reactive species at a known instant), not by quantum yields or excited states.

## 3. Prerequisites the reader brings

General chemistry: average and instantaneous rates, rate laws with orders found from tables of initial
rates, first-order half-lives, the idea of a mechanism; the Beer–Lambert law in words (absorbance
proportional to concentration). Calculus: the derivative (two semesters; Chapter 0 is the refresher).
Chapter 1: *pV* = *nRT*, partial pressures, number density *N*/*V* (1.1, 1.2). Chapter 3: stoichiometric
numbers and the extent of reaction (3.1). Chapters 5 and 8: thermodynamics says where a reaction ends,
not how fast it gets there (5.1, 8.1).

## 4. Notation (`spec/notation.md`)

**Listed:** ***v*** rate of reaction (§4), ***k*** rate constant (§4), ***t*<sub>1/2</sub>** (only if
you mention a half-life; 10.2 owns it), ***ξ*, *ν*<sub>B</sub>** (§3), ***c*<sub>B</sub> or [B]**
amount concentration (§3), ***k*<sub>B</sub>**, ***N*<sub>A</sub>**, ***R***, ***T***, ***p***, ***V***.

**Not in notation.md; use these forms and list them in your note** (all five Chapter 10 writers use
the same forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- **[J]** for the amount concentration of species J in mol L⁻¹, the species label upright inside the
  brackets (`[\mathrm{NO}]`, `[\mathrm{O_2}]`); generic species A, B, C upright (`[\mathrm{A}]`).
- ***ν*<sub>J</sub>** with J as the generic species label (`\nu_\mathrm{J}`), because in Chapter 10
  A and B name species; it is 3.1's *ν*<sub>B</sub> with another label (9.3 used J the same way).
- **[J]<sub>0</sub>** initial concentration (subscript zero), ***v*<sub>0</sub>** initial rate.
- **Partial orders *α*, *β*** in *v* = *k*[A]<sup>*α*</sup>[B]<sup>*β*</sup> (not *a*, *b*, which are
  the van der Waals constants and activities; not *m*, *n*, because *n* is the amount of substance); the
  overall order written as *α* + *β* or in words.
- ***k*<sub>obs</sub>** (`k_\mathrm{obs}`), the rate constant an experiment measures under isolation,
  here *k*<sub>obs</sub> = *k*[CH<sub>4</sub>] (10.5 uses the same symbol for a composite constant). The
  OH loss without methane (Berg's "zero decay", 2.5 s⁻¹) is described in words or as
  *k*<sub>loss</sub>; do not write it *k*<sub>0</sub>, which 10.5 uses for a low-pressure limit.

**Collisions:**

- ***v* rate against *v* speed** (1.2 writes molecular speeds *v*, *v*<sub>mean</sub>): never write a
  speed symbol in this section; speeds, if any, in words.
- ***k* against *k*<sub>B</sub>:** Boltzmann's constant always carries its subscript (number density
  *N*/*V* = *p*/*k*<sub>B</sub>*T* in the methane conversion).
- **Absorbance in words.** Do not write *A* for absorbance or *ε* for the molar absorption coefficient:
  *A* is the pre-exponential factor in 10.4 and a species label throughout the chapter, and *ε* is
  Chapter 1's Lennard-Jones well depth. "The absorbance, which is proportional to the concentration of
  the absorbing species (the Beer–Lambert law of general chemistry)" is enough.
- **Species A upright against quantity *A* italic**; you need only the species.
- ***K*** is not needed here; if the kelvin unit and a constant meet, follow 9.2's rule (alt text says
  "equilibrium constant" in words, "kelvin" spelled out).
- **Subscript 0** means initial in this section ([J]<sub>0</sub>, *v*<sub>0</sub>).
- ***α*** here is a partial order, not Chapter 2's expansion coefficient (different chapter, never the
  same section).

**Terms** (`\term` once each): rate of reaction, rate law, rate constant, order (with "partial order"
and "overall order" defined in the same sentence or the next), initial rate, method of initial rates,
stopped flow (or "flow method"), flash photolysis, isolation method, pseudo-first-order. Do not
`\term` extent of reaction or stoichiometric number (3.1), half-life (10.2), rate-determining step
(10.3), elementary reaction or mechanism (10.5).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 10 values are in the registry (merged 2026-11-13) under the new top-level group
`kinetics`. Read **in full** `work/ch10/registry_values.md` (the keys and the derivations the registry
agent checked) and the registry numbers check `work/ch10/flags_registry.json` (0 errors, 5 should-fix,
3 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). The should-fix findings, for orientation: N1 the N<sub>2</sub>O<sub>5</sub>
*K*<sub>c</sub> key is a room-temperature value, not a ratio of the stored rate constants; N2 the
N<sub>2</sub>O<sub>5</sub> half-life of seconds holds only with NO<sub>3</sub> scavenged; N3 the
NO<sub>2</sub> dimerization half-life ignores the fast reverse reaction; N4 carbon-14 is stored twice
(use `nuclides.C-14.half_life`); N5 two source locators in the Eigen entries (values are right). None
changes your numbers; N7 (the Berg table is 14 measurements at seven nominal temperatures per canister,
not "14 temperatures") matters if you describe that experiment.

Your keys:

- `kinetics.NO_O2_termolecular.k_298_iupac` (2 NO + O<sub>2</sub>, *v* = *k*[NO]²[O<sub>2</sub>], in
  cm⁶ molecule⁻² s⁻¹): convert in the script to L² mol⁻² s⁻¹ (×*N*<sub>A</sub>²/10⁶). Do not use its
  Arrhenius expression (10.4's).
- `kinetics.OH_CH4.berg_2024_methane_mixing_ratio` (63 ppmv), `berg_2024_zero_decay` (2.5 s⁻¹),
  `berg_2024_arrhenius` (its `k_294`, 6.1 × 10⁻¹⁵ cm³ molecule⁻¹ s⁻¹), and `constants.k_B`. The flow
  tube's pressure ("about 1000 hPa") and temperature (294 K) appear only in the entries' conditions
  and derive texts, not as values: add them as stored values with the source page (Berg et al. 2024,
  Table 1 and p. 13720) and say so in your note, rather than typing them. The OH concentration is not
  stored; state the condition [CH<sub>4</sub>] ≫ [OH] without a number for OH.
- `kinetics.fast_reaction_methods.flow_mixing_time_eigen` (about 1 ms) and
  `flash_photolysis_time_resolution_porter` (about 1 ms with the first apparatus, about 1 μs later, about
  1 ns by 1967). These are order-of-magnitude statements of 1967; print them as "about". Leave
  `relaxation_time_resolution_eigen` to 10.3. No commercial stopped-flow dead time is stored; do not
  quote one.
- `constants.N_A` for every unit conversion; `materials.dry_air.composition` for the O<sub>2</sub>
  mole fraction of air if a Practice item or Challenge needs it.

**Missing, and how to handle it.** No open initial-rate data set exists for any reaction: compute the
initial rates of 2 NO + O<sub>2</sub> at concentrations you choose (set in the script, printed through
`\val`) from *v*<sub>0</sub> = *k*[NO]<sub>0</sub>²[O<sub>2</sub>]<sub>0</sub> with the registry *k*, and
say so in the table caption and the text. No measured concentration–time curve is stored: the tangent
figure is computed from the same rate law (the script may integrate it numerically or, for
[NO]<sub>0</sub> = 2[O<sub>2</sub>]<sub>0</sub>, in closed form; the text does not show how). Choose
concentrations of a few mmol L⁻¹ so that the time scale is tens of seconds (check in the script).

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s101-…}` from `compute/ch10/ch10_01.py`. Values earlier chapters printed are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and
* as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **The derivative as the slope of a tangent** (instantaneous rate), where *v* is first defined. A
   concentration plotted against time has at each instant a slope, the limit of Δ[J]/Δ*t* over ever
   shorter intervals; the tangent touching the curve at that instant has that slope; its units are
   mol L⁻¹ s⁻¹. The initial rate is the slope at *t* = 0. Tie it to the tangent figure. One to four
   sentences.
2. **Units of *k* by dimensional analysis**, where the rate constant is introduced. *v* always has
   units mol L⁻¹ s⁻¹; dividing by the concentration factors of the rate law leaves the units of *k*,
   (mol L⁻¹)<sup>1−(*α*+*β*)</sup> s⁻¹, so s⁻¹ for first order, L mol⁻¹ s⁻¹ for second, L² mol⁻² s⁻¹
   for third. The molecule-unit conversion follows in the text with one number (the 2 NO + O<sub>2</sub>
   constant in both units). Brief: a Math note on the bookkeeping, not on SI.
3. **Order as the slope of a log–log plot**, where the initial-rate data are analyzed. The logarithm of
   a product is the sum of the logarithms, and the logarithm of a power is the exponent times the
   logarithm, so ln *v*<sub>0</sub> = ln(*k*[O<sub>2</sub>]<sub>0</sub><sup>*β*</sup>) +
   *α* ln[NO]<sub>0</sub>: at fixed [O<sub>2</sub>]<sub>0</sub> a plot of ln *v*<sub>0</sub> against
   ln[NO]<sub>0</sub> is a straight line of slope *α*; from two runs, *α* = ln(*v*<sub>2</sub>/*v*<sub>1</sub>)/ln([NO]<sub>2</sub>/[NO]<sub>1</sub>).
   Logarithms of quantities with units: take them of the ratio to a unit (ln(*v*<sub>0</sub>/(mol L⁻¹ s⁻¹))),
   as axis labels do; one clause. This is the chapter's Math note on the rules of logarithms; Sections
   10.2 and 10.4 cite it.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch08_01.tex` (a definition built on the extent of reaction; a Math note on exponentials and
logarithms), `book/src/ch06_03.tex` (a straight-line plot of a logarithm and how its slope is read),
`book/src/ch01_02.tex` (a figure whose caption states the finding, with alt text and a long description
through `\val`; the misconception box), `book/src/ch08_04.tex` (a table with a marked header row,
`tab-ch08-cmp-nh3`), their practice and solution files, and `book/compute/ch08/ch08_01.py`. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9. The
voice file's §5 sample includes a cooking story and the Everest egg; do not borrow them or their
settings.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch10_01.tex` | replace the placeholder; starts `\section{Measuring how fast a reaction runs}\label{sec-ch10-rates}` (numbers as 10.1) |
| `SB/src/ch10_01_…` (Practice and Challenges; see below) | the section's Practice items and Challenges |
| `SB/src/ch10_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch10/ch10_01.py` | every number; writes `SB/compute/out/ch10_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch10_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch10/10-01/draft/writer_note.md` | your note |

**Practice items and Challenges.** The editor-in-chief renamed the end-of-chapter sets on 2026-11-12:
exercises are now **Practice** items (printed P10.n) and problems **Challenges** (printed C10.n). A
conversion of macros, file names and label prefixes is being made in `book/` now; its record will be
`work/practice_challenges_conversion.md`. Read it before you write your set. If it exists, use exactly
the file name, macros and label prefixes it names (seen in `book/src` mid-conversion on 2026-11-13:
file `ch09_02_practice.tex`, `\practicegroup{sec-…}`, `\practiceitem{prc-ch09-nrn-…}{…}`,
`\challengeitem{chl-ch09-nrn-…}{…}`; the record, not this list, is authoritative). If it does not exist
when you start, write the old forms (`SB/src/ch10_01_exercises.tex`, `\exgroup{sec-ch10-rates}`,
`\exercise{exr-ch10-rat-…}`, `\problem{exr-ch10-rat-…}`); they are converted afterward. Say in your
note which you used. In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `rat-`: `eq-ch10-rat-…`, `fig-ch10-rat-…`,
`tab-ch10-rat-…`, `ex-ch10-rat-…`, `der-ch10-rat-…`, and the Practice and Challenge labels with the
prefixes above. `\val` keys start with `s101-`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch10.tex`, the placeholders
for 10.2–10.5, the opener, Chapters 0–9, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command (a unit macro for molecule, for example), ask in your note and write the unit in math mode
meanwhile. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`
and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s101/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch10\.S1|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
practice and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s101/book_print.pdf --pages
a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of
the text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s101/src/ch10_01.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the
Write and Edit tools. The definition chain *v* = (1/*V*) d*ξ*/d*t* = (1/*ν*<sub>J</sub>) d[J]/d*t*, the
three species rates of 2 NO + O<sub>2</sub>, the log form of the rate law and the unit conversion are
wide: set them as `align` lines and check the 320 px reflow. The initial-rate table needs a marked
header row and quantity-calculus headings ([NO]<sub>0</sub>/(mmol L⁻¹), *v*<sub>0</sub>/(mol L⁻¹ s⁻¹)
or a power of ten in the heading); check that its numeric cells right-align in HTML. Check that MathML
reads [NO] (brackets and upright formula), *ν*<sub>J</sub> and the molecule units sensibly. Wait for
every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **The rate of a reaction, as text with the tangent Math note.** Lead with a concrete case: nitric
  oxide from a hot exhaust meets air and turns brown as NO<sub>2</sub> forms, with one number (from the
  script: the initial rate, or the time for half the O<sub>2</sub> to be used, in the mixture of the
  figure). Each species changes at its own pace, d[NO]/d*t* = 2 d[O<sub>2</sub>]/d*t*, so a rate that
  belongs to the reaction divides by the stoichiometric number: *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, which
  at constant volume is (1/*V*) d*ξ*/d*t* with 3.1's extent. The sign of *ν*<sub>J</sub> makes *v*
  positive for reactants and products alike. Notice that *v* depends on how the equation is written:
  for NO + ½ O<sub>2</sub> → NO<sub>2</sub> it doubles, and *k* with it (one sentence; this is why every
  *k* in the chapter comes with its equation). The tangent figure; the initial rate.
- **Rate laws, orders, the rate constant and its units.** *v* = *k*[A]<sup>*α*</sup>[B]<sup>*β*</sup>
  for many reactions, with partial orders *α*, *β* and overall order *α* + *β*; orders need not be
  integers, and some rate laws are not products of powers at all (one clause). The units Math note; then
  2 NO + O<sub>2</sub>: *v* = *k*[NO]²[O<sub>2</sub>], third order overall, *k* at 298 K in
  cm⁶ molecule⁻² s⁻¹ and in L² mol⁻² s⁻¹ (a quick example or a sentence; the conversion through
  *N*<sub>A</sub>).
- a **Common misconception**, worded as the wrong idea: "Many students read the orders of a rate law
  from the coefficients of the balanced equation." Reply: H<sub>2</sub> + Br<sub>2</sub> → 2 HBr has
  coefficients 1 and 1, but its rate law at the start is *v* = *k*[H<sub>2</sub>][Br<sub>2</sub>]<sup>1/2</sup>,
  and once HBr has built up the rate law is not a product of powers at all (state the full form in words
  or display it unnumbered: HBr appears in a denominator); doubling [Br<sub>2</sub>] raises the initial
  rate by a factor of 2<sup>1/2</sup> (from the script), not 2. For 2 NO + O<sub>2</sub> the orders do
  equal the coefficients, which the equation alone could not have told us. Orders are measured; only
  for a single elementary step do they follow from the equation, and Section 10.5 derives the half order
  of H<sub>2</sub> + Br<sub>2</sub> from its steps (your one forward pointer, if you spend it). No rate
  constants for H<sub>2</sub> + Br<sub>2</sub>.
- **Following a reaction, as text.** Any property that changes with the extent will do. Absorbance
  (NO<sub>2</sub> is brown, so its formation can be followed by the light it absorbs; absorbance in
  words, proportional to concentration). Pressure, for a gas reaction that changes the amount of gas: for
  2 NO + O<sub>2</sub> → 2 NO<sub>2</sub> at constant *V* and *T*, three moles of gas become two, so
  d*p*/d*t* = −*RT v* (from *pV* = *nRT*, Section 1.1; derive in two lines, it is a nice use of *ξ*).
  Conductivity, for a reaction in solution that makes or consumes ions (one sentence, a named example
  without numbers is fine, for instance the hydrolysis of an alkyl halide that releases H⁺ and a halide
  ion). Fast reactions, in words, each with its time scale from the registry: mixing two solutions in a
  flow apparatus and stopping the flow (stopped flow) reaches about a millisecond, set by how fast the
  solutions mix; flash photolysis starts the reaction with a short flash of light instead, which needs no
  mixing, and reached about a microsecond and then about a nanosecond by 1967. No history beyond what
  the numbers need: if you name Eigen or Porter, the names and dates need a checked source in the
  registry's `history` section (`spec/style_guide.md` §10); otherwise leave the names out. No
  historical image.
- a **Worked example**: the orders and rate constant of 2 NO + O<sub>2</sub> by the method of initial
  rates. A table (`tab-ch10-rat-initial`) of three or four runs at 298 K with chosen initial
  concentrations and their initial rates, computed from the measured rate law and said so in the caption.
  Method: hold [O<sub>2</sub>]<sub>0</sub> and change [NO]<sub>0</sub>, take the ratio of rates and its
  logarithm (Math note 3) to get *α*; the same for *β*; then *k* from any run, with its units. What the
  student would ask: why two runs with only one concentration changed? Your turn: a further run with
  both concentrations changed, predict *v*<sub>0</sub> (answer in brackets).
- **The log–log plot, as text before or after the example.** Figure 2: ln *v*<sub>0</sub> against
  ln[NO]<sub>0</sub> at fixed [O<sub>2</sub>]<sub>0</sub> and ln *v*<sub>0</sub> against
  ln[O<sub>2</sub>]<sub>0</sub> at fixed [NO]<sub>0</sub>: straight lines of slopes 2 and 1. With real
  data the points scatter and the slope comes from a fit; here they lie on the lines because they were
  computed (one sentence, candidly).
- **Isolation and pseudo-first-order conditions, as text before the box.** When one reactant is in large
  excess its concentration barely changes, so *v* = *k*[OH][CH<sub>4</sub>] behaves as
  *v* = *k*<sub>obs</sub>[OH] with *k*<sub>obs</sub> = *k*[CH<sub>4</sub>]; measuring *k*<sub>obs</sub> at
  several excess concentrations gives *k* as the slope (Eq. `eq-ch10-rat-pseudo`). The orders of a
  reaction with several reactants are found one at a time this way.
- an **In practice** box (`\begin{practice}{…}`): how fast OH removes methane, measured in a flow tube.
  Berg et al. made OH by laser flash photolysis in synthetic air at about 1 bar with methane at 63 ppmv,
  far in excess of OH (the registry entries' conditions), and followed the OH by its fluorescence. The
  number: [CH<sub>4</sub>] = *x p*/(*k*<sub>B</sub>*T*) in molecule cm⁻³, then *k*<sub>obs</sub> =
  *k*[CH<sub>4</sub>] plus the OH loss without methane, against which the measured decay is compared
  (registry derive: 9.47 s⁻¹ and 11.97 s⁻¹; recompute). One sentence on why the atmosphere cares: OH is
  the main sink of methane (stated without a lifetime, which is not stored). 10.4 uses the same paper's
  temperature series; do not plot or discuss temperature here.

Box count: Common misconception, Worked example, In practice, plus three Math notes; no two of a type
adjacent.

**History.** None needed, and no historical image.

Figures (two):

1. **The rate as a slope** (`fig-ch10-rat-tangent`): [NO<sub>2</sub>] (or [O<sub>2</sub>]) against time
   for one 2 NO + O<sub>2</sub> mixture at 298 K, computed from the measured rate law, with the tangent
   at *t* = 0 (the initial rate) and at one later time, each labeled with its slope on the plot. Message:
   the rate is the slope of the tangent, and it falls as the reactants are used up. Axes "Time, *t*/s" and
   "Concentration, [NO<sub>2</sub>]/(mmol L⁻¹)". Brand colors (`spec/figures_and_accessibility.md` §3),
   curve solid, tangents dashed; labels on the plot.
2. **Order as a slope** (`fig-ch10-rat-loglog`): the two series of the Worked example on log–log axes
   (log scales labeled in decades, or ln values), with distinct markers and dash patterns and the
   slopes 2 and 1 written on the plot. Message: on log–log axes the initial rate rises along a straight
   line whose slope is the order.

Each figure with caption (finding first; "computed from the measured rate law" in the caption), alt text
and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the rates of change of every species from *v* for a stated
reaction and a stated rate (ammonia synthesis in a converter, or the combustion of methane), and *v*
when the equation is written with halved coefficients; the units of *k* for orders zero to three, and
the conversion of a stored second-order atmospheric constant (OH + CH<sub>4</sub> at 298 K,
`k_298_iupac`) to L mol⁻¹ s⁻¹; an order from two initial rates at two concentrations by logarithms
(Math skill), for a reaction other than your Worked example's (for example NO + O<sub>3</sub>, with
initial rates computed from *v* = *k*[NO][O<sub>3</sub>] and its `k_298_iupac`, said so; no half-life,
which is 10.2's); the pressure change d*p*/d*t* of a 2 NO + O<sub>2</sub> mixture in a closed vessel at a
stated initial rate; *k*<sub>obs</sub> for OH in the flow tube at a different methane mixing ratio, and
the methane mixing ratio needed for a stated *k*<sub>obs</sub>; which method (absorbance, pressure,
conductivity) would follow a stated reaction and why. Challenges 1–3, for example: oxidation of nitric
oxide in air, isolated by the large excess of O<sub>2</sub>: the pseudo-second-order constant
*k*[O<sub>2</sub>] in air at 1 bar and 298 K (`materials.dry_air.composition`) and the initial fractional
rate *v*/[NO] at two NO levels, one typical of an exhaust stack and one of city air (chosen, stated as
illustrative), showing that the third order makes oxidation fast only at high NO; the units of a
rate constant of order 3/2 (the H<sub>2</sub> + Br<sub>2</sub> form) and what the half order does to an
initial-rate test; designing an isolation experiment for 2 NO + O<sub>2</sub> that measures the order in
NO alone, with the excess factor needed to keep [O<sub>2</sub>] within 1 percent of its start while
half the NO reacts. Each with a full worked solution whose numbers come from the compute script. Vary
contexts (the atmosphere, engines and industry, the laboratory, solutions). Avoid integrated rate
laws and half-lives (10.2), temperature dependence (10.4), mechanisms (10.5), and the examples the
other sections own (§2).

**Orchestrator note (2026-11-13):** formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and tables, with more digits only where a calculation needs them, and the text says so where it happens (formatting §7, editor-in-chief 2026-11-13).
