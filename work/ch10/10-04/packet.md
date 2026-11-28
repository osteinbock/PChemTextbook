# Section packet: 10.4 Activation energy and the Arrhenius plot

Chapter 10 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapter 0 is being
written at the same time as Chapter 10. You work only in your sandbox `sandboxes/s104/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 10.1–10.3 and 10.5 are written at the
same time in `sandboxes/s101/` … `s103/` and `s105/`; the orchestrator merges all five into `book/`
afterward. In SB, Chapters 1–9 are real; Chapter 0 and the other four Chapter 10 sections are
heading-only placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md` if
it exists, otherwise `writer_common_v3.md`; where this packet and the rule files differ, the rule files
win. Part II belongs to semester 1, and quantum mechanics stays out (outline header): energy barriers
are described in plain words and with the Maxwell–Boltzmann distribution of Section 1.2, with no energy
levels, partition functions or zero-point energies, and no tunneling.

## 1. Assignment

- **Section:** 10.4 *Activation energy and the Arrhenius plot*, Chapter 10 *Reaction rates and the
  steps behind them*, the fourth of five.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 650 words on the Arrhenius equation, the plot and the Math notes (with
  the Berg data); 450 on the Worked example (two temperatures against the fit); 350 on the energy profile
  in words; 550 on *E*<sub>a,f</sub> − *E*<sub>a,r</sub> with its Derivation and the N<sub>2</sub>O<sub>4</sub>
  number; 350 on the misconception; 550 on curved plots and negative activation energies; 300 on the In
  practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 10.4 | Activation energy and the Arrhenius plot | 4 | The Arrhenius equation; *E*<sub>a</sub> and *A* from an Arrhenius plot and from two temperatures; the energy profile of a reaction in words; *E*<sub>a,forward</sub> − *E*<sub>a,reverse</sub> and the reaction enthalpy; how far "rates double every 10 K" holds; curved Arrhenius plots and negative activation energies as signs of a composite mechanism | ln of an exponential; linearizing an equation; d ln *k*/d*T* and d ln *k*/d(1/*T*) as slopes |

  The title was renamed by the title check (it was "Temperature and the rate constant", close to
  "Temperature Dependence of Rate Constants" in Engel & Reid and Levine). Avoid as subsection headings
  "The temperature dependence of reaction rates", "The interpretation of the Arrhenius parameters",
  "Temperature dependence of rate constants" and "The Arrhenius equation" alone if a fuller heading
  reads as well (Atkins 17D and its subsections, from memory, not from a checked contents page; the
  style checker checks). Standard names ("The Arrhenius plot") are acceptable under the title principle
  (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better.
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch10_opener.tex` is the
  orchestrator's, do not edit it): "thermodynamics says diamond should turn into graphite and a sugar
  cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
  drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate question
  with its own laws." This section explains why: a barrier, measured by the activation energy, keeps
  most collisions from reacting, and a straight-line plot reads that barrier off rate constants
  measured at a few temperatures. It also ties the barrier heights in both directions to the reaction
  enthalpy of Part I.

## 2. Neighbors

**Who owns what in Chapter 10.** All five sections are written at the same time. In SB the other four
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch10-rates}`, `Section~\ref{sec-ch10-time}`, `Section~\ref{sec-ch10-sequence}` and
`Section~\ref{sec-ch10-mechanisms}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Rate of reaction *v*, rate laws, orders, *k* and its units (the molecule-unit conversion); initial rates (2 NO + O<sub>2</sub> at 298 K); the Math note on logarithms of products and powers; isolation and *k*<sub>obs</sub> (OH + CH<sub>4</sub> in the flow tube of Berg et al. at one temperature, In practice) | 10.1 |
| First-order decay, half-life, the semi-log plot (Math note including ln of an exponential); second and zero order; radiocarbon, amoxicillin, ethanol, NO + O<sub>3</sub> at 298 K, N<sub>2</sub>O<sub>5</sub> at 298 K with NO<sub>3</sub> removed | 10.2 |
| A ⇌ B relaxation; *K* = *k*<sub>f</sub>/*k*<sub>r</sub> for an elementary reversible step and the link to 8.1 (N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub>: *K* from the rate constants at 298 K); temperature jump; consecutive reactions, rate-determining step, the Euler method | 10.3 |
| **The Arrhenius equation *k* = *A* exp(−*E*<sub>a</sub>/*RT*); the activation energy and the pre-exponential factor; the Arrhenius plot ln *k* against 1/*T*; *E*<sub>a</sub> and *A* from a fit and from two temperatures; *E*<sub>a</sub> defined in general through d ln *k*/d*T*; Math notes on ln of an exponential product, linearizing, and d ln *k*/d*T* and d ln *k*/d(1/*T*) as slopes; the energy profile of a reaction in words (barrier above reactants and products, the fraction of molecules energetic enough rising steeply with *T*, in words, citing 1.2); *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy (Derivation, from 10.3's *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and 8.2's van 't Hoff equation; N<sub>2</sub>O<sub>4</sub> and N<sub>2</sub>O<sub>5</sub> numbers); "rates double every 10 K" (misconception); curved Arrhenius plots (OH + CH<sub>4</sub> over a wide range; NO + O<sub>3</sub>) and negative activation energies (2 NO + O<sub>2</sub>), as possible signs of a composite mechanism; OH + CH<sub>4</sub> in cold air (In practice)** | **10.4** |
| Elementary reactions, mechanisms, pre-equilibrium (it explains the third order and the negative activation energy of 2 NO + O<sub>2</sub> by a fast exothermic pre-equilibrium: an apparent *E*<sub>a</sub> that is a sum of a step's *E*<sub>a</sub> and a reaction energy); the steady-state approximation; H<sub>2</sub> + Br<sub>2</sub> (its own apparent *E*<sub>a</sub> may appear in a Challenge); Lindemann–Hinshelwood (pressure dependence) | 10.5 |

So in this section: cite 10.1 for *k*, its units and the molecule-unit conversion, 10.2 for the
semi-log plot and ln of an exponential, 10.3 for *K* = *k*<sub>f</sub>/*k*<sub>r</sub> (one clause each, do not
re-teach them). Display *K* = *k*<sub>f</sub>/*k*<sub>r</sub> once, unnumbered, citing 10.3. Number the
Arrhenius equation (suggested `eq-ch10-arr-arrhenius`), its linear form (`eq-ch10-arr-lin`), the
general definition of *E*<sub>a</sub> (`eq-ch10-arr-ea`), the two-temperature form (`eq-ch10-arr-two`)
and *E*<sub>a,f</sub> − *E*<sub>a,r</sub> (`eq-ch10-arr-diff`); 10.5 and 11.1 will cite them after the
merge. Do not derive why the exponential appears: that the fraction of collisions with enough energy
is exp(−*E*<sub>a</sub>/*RT*) is 11.1's derivation from the Maxwell–Boltzmann distribution. You may say
in words, citing Figure~\ref{fig-ch01-spd-mb} of Section 1.2, that the fraction of fast molecules rises
steeply with temperature, which is why rate constants do; 1.2's text already says that "processes that
need fast molecules, such as reactions that occur only in energetic collisions, respond steeply to
heating" (you deliver that remark). Do not name the activated complex or the reaction coordinate as
terms (11.1); "the top of the barrier" and "the progress of the reaction" in plain words are fine.

**Chapter 10's shared examples, so that no calculation is done twice.** Yours: the temperature
dependence of every reaction in the chapter. OH + CH<sub>4</sub>: the Arrhenius plot of the Berg et
al. data (10.1 used the same paper's flow-tube setup at one temperature), the IUPAC lines and the
high-temperature point; NO + O<sub>3</sub>: the 10 K ratio and its two slopes; 2 NO + O<sub>2</sub>: the
negative activation energy and the minimum near 600 K (10.1 owns its 298 K rate law and constant, 10.5
its mechanism; you give only the number and say that a composite mechanism can produce it);
N<sub>2</sub>O<sub>4</sub> and N<sub>2</sub>O<sub>5</sub>: activation energies of dissociation and
recombination against the reaction enthalpy (10.3 owns the N<sub>2</sub>O<sub>4</sub> *K* at 298 K;
10.2 the N<sub>2</sub>O<sub>5</sub> half-life; 10.5 its pressure dependence). Others': carbon-14,
amoxicillin, ethanol (10.2); lactose, water, technetium (10.3); H<sub>2</sub> + Br<sub>2</sub> (10.5).

**One set of rules for the whole chapter** (all five packets carry them):

- **Rate convention.** *k* always refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; the registry follows the
  same IUPAC convention (`work/ch10/registry_values.md`, "Rate convention"). Every *k* is printed with
  its reaction written out.
- **Units.** Gas-phase rate constants are stored in molecule units. On an Arrhenius plot of gas data,
  keep the data's unit (ln(*k*/(cm³ molecule⁻¹ s⁻¹)) on the axis, written in math mode); give the mol L⁻¹
  value of *A* once, citing 10.1 for the conversion. *E*<sub>a</sub> in kJ mol⁻¹. Never "M" as a unit.
