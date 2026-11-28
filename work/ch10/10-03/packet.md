# Section packet: 10.3 Reactions that run both ways or in sequence

Chapter 10 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapter 0 is being
written at the same time as Chapter 10. You work only in your sandbox `sandboxes/s103/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 10.1, 10.2, 10.4 and 10.5 are written
at the same time in `sandboxes/s101/`, `s102/`, `s104/` and `s105/`; the orchestrator merges all five
into `book/` afterward. In SB, Chapters 1–9 are real; Chapter 0 and the other four Chapter 10 sections
are heading-only placeholders. Your prompt carries the common block
`work/prompts/writer_common_v4.md` if it exists, otherwise `writer_common_v3.md`; where this packet
and the rule files differ, the rule files win. Part II belongs to semester 1, and quantum mechanics
stays out (outline header).

## 1. Assignment

- **Section:** 10.3 *Reactions that run both ways or in sequence*, Chapter 10 *Reaction rates and the
  steps behind them*, the third of five.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 700 words on A ⇌ B (rate equation, trial exponential with its Math
  note, relaxation and *τ*, lactose); 350 on *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and the link to
  Section 8.1 (N<sub>2</sub>O<sub>4</sub>); 300 on the misconception; 350 on the Worked example; 300 on
  temperature-jump relaxation; 600 on consecutive reactions, *t*<sub>max</sub> and the rate-determining
  step with the In practice box; 600 on the Euler method (Math note, the steps in a table, the figure).
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 10.3 | Reactions that run both ways or in sequence | 4 | Reversible first-order reaction A ⇌ B: relaxation toward equilibrium with rate constant *k*<sub>f</sub> + *k*<sub>r</sub>; *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and the link to Section 8.1; temperature-jump relaxation, in words; consecutive reactions A → B → C, the maximum of the intermediate and the time it is reached; the rate-determining step | A linear first-order differential equation solved with a trial exponential; integrating coupled rate equations numerically, step by step (Euler; static code and a figure, a candidate for the interactives pass) |

  **Static code is not possible either.** The book has no code environment (no listings package in the
  tagged build, and the editor-in-chief replaced runnable Python with "static code and a figure", which
  the build cannot typeset yet). So: show the Euler steps in the text, as equations and a short table of
  the first steps with numbers from the script, and in a figure; write no code in the section. Name in
  your writer note where a runnable example would go (which paragraph, what it would let a student
  change: the step size, the rate constants) for the interactives pass.

  The title was kept after the title check (shares topics, not wording, with Atkins 17C and 17E). Avoid
  these Atkins subsection headings (from memory, not from a checked contents page; the style checker
  checks): "First-order reactions approaching equilibrium", "Relaxation methods", "Consecutive
  elementary reactions", "The rate-determining step", "Reactions approaching equilibrium". Standard
  names alone ("The Euler method", "Temperature jump") are fine under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better.
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch10_opener.tex` is the
  orchestrator's, do not edit it): "thermodynamics says diamond should turn into graphite and a sugar
  cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
  drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate question
  with its own laws." This section joins kinetics to Part I: a reaction that runs both ways relaxes to
  the equilibrium of Chapter 8 at a rate set by the sum of its rate constants, and the ratio of the two
  is *K*. It also gives the chapter its first numerical method, which Section 11.3 reuses.

## 2. Neighbors

