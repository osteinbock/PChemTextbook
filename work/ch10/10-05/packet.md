# Section packet: 10.5 From elementary steps to rate laws

Chapter 10 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapter 0 is being
written at the same time as Chapter 10. You work only in your sandbox `sandboxes/s105/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 10.1–10.4 are written at the same time
in `sandboxes/s101/` … `s104/`; the orchestrator merges all five into `book/` afterward. In SB,
Chapters 1–9 are real; Chapter 0 and the other four Chapter 10 sections are heading-only
placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md` if it exists,
otherwise `writer_common_v3.md`; where this packet and the rule files differ, the rule files win. Part
II belongs to semester 1, and quantum mechanics stays out (outline header): an energized molecule is
described as one with enough energy in its vibrations and rotations to come apart, in plain words, with
no energy levels or state counting (RRK and RRKM theory stay out).

## 1. Assignment

- **Section:** 10.5 *From elementary steps to rate laws*, Chapter 10 *Reaction rates and the steps
  behind them*, the last of five.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 450 words on elementary reactions, molecularity and mechanisms; 450 on
  pre-equilibrium with 2 NO + O<sub>2</sub>; 300 on the misconception; 400 on the steady-state
  approximation and its conditions (with the two Math notes); 800 on the H<sub>2</sub> + Br<sub>2</sub>
  Worked example with chain branching in two sentences; 800 on Lindemann–Hinshelwood with its
  Derivation and the falloff figure.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 10.5 | From elementary steps to rate laws | 4 | Elementary reactions and molecularity; the rate law of an elementary step; a mechanism as a sequence of elementary steps; pre-equilibrium; the steady-state approximation and the conditions under which it holds; the H<sub>2</sub> + Br<sub>2</sub> chain reaction (initiation, propagation, termination) as a Worked example of the steady-state approximation, with chain branching and explosions in two sentences; the Lindemann–Hinshelwood mechanism and the pressure dependence of unimolecular reactions; agreement with a rate law supports a mechanism but does not prove it | Eliminating an intermediate algebraically; limiting forms of a fraction at high and low concentration |

  The H<sub>2</sub> + Br<sub>2</sub> chain moved here from Section 11.3 at the editor-in-chief's approval
  (2026-11-12, `spec/CHANGELOG.md`); 11.3 is now "Oscillating reactions". The title was kept after the
  title check (it shares topics, not wording, with Engel & Reid 19.1 "Reaction Mechanisms and Rate Laws",
  which renamed Chapter 10). Avoid as subsection headings "Reaction mechanisms", "Elementary
  reactions", "Pre-equilibria", "Unimolecular reactions", "Kinetic and thermodynamic control",
  "Radical-Chain Reactions", "Examples of reaction mechanisms" (Atkins 17E–17F and Engel & Reid 19.5,
  from memory except the last, not from a checked contents page; the style checker checks). Standard
  names ("The steady-state approximation", "The Lindemann–Hinshelwood mechanism") are acceptable under
  the title principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better.
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch10_opener.tex` is the
  orchestrator's, do not edit it): "thermodynamics says diamond should turn into graphite and a sugar
  cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
  drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate question
  with its own laws." This section closes the chapter by explaining where measured rate laws come
  from: a few elementary steps, each with the simple rate law its equation implies, combine into the
  half orders, inhibition terms, negative activation energies and pressure-dependent constants that the
  earlier sections measured. The "ozone-destroying radicals" of the opener are chain carriers, and
  this section shows how a chain runs.

## 2. Neighbors

**Who owns what in Chapter 10.** All five sections are written at the same time. In SB the other four
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch10-rates}`, `Section~\ref{sec-ch10-time}`, `Section~\ref{sec-ch10-sequence}` and
`Section~\ref{sec-ch10-arrhenius}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Rate of reaction *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; rate laws, partial and overall orders, *k* and its units (the molecule-unit conversion); orders come from experiment, not the equation (misconception: it states the H<sub>2</sub> + Br<sub>2</sub> rate law *v* = *k*[H<sub>2</sub>][Br<sub>2</sub>]<sup>1/2</sup> at early times, says that HBr later appears in a denominator, and may point to you for where the half comes from); 2 NO + O<sub>2</sub>: *v* = *k*[NO]²[O<sub>2</sub>] and its 298 K constant from initial rates; isolation and *k*<sub>obs</sub> | 10.1 |
| First, second and zero order integrated; half-lives; N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub> at 298 K "in nitrogen at high pressure" with NO<sub>3</sub> removed (it may point to you for why its rate constant depends on pressure); zero order of a saturated enzyme, in words | 10.2 |
| A ⇌ B and relaxation; *K* = *k*<sub>f</sub>/*k*<sub>r</sub> for an elementary reversible step at equilibrium; consecutive A → B → C with the two limits (when *k*<sub>2</sub> ≫ *k*<sub>1</sub>, B stays small and changes slowly; it stops before naming the steady-state approximation); the terms intermediate and rate-determining step; the Euler method | 10.3 |
| The Arrhenius equation, *E*<sub>a</sub> = *RT*² d ln *k*/d*T* as the general definition; *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy; curved plots; the negative activation energy of 2 NO + O<sub>2</sub> (−4.4 kJ mol⁻¹) and its minimum near 600 K, stated as a sign of a composite mechanism, with a pointer to you | 10.4 |
| **Elementary reactions and molecularity (unimolecular, bimolecular, termolecular); the rate law of an elementary step follows from its equation (the one case where it does); a mechanism as a sequence of elementary steps that adds up to the overall equation; intermediates eliminated algebraically (Math note); pre-equilibrium (2 NO + O<sub>2</sub>: third order and the negative activation energy explained; two candidate pre-equilibria and a single termolecular step all fit); agreement with a rate law supports a mechanism but does not prove it (misconception); the steady-state approximation and the conditions under which it holds; the H<sub>2</sub> + Br<sub>2</sub> chain (Worked example: initiation, propagation, inhibition, termination; the rate law with [HBr] in the denominator; its limiting forms, Math note); chain branching and explosions in two sentences; the Lindemann–Hinshelwood mechanism (Derivation by the steady state of the energized molecule) and the pressure dependence of unimolecular reactions (N<sub>2</sub>O<sub>5</sub> falloff, figure)** | **10.5** |

So in this section: cite 10.1 for *v*, orders and *k*; 10.3 for *K* = *k*<sub>f</sub>/*k*<sub>r</sub>, intermediates
and the rate-determining step; 10.4 for activation energies and the negative *E*<sub>a</sub> of
2 NO + O<sub>2</sub> (one clause each; do not re-teach). You deliver three pointers that may arrive from
the parallel sections: the half order of H<sub>2</sub> + Br<sub>2</sub> (10.1), the pressure dependence of
N<sub>2</sub>O<sub>5</sub>'s rate constant (10.2), and the negative activation energy of
2 NO + O<sub>2</sub> (10.4). Each is delivered by your text whether or not the pointer survives. Number
the pre-equilibrium rate law (suggested `eq-ch10-mec-pre`), the steady-state condition
(`eq-ch10-mec-ss`), the H<sub>2</sub> + Br<sub>2</sub> rate law (`eq-ch10-mec-hbr`) and the Lindemann rate
constant (`eq-ch10-mec-lind`); 11.2 (Michaelis–Menten through the steady state) will cite them after the
merge.

**Chapter 10's shared examples, so that no calculation is done twice.** Yours: the mechanisms of
2 NO + O<sub>2</sub> (no new numbers needed beyond its 298 K constant and *E*<sub>a</sub>, recomputed in
your script); H<sub>2</sub> + Br<sub>2</sub> (the NIST elementary rate constants and the JANAF Br data);
the falloff of N<sub>2</sub>O<sub>5</sub> dissociation (and, for Practice items, of N<sub>2</sub>O<sub>4</sub>
dissociation or NO<sub>2</sub> + NO<sub>3</sub> association). Others': OH + CH<sub>4</sub> (10.1, 10.4);
NO + O<sub>3</sub>, carbon-14, amoxicillin, ethanol (10.2); lactose, water, technetium, the
N<sub>2</sub>O<sub>4</sub> *K* at 298 K (10.3); all Arrhenius parameters and *E*<sub>a,f</sub> −
*E*<sub>a,r</sub> (10.4).

**One set of rules for the whole chapter** (all five packets carry them):

- **Rate convention.** *k* always refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; for H<sub>2</sub> + Br<sub>2</sub> →
  2 HBr, *v* = ½ d[HBr]/d*t*. The registry follows the same IUPAC convention
  (`work/ch10/registry_values.md`, "Rate convention"; for 2 Br + M → Br<sub>2</sub> + M,
  −½ d[Br]/d*t* = *k*[Br]²[M]). Every *k* is printed with its step written out; a factor 2 that enters
  from a step consuming or making two of a species is written explicitly and explained once.
- **Units.** Concentrations in mol L⁻¹. Gas-phase rate constants are stored in molecule units (cm³
  molecule⁻¹ s⁻¹); the unimolecular constants in s⁻¹; the low-pressure limits as a coefficient times
  [N<sub>2</sub>]. Print molecule units in math mode (`$\mathrm{cm^3\,molecule^{-1}\,s^{-1}}$`) with the
  mol L⁻¹ value beside them at first use, citing 10.1. The composite constant of H<sub>2</sub> + Br<sub>2</sub>
  has units (L mol⁻¹)<sup>1/2</sup> s⁻¹ (convert in the script; a Practice item may ask for them).
  Pressure in bar; [M] = *p*/(*k*<sub>B</sub>*T*) for the third body. Never "M" as a concentration unit
  (M is the third body here).
- **Values at 298 K** are the stored preferred values where they exist; IUPAC values are for "298 K":
  write 298 K. The H<sub>2</sub> + Br<sub>2</sub> numbers are at 500 K or 600 K (below).
- **Computed, not measured.** Bodenstein and Lind's measured *k* and *k*′ are not available from an open
  source. Your H<sub>2</sub> + Br<sub>2</sub> constants are computed from evaluated elementary rate
  constants (NIST) and JANAF thermochemistry, and the text says so. Falloff curves are computed from the
  evaluated expressions. No added noise.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **8.1** (`sec-ch08-constant`) owns *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); you need it for the Br<sub>2</sub> ⇌
  2 Br equilibrium (from JANAF Δ<sub>f</sub>*G*° of Br, `species.Br.janaf_gibbs_table`), converted to
  *K*<sub>c</sub> in molecule cm⁻³ or mol L⁻¹ (one line with *p*°/(*k*<sub>B</sub>*T*) or *p*°/(*RT*)). Recompute
  in your own script; do not read 8.1's `\val` keys.
- **8.2** (`sec-ch08-shifting`) owns the van 't Hoff equation; one clause if the apparent activation
  energy of a pre-equilibrium mechanism needs the temperature dependence of *K*<sub>1</sub>.
- **1.2** (`sec-ch01-speeds`) owns the collision frequency, which a Lindemann picture tempts you to use
  for the activation rate constant. Do not compute *k*<sub>1</sub> from collision theory (11.1); keep the
  Lindemann rate constants as measured limits.
- **5.1** (`sec-ch05-gibbs`) and the chapter opener carry "thermodynamics says nothing about rates";
  not needed here.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.3 (`sec-ch00-estimates`) is planned
to name the steady state as a deliberate approximation, with the idea that knowing when an approximation
holds is part of the answer. That is the spirit of your "conditions" paragraph; you may cite
Section~\ref{sec-ch00-estimates} once, never its content.

**What Sections 10.1, 10.3 and 10.4 will establish** (written in parallel; cite only by section
label): 10.1: *v* and its convention, rate laws, orders, units, molecule units, *k*<sub>obs</sub>, the
2 NO + O<sub>2</sub> rate law and 298 K constant, the stated form of the H<sub>2</sub> + Br<sub>2</sub>
rate law. 10.3: *K* = *k*<sub>f</sub>/*k*<sub>r</sub> for an elementary reversible step; intermediate;
rate-determining step for a sequence of irreversible first-order steps; the *k*<sub>2</sub> ≫ *k*<sub>1</sub>
limit in which B stays small. 10.4: *E*<sub>a</sub> = *RT*² d ln *k*/d*T*; *E*<sub>a,f</sub> − *E*<sub>a,r</sub>
= Δ<sub>r</sub>*H*° − Δ*ν*<sub>g</sub>*RT* for an ideal-gas step (so the temperature coefficient of a
*K*<sub>c</sub> is a reaction energy, not exactly the enthalpy); the negative *E*<sub>a</sub> of
2 NO + O<sub>2</sub>.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
- 8.1 (`sec-ch08-constant`): "A reacting mixture moves downhill in Gibbs energy until the slope
  $\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ vanishes, so the standard reaction Gibbs energy
  fixes the equilibrium constant, $K=\exp(-\Delta_\mathrm{r}G^\circ/RT)$."
- 8.2 (`sec-ch08-shifting`): "Adding or removing a substance and compressing a gas mixture move the
  reaction quotient away from the equilibrium constant, while a change of temperature moves the
  constant itself."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). Prefer none. The steady-state approximation returns in Michaelis–Menten kinetics (11.2), three
sections later; if you spend your one pointer, that is the only candidate, and 11.2 must deliver it (its
outline row says "the Michaelis–Menten mechanism through the steady state", so it will). Chain
branching and explosions get their two sentences here and are not promised elsewhere; catalysts,
enzymes and oscillations (Chapter 11) are not previewed.

**Later chapters** (no pointers): 11.1 collision theory, the steric factor, the activated complex,
Eyring; 11.2 catalysts, Langmuir, Michaelis–Menten, inhibition; 11.3 oscillating reactions, autocatalysis
and feedback (do not discuss autocatalysis here; a chain is not autocatalysis); 12.2 diffusion-controlled
rate constants; Chapter 21 photochemistry (initiation by light is named only, if at all).

## 3. Prerequisites the reader brings

General chemistry: mechanisms with a slow step, intermediates, molecularity as a word, "the rate law of
the slow step". Algebra: solving two linear equations for two unknowns, factoring (Chapter 0 is the
refresher). Chapter 8: *K* from Δ<sub>r</sub>*G*° and its temperature dependence (8.1, 8.2). Sections
10.1, 10.3, 10.4 (parallel): rate laws and orders, *K* = *k*<sub>f</sub>/*k*<sub>r</sub>, rate-determining
step, activation energy.

## 4. Notation (`spec/notation.md`)

**Listed:** ***v***, ***k***, ***E*<sub>a</sub>** (§4), ***K*** (§3), Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*G*° (§1),
***k*<sub>B</sub>**, ***R***, ***T***, ***p***, ***p*°**.

**Not in notation.md; use these forms and list them in your note** (all five Chapter 10 writers use
the same forms; the chapter reader collects one batch in the format of `spec/notation.md` §9):

- **[J]**, species upright; ***ν*<sub>J</sub>** with J as the generic label.
- ***k*<sub>1</sub>, *k*<sub>−1</sub>, *k*<sub>2</sub>, …** for numbered elementary steps, the minus sign
  for the reverse of a step (`k_{-1}`); number the steps of each mechanism in the text where the
  mechanism is written, (1), (2), …, with the reverse of step 1 as (−1). For H<sub>2</sub> + Br<sub>2</sub>
  number the five steps once and keep the numbers.
- ***K*<sub>1</sub>** = *k*<sub>1</sub>/*k*<sub>−1</sub>, the concentration equilibrium constant of a fast
  pre-equilibrium (step 1); it is a *K*<sub>c</sub> in 10.3's sense (units may not cancel). Say once that
  it is written with concentrations.
- ***k*<sub>obs</sub>**, the measured composite constant (10.1's symbol, here for a combination such as
  *k*<sub>2</sub>*K*<sub>1</sub>); for H<sub>2</sub> + Br<sub>2</sub> write the composite in terms of the step
  constants (*k*<sub>2</sub>*K*<sup>1/2</sup>, with *K* the Br<sub>2</sub> dissociation constant written in
  concentrations) and the inhibition ratio *k*<sub>4</sub>/*k*<sub>3</sub> written out, not as *k*′.
- **M** (upright, `\mathrm{M}`), any third body (a collision partner that takes up or gives energy);
  [M] its concentration, = *p*/(*k*<sub>B</sub>*T*) in molecule units for a bath gas.
- **A\*** (`\mathrm{A}^*`), an energized molecule in the Lindemann mechanism; in matplotlib a plain *.
  The asterisk here is not a standard state (°) and not a complex conjugate (Part III): say "energized"
  once.
- ***k*<sub>0</sub>, *k*<sub>∞</sub>** (`k_0`, `k_\infty`), the low- and high-pressure limits of a
  unimolecular rate constant (IUPAC's names). In this section subscript 0 means the low-pressure limit,
  not "initial": write initial concentrations, if any, with words or [J]<sub>init</sub>, and say once
  what *k*<sub>0</sub> means. *k*<sub>0</sub> is proportional to [M].
- ***F*<sub>c</sub>** or "a broadening factor": only if you print the evaluated falloff curve's
  correction; prefer words ("an empirical broadening factor from the evaluation") over a symbol, because
  *F* is the Faraday constant (Chapter 9) and the phase-rule *F* (7.4).

**Collisions:**

- **M third body against *M* molar mass and M the molar unit:** upright M only as the third body; no
  molar mass and no "M" unit in this section.
- ***k*<sub>0</sub> against [J]<sub>0</sub>:** above.
- ***K* the constant against K the kelvin:** the constant is italic *K* in math mode; the unit is
  `\kelvin` inside `\SI`. In alt text and long descriptions write "equilibrium constant" in words and
  spell "kelvin" in any sentence that also holds the constant.
- ***K*<sub>1</sub> (a pre-equilibrium constant) against *k*<sub>1</sub> (a rate constant):** capital and
  lower case of the same letter with the same subscript in one paragraph; read them aloud once in the
  text ("the equilibrium constant *K*<sub>1</sub> of step 1") so a screen-reader user hears the
  difference, and check that MathML keeps the case.
- **H, Br as atoms** (radicals) written upright without a dot; say once that they are atoms with an
  unpaired electron, in plain words (no orbitals).
- ***v*** rate only; ***E*<sub>a</sub>**, never a bare *E*.
- **Species A upright** in the Lindemann mechanism (A → products); no italic *A* here (the
  pre-exponential factor is 10.4's).

**Terms** (`\term` once each): elementary reaction, molecularity (with unimolecular, bimolecular and
termolecular defined in the same sentence or the next), reaction mechanism (or mechanism), pre-equilibrium,
steady-state approximation, chain reaction, chain carrier, initiation, propagation, termination,
inhibition (if it reads well), chain branching, third body, Lindemann–Hinshelwood mechanism, falloff (if
it reads well). Do not `\term` intermediate or rate-determining step (10.3), rate law, order (10.1),
activation energy (10.4).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 10 values are in the registry (merged 2026-11-13) under the new top-level group
`kinetics`. Read **in full** `work/ch10/registry_values.md` (the keys and the derivations the registry
agent checked) and the registry numbers check `work/ch10/flags_registry.json` (0 errors, 5 should-fix,
3 suggestions; every finding concerns every section; decide in your script how to handle any that
touch you, and say so in your note). The should-fix findings, for orientation: **N1** (yours if you use
it): `kinetics.N2O5_dissociation.Kc_298_iupac` (2.3 × 10⁻¹¹ cm³ molecule⁻¹) is a room-temperature value
quoted on the data sheet, not the ratio of the stored rate constants (which gives 2.75 × 10⁻¹¹ at
298 K); call it a room-temperature value, or better, do not use it; **N2** (yours in spirit): the
N<sub>2</sub>O<sub>5</sub> dissociation constants describe N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub>
alone, a unimolecular step, which is what the falloff concerns; never present them as the rate of
2 N<sub>2</sub>O<sub>5</sub> → 4 NO<sub>2</sub> + O<sub>2</sub>; N3 the NO<sub>2</sub> dimerization half-life
ignores the fast reverse reaction (irrelevant to falloff); N4 carbon-14 stored twice; N5 two Eigen
source locators.

Your keys:

- **H<sub>2</sub> + Br<sub>2</sub>:** `kinetics.Br_H2.rate_constant_nist` (Br + H<sub>2</sub> → HBr + H;
  *A* = 8.0 × 10⁻¹¹ cm³ molecule⁻¹ s⁻¹, *n* = 0.43, *E*<sub>a</sub> = 74581 J mol⁻¹, 214–1700 K, in the form
  *A*(*T*/298 K)<sup>*n*</sup> exp(−*E*<sub>a</sub>/*RT*)), `kinetics.H_Br2.rate_constant_nist` (H + Br<sub>2</sub>
  → HBr + Br; 300–1700 K), `kinetics.H_HBr.rate_constant_nist` (H + HBr → H<sub>2</sub> + Br; 214–1700 K),
  and `species.Br.janaf_gibbs_table` (Δ<sub>f</sub>*G*° of Br(g) at 298.15 K and 350–800 K). Do not print the
  NIST three-parameter forms in the text (their *A*, *n* and *E*<sub>a</sub> would collide with 10.4's
  two-parameter Arrhenius symbols); evaluate them in the script and print rate constants at the chosen
  temperature. Work at 500 K (or 600 K; the classic experiments ran near 500–575 K, which you may say
  without names or dates): JANAF's Δ<sub>f</sub>*G*° of Br(g) refers to Br<sub>2</sub>(g) only above the
  boiling point of bromine, so the registry's *K*<sub>p</sub> = exp(−2Δ<sub>f</sub>*G*°(Br)/*RT*) for
  Br<sub>2</sub>(g) ⇌ 2 Br(g) is valid from 350 K up (state the temperature, do not explain JANAF's
  reference states). Registry derive (recompute): *k*<sub>4</sub>/*k*<sub>3</sub> = 0.0762 (500 K), 0.0884
  (600 K); *K*<sub>p</sub> = 2.258 × 10⁻¹⁵ (500 K), 5.388 × 10⁻¹² (600 K); *K*<sub>c</sub> = 3.271 × 10⁴ and
  6.505 × 10⁷ molecule cm⁻³; *k*<sub>2</sub>*K*<sub>c</sub><sup>1/2</sup> = 2.92 × 10⁻¹⁶ (500 K) and
  2.80 × 10⁻¹³ (600 K) cm<sup>3/2</sup> molecule<sup>−1/2</sup> s⁻¹. **Candor:** the H + Br<sub>2</sub>
  record was itself fitted to the H<sub>2</sub> + Br<sub>2</sub> mechanism, so *k*<sub>4</sub>/*k*<sub>3</sub> is not
  independent of the overall reaction data; one clause in the text or the caption ("from evaluated
  elementary rate constants, one of which was fitted to this mechanism"). No history (Bodenstein and
  Lind, 1907) unless you add a checked source to the registry's `history` section; the section tells no
  other history.
- **N<sub>2</sub>O<sub>5</sub> falloff:** `kinetics.N2O5_dissociation.kinf_iupac` (9.7 × 10¹⁴
  (*T*/300 K)<sup>0.1</sup> exp(−11080 K/*T*) s⁻¹), `k0_iupac` (1.3 × 10⁻³ (*T*/300 K)<sup>−3.5</sup>
  exp(−11000 K/*T*) [N<sub>2</sub>] s⁻¹), `Fc_iupac` (0.35), with the IUPAC falloff formula written in the
  entries' `derive` text (Lindemann–Hinshelwood times a broadening factor *F*). Registry derive at 298 K
  (recompute): *k*<sub>∞</sub> = 6.90 × 10⁻² s⁻¹; at 1 bar N<sub>2</sub> ([N<sub>2</sub>] = 2.431 × 10¹⁹
  molecule cm⁻³) *k*<sub>0</sub> = 3.01 s⁻¹, *F* = 0.660, *k* = 4.45 × 10⁻² s⁻¹; as [N<sub>2</sub>] → 0, *k* →
  *k*<sub>0</sub>, proportional to *p*. The pure Lindemann form, *k* = *k*<sub>0</sub>*k*<sub>∞</sub>/(*k*<sub>0</sub> +
  *k*<sub>∞</sub>), gives a larger value at 1 bar (compute it); the evaluation's broadening factor is
  empirical: name it in one clause, do not derive it, and plot both.
- **For Practice items:** `kinetics.N2O4_dissociation.k0_iupac`, `kinf_iupac`, `Fc_iupac`;
  `kinetics.NO2_NO3_association.*` (the reverse of the N<sub>2</sub>O<sub>5</sub> dissociation: a
  termolecular association at low pressure, the other face of falloff);
  `materials.us_standard_atmosphere.*` (pressure at a stated altitude, `pressure_at_altitude`, and the
  temperature from `T0` and the lapse rate) if a Challenge sets falloff at altitude.
- **2 NO + O<sub>2</sub>:** `kinetics.NO_O2_termolecular.k_298_iupac`, `arrhenius_iupac` (*E*<sub>a</sub> =
  −4.4 kJ mol⁻¹, recompute), `dH_r_iupac`. The data sheet mentions two mechanisms (through NO<sub>3</sub>,
  better written as the peroxy isomer OONO, or through the dimer (NO)<sub>2</sub>); the pre-equilibrium
  constants are **not** stored, so your treatment is symbolic, with only the measured third-order *k* and
  *E*<sub>a</sub> as numbers.

**Missing.** Bodenstein and Lind's measured constants; the pre-equilibrium constants for 2 NO ⇌
(NO)<sub>2</sub> and NO + O<sub>2</sub> ⇌ OONO; the H<sub>2</sub> + O<sub>2</sub> explosion limits (so the
chain-branching sentences carry no numbers, or one you add with a source). A value you need that is not
there is proposed in your note with its source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s105-…}` from `compute/ch10/ch10_05.py`. Values earlier chapters printed are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and
* as plain Unicode characters, never mathtext (A* as a plain asterisk).