- **Values at 298 K** are the stored preferred values where they exist; your Arrhenius expressions give
  values at other temperatures. Where an expression evaluated at 298 K differs from the stored 298 K
  value (2 NO + O<sub>2</sub>: 1.95 × 10⁻³⁸ against 2.0 × 10⁻³⁸; NO + O<sub>3</sub>: 1.73 × 10⁻¹⁴
  against 1.8 × 10⁻¹⁴), use ratios from the expression for temperature effects and do not print both
  values side by side without saying that they agree within the evaluation's reliability. Write 298 K,
  not 298.15 K, for IUPAC values.
- **Measured against computed.** The Berg points and the 1234 K point are measured; lines from an
  expression or a fit are computed. Captions say which ("measured", "fit", "computed from the evaluated
  expression"). Do not mix the IUPAC preferred OH + CH<sub>4</sub> line with the Berg points in one
  table without saying so (they agree within 3 percent at 294 K).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs (an *E*<sub>a</sub> from two printed rate constants and two printed temperatures); large and small
  values go into scientific notation in math mode with the mantissa and exponent as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **6.3** (`sec-ch06-boundaries`) has the Clausius–Clapeyron plot, ln *p** against 1/*T* with slope
  −Δ<sub>vap</sub>*H*/*R* (`eq-ch06-bnd-cc`, `fig-ch06-bnd-vapor`), and the Math note on separating
  variables. **8.2** (`sec-ch08-shifting`) has the van 't Hoff equation d ln *K*/d*T* =
  Δ<sub>r</sub>*H*°/*RT*² (`eq-ch08-shf-vth`), its integrated form (`eq-ch08-shf-vthint`), the Math note on
  the chain rule for d ln *K*/d(1/*T*) = −*T*² d ln *K*/d*T*, and the remark that *K* for dinitrogen
  tetroxide "doubles for every" so many kelvin. The Arrhenius plot is the third member of this family:
  say so in one sentence (analogy to the simpler case, `spec/voice_textbook.md` §1 item 6), cite both, and
  keep your chain-rule Math note to a brief repeat (Math notes are per chapter). Your Derivation of
  *E*<sub>a,f</sub> − *E*<sub>a,r</sub> starts from `eq-ch08-shf-vth`.
- **8.1** (`sec-ch08-constant`) owns *K* and its N<sub>2</sub>O<sub>4</sub> example; you need the
  reaction enthalpies only (registry `dH_r_iupac` of each data sheet, or Δ<sub>f</sub>*H*° from Chapter
  3's keys; say which and why).
- **3.2** (`sec-ch03-formation`) owns Δ<sub>r</sub>*H*° from formation enthalpies; **3.1**
  (`sec-ch03-transitions`) owns the difference between Δ<sub>r</sub>*H* and Δ<sub>r</sub>*U* for gas
  reactions, Δ*ν*<sub>g</sub>*RT* per mole of reaction (`eq-ch03-trn-dnug`): cite it where the
  Δ*ν*<sub>g</sub>*RT* term of your Derivation appears, and say in a clause that the activation-energy
  difference is the reaction's internal-energy change.
- **1.2** (`sec-ch01-speeds`): the Maxwell–Boltzmann figure (above). **4.1** (`sec-ch04-spontaneous`)
  has *S* = *k*<sub>B</sub> ln *W*; not needed here.
- **5.1** (`sec-ch05-gibbs`) has the misconception that a negative Δ<sub>r</sub>*G*° means a fast
  reaction; the opener's diamond is its case. Do not repeat it; a barrier is the reason, in one clause
  citing 5.1 at most.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) is
planned to cover linearizing an exponential and the chain rule. You may cite it once; never its
content.

**What Sections 10.1–10.3 will establish** (written in parallel; cite only by section label): 10.1:
*k* and its units, the molecule-unit conversion, the Math note on logarithms of products and powers,
the 2 NO + O<sub>2</sub> rate law *v* = *k*[NO]²[O<sub>2</sub>] at 298 K, the flow-tube measurement of
OH + CH<sub>4</sub> at one temperature. 10.2: ln of an exponential in its semi-log Math note. 10.3:
*K* = *k*<sub>f</sub>/*k*<sub>r</sub> for an elementary reversible step at equilibrium, and the
N<sub>2</sub>O<sub>4</sub> *K* from rate constants at 298 K.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
- 6.3 (`sec-ch06-boundaries`): "The slope of a coexistence line is the enthalpy of transition divided by
  the temperature and the volume of transition; the logarithm of a vapor pressure falls almost linearly
  with $1/T$."
- 8.2 (`sec-ch08-shifting`): "Adding or removing a substance and compressing a gas mixture move the
  reaction quotient away from the equilibrium constant, while a change of temperature moves the
  constant itself."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, delivered by its target: the natural one is that the negative activation energy of
2 NO + O<sub>2</sub> follows from a fast pre-equilibrium, which Section~\ref{sec-ch10-mechanisms}
works out (10.5 delivers it). No pointer to Chapter 11 or 25 (collision theory, the activated complex,
Eyring): describe the barrier in plain words and stop.

## 3. Prerequisites the reader brings

General chemistry: the Arrhenius equation and the two-temperature form, an energy diagram with a hump,
the idea that catalysts lower the barrier. Calculus: derivatives, the chain rule (Chapter 0 is the
refresher). Chapter 1: the Maxwell–Boltzmann distribution and the steep rise of the fast fraction with
temperature (1.2). Chapters 3 and 8: reaction enthalpies (3.2), the van 't Hoff equation and its plot
(8.2), the analogous vapor-pressure plot (6.3). Sections 10.1–10.3 (parallel): *k*, units, *K* =
*k*<sub>f</sub>/*k*<sub>r</sub>.

## 4. Notation (`spec/notation.md`)

**Listed:** ***E*<sub>a</sub>, *A*** activation energy and pre-exponential factor (§4, with the
collision rule in §8), ***k*** (§4), ***K***, Δ<sub>r</sub>*H*° (§1, §3), ***R***, ***T***,
***k*<sub>B</sub>**, Δ*ν*<sub>g</sub> (as 8.2 writes it).

**Not in notation.md; use these forms and list them in your note** (all five Chapter 10 writers use
the same forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***E*<sub>a,f</sub>, *E*<sub>a,r</sub>** (`E_{\mathrm{a,f}}`, `E_{\mathrm{a,r}}`), the activation
  energies of the forward and reverse reactions; ***k*<sub>f</sub>, *k*<sub>r</sub>** as 10.3 writes them
  (f is forward, never final or formation here).
- ***K*<sub>c</sub>**, the equilibrium constant in concentrations (10.3's form), where the
  *E*<sub>a,f</sub> − *E*<sub>a,r</sub> Derivation needs it; *c*° = 1 mol L⁻¹ if needed (propose if SB has
  no form).
- **The general definition** *E*<sub>a</sub> = *RT*² d ln *k*/d*T* (IUPAC's), which allows
  *E*<sub>a</sub> to depend on *T*; the "local" activation energy of a curved plot is this quantity at a
  stated temperature. No new symbol.
- **ln(*k*/units)**: logarithms are taken of *k* divided by its unit; write it so on axes and in the
  linear form once.
- **Partial orders** *α*, *β* only if you need them (10.1's form).

**Collisions:**

- ***A* the pre-exponential factor against species A and absorbance:** in this section italic *A* is the
  factor only. Use real formulas for reactions; if a generic reaction is needed, write it with formulas or
  in words, not "A → products". No absorbance symbol. No Helmholtz energy.
- ***E*<sub>a</sub> against *E*:** never a bare *E* (it is Chapter 9's cell potential); an energy of a
  molecule is written in words.
- ***v*** rate against ***v*** speed: do not write a speed symbol; refer to 1.2's figure in words.
- ***k* against *k*<sub>B</sub>:** Boltzmann always *k*<sub>B</sub>.
- ***K* the constant against K the kelvin:** the constant is italic *K* in math mode; the unit is
  `\kelvin` inside `\SI`. In alt text and long descriptions write "equilibrium constant" in words and
  spell "kelvin" in any sentence that also holds the constant. This section is dense in both: check every
  alt text.
- ***T* and 1/*T*:** axis "Inverse temperature, 1/*T* in K⁻¹" in quantity calculus (`(1/T)/K^{-1}` or
  "1000 K/*T*"); choose one and keep it in both figures.
- **° only for standard states:** Δ<sub>r</sub>*H*° is standard; °C appears only for an everyday
  temperature with kelvin alongside.

**Terms** (`\term` once each): Arrhenius equation, activation energy, pre-exponential factor (with
"frequency factor" named once as a common alternative, `spec/style_guide.md` §6), Arrhenius plot,
energy profile (if it reads well). Do not `\term` rate constant (10.1), relaxation, rate-determining
step (10.3), pre-equilibrium, elementary reaction, mechanism (10.5), activated complex, collision theory,
steric factor (11.1), van 't Hoff equation (8.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 10 values are in the registry (merged 2026-11-13) under the new top-level group
`kinetics`. Read **in full** `work/ch10/registry_values.md` (the keys and the derivations the registry
agent checked) and the registry numbers check `work/ch10/flags_registry.json` (0 errors, 5 should-fix,
3 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). The should-fix findings, for orientation: N1 the
N<sub>2</sub>O<sub>5</sub> *K*<sub>c</sub> key is a room-temperature value, not a ratio of stored rate
constants; N2 the N<sub>2</sub>O<sub>5</sub> half-life of seconds holds only with NO<sub>3</sub>
scavenged; N3 the NO<sub>2</sub> dimerization half-life ignores the fast reverse reaction; N4 carbon-14
stored twice; N5 two Eigen source locators. Two suggestions are yours: **N6**, the IUPAC
OH + CH<sub>4</sub> Arrhenius *A* (1.85 × 10⁻¹²) is 3 percent above what its own three-parameter
recipe gives at 250 K (1.795 × 10⁻¹²), so do not show that conversion as if it reproduced the printed
*A*; **N7**, the Berg table is 14 measurements at seven nominal temperatures for each of two methane
canisters (A, B), paired points differing by up to 1.6 K: write it that way, not "14 temperatures".

Your keys:

- **OH + CH<sub>4</sub>:** `kinetics.OH_CH4.berg_2024_table` (14 rows: *T*, its uncertainty, *k* in
  10⁻¹⁴ cm³ molecule⁻¹ s⁻¹, its uncertainty, canister), `berg_2024_arrhenius` (the authors' fit: *A* =
  (2.0 ± 0.2) × 10⁻¹², *E*<sub>a</sub>/*R* = 1706 ± 35 K, 280–340 K), `arrhenius_iupac` (1.85 × 10⁻¹²
  exp(−1690 K/*T*), 200–300 K), `three_parameter_iupac` (1.85 × 10⁻²⁰ *T*<sup>2.82</sup> exp(−987 K/*T*),
  195–420 K), `k_1234K_bott_cohen` ((4.3 ± 0.9) × 10⁻¹² at 1234 K, measured), `dH_r_iupac` (−57.8 kJ mol⁻¹),
  `k_298_iupac` (6.4 × 10⁻¹⁵). Registry derive (recompute all): an unweighted least-squares fit of
  ln *k* on 1/*T* through all 14 points gives *E*<sub>a</sub>/*R* = 1721 K, *E*<sub>a</sub> = 14.31 kJ mol⁻¹,
  *A* = 2.08 × 10⁻¹² (the authors' 1706 K, in good agreement; their weighting is not stated, so say "an
  unweighted fit"); the two canister-A end points (286.0 K and 340.3 K) give 1846 K; local
  *E*<sub>a</sub> from the three-parameter form, *R*(987 K + 2.82*T*): 14.07 (250 K), 15.19 (298 K), 37.14
  kJ mol⁻¹ (1234 K); the three-parameter form at 1234 K gives 4.34 × 10⁻¹², against the measured 4.3 ×
  10⁻¹²; *k*(308 K)/*k*(298 K) = 1.20 from the Berg line.
- **NO + O<sub>3</sub>:** `kinetics.NO_O3.arrhenius_iupac` (1.4 × 10⁻¹² exp(−1310 K/*T*), 195–308 K),
  `curvature_michael_1981` (*E*/*R* = 1258 K over 195–260 K and 1656 K over 260–369 K), `dH_r_iupac`
  (−199.8 kJ mol⁻¹). Derive: *E*<sub>a</sub> = 10.89 kJ mol⁻¹; *k*(308 K)/*k*(298 K) = 1.15.
- **2 NO + O<sub>2</sub>:** `kinetics.NO_O2_termolecular.arrhenius_iupac` (3.3 × 10⁻³⁹ exp(+530 K/*T*),
  270–600 K, stored as E_over_R = −530), `k_minimum_T_olbregts` (the rate constant passes through a
  minimum near 600 K), `dH_r_iupac` (−114.1 kJ mol⁻¹). Derive: *E*<sub>a</sub> = −4.41 kJ mol⁻¹.
- **N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub>:** `kinetics.N2O4_dissociation.kinf_iupac`
  (1.15 × 10¹⁶ exp(−6460 K/*T*) s⁻¹), `dH_r_iupac` (57.3 kJ mol⁻¹); `kinetics.NO2_dimerization.kinf_iupac`
  (1.0 × 10⁻¹² cm³ molecule⁻¹ s⁻¹, independent of *T* over 250–300 K). Derive: *E*<sub>a,f</sub> =
  *R* × 6460 K = 53.71 kJ mol⁻¹, *E*<sub>a,r</sub> ≈ 0, against Δ<sub>r</sub>*H*° = 57.3 kJ mol⁻¹. Both are
  high-pressure limits (say so; the falloff is 10.5's).
- **N<sub>2</sub>O<sub>5</sub> ⇌ NO<sub>2</sub> + NO<sub>3</sub>:** `kinetics.N2O5_dissociation.kinf_iupac`
  (9.7 × 10¹⁴ (*T*/300 K)<sup>0.1</sup> exp(−11080 K/*T*) s⁻¹), `dH_r_iupac` (95.6 kJ mol⁻¹),
  `kinetics.NO2_NO3_association.kinf_iupac` (1.9 × 10⁻¹² (*T*/300 K)<sup>0.2</sup>). With
  *E*<sub>a</sub> = *RT*² d ln *k*/d*T*: *E*<sub>a,f</sub> = *R*(11080 K + 0.1*T*) = 92.37 kJ mol⁻¹ at 298 K,
  *E*<sub>a,r</sub> = 0.2*RT* (recompute). Do not use `Kc_298_iupac` (flag N1).

**A physics point the outline compresses, and the registry numbers show.** With rate constants in
concentration units, *K*<sub>c</sub> = *k*<sub>f</sub>/*k*<sub>r</sub>, and the van 't Hoff equation of 8.2,
written for *K*<sub>c</sub> of an ideal-gas reaction, carries Δ<sub>r</sub>*H*° − Δ*ν*<sub>g</sub>*RT*
(the reaction internal energy) in place of Δ<sub>r</sub>*H*°, because *K* = *K*<sub>c</sub>(*c*°*RT*/*p*°)<sup>Δ*ν*<sub>g</sub></sup>.
So *E*<sub>a,f</sub> − *E*<sub>a,r</sub> = Δ<sub>r</sub>*H*° − Δ*ν*<sub>g</sub>*RT* for a gas reaction, and
= Δ<sub>r</sub>*H*° for a reaction in solution or one with Δ*ν*<sub>g</sub> = 0. For N<sub>2</sub>O<sub>4</sub>
(Δ*ν*<sub>g</sub> = +1) the correction, about 2.5 kJ mol⁻¹ at 298 K, accounts for most of the 3.6 kJ mol⁻¹
between 53.7 and 57.3 (check in the script; the rest is within the evaluation's reliability). State the
relation with its condition, not as an unqualified equality; this is the outline's "and the reaction
enthalpy", made exact.

**A second physics point.** The outline lists "curved Arrhenius plots and negative activation energies
as signs of a composite mechanism". The registry's clearest curved plot is OH + CH<sub>4</sub>, which is
a single elementary step (H-atom abstraction): its curvature comes from a pre-exponential factor that
itself grows with temperature, not from a composite mechanism. Write it so: a curved plot means that
*E*<sub>a</sub> changes with temperature, which can happen within one step (a temperature-dependent
*A*, without explaining why: that is 11.1's and Chapter 25's) or when two paths or steps with different
barriers compete (a composite mechanism, the kink of NO + O<sub>3</sub> is consistent with that; give no
cause the registry does not hold); a negative *E*<sub>a</sub> is the clearer sign of a composite
mechanism (2 NO + O<sub>2</sub>). Do not attribute the OH + CH<sub>4</sub> curvature to tunneling
(quantum mechanics stays out).

**Missing.** No food, drug-stability or biological rate constants at several temperatures; no
atmospheric OH concentration or methane lifetime (so no lifetimes in the In practice box). A value you
need that is not there is proposed in your note with its source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s104-…}` from `compute/ch10/ch10_04.py`. Values earlier chapters printed are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and
* as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **ln of an exponential; linearizing an equation**, where the linear form is first written. Taking
   the natural logarithm of *k* = *A* exp(−*E*<sub>a</sub>/*RT*) turns the product into a sum (10.1's
   note) and undoes the exponential (10.2's note): ln *k* = ln *A* − (*E*<sub>a</sub>/*R*)(1/*T*), which has
   the form *y* = *b* + *mx* with *y* = ln *k* and *x* = 1/*T*; a curve becomes a straight line whose
   slope and intercept are the two parameters. One to four sentences; cite 10.1 and 10.2 in a clause
   each rather than re-explaining the rules.
2. **d ln *k*/d*T* and d ln *k*/d(1/*T*) as slopes**, where *E*<sub>a</sub> is defined in general.
   d ln *k*/d(1/*T*) is the slope of the Arrhenius plot, −*E*<sub>a</sub>/*R*; by the chain rule (with
   d(1/*T*)/d*T* = −1/*T*², Section 8.2's note) d ln *k*/d*T* = *E*<sub>a</sub>/*RT*², the fractional change
   of *k* per kelvin. On a curved plot the slope differs from point to point, and so does
   *E*<sub>a</sub>. Brief: 8.2 has the full chain-rule note; one to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch06_03.tex` (the Clausius–Clapeyron straight line, `fig-ch06-bnd-vapor`, and how its slope is
read), `book/src/ch08_02.tex` (the van 't Hoff Derivation and its chain-rule Math note; the "doubles for
every so many kelvin" passage), `book/src/ch05_03.tex` (a Derivation with assumptions first and units at
the end), `book/src/ch01_02.tex` (the Maxwell–Boltzmann figure you cite, and a misconception answered
with numbers), `book/src/ch05_04.tex` (an In practice box), their practice and solution files, and
`book/compute/ch08/ch08_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–9. The voice file's §5 sample includes a cooking story and the
Everest egg; do not borrow them or their settings.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch10_04.tex` | replace the placeholder; starts `\section{Activation energy and the Arrhenius plot}\label{sec-ch10-arrhenius}` (numbers as 10.4) |
| `SB/src/ch10_04_…` (Practice and Challenges; see below) | the section's Practice items and Challenges |
| `SB/src/ch10_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch10/ch10_04.py` | every number; writes `SB/compute/out/ch10_04.tex`, figures, CSV; the least-squares fit is computed here |
| `SB/figures/` | figures named `ch10_04_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch10/10-04/draft/writer_note.md` | your note |

**Practice items and Challenges.** The editor-in-chief renamed the end-of-chapter sets on 2026-11-12:
exercises are now **Practice** items (printed P10.n) and problems **Challenges** (printed C10.n). A
conversion of macros, file names and label prefixes is being made in `book/` now; its record will be
`work/practice_challenges_conversion.md`. Read it before you write your set. If it exists, use exactly
the file name, macros and label prefixes it names (seen in `book/src` mid-conversion on 2026-11-13:
file `ch09_02_practice.tex`, `\practicegroup{sec-…}`, `\practiceitem{prc-ch09-nrn-…}{…}`,
`\challengeitem{chl-ch09-nrn-…}{…}`; the record, not this list, is authoritative). If it does not exist
when you start, write the old forms (`SB/src/ch10_04_exercises.tex`, `\exgroup{sec-ch10-arrhenius}`,
`\exercise{exr-ch10-arr-…}`, `\problem{exr-ch10-arr-…}`); they are converted afterward. Say in your
note which you used. In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `arr-`: `eq-ch10-arr-…`, `fig-ch10-arr-…`,
`tab-ch10-arr-…`, `ex-ch10-arr-…`, `der-ch10-arr-…`, and the Practice and Challenge labels with the
prefixes above. `\val` keys start with `s104-`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch10.tex`, the placeholders
for 10.1–10.3 and 10.5, the opener, Chapters 0–9, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s104/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch10\.S4|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
practice and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s104/book_print.pdf --pages
a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of
the text height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s104/src/ch10_04.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the
Write and Edit tools. The two-temperature form with numbers, the Derivation's van 't Hoff step for
*K*<sub>c</sub>, and *k* = *A* exp(−*E*<sub>a</sub>/*RT*) with molecule units are wide: set them as `align`
lines and check the 320 px reflow. A table (if you print the Berg data, `tab-ch10-arr-berg`, 14 rows:
*T*/K, *k*/(10⁻¹⁴ cm³ molecule⁻¹ s⁻¹), canister) needs a marked header row and right-aligned numeric
cells in HTML; the figure's CSV may carry the data instead, and the long description must then say that
the data table is in the details. Check that MathML reads *E*<sub>a,f</sub>, exp(−*E*<sub>a</sub>/*RT*),
the molecule units and 1/*T* sensibly. Wait for every build to finish before reporting. Render every
figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **The Arrhenius equation and plot, as text with Math notes 1 and 2 and Figure 1.** Lead with a
  concrete case and a number: the rate constant of OH + CH<sub>4</sub>, the reaction that removes most
  methane from the air, rises by a factor (from the script) between the coldest and warmest
  measurements of Berg et al. Then *k* = *A* exp(−*E*<sub>a</sub>/*RT*) (`eq-ch10-arr-arrhenius`) with
  *E*<sub>a</sub> and *A* defined after it, *A* in the units of *k*; the linear form
  (`eq-ch10-arr-lin`); the Arrhenius plot of the Berg data with an unweighted least-squares line
  (`fig-ch10-arr-plot`); *E*<sub>a</sub> and *A* from slope and intercept (numbers, in good agreement with
  the authors' fit). The family resemblance to 6.3's and 8.2's plots (one sentence). The general
  definition *E*<sub>a</sub> = *RT*² d ln *k*/d*T* (`eq-ch10-arr-ea`), which equals the Arrhenius
  parameter when the plot is straight and defines a local value when it is not. Limiting cases: as
  *T* → ∞ the exponential tends to 1 and *k* to *A*, the rate constant if every encounter reacted (in
  words; no collision theory); a small *E*<sub>a</sub> makes *k* nearly independent of *T*.
- a **Worked example**: the activation energy of OH + CH<sub>4</sub> from two temperatures. The two
  canister-A end points (registry; *T* and *k* printed). Method: the two-temperature form
  ln(*k*<sub>2</sub>/*k*<sub>1</sub>) = −(*E*<sub>a</sub>/*R*)(1/*T*<sub>2</sub> − 1/*T*<sub>1</sub>)
  (`eq-ch10-arr-two`), then *A* from either point. What the student would ask: why does this differ from
  the fit of Figure 1? (Two points carry each one's scatter in full; the fit averages 14; the difference,
  in percent, from the script.) Your turn: *k* at 310 K from the fitted parameters, or the two-point
  *E*<sub>a</sub> from the canister-B end points (answer in brackets).
- **The energy profile, in words.** Reactants must pass over a barrier on the way to products; the
  activation energy is roughly its height above the reactants per mole, and the fraction of molecules
  with enough energy to pass rises steeply with temperature (cite Figure~\ref{fig-ch01-spd-mb} and
  1.2's remark, in words; the exponential form is 11.1's). From the products' side the same barrier
  stands *E*<sub>a,r</sub> high, and the difference between the two heights is the energy of reaction. An
  optional schematic (TikZ, `fig-ch10-arr-profile`): energy against the progress of the reaction, the
  hump, *E*<sub>a,f</sub>, *E*<sub>a,r</sub> and their difference marked, with the N<sub>2</sub>O<sub>4</sub>
  heights drawn to scale from computed values (`spec/figures_and_accessibility.md` §4). If drawn, label
  the top "top of the barrier", not "activated complex" or "transition state", and keep it qualitative;
  schematics get a human editor's review, and an unclear one is cut.
- a **Derivation** (`der-ch10-arr-diff`): *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy.
  Assumptions first: a single reversible step at equilibrium, ideal gases or dilute solution, rate
  constants in concentration units. *K*<sub>c</sub> = *k*<sub>f</sub>/*k*<sub>r</sub> (10.3, unnumbered);
  ln *K*<sub>c</sub> = ln *k*<sub>f</sub> − ln *k*<sub>r</sub>; differentiate with respect to *T* and use
  `eq-ch10-arr-ea` for each rate constant; for the right side, the van 't Hoff equation (8.2) for *K*,
  converted to *K*<sub>c</sub> through *K* = *K*<sub>c</sub>(*c*°*RT*/*p*°)<sup>Δ*ν*<sub>g</sub></sup> (one line
  with the derivative of ln *T*); result *E*<sub>a,f</sub> − *E*<sub>a,r</sub> = Δ<sub>r</sub>*H*° −
  Δ*ν*<sub>g</sub>*RT* (`eq-ch10-arr-diff`), which is Δ<sub>r</sub>*H*° in solution or when
  Δ*ν*<sub>g</sub> = 0. Units at the end. Then the number in the text: N<sub>2</sub>O<sub>4</sub>
  dissociation, *E*<sub>a,f</sub> from the stored expression, *E*<sub>a,r</sub> ≈ 0, against
  Δ<sub>r</sub>*H*° − *RT* (numbers from the script, the remaining difference stated against the
  evaluation's reliability). Meaning: an endothermic step has a forward barrier at least as high as its
  reaction energy; a recombination of two radicals often has almost none.
- a **Common misconception**, worded as the wrong idea: "Many students carry from general chemistry the
  rule that every reaction rate doubles for each 10 K rise in temperature." Reply: the factor is
  exp[(*E*<sub>a</sub>/*R*)(1/*T*<sub>1</sub> − 1/*T*<sub>2</sub>)], so it depends on *E*<sub>a</sub> and on
  the temperature; doubling between 298 K and 308 K needs *E*<sub>a</sub> of about 53 kJ mol⁻¹ (from the
  script); NO + O<sub>3</sub> rises by only a factor of about 1.15 and OH + CH<sub>4</sub> about 1.20,
  while the dissociation of N<sub>2</sub>O<sub>5</sub> more than triples (numbers from the script); and
  the same *E*<sub>a</sub> gives a smaller factor at higher temperature because of the 1/*T*². Section 8.2
  found the same kind of rule for *K* (cite in a clause).
- **Curved plots and negative activation energies, as text with Figure 2.** Over a wide range the
  OH + CH<sub>4</sub> plot bends (Figure 2): the local *E*<sub>a</sub> rises from 250 K to 1234 K (numbers),
  and the 1234 K measurement lies far above the low-temperature Arrhenius line (factor from the script)
  but on the three-parameter curve. Then the second physics point (§5) in two or three sentences. NO +
  O<sub>3</sub>: two slopes below and above 260 K (numbers). 2 NO + O<sub>2</sub>: *k* falls as *T* rises,
  *E*<sub>a</sub> = −4.4 kJ mol⁻¹ (from the script), and the rate constant passes through a minimum near
  600 K; a single step cannot have a negative barrier, so a negative *E*<sub>a</sub> is a sign that the
  measured constant is a composite of several steps (your one forward pointer, to 10.5).
- an **In practice** box (`\begin{practice}{…}`): why methane outlasts many pollutants in the cold upper
  troposphere. Air at a chosen upper-tropospheric temperature within the IUPAC range (for example 230 K or
  250 K; stated as typical, no altitude data needed) reacts with OH more slowly than at 298 K by a factor
  from the IUPAC Arrhenius expression (200–300 K), and so climate models need the rate constant at
  every temperature, which is what the Berg measurements supply (one sentence). No lifetimes (not
  stored). If you judge this too close to 10.1's In practice box on the same reaction, replace it by none
  and say so in your note.

Box count: Worked example, Derivation, Common misconception, In practice, plus two Math notes; four
boxes, no two of a type adjacent.

**History.** None needed, and no historical image: the section tells no history (Arrhenius 1889 would
need a checked registry source; leave the date out, the name stays as the equation's name).

Figures (two, and an optional schematic):

1. **The Arrhenius plot** (`fig-ch10-arr-plot`): ln(*k*/(cm³ molecule⁻¹ s⁻¹)) against 1/*T* for the 14
   Berg measurements, canister A and B with distinct markers (and fill or shape, not color alone), the
   unweighted least-squares line, and a secondary label of *T* in kelvin along the top if it helps
   reading (optional). Message: ln *k* falls on a straight line in 1/*T*, and its slope is
   −*E*<sub>a</sub>/*R*. Caption: "measured" points, "fit" line. Error bars from the stored uncertainties
   if they do not clutter.
2. **A plot that curves** (`fig-ch10-arr-curved`): ln *k* against 1/*T* for OH + CH<sub>4</sub> from about
   200 K to 1234 K, the three-parameter form as a solid curve, the low-temperature Arrhenius line extended
   as a dashed line, and the measured 1234 K point as a marker (with its uncertainty). Message: over a
   wide temperature range the Arrhenius plot of even a single step bends, so *E*<sub>a</sub> changes with
   temperature. Caption: "computed from the evaluated expressions" and "measured". Do not put the Berg
   points on this figure unless the caption says they come from a different source.

Each figure with caption (finding first), alt text and long description through `\val`, and CSV of the
plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: *E*<sub>a</sub> and *A* of NO + O<sub>3</sub> from its rate
constants at two stated temperatures (computed from the evaluated expression, said so), and *k* at a
third temperature; the factor by which *k* of N<sub>2</sub>O<sub>5</sub> dissociation (high-pressure
limit) rises between 298 K and 308 K, from its activation energy; the activation energy that would make a
rate double between 310 K and 320 K, and why it differs from the 298–308 K value (Math skill: 1/*T*
differences); d ln *k*/d*T* for OH + CH<sub>4</sub> at 298 K in percent per kelvin, compared with the
same quantity for 8.2's dinitrogen tetroxide *K* (recomputed from the registry); *E*<sub>a,f</sub> −
*E*<sub>a,r</sub> for N<sub>2</sub>O<sub>5</sub> ⇌ NO<sub>2</sub> + NO<sub>3</sub> from the two stored
expressions, against Δ<sub>r</sub>*H*° − *RT* (the N<sub>2</sub>O<sub>5</sub> numbers, not shown in the text);
by what factor *k* of 2 NO + O<sub>2</sub> falls between 298 K and 400 K; reading *E*<sub>a</sub> off a
slope stated in kelvin (Math skill, if it helps). Challenges 1–3, for example: the local activation
energy of OH + CH<sub>4</sub> from the three-parameter form, *E*<sub>a</sub> = *R*(*D* + *nT*), derived from
the definition `eq-ch10-arr-ea` (a Math-skill Challenge on differentiating ln of a product with a power
of *T*), evaluated at 250 K and 1234 K, and the ratio of the measured 1234 K constant to the
low-temperature Arrhenius line; the scatter of two-point estimates: the *E*<sub>a</sub> from every
canister-A pair of neighboring temperatures, their spread, and why the fit of all 14 is better (numbers
from the script); the N<sub>2</sub>O<sub>4</sub> energy balance worked fully, including the
Δ*ν*<sub>g</sub>*RT* term, at 250 K and 300 K, showing how the correction changes with temperature. Each
with a full worked solution whose numbers come from the compute script. Vary contexts (the atmosphere and
climate, combustion and engines, the laboratory). Avoid mechanisms (10.5: do not derive why
2 NO + O<sub>2</sub> has a negative *E*<sub>a</sub>), collision theory, the Boltzmann factor and the
Eyring equation (11.1), catalysts (11.2), and the examples the other sections own (§2).

**Orchestrator note (2026-11-13):** formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and tables, with more digits only where a calculation needs them, and the text says so where it happens (formatting §7, editor-in-chief 2026-11-13).