**Who owns what in Chapter 10.** All five sections are written at the same time. In SB the other four
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch10-rates}`, `Section~\ref{sec-ch10-time}`, `Section~\ref{sec-ch10-arrhenius}` and
`Section~\ref{sec-ch10-mechanisms}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Rate of reaction *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; rate laws, orders, units of *k* (and the molecule-unit conversion); orders come from experiment; following a reaction; stopped flow and flash photolysis (the flow-mixing and flash time scales); initial rates; the log–log plot; isolation and *k*<sub>obs</sub>; the Math note on the derivative as the slope of a tangent | 10.1 |
| First-order decay by separating variables, the exponential as the solution of d*x*/d*t* = −*kx* (Math note), half-life ln 2/*k*, the semi-log plot; second and zero order; telling the order; radiocarbon, amoxicillin, ethanol, NO + O<sub>3</sub>, N<sub>2</sub>O<sub>5</sub> with NO<sub>3</sub> removed | 10.2 |
| **A ⇌ B first order both ways: the rate equation, its solution with a trial exponential (Math note), relaxation toward equilibrium with the rate constant *k*<sub>f</sub> + *k*<sub>r</sub> and the relaxation time *τ* = 1/(*k*<sub>f</sub> + *k*<sub>r</sub>); *K* = *k*<sub>f</sub>/*k*<sub>r</sub> at equilibrium (delivering the sentence of Section 8.2) and the link to *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) of 8.1 (lactose mutarotation; N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> from rate constants against thermochemistry); equilibrium is dynamic (misconception); temperature-jump relaxation in words, with the relaxation-method time resolution and the relaxation time of pure water; consecutive A → B → C, [B](*t*), *t*<sub>max</sub>; the term intermediate; the rate-determining step (term owned here); integrating coupled rate equations by the Euler method (Math note; steps in the text, a table and a figure; no code); the <sup>99</sup>Mo → <sup>99m</sup>Tc → <sup>99</sup>Tc generator (In practice)** | **10.3** |
| The Arrhenius equation and plot, *E*<sub>a</sub> and *A*; the energy profile in words; *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy (it builds on your *K* = *k*<sub>f</sub>/*k*<sub>r</sub>; it owns the N<sub>2</sub>O<sub>4</sub> activation energies); "rates double every 10 K"; curved plots and negative *E*<sub>a</sub> | 10.4 |
| Elementary reactions and molecularity; mechanisms; pre-equilibrium (it uses your rate-determining step and your *K* = *k*<sub>f</sub>/*k*<sub>r</sub> for a fast reversible step); the steady-state approximation (an intermediate whose concentration stays small, the limit of your A → B → C with *k*<sub>2</sub> ≫ *k*<sub>1</sub>: describe that limit, do not name or develop the approximation); H<sub>2</sub> + Br<sub>2</sub>; Lindemann–Hinshelwood | 10.5 |

So in this section: cite 10.1 for *v*, orders and units, and 10.2 for the first-order solution and the
half-life (one clause each). Display *v* and the first-order exponential once, unnumbered, citing them.
Number the A ⇌ B rate equation (suggested `eq-ch10-seq-rev`), its solution (`eq-ch10-seq-relax`),
*τ* (`eq-ch10-seq-tau`), *K* = *k*<sub>f</sub>/*k*<sub>r</sub> (`eq-ch10-seq-k`), [B](*t*) for consecutive
reactions (`eq-ch10-seq-b`), *t*<sub>max</sub> (`eq-ch10-seq-tmax`) and the Euler step
(`eq-ch10-seq-euler`); 10.4, 10.5 and 11.3 will cite them after the merge. The steady-state
approximation is 10.5's: when you discuss *k*<sub>2</sub> ≫ *k*<sub>1</sub>, say that B then stays
small and changes slowly, and stop there.

**Chapter 10's shared examples, so that no calculation is done twice.** Yours: lactose mutarotation
(the A ⇌ B example); N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> as the link to Section 8.1 (its
equilibrium constant from the two rate constants against the JANAF value; 10.4 owns its activation
energies); H⁺ + OH⁻ and the relaxation time of water; the relaxation-method time resolution; the
<sup>99</sup>Mo → <sup>99m</sup>Tc → <sup>99</sup>Tc chain (A → B → C, *t*<sub>max</sub>, the
rate-determining step, the Euler figure). Others': 2 NO + O<sub>2</sub> and OH + CH<sub>4</sub> (10.1,
10.4, 10.5); carbon-14, amoxicillin, ethanol, NO + O<sub>3</sub>, N<sub>2</sub>O<sub>5</sub> (10.2, 10.4,
10.5); H<sub>2</sub> + Br<sub>2</sub> (10.5).

**One set of rules for the whole chapter** (all five packets carry them):

- **Rate convention.** *k* always refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, never to the rate of
  change of one species; the registry follows the same IUPAC convention
  (`work/ch10/registry_values.md`, "Rate convention"). Every *k* is printed with its reaction written
  out. For N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> this matters: the stored recombination constant
  refers to *v* = −½ d[NO<sub>2</sub>]/d*t* = *k*<sub>r</sub>[NO<sub>2</sub>]², so at equilibrium
  *k*<sub>f</sub>[N<sub>2</sub>O<sub>4</sub>] = *k*<sub>r</sub>[NO<sub>2</sub>]² and *K*<sub>c</sub> =
  *k*<sub>f</sub>/*k*<sub>r</sub> without a factor 2.
- **Units.** Concentrations in mol L⁻¹; first-order *k* in s⁻¹, min⁻¹ or h⁻¹ as the time scale calls for
  (h⁻¹ for lactose and technetium); second-order in L mol⁻¹ s⁻¹. Gas-phase rate constants are stored in
  molecule units (cm³ molecule⁻¹ s⁻¹), printed in math mode (`$\mathrm{cm^3\,molecule^{-1}\,s^{-1}}$`)
  with the mol L⁻¹ value beside them at first use, citing 10.1 for the conversion. Never "M" as a unit.
- **Values at 298 K** are the stored preferred values (the 298 K values printed in the entries) where
  they exist; Arrhenius expressions are 10.4's tool. IUPAC values are for "298 K": write 298 K. Eigen's
  and the lactose values are at 25 °C: write "25 °C (298 K)".
- **Generated curves.** Concentration–time curves are computed from the rate constants and labeled so
  ("computed from the measured rate constants"); never "measured"; no added noise.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **8.1** (`sec-ch08-constant`) owns *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) (`eq-ch08-rgk-k`), *Q*, and the
  dinitrogen tetroxide equilibrium as its opening case and Worked example (`ex-ch08-rgk-n2o4`, from JANAF
  formation Gibbs energies). Your link: an elementary reversible step at equilibrium has equal forward
  and reverse rates, so *K* = *k*<sub>f</sub>/*k*<sub>r</sub>; with the stored rate constants for
  N<sub>2</sub>O<sub>4</sub> this gives *K* close to 8.1's (recompute 8.1's *K* in your own script from
  `species.NO2` and `species.N2O4` `dGf_298_g` or the JANAF tables; never read 8.1's `\val` keys).
  8.4 (`sec-ch08-compositions`) also solves an N<sub>2</sub>O<sub>4</sub> equilibrium; do not redo
  compositions.
- **8.2** (`sec-ch08-shifting`) says in passing: "For a single elementary step, whose forward and reverse
  rates are equal at equilibrium, the equilibrium constant written with concentrations is in fact the
  ratio of the forward and reverse rate constants," and that a catalyst speeds both directions alike.
  You deliver the first sentence (derive it; cite 8.2 in a clause); the catalyst is 11.2's.
- **8.1's misconception** is about Δ<sub>r</sub>*G*° at equilibrium, not about dynamic equilibrium, so
  your misconception does not repeat it.
- **8.3** (`sec-ch08-solution`) owns *K*<sub>w</sub> and pH; you use the registry's p*K*<sub>w</sub> at
  25 °C for the ion concentrations of pure water (cite 8.3 in a clause, do not redefine pH).
- **6.3** and **2.4** separated variables; 10.2 owns it in this chapter.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) reviews
derivatives and exponentials. You may cite it once; never its content.

**What Sections 10.1 and 10.2 will establish** (written in parallel; cite only by section label):
10.1: *v*, rate laws, orders, *k* and its units, the molecule-unit conversion, *k*<sub>obs</sub>, and the
Math note on the derivative as the slope of a tangent (your Euler Math note builds on it: cite it in a
clause). 10.2: first-order decay [A] = [A]<sub>0</sub>e<sup>−*kt*</sup> by separating variables, the
Math note that the exponential is the solution of d*x*/d*t* = −*kx* (your trial exponential builds on it),
the half-life ln 2/*k* and the semi-log plot; radioactive decay as first order in plain words.

**Key ideas you build on, verbatim:**

- 8.1 (`sec-ch08-constant`): "A reacting mixture moves downhill in Gibbs energy until the slope
  $\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ vanishes, so the standard reaction Gibbs energy
  fixes the equilibrium constant, $K=\exp(-\Delta_\mathrm{r}G^\circ/RT)$."
- 8.2 (`sec-ch08-shifting`): "Adding or removing a substance and compressing a gas mixture move the
  reaction quotient away from the equilibrium constant, while a change of temperature moves the
  constant itself."
- 8.3 (`sec-ch08-solution`): "Acid constants, solubility products, and the Gibbs energy of ATP
  hydrolysis all follow from $\Delta_\mathrm{r}G^\circ=-RT\ln K$ written with activities; a cell runs on
  its distance from equilibrium."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, delivered by its target, and prefer none. If you spend it, the natural target is
10.4 (that *K* = *k*<sub>f</sub>/*k*<sub>r</sub> ties the temperature dependence of the two rate constants
to the reaction enthalpy, which Section~\ref{sec-ch10-arrhenius} works out) or 10.5 (that a fast
reversible step ahead of a slow one is the pre-equilibrium of Section~\ref{sec-ch10-mechanisms}). Not
both. No pointer to 11.3: the Euler method stands on its own here, and 11.3 will cite you.

**Later chapters** (no pointers): 11.2 catalysts and enzymes; 11.3 oscillating reactions, which simulates
the Brusselator "with the Euler method of Section 10.3" (so write the Euler step in a general form,
d*x*/d*t* = *f*(*x*, *y*, …), not only for A → B → C); 12.2 diffusion-controlled rate constants. Do not
explain why H⁺ + OH⁻ is so fast (diffusion control is 11.1's and 12.2's); the number alone, with "among
the fastest reactions in water", is enough.