## 6. Math to explain at first use

1. **Eliminating an intermediate algebraically**, at the first steady-state calculation (Lindemann or
   H<sub>2</sub> + Br<sub>2</sub>, whichever comes first; the pre-equilibrium needs only one substitution).
   Setting d[I]/d*t* = 0 turns a differential equation into an algebraic one, which is solved for [I] in
   terms of the reactants; substituting that expression into the rate of product formation removes [I].
   With two intermediates (H and Br), there are two equations; adding them, or solving one for one
   unknown and substituting in the other, gives each. One to four sentences.
2. **Limiting forms of a fraction at high and low concentration**, where the Lindemann result (and the
   H<sub>2</sub> + Br<sub>2</sub> denominator) is read. For *ab*[M]/(*c*[M] + *b*): when *c*[M] ≫ *b* the *b* in
   the denominator is negligible and the fraction tends to *ab*/*c*, independent of [M]; when *c*[M] ≪ *b*
   it tends to *a*[M]; the crossover is where the two terms are equal. Use the actual symbols, not *a*, *b*,
   *c* (which collide with the van der Waals constants and activities); the letters here are only this
   packet's shorthand. One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch08_01.tex` (a Derivation that builds a rate-free equilibrium result step by step, with a
Worked example), `book/src/ch05_03.tex` (a Derivation with assumptions first and units at the end),
`book/src/ch08_04.tex` (a long Worked example with a table of steps), `book/src/ch01_02.tex` (a figure
with alt text and long description through `\val`; a misconception answered with numbers), their
practice and solution files, and `book/compute/ch08/ch08_01.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9; §6 item 3 matters
most here: a chain mechanism told as a chain of short clauses is the "bad Claude fingerprint", so write
each step's role in sentences of ordinary length and let the numbered equations carry the list. The
voice file's §5 sample includes a cooking story and the Everest egg; do not borrow them or their
settings.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch10_05.tex` | replace the placeholder; starts `\section{From elementary steps to rate laws}\label{sec-ch10-mechanisms}` (numbers as 10.5) |
| `SB/src/ch10_05_…` (Practice and Challenges; see below) | the section's Practice items and Challenges |
| `SB/src/ch10_05_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch10/ch10_05.py` | every number; writes `SB/compute/out/ch10_05.tex`, figures, CSV |
| `SB/figures/` | figures named `ch10_05_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch10/10-05/draft/writer_note.md` | your note |

**Practice items and Challenges.** The editor-in-chief renamed the end-of-chapter sets on 2026-11-12:
exercises are now **Practice** items (printed P10.n) and problems **Challenges** (printed C10.n). A
conversion of macros, file names and label prefixes is being made in `book/` now; its record will be
`work/practice_challenges_conversion.md`. Read it before you write your set. If it exists, use exactly
the file name, macros and label prefixes it names (seen in `book/src` mid-conversion on 2026-11-13:
file `ch09_02_practice.tex`, `\practicegroup{sec-…}`, `\practiceitem{prc-ch09-nrn-…}{…}`,
`\challengeitem{chl-ch09-nrn-…}{…}`; the record, not this list, is authoritative). If it does not exist
when you start, write the old forms (`SB/src/ch10_05_exercises.tex`, `\exgroup{sec-ch10-mechanisms}`,
`\exercise{exr-ch10-mec-…}`, `\problem{exr-ch10-mec-…}`); they are converted afterward. Say in your
note which you used. In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `mec-`: `eq-ch10-mec-…`, `fig-ch10-mec-…`,
`tab-ch10-mec-…`, `ex-ch10-mec-…`, `der-ch10-mec-…`, and the Practice and Challenge labels with the
prefixes above. `\val` keys start with `s105-`. Cross-reference a Practice item or Challenge with
`\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch10.tex`, the placeholders
for 10.1–10.4, the opener, Chapters 0–9, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`,
`practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s105/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch10\.S5|Ch10|Ch10\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
practice and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s105/book_print.pdf --pages
a-b` from ROOT with your section's printed pages and fix any column that ends more than 10 percent of
the text height short because of your content (a long Worked example is breakable; check that it does
not leave its title alone). Run `python -X utf8 -I tools/prose_stats.py sandboxes/s105/src/ch10_05.tex`
and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000
words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. The five
H<sub>2</sub> + Br<sub>2</sub> steps (one numbered line each, an `align` with step numbers as text, not as
equation numbers if they would collide with the chapter's), the two steady-state equations, the
H<sub>2</sub> + Br<sub>2</sub> rate law (a fraction with a square root) and the Lindemann expression are
wide: set them as `align` lines and check the 320 px reflow. Check that MathML reads
[Br<sub>2</sub>]<sup>1/2</sup>, *k*<sub>−1</sub>, *K*<sub>1</sub> against *k*<sub>1</sub>, A\*, M and *k*<sub>∞</sub>
sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Elementary steps and mechanisms, as text.** Lead with a concrete case and a number: the rate law of
  H<sub>2</sub> + Br<sub>2</sub> (10.1 stated its form) has a half order and HBr in a denominator, and a
  mechanism of five simple steps reproduces it (one number from the script, for example by how much
  HBr slows the reaction once [HBr] equals [Br<sub>2</sub>] at 500 K). Then: an elementary reaction is one
  that happens in a single encounter as written; molecularity counts the species that meet
  (unimolecular, bimolecular, termolecular, the last rare because three-body encounters are rare, in
  words); for an elementary step, and only there, the rate law follows from the equation (*v* =
  *k*[A][B] for A + B → products). A mechanism is a sequence of such steps that adds up to the overall
  equation; intermediates (10.3's term) appear in it but not in the overall equation.
- **Pre-equilibrium, as text.** A fast reversible step ahead of a slow one stays at equilibrium, so
  [I] = *K*<sub>1</sub>[A][B] and *v* = *k*<sub>2</sub>*K*<sub>1</sub>… (`eq-ch10-mec-pre`). The case: 2 NO +
  O<sub>2</sub>, through 2 NO ⇌ (NO)<sub>2</sub> followed by (NO)<sub>2</sub> + O<sub>2</sub> → 2 NO<sub>2</sub>,
  gives *v* = *k*<sub>2</sub>*K*<sub>1</sub>[NO]²[O<sub>2</sub>], the measured third order (cite 10.1). The
  apparent activation energy is *E*<sub>a,2</sub> plus the temperature coefficient of *K*<sub>1</sub>, which is
  the reaction energy of the pre-equilibrium (*RT*² d ln *K*<sub>1</sub>/d*T*, cite 10.4 and 8.2); because
  forming the loosely bound dimer releases energy, the sum can be negative, which explains the measured
  −4.4 kJ mol⁻¹ (recomputed; cite 10.4). No numbers for *K*<sub>1</sub> or Δ*H*<sub>1</sub> (not stored).
  Notice that the slow step need not be the first: the rate-determining step of 10.3 now sits behind an
  equilibrium (one clause).
- a **Common misconception**, worded as the wrong idea: "Many students take a mechanism whose rate law
  matches the measured one as proven." Reply: for 2 NO + O<sub>2</sub> the single termolecular step, the
  pre-equilibrium through (NO)<sub>2</sub> and the pre-equilibrium through the peroxy intermediate OONO
  (written NO<sub>3</sub> on data sheets) all give *v* = *k*[NO]²[O<sub>2</sub>], and the two pre-equilibria
  also give a negative activation energy; the rate law rules mechanisms out, it never rules one in. What
  decides is evidence beyond the rate law, such as detecting the intermediate (in words; no
  spectroscopy). Numbers: the measured third-order *k* at 298 K and *E*<sub>a</sub> (recomputed). Place it
  right after the pre-equilibrium.
- **The steady-state approximation, as text with Math note 1.** A reactive intermediate that is used up
  as fast as it is made stays at a small, nearly constant concentration, so d[I]/d*t* ≈ 0
  (`eq-ch10-mec-ss`). Conditions, stated plainly: the intermediate must be far more reactive than the
  reactants, so that its concentration stays much smaller than theirs, and the approximation holds only
  after a short induction period during which [I] builds up (10.3's *k*<sub>2</sub> ≫ *k*<sub>1</sub> limit,
  cite it in a clause). One number that makes the condition concrete, from the H<sub>2</sub> + Br<sub>2</sub>
  case: the ratio [Br]/[Br<sub>2</sub>] at 500 K at a chosen Br<sub>2</sub> pressure (from the JANAF
  *K*<sub>c</sub>; tiny). The approximation is deliberate, and knowing when it holds is part of the answer
  (Chapter 0's theme, one clause with the citation if you use it).
- a **Worked example**: where the rate law of H<sub>2</sub> + Br<sub>2</sub> comes from. The steps: (1)
  Br<sub>2</sub> + M → 2 Br + M (initiation), (2) Br + H<sub>2</sub> → HBr + H, (3) H + Br<sub>2</sub> → HBr +
  Br (propagation), (4) H + HBr → H<sub>2</sub> + Br (inhibition), (5) 2 Br + M → Br<sub>2</sub> + M
  (termination). Method: steady state for H and for Br; adding the two conditions shows that initiation
  and termination balance, so [Br] = *K*<sub>c</sub><sup>1/2</sup>[Br<sub>2</sub>]<sup>1/2</sup> with the
  Br<sub>2</sub> dissociation constant (8.1, from JANAF); the H condition gives [H]; substituting gives
  ½ d[HBr]/d*t* = *k*<sub>2</sub>*K*<sub>c</sub><sup>1/2</sup>[H<sub>2</sub>][Br<sub>2</sub>]<sup>1/2</sup>/(1 +
  (*k*<sub>4</sub>/*k*<sub>3</sub>)[HBr]/[Br<sub>2</sub>]) (`eq-ch10-mec-hbr`). Answer, at 500 K: the composite
  constant in (L mol⁻¹)<sup>1/2</sup> s⁻¹ and *k*<sub>4</sub>/*k*<sub>3</sub> (numbers from the script, said to
  be computed from evaluated elementary constants, with the candor clause). Math note 2 reads the
  denominator: early on [HBr] ≈ 0 and the rate law is 10.1's *k*[H<sub>2</sub>][Br<sub>2</sub>]<sup>1/2</sup>;
  as HBr accumulates, step 4 competes with step 3 for H atoms and slows the reaction. What the student
  would ask: why is the reaction not stopped by the termination step? (Each initiation starts a chain
  that turns over many times before it ends; the chain length, the ratio of the propagation rate to the
  initiation rate at 500 K and a chosen composition, is a number from the script, optional.) Your turn:
  the factor by which the rate falls when [HBr] = [Br<sub>2</sub>] at 600 K (answer in brackets).
- **Chain branching and explosions, two sentences.** When a step makes two chain carriers from one, as
  H + O<sub>2</sub> → OH + O does in the hydrogen–oxygen reaction, the number of carriers multiplies, and
  if branching outpaces termination the rate grows without limit: an explosion. No numbers (none stored);
  the equation for the branching step is fine, as a named example.
- **Unimolecular reactions and the Lindemann–Hinshelwood mechanism, as a Derivation, then text with the
  figure.** A molecule that falls apart on its own must first be energized by collisions:
  A + M ⇌ A\* + M (steps 1, −1), A\* → products (step 2). Derivation (`der-ch10-mec-lind`): assumptions
  first (A\* in steady state; M in large excess; ideal gas); steady state for A\*; *v* = *k*<sub>2</sub>[A\*] =
  *k*[A] with *k* = *k*<sub>1</sub>*k*<sub>2</sub>[M]/(*k*<sub>−1</sub>[M] + *k*<sub>2</sub>) (`eq-ch10-mec-lind`);
  limits by Math note 2: at high pressure *k* → *k*<sub>∞</sub> = *k*<sub>1</sub>*k*<sub>2</sub>/*k*<sub>−1</sub>,
  first order; at low pressure *k* → *k*<sub>0</sub> = *k*<sub>1</sub>[M], proportional to pressure, and the
  reaction is second order overall; the same expression in the form *k*<sub>0</sub>*k*<sub>∞</sub>/(*k*<sub>0</sub> +
  *k*<sub>∞</sub>); units at the end. Then the number and Figure 1: N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> +
  NO<sub>3</sub> at 298 K in N<sub>2</sub>: *k*<sub>∞</sub>, *k* at 1 bar from the evaluated falloff (and from the
  pure Lindemann form, which overshoots in the falloff region because energizing is not one sharp step,
  in one clause; the broadening factor named, not derived), and the pressure below which *k* is roughly
  proportional to *p* (from the script). Meaning: a "first-order" rate constant of a gas-phase
  dissociation is first order only at high enough pressure. N<sub>2</sub>O<sub>5</sub> with NO<sub>3</sub>
  removed, as flag N2 requires if you speak of its decay.
- **An In practice box** is optional: falloff matters in the atmosphere, where pressure falls with
  altitude (N<sub>2</sub>O<sub>5</sub> or N<sub>2</sub>O<sub>4</sub> at a stated altitude from the US Standard
  Atmosphere in the registry). Use it only if the section has room; otherwise make it a Challenge.

Box count: Common misconception, Worked example, Derivation (and the optional In practice), plus two
Math notes; no two of a type adjacent (the Worked example and the Derivation are separated by the
chain-branching text).

**History.** None needed, and no historical image (see §5 on Bodenstein and Lind).

Figures (one, and an optional schematic):

1. **A rate constant that depends on pressure** (`fig-ch10-mec-falloff`): log *k* against log *p* (bar)
   for N<sub>2</sub>O<sub>5</sub> → NO<sub>2</sub> + NO<sub>3</sub> at 298 K in N<sub>2</sub>, from about 10⁻⁴ bar
   to 10² bar (check that the expressions hold over the range you plot; say "computed from the evaluated
   expressions"), with the evaluated falloff curve (solid), the pure Lindemann form (dashed), and the two
   limits *k*<sub>0</sub> ∝ *p* and *k*<sub>∞</sub> as thin lines, 1 bar marked. Message: at high pressure the
   rate constant levels off at *k*<sub>∞</sub>, and at low pressure it falls in proportion to *p*. Labels on the
   plot; brand palette with dash patterns.
2. *Optional:* a schematic of the H<sub>2</sub> + Br<sub>2</sub> chain as a cycle (TikZ): Br and H carried
   around the two propagation steps, initiation feeding and termination draining the cycle. Only if it
   reads cleanly; schematics get a human editor's review and an unclear one is cut. If you draw it, it
   replaces prose, in keeping with `spec/voice_textbook.md` §6 item 3.

Each figure with caption (finding first), alt text and long description through `\val`, and CSV of the
plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the molecularity and rate law of each of the five
H<sub>2</sub> + Br<sub>2</sub> steps, and which are not elementary-looking at first sight (step 1 with M);
show that a stated mechanism for 2 NO + O<sub>2</sub> through OONO adds up to the overall equation, name
the intermediate and derive its pre-equilibrium rate law (Math skill: eliminating the intermediate); the
units of *k*<sub>2</sub>*K*<sub>c</sub><sup>1/2</sup> and its value in (L mol⁻¹)<sup>1/2</sup> s⁻¹ from the molecule
units; the initial rate of HBr formation at 500 K for chosen partial pressures of H<sub>2</sub> and
Br<sub>2</sub> (concentrations from *p*/*RT*); *k* for N<sub>2</sub>O<sub>4</sub> dissociation at 1 bar and at a
low pressure from its stored limits and the Lindemann form, and the fraction of *k*<sub>∞</sub> it reaches;
the pressure at which the Lindemann *k* of N<sub>2</sub>O<sub>5</sub> is half of *k*<sub>∞</sub> (Math skill:
limits of a fraction). Challenges 1–3, for example: the apparent activation energy of the
H<sub>2</sub> + Br<sub>2</sub> composite constant between 500 K and 600 K, compared with *E*<sub>a</sub> of
step 2 plus half the energy of Br<sub>2</sub> dissociation (from the JANAF data; explain the half); the
falloff of N<sub>2</sub>O<sub>5</sub> dissociation at the pressure and temperature of a stated altitude
from the US Standard Atmosphere, against the ground-level value, with what the comparison means for
nighttime N<sub>2</sub>O<sub>5</sub> aloft (in words); the steady-state approximation tested: for the Lindemann
mechanism with chosen illustrative constants (stated as such) and M in large excess, [A\*](*t*) from a
few Euler steps (10.3's method, cited) or from the exact solution of the two linear equations, against
the steady-state value, and the time after which they agree within 1 percent.
Each with a full worked solution whose numbers come from the compute script. Vary contexts (the
atmosphere, combustion and industrial chemistry, the laboratory). Avoid enzymes and Michaelis–Menten,
catalysts and surfaces (11.2), collision theory and the steric factor (11.1), autocatalysis and
oscillations (11.3), and the examples the other sections own (§2).

**Orchestrator note (2026-11-13):** formation and reaction enthalpies and Gibbs energies print to 0.1 kJ/mol in running text and tables, with more digits only where a calculation needs them, and the text says so where it happens (formatting §7, editor-in-chief 2026-11-13).