## 3. Prerequisites the reader brings

General chemistry: dynamic equilibrium as a phrase, *K* from concentrations, radioactive half-lives,
technetium in medical imaging as a name at most. Calculus: derivatives and the exponential (Chapter 0
is the refresher). Chapter 8: *K* and Δ<sub>r</sub>*G*° (8.1), the remark that *K*<sub>c</sub> =
*k*<sub>f</sub>/*k*<sub>r</sub> for one step (8.2), *K*<sub>w</sub> and pH (8.3). Sections 10.1 and 10.2
(parallel): *v*, rate laws, first-order decay, half-lives, the exponential as the solution of
d*x*/d*t* = −*kx*, the derivative as a slope.

## 4. Notation (`spec/notation.md`)

**Listed:** ***v***, ***k***, ***t*<sub>1/2</sub>** (§4), ***K*** thermodynamic (dimensionless)
equilibrium constant, ***Q*** (§3), Δ<sub>r</sub>*G*° (§1), ***ξ***, ***ν*<sub>B</sub>** (§3),
***c*<sub>B</sub> or [B]** (§3), ***k*<sub>B</sub>**, ***R***, ***T***, ***p*°** = 1 bar.

**Not in notation.md; use these forms and list them in your note** (all five Chapter 10 writers use
the same forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- **[J]**, **[J]<sub>0</sub>** (initial), **[J]<sub>eq</sub>** (at equilibrium, upright eq), species
  labels upright; ***ν*<sub>J</sub>** with J as the generic label.
- ***k*<sub>f</sub>, *k*<sub>r</sub>** (`k_\mathrm{f}`, `k_\mathrm{r}`), the forward and reverse rate
  constants of one reversible reaction. Here f means forward, not final (notation.md's subscripts i, f
  for initial and final states) and not formation (Δ<sub>f</sub>); write initial values with subscript
  0, never i, in this section, so f has one meaning. The lactose paper writes *k*<sub>α</sub>,
  *k*<sub>β</sub>: name that once if you quote it, then use *k*<sub>f</sub>, *k*<sub>r</sub>.
- ***k*<sub>1</sub>, *k*<sub>2</sub>** for the two steps of A → B → C (10.5 adds *k*<sub>−1</sub> for the
  reverse of step 1).
- ***τ*** = 1/(*k*<sub>f</sub> + *k*<sub>r</sub>), the relaxation time (`\tau`). notation.md §9 already
  has *τ* proposed for a reduced temperature *T*/(1000 K) in Section 2.3: different chapter and part,
  never the same section, so allowed by §8's rule; say so in your note.
- ***t*<sub>max</sub>** (`t_\mathrm{max}`), the time at which the intermediate peaks.
- ***K*<sub>c</sub>** (`K_\mathrm{c}`), the equilibrium constant written with concentrations, which has
  units when the amounts of gas change; related to 8.1's dimensionless *K* by
  *K* = *K*<sub>c</sub>(*c*°*RT*/*p*°)<sup>Δ*ν*<sub>g</sub></sup> for ideal gases, with
  *c*° = 1 mol L⁻¹ (propose *c*° if Chapters 7–8 in SB have no form for it; check first). For
  A ⇌ B, *K*<sub>c</sub> = *K*. Δ*ν*<sub>g</sub> is 8.2's form.
- **Δ*t*** the Euler step; **[B]<sub>*n*</sub>** the value after *n* steps (subscript italic *n*, an
  index); do not use *h* for the step (Planck's constant).
- **Number of nuclei** for the technetium chain: *N* with an upright nuclide label
  (`N_{\mathrm{Mo}}`, `N_{\mathrm{Tc}}`, defined once as <sup>99</sup>Mo and <sup>99m</sup>Tc), or
  fractions of the initial <sup>99</sup>Mo; do not write *A* for activity (activity in words).

**Collisions:**

- ***K* the constant against K the kelvin:** the constant is italic *K* in math mode; the unit is
  `\kelvin` inside `\SI`. In alt text and long descriptions write "equilibrium constant" in words and
  spell "kelvin" in any sentence that also holds the constant.
- ***K* against *K*<sub>c</sub>:** never call *K*<sub>c</sub> "the equilibrium constant" without its
  subscript where the two differ; for the lactose isomerization they are equal (say so once).
- ***k*<sub>r</sub> against *R*:** the reverse rate constant is lowercase italic with an upright r;
  never write a bare *r*.
- ***τ*** is the relaxation time only; a mean lifetime 1/*k* is written out.
- **Species A, B, C upright** against italic quantities; no italic *A* in this section.
- ***v*** rate only; ***p*** pressure; ***t*** time and ***T*** temperature.

**Terms** (`\term` once each): relaxation (or "relaxation toward equilibrium"), relaxation time,
temperature jump, consecutive reactions, intermediate, rate-determining step, Euler method. Do not
`\term` equilibrium constant or reaction quotient (8.1), rate constant, rate law, order (10.1),
half-life (10.2), pre-equilibrium, steady-state approximation, elementary reaction (10.5).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 10 values are in the registry (merged 2026-11-13) under the new top-level group
`kinetics`. Read **in full** `work/ch10/registry_values.md` (the keys and the derivations the registry
agent checked) and the registry numbers check `work/ch10/flags_registry.json` (0 errors, 5 should-fix,
3 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). The should-fix findings, for orientation: N1 the
N<sub>2</sub>O<sub>5</sub> *K*<sub>c</sub> key is a room-temperature value, not a ratio of stored rate
constants; N2 the N<sub>2</sub>O<sub>5</sub> half-life of seconds holds only with NO<sub>3</sub>
scavenged; N3 the NO<sub>2</sub> dimerization half-life ignores the fast reverse reaction (which is the
reaction you use: its fast reverse is your point); N4 carbon-14 stored twice; **N5** the source
locators of `H_OH_recombination.k_25C_eigen` and `fast_reaction_methods.flow_mixing_time_eigen` name
the wrong section of Eigen's lecture (the values and page numbers are right; nothing changes in your
text, but if you add a registry value from the same lecture, use the corrected locator). Also **N8**
(suggestion): `Mo99_decay.beta_branch_to_Tc99m_level` (82.2 percent) is the direct β⁻ branch to the
<sup>99m</sup>Tc level, not the fraction of <sup>99</sup>Mo decays that yield <sup>99m</sup>Tc, which is
larger once cascades from higher levels count and is not stored. *t*<sub>max</sub> does not depend on it.

Your keys:

- **Lactose:** `kinetics.lactose_mutarotation.K_c_eq` (1.596, *c*<sub>β,eq</sub>/*c*<sub>α,eq</sub> at
  25 °C in water), `k_sum` (1.117 h⁻¹, *k*<sub>f</sub> + *k*<sub>r</sub>), `k_alpha` (0.687 h⁻¹, α → β).
  Registry derive: *k*<sub>r</sub> = 0.430 h⁻¹, *K* from the rate constants 1.598 against 1.596, *τ* =
  0.8953 h = 53.7 min (recompute). **Candor:** the three numbers come from one fit in one paper, so
  their agreement is a consistency check, not an independent test; say so in a clause, and let
  N<sub>2</sub>O<sub>4</sub> carry the independent comparison. The paper gives no starting
  concentration ("dilute") and no Arrhenius parameters as numbers; any concentration you print is
  chosen and stated as illustrative.
- **N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub>:** `kinetics.N2O4_dissociation.kinf_iupac` (its 298 K
  value 4.4 × 10⁶ s⁻¹) and `kinetics.NO2_dimerization.kinf_iupac` (1.0 × 10⁻¹² cm³ molecule⁻¹ s⁻¹,
  250–300 K), both high-pressure limits (say "at high pressure"; the falloff is 10.5's). Registry derive:
  *K*<sub>c</sub> = 4.4 × 10¹⁸ molecule cm⁻³, *K* = *K*<sub>c</sub>*k*<sub>B</sub>*T*/*p*° = 0.181 against
  JANAF's 0.148 at 298.15 K, within the evaluation's stated reliability of the rate constants (±0.4 in
  log *k*). Recompute both; print the comparison as a ratio or a percent, and state the reliability so the
  20 percent difference reads as agreement within error, not as a failure. JANAF *K* from
  `species.NO2.dGf_298_g` and `species.N2O4.dGf_298_g` (or their JANAF tables) through
  *K* = exp(−Δ<sub>r</sub>*G*°/*RT*).
- **Water:** `kinetics.H_OH_recombination.k_25C_eigen` (1.4 × 10¹¹ L mol⁻¹ s⁻¹ at 25 °C; Eigen printed
  "mole⁻¹ sec⁻¹", L understood) and `species.H2O.pKw_iapws_table` (13.99 at 25 °C). Registry derive:
  [H⁺] = [OH⁻] = 1.012 × 10⁻⁷ mol L⁻¹, *τ* = 35.3 μs from 1/*τ* = *k*([H⁺] + [OH⁻]) (the dissociation
  term is negligible; recompute and check it).
- **Time resolution:** `kinetics.fast_reaction_methods.relaxation_time_resolution_eigen` (about 50 ns;
  "about", a 1967 statement). 10.1 owns the flow and flash time scales.
- **Technetium:** `kinetics.Mo99_decay.half_life` (65.924 h), `kinetics.Tc99m_decay.half_life`
  (6.0072 h), `kinetics.Tc99_decay.half_life` (2.111 × 10⁵ years, stable on this time scale). Registry
  derive: *k*<sub>1</sub> = 0.010514 h⁻¹, *k*<sub>2</sub> = 0.115386 h⁻¹, *t*<sub>max</sub> = 22.84 h
  (recompute). Present [B] per unit of feeding (as if every <sup>99</sup>Mo decay gave
  <sup>99m</sup>Tc) and say in one clause that most, but not all, <sup>99</sup>Mo decays feed
  <sup>99m</sup>Tc; do not print 82.2 percent as the yield (flag N8).

**Missing.** No glucose mutarotation (the source refused access), no drug with an active metabolite,
no total <sup>99m</sup>Tc feeding fraction, no T-jump instrument data. A value you need that is not
there is proposed in your note with its source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s103-…}` from `compute/ch10/ch10_03.py`. Values earlier chapters printed are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and
* as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **A linear first-order differential equation solved with a trial exponential**, where the A ⇌ B
   equation is solved. With [A] + [B] = [A]<sub>0</sub>, d[A]/d*t* = −*k*<sub>f</sub>[A] +
   *k*<sub>r</sub>([A]<sub>0</sub> − [A]); writing *x* = [A] − [A]<sub>eq</sub> turns it into
   d*x*/d*t* = −(*k*<sub>f</sub> + *k*<sub>r</sub>)*x* (the constant terms cancel because they vanish at
   equilibrium); try *x* = *C*e<sup>−*λt*</sup>, substitute, and the equation holds for every *t* only if
   *λ* = *k*<sub>f</sub> + *k*<sub>r</sub>; *C* comes from *t* = 0. Cite 10.2's note that the exponential
   solves d*x*/d*t* = −*kx*. One to four sentences; the substitution itself goes in the text. (Use a
   letter other than *λ* if you prefer; *λ* is the mean free path of Section 1.2, so say "a constant to
   be found" and write it *s* or reuse *k* only after the fact. Propose what you use.)
2. **Integrating coupled rate equations numerically, step by step (Euler)**, where the A → B → C
   equations are first solved by steps. Over a short time Δ*t* each concentration changes by its rate
   times Δ*t*, so [B]<sub>*n*+1</sub> = [B]<sub>*n*</sub> + Δ*t*(*k*<sub>1</sub>[A]<sub>*n*</sub> −
   *k*<sub>2</sub>[B]<sub>*n*</sub>), and the same for A and C, each step using the values from the step
   before: the method follows the tangent of Section 10.1's Math note for one short step at a time. Halving
   Δ*t* roughly halves the error. One to four sentences; the table of steps does the rest.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch08_04.tex` (a numerical method, bisection, explained in prose with a Math note and a table
of its steps, `tab-ch08-cmp-nh3`, no code), `book/src/ch08_01.tex` (the N<sub>2</sub>O<sub>4</sub>
equilibrium and *K* from Δ<sub>r</sub>*G*°; read it to link to it, not to repeat it),
`book/src/ch01_02.tex` (a figure with alt text and a long description through `\val`; a misconception
answered with numbers), `book/src/ch05_04.tex` (an In practice box), their practice and solution files,
and `book/compute/ch08/ch08_04.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–9. The voice file's §5 sample includes a cooking story and the
Everest egg; do not borrow them or their settings.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch10_03.tex` | replace the placeholder; starts `\section{Reactions that run both ways or in sequence}\label{sec-ch10-sequence}` (numbers as 10.3) |
| `SB/src/ch10_03_…` (Practice and Challenges; see below) | the section's Practice items and Challenges |
| `SB/src/ch10_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch10/ch10_03.py` | every number; writes `SB/compute/out/ch10_03.tex`, figures, CSV; the Euler steps are computed here (the table and figure come from it) |
| `SB/figures/` | figures named `ch10_03_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch10/10-03/draft/writer_note.md` | your note, including where a runnable Euler example would go |

**Practice items and Challenges.** The editor-in-chief renamed the end-of-chapter sets on 2026-11-12:
exercises are now **Practice** items (printed P10.n) and problems **Challenges** (printed C10.n). A
conversion of macros, file names and label prefixes is being made in `book/` now; its record will be
`work/practice_challenges_conversion.md`. Read it before you write your set. If it exists, use exactly
the file name, macros and label prefixes it names (seen in `book/src` mid-conversion on 2026-11-13:
file `ch09_02_practice.tex`, `\practicegroup{sec-…}`, `\practiceitem{prc-ch09-nrn-…}{…}`,
`\challengeitem{chl-ch09-nrn-…}{…}`; the record, not this list, is authoritative). If it does not exist
when you start, write the old forms (`SB/src/ch10_03_exercises.tex`, `\exgroup{sec-ch10-sequence}`,
`\exercise{exr-ch10-seq-…}`, `\problem{exr-ch10-seq-…}`); they are converted afterward. Say in your
note which you used. In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `seq-`: `eq-ch10-seq-…`, `fig-ch10-seq-…`,
`tab-ch10-seq-…`, `ex-ch10-seq-…`, `der-ch10-seq-…`, and the Practice and Challenge labels with the
prefixes above. `\val` keys start with `s103-`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch10.tex`, the placeholders
for 10.1, 10.2, 10.4 and 10.5, the opener, Chapters 0–9, the style files (`opchem-print.sty`,
`book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you
need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements: no `tryit` and no `\tryit`, and no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s103/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch10\.S3|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
practice and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s103/book_print.pdf --pages
a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of
the text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s103/src/ch10_03.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the
Write and Edit tools. The A ⇌ B solution, [B](*t*) for consecutive reactions, the Euler step and the
*K*<sub>c</sub>-to-*K* conversion with numbers are wide: set them as `align` lines and check the 320 px
reflow. The Euler table (step, *t*, [A], [B], [C], perhaps the exact [B] beside it) needs a marked
header row, at most five or six columns, and quantity-calculus headings; check that its numeric cells
right-align in HTML. Check that MathML reads ⇌ (write `\rightleftharpoons`), *k*<sub>f</sub> + *k*<sub>r</sub>,
<sup>99m</sup>Tc (`$^{99\mathrm{m}}\mathrm{Tc}$`; say "technetium-99m" in prose and alt text) and the
subscripted step index sensibly. Wait for every build to finish before reporting. Render every figure
and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Relaxation toward equilibrium, as text with Math note 1.** Lead with a concrete case and a number:
  freshly dissolved α-lactose (milk sugar) turns partly into its β form in water until the ratio β/α
  reaches 1.596 at 25 °C, and it gets most of the way there in about an hour (number from the script, for
  example the time to cover 90 percent of the change). The rate equation (`eq-ch10-seq-rev`); the trial
  exponential; [A] − [A]<sub>eq</sub> = ([A]<sub>0</sub> − [A]<sub>eq</sub>)e<sup>−(*k*<sub>f</sub>+*k*<sub>r</sub>)*t*</sup>
  (`eq-ch10-seq-relax`); *τ* = 1/(*k*<sub>f</sub> + *k*<sub>r</sub>) (`eq-ch10-seq-tau`). Meaning: the
  approach is governed by the sum, not by *k*<sub>f</sub> alone, so a reaction with a tiny reverse rate
  constant relaxes like 10.2's decay, and one with a large reverse constant relaxes faster than its
  forward constant suggests. Limiting case *k*<sub>r</sub> → 0: 10.2's first-order decay. Figure 1.
- **The link to Section 8.1, as text.** At equilibrium d[A]/d*t* = 0, so *k*<sub>f</sub>[A]<sub>eq</sub> =
  *k*<sub>r</sub>[B]<sub>eq</sub> and *K* = *k*<sub>f</sub>/*k*<sub>r</sub> (`eq-ch10-seq-k`), the sentence of
  8.2 derived. Lactose: *K* from the two rate constants against the measured ratio (one number, with the
  candor clause). Then the independent test: for N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub>, the
  dissociation and recombination rate constants measured in kinetic experiments give *K*<sub>c</sub>,
  converted to 8.1's *K* (the *c*°*RT*/*p*° factor, one line), and the result agrees with the *K* from
  thermochemical tables within the reliability of the rate constants (numbers from the script). Note
  that this holds for a single step; a reaction that runs through several steps has *K* equal to the
  product of the steps' ratios (one sentence, no example: 10.5 has mechanisms).
- a **Common misconception**, worded as the wrong idea: "Many students picture chemical equilibrium as
  the point where the reaction stops." Reply: both directions keep running at equal rates; with numbers
  for lactose at a chosen total concentration (stated as illustrative), the amount converted each way per
  hour at equilibrium (from the script), compared with the forward rate at the start of a run from pure
  α. Isotope labeling would show the exchange (one clause, no example
  needed). Optional; if the section runs long, drop this box first.
- a **Worked example**: how long does a lactose solution take to settle? Starting from pure α-lactose
  (dissolved crystals), find *k*<sub>f</sub> and *k*<sub>r</sub> from *K* and *k*<sub>f</sub> + *k*<sub>r</sub>,
  the equilibrium fraction of β, and the time to reach 99 percent of the equilibrium change (from the
  printed values). What the student would ask: would starting from pure β change the time? (No: the same
  *τ*; say why.) Your turn: the fraction of β after 30 min, or the time for a solution started from pure
  β (answer in brackets).
- **Temperature-jump relaxation, in words.** A fast reaction cannot be started by mixing, but a mixture
  already at equilibrium can be shifted: a sudden temperature rise (an electrical discharge through the
  solution) changes *K*, and the mixture relaxes to the new equilibrium with the relaxation time of
  Eq. `eq-ch10-seq-tau` or its analog, which the absorbance or conductivity follows (10.1's methods,
  cite). Time resolution about 50 ns (registry). The case: water itself. For H⁺ + OH⁻ ⇌ H<sub>2</sub>O
  close to equilibrium the relaxation rate constant is the recombination constant times the sum of the
  two ion concentrations (state it; the linearization that gives it is a Challenge), so pure water at
  25 °C relaxes in about 35 μs (from the script, with [H⁺] = [OH⁻] from p*K*<sub>w</sub>, citing 8.3), and
  the recombination constant, 1.4 × 10¹¹ L mol⁻¹ s⁻¹, is among the largest known for reactions in water.
  No history unless you add a checked `history` source (Eigen's name and the 1967 lecture are sources of
  values, not of historical statements); no historical image.
- **Consecutive reactions and the rate-determining step, as text before the box.** A → B → C with
  *k*<sub>1</sub>, *k*<sub>2</sub>: [A] decays as in 10.2; d[B]/d*t* = *k*<sub>1</sub>[A] − *k*<sub>2</sub>[B];
  [B](*t*) = *k*<sub>1</sub>[A]<sub>0</sub>(e<sup>−*k*<sub>1</sub>*t*</sup> −
  e<sup>−*k*<sub>2</sub>*t*</sup>)/(*k*<sub>2</sub> − *k*<sub>1</sub>) (`eq-ch10-seq-b`; show that it
  satisfies the equation, using the same trial-exponential idea; one line for [C] from the balance);
  setting d[B]/d*t* = 0 gives *t*<sub>max</sub> = ln(*k*<sub>2</sub>/*k*<sub>1</sub>)/(*k*<sub>2</sub> −
  *k*<sub>1</sub>) (`eq-ch10-seq-tmax`). The two limits: if *k*<sub>2</sub> ≫ *k*<sub>1</sub>, B never
  builds up, stays small and changes slowly, and C forms at the rate of the first step; if
  *k*<sub>1</sub> ≫ *k*<sub>2</sub>, A turns into B quickly and C forms at the rate of the second. In
  either case the slower step sets how fast C appears: the **rate-determining step** (`\term`), stated
  carefully for a sequence of irreversible first-order steps (10.5 extends it to pre-equilibria).
  Notice that the rate-determining step is the step with the smaller rate constant here only because both
  steps are first order; with steps of different order compare rates, not constants (one clause).
- an **In practice** box (`\begin{practice}{…}`): the technetium generator in a hospital's nuclear
  medicine department. <sup>99</sup>Mo (half-life from the registry) decays to <sup>99m</sup>Tc (half-life
  from the registry), the isotope most used in medical imaging (stated without a number, or drop the
  claim), which decays to <sup>99</sup>Tc, effectively stable on this time scale. After the
  <sup>99m</sup>Tc is washed out of the generator it grows back and peaks after *t*<sub>max</sub> (from the
  script), which is why a generator can be eluted about once a day. Here *k*<sub>1</sub> ≪ *k*<sub>2</sub>:
  after a few <sup>99m</sup>Tc half-lives its amount follows the slow decline of <sup>99</sup>Mo, the
  rate-determining step (one sentence with the ratio of the two rate constants). Feeding fraction per
  flag N8.
- **The Euler method, as text with Math note 2, a table and Figure 2.** The analytic [B](*t*) exists for
  this chain, but most coupled rate equations have none (for example the oscillating reactions of
  Chapter 11; say "many coupled rate equations" without a pointer). The Euler step for d*x*/d*t* =
  *f*(*x*, *y*, …) in general (`eq-ch10-seq-euler`), then applied to the generator with a stated Δ*t*: a
  short table (`tab-ch10-seq-euler`) of the first three or four steps with the exact [B] beside them,
  numbers from the script. The error and the step size: with half the step, the error at
  *t*<sub>max</sub> roughly halves (numbers from the script). A runnable version is a candidate for the
  interactives pass: name the place in your note, write no code.

Box count: Common misconception (optional), Worked example, In practice, plus two Math notes; no two of
a type adjacent. If you drop the misconception, three boxes remain.

**History.** None needed, and no historical image.

Figures (two):

1. **Relaxation toward equilibrium** (`fig-ch10-seq-relax`): the fraction of lactose in the β form
   against time at 25 °C, computed from the measured rate constants, starting from pure α (and, as a
   second line, from pure β, which some samples approach), both converging on the equilibrium fraction
   (a thin horizontal line), with *τ* marked. Message: from either side the mixture closes the gap to
   equilibrium by the same factor e in every *τ*, set by *k*<sub>f</sub> + *k*<sub>r</sub>. Axes "Time,
   *t*/h" and "Fraction in the β form"; brand colors with distinct dash patterns; labels on the plot.
2. **An intermediate that peaks** (`fig-ch10-seq-chain`), two panels compared directly: (a) the
   fractions of <sup>99</sup>Mo, <sup>99m</sup>Tc (per unit feeding) and <sup>99</sup>Tc against time over
   about three days, exact curves, with *t*<sub>max</sub> marked; (b) <sup>99m</sup>Tc only, the exact
   curve as a line with Euler points for two step sizes as markers, over the first day. Message: the
   intermediate rises, peaks at *t*<sub>max</sub> and then follows its parent; Euler steps track the exact
   curve, more closely for the smaller step. Three series in (a): use the four-series brand palette with
   fixed dash patterns (`spec/figures_and_accessibility.md` §3).

Each figure with caption (finding first; "computed from the measured half-lives" or "rate constants"),
alt text and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: Δ<sub>r</sub>*G*° of the lactose mutarotation at 25 °C from
*K* (8.1's relation, one line) and what its sign says about the equilibrium mixture; the time for a lactose
solution started from pure β to come within 5 percent of equilibrium; the relaxation time after a
temperature jump in a solution of a stated pH (chosen) using 1/*τ* = *k*([H⁺] + [OH⁻]), and why it is
shorter than in pure water; the fraction of <sup>99m</sup>Tc (per unit feeding) at 6 h and 24 h after
elution, and *t*<sub>max</sub> recomputed if the generator held a nuclide pair with stated half-lives
(chosen, said to be hypothetical) to show how *t*<sub>max</sub> depends on the ratio; two Euler steps by
hand for the lactose relaxation with Δ*t* = a stated fraction of an hour, against the exact solution
(Math skill); identify the rate-determining step in the generator and the time after which the
<sup>99m</sup>Tc-to-<sup>99</sup>Mo ratio stays within 1 percent of its final value. Challenges 1–3, for
example: the linearization behind water's relaxation time: for A ⇌ B + C close to equilibrium, write
each concentration as its equilibrium value plus a small deviation, keep terms first order in the
deviation, and show that 1/*τ* = *k*<sub>f</sub> + *k*<sub>r</sub>([B]<sub>eq</sub> + [C]<sub>eq</sub>);
then, for water, where A is the solvent at constant concentration and the dissociation constant
*k*<sub>f</sub> = *k*<sub>r</sub>*K*<sub>w</sub>/[H<sub>2</sub>O] is tiny, why the first term is
negligible (numbers from the script; label the two directions clearly in the question, and note that
*K*<sub>w</sub> here carries concentrations, so the comparison is approximate); the special case *k*<sub>1</sub> = *k*<sub>2</sub>, where
Eq. `eq-ch10-seq-b` becomes 0/0, taken as a limit (the result *k*[A]<sub>0</sub>*t*e<sup>−*kt*</sup>
checked by substitution, and *t*<sub>max</sub> = 1/*k*); the Euler error for first-order decay over one
half-life as a function of the number of steps (the exact factor (1 − *k*Δ*t*)<sup>*n*</sup> against
½, shown to approach it), a Math-skill Challenge on why halving Δ*t* halves the error. Each with a full
worked solution whose numbers come from the compute script. Vary contexts (food chemistry, medicine,
the atmosphere, water and solutions). Avoid temperature dependence and activation energies (10.4),
mechanisms, pre-equilibrium and the steady state by name (10.5), and the examples the other sections
own (§2).

**Orchestrator note (2026-11-13):** formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and tables, with more digits only where a calculation needs them, and the text says so where it happens (formatting §7, editor-in-chief 2026-11-13).
