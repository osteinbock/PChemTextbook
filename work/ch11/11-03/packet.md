# Section packet: 11.3 Oscillating reactions

Chapter 11 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapters 0 and 10
are being written in parallel. You work only in your sandbox `sandboxes/s113/` (called SB below), a
copy of `book/` prepared by the orchestrator. Sections 11.1 and 11.2 are written at the same time in
`sandboxes/s111/` and `s112/`; the orchestrator merges them into `book/` afterward. In SB, Chapters
1–9 are real; Chapters 0 and 10 may be placeholders, and the other two Chapter 11 sections are
heading-only placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part II belongs to semester 1, and
quantum mechanics stays out (outline header).

**Read this first.** The editor-in-chief is a specialist in the Belousov–Zhabotinsky reaction and its
waves, and the outline asks the part editor to look closely at this section. Be precise. Do not simplify
the mechanism into errors: name the species that actually oscillate, say which step is autocatalytic and
which species inhibits it, keep the three processes of the FKN mechanism distinct, and say "in outline"
where you leave steps out rather than writing a tidier mechanism that is wrong. Every chemical statement
about the BZ reaction in your text must follow from the registry entries below, from the mechanism as
the registry stores it, or from a source you add to the registry. If you are unsure of a statement, leave
it out and say so in your note. A short list of errors that often appear in textbook accounts is in §10.

## 1. Assignment

- **Section:** 11.3 *Oscillating reactions*, Chapter 11 *Collisions, catalysts and feedback*, the last
  of three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split, in the outline's order: about 400 words on the second law (open systems,
  batches far from equilibrium) and 300 on the misconception; 450 on autocatalysis and feedback; 400 on
  the Lotka–Volterra model (the outline's "about half a page"); 850 on the Brusselator, the Euler
  method (Math note 1) and the phase plane (Math note 2) with the figures; 300 on the BZ experiment; 500
  on the FKN mechanism in outline with its table and the Oregonator named; 350 on the Worked example;
  200 on waves; 250 on the In practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 11.3 | Oscillating reactions | 5 | Centered on the Belousov–Zhabotinsky (BZ) reaction, in this order: why oscillations do not violate the second law (far from equilibrium: an open system, or a batch that winds down slowly); autocatalysis and feedback; the Lotka–Volterra model in about half a page, as the first model and its flaw (neutral cycles whose amplitude is set by the initial conditions, no limit cycle); a limit-cycle model (the Brusselator, simulated with the Euler method of Section 10.3; the phase plane in words); the BZ reaction: the experiment, the FKN mechanism in outline, the Oregonator named; one paragraph that waves exist (target patterns and spirals in unstirred layers). A historical image only if a free one exists | Nonlinear rate equations solved numerically (Euler, static code and a figure); reading a plot of one concentration against another (a phase plane, in words) |

  **Static code is not possible.** The book has no code environment (no listings package in the tagged
  build). So: show the Euler steps for the Brusselator in the text, as equations and, if it helps, a
  short table of the first steps with numbers from the script, and in a figure; write no code in the
  section. Name in your writer note where a runnable example would go (which paragraph, what it would let
  a student change: [B], the step size, the starting point) for the interactives pass.

  The title "Oscillating reactions" was set by the editor-in-chief at approval (2026-11-12), a standard
  name for the field. Avoid as subsection headings Engel & Reid's "Feedback, Nonlinearity, and Oscillating
  Reactions" and any near copy of it, and Atkins's "Autocatalysis" or "Oscillating reactions" as
  subsection headings if a heading that states the physics reads as well (from memory, not from a checked
  contents page; the style checker checks). Headings that state the physics are better ("A clock that
  runs downhill", "A product that makes more of itself", "Cycles that remember where they started", "A
  cycle that forgets", "Bromide switches the clock").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch11_opener.tex` is the
  orchestrator's, do not edit it): "the Haber–Bosch catalyst, the enzymes that digest food and the
  chemical clocks that keep circadian time all work by changing the path a reaction takes, not its end
  point." This section delivers the "chemical clocks": a reaction whose overall direction is fixed by
  thermodynamics can still run through its intermediates in cycles, when an autocatalytic step and a
  delayed inhibition shape the path. Say nothing about circadian biochemistry beyond what the opener says
  (no registry source); the BZ reaction is the clock this section explains.

## 2. Neighbors

**Who owns what in Chapter 11.** All three sections are written at the same time. In SB the other two
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch11-collisions}` and `Section~\ref{sec-ch11-catalysis}`, never to their equations,
figures or boxes. Chapter 10 is being written in parallel as well; cite its sections only by label
(`sec-ch10-rates`, `sec-ch10-time`, `sec-ch10-sequence`, `sec-ch10-arrhenius`,
`sec-ch10-mechanisms`), never their equations, figures or `\val` keys.

| Topic | Owner |
| --- | --- |
| Rate *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, rate laws, orders, *k* and its units | 10.1 |
| First-order decay, the exponential as the solution of d*x*/d*t* = −*kx* | 10.2 |
| *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and equilibrium as dynamic; intermediate; rate-determining step; **the Euler method for coupled rate equations d*x*/d*t* = *f*(*x*, *y*, …) (Math note, a table of steps, a figure; the error halves with the step)**, which you reuse | 10.3 |
| Elementary reactions and their rate laws; mechanisms; the steady-state approximation; chain reactions (H<sub>2</sub> + Br<sub>2</sub>), chain branching and explosions in two sentences; "a chain is not autocatalysis" (10.5's packet tells its writer not to discuss autocatalysis: it is yours) | 10.5 |
| Collision theory, the activated complex, Eyring | 11.1 |
| Catalysts leave *K* unchanged; enzymes and Michaelis–Menten; saturation | 11.2 |
| **Oscillating reactions: why they do not violate the second law (open systems; batches far from equilibrium) and the misconception; autocatalysis and positive and negative feedback (terms owned here); the Lotka–Volterra model and its flaw; the limit cycle and the Brusselator, integrated by Euler, and the phase plane in words (Math notes); the BZ reaction: the experiment, the FKN mechanism in outline (processes A, B, C), the critical bromide concentration (Worked example), the Oregonator named; waves in unstirred layers, one paragraph; the BZ demonstration (In practice)** | **11.3** |
| Diffusion (Chapter 12): the waves of this section travel because molecules diffuse; say it in words, with no pointer | 12.1, 12.2 |

So in this section: cite 10.3 for the Euler method, 10.5 for elementary reactions and mechanisms (and
for the term steady state if you use it), 11.2 for the word catalyst (one clause each; do not re-teach
them). Number the Lotka–Volterra rate equations (suggested `eq-ch11-osc-lv`), the Brusselator rate
equations in scaled form (`eq-ch11-osc-bru`), the Euler step written for the Brusselator
(`eq-ch11-osc-euler`) and the critical bromide concentration (`eq-ch11-osc-crit`); the chapter summary and
later chapters may cite them.

**Chapter 11's shared examples, so that no calculation is done twice.** Yours: the BZ reaction (recipe,
periods, the FKN steps and their rate constants, the Oregonator parameters), the Lotka–Volterra model,
the Brusselator. Others': the sugars, enzymes, Langmuir and ammonia (11.2); F + CH<sub>4</sub>, F + H<sub>2</sub>,
OH + CH<sub>4</sub> and Eyring (11.1); H<sub>2</sub> + Br<sub>2</sub> (10.5; it is a bromine chain, not an oscillator: do
not compare it with BZ beyond, at most, one clause).

**One set of rules for the whole chapter** (all three packets carry them):

- **Rate convention.** As in Chapter 10: *k* refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; every *k* is printed
  with its step written out. The registry stores the FKN constants as printed, in "M" units with the
  [H⁺] dependence included in the step (third-order constants in M⁻² s⁻¹ include H⁺ as a reactant).
- **Units.** Concentrations in mol L⁻¹ or mmol L⁻¹ (the recipe was printed in mmol L⁻¹: flag N11, print
  77, 20, 100 and 8 mmol L⁻¹, not 0.1 mol L⁻¹ for malonic acid); rate constants in L mol⁻¹ s⁻¹,
  L² mol⁻² s⁻¹, s⁻¹ as the step's order requires (written in math mode, never "M"). Model concentrations
  of the Lotka–Volterra model and the Brusselator are in scaled units (say so once for each; no units).
- **Model against measurement.** The Lotka–Volterra model and the Brusselator are models with chosen
  parameter values (stated as chosen, printed through `\val`); the BZ periods and recipe are measured; the
  FKN rate constants are evaluated values from the literature; the Oregonator parameters are model values
  (`kc` and `f` are adjustable). Captions say "computed from the model with the parameters …" or
  "measured", never "measured" for a model curve.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **2.1** (`sec-ch02-systems`) defines closed and isolated systems (and open systems by contrast); cite it
  for the words, do not redefine them.
- **4.1** (`sec-ch04-spontaneous`) states the second law as the inequality `eq-ch04-spo-tot` (the total
  entropy of system and surroundings rises in a spontaneous change); **5.1** (`sec-ch05-gibbs`) turns it
  into the decrease of *G* at constant *T* and *p*; **8.1** (`sec-ch08-constant`) shows *G* of a reacting
  mixture falling to a minimum at equilibrium. Your second-law argument stands on these three (cite each
  in a clause): in a closed vessel at constant *T* and *p*, *G* of the whole mixture can only fall, so the
  overall reaction runs one way; nothing forbids the concentrations of intermediates from rising and falling
  while *G* falls. Do not redo the entropy derivations.
- **8.3** (`sec-ch08-solution`): "a cell runs on its distance from equilibrium" is the same idea; one
  clause at most.

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) covers
derivatives and logarithms; you may cite it once; never its content.

**What Chapter 10 will establish** (written in parallel; cite only by section label): 10.3: the Euler
method in general form, d*x*/d*t* = *f*(*x*, *y*, …), with the new value equal to the old plus Δ*t* times the
rate evaluated with the old values, and the observation that halving Δ*t* roughly halves the error; the
term intermediate; equilibrium as dynamic. 10.5: elementary reactions, the rate law of an elementary
step, mechanisms; the steady-state approximation.

**Key ideas you build on, verbatim:**

- 4.1 (`sec-ch04-spontaneous`): "A change runs by itself when it raises the total entropy of system and
  surroundings; entropy, $S=k_\mathrm{B}\ln W$, counts the microstates over which matter and energy can
  spread."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 8.1 (`sec-ch08-constant`): "A reacting mixture moves downhill in Gibbs energy until the slope
  $\Delta_\mathrm{r}G=\Delta_\mathrm{r}G^\circ+RT\ln Q$ vanishes, so the standard reaction Gibbs energy
  fixes the equilibrium constant, $K=\exp(-\Delta_\mathrm{r}G^\circ/RT)$."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). **Prefer none.** Waves need diffusion, which Chapter 12 treats; describe it in words ("molecules
spread from one region into the next") without a pointer. No pointer to Part V (nonequilibrium
thermodynamics is not in the book).

## 3. Prerequisites the reader brings

General chemistry: oxidation states, redox reactions of bromine species, a color indicator; perhaps a
classroom demonstration of a clock or oscillating reaction. Calculus: derivatives, the chain rule,
ln *x* (Chapter 0 is the refresher). Chapter 2: open, closed and isolated systems (2.1). Chapters 4, 5 and
8: the second law, *G* falls at constant *T* and *p*, equilibrium at the minimum of *G*. Chapter 10
(parallel): rate laws, elementary steps and mechanisms, intermediates, the Euler method. Sections 11.1 and
11.2 (parallel): barriers, catalysts.

## 4. Notation (`spec/notation.md`)

**Listed:** ***v***, ***k*** (§4), ***G***, ***S***, ***T***, ***p*** (§3), ***K***, ***Q*** (§3),
Δ<sub>r</sub>*G* (§1), ***c*<sub>B</sub> or [B]** (§3), ***t***.

**Not in notation.md; use these forms and list them in your note** (the three Chapter 11 writers use
the same forms where they overlap; the chapter reader collects one batch in the format of
`spec/notation.md` §9):

- **[X], [Y], [A], [B]** for the model species of the Lotka–Volterra model and the Brusselator, with the
  species labels upright (A and B the reservoir species held at constant concentration, X and Y the
  intermediates, P, D, E products as the model needs; define each once). In scaled units (all rate
  constants equal to 1, concentrations in units chosen accordingly) the rate equations of the Brusselator
  read d[X]/d*t* = [A] − ([B] + 1)[X] + [X]²[Y] and d[Y]/d*t* = [B][X] − [X]²[Y]; say once what the scaling
  does and that *t* is then in scaled units. Do not introduce new letters (*a*, *b*, *x*, *y*) for scaled
  concentrations: *a* and *b* are Chapter 1's van der Waals constants and 11.2's Langmuir *b*, *x*<sub>B</sub> is a
  mole fraction.
- ***k*<sub>1</sub> … *k*<sub>4</sub>** for the steps of each model, defined with the steps (different models,
  different sections from Chapter 10's *k*<sub>1</sub>, *k*<sub>2</sub>: say "the steps of this model").
- ***k*<sub>R2</sub>, *k*<sub>R5</sub>** (`k_\mathrm{R2}`, `k_\mathrm{R5}`) for the FKN steps, using the registry's
  step names R1–R6 (with R5a); if you number the FKN steps differently in your table, map them to the
  registry's names in your note.
- **[Br⁻]<sub>crit</sub>** (`[\mathrm{Br^-}]_\mathrm{crit}`), the critical bromide concentration.
- **Δ*t*** the Euler step and **[X]<sub>*n*</sub>** the value after *n* steps (10.3's forms); never *h* for the
  step (Planck's constant).
- **The period** in words with its value; no symbol (*T* is temperature, *τ* is 10.3's relaxation time,
  *P* is 11.1's steric factor).
- **Ce(III), Ce(IV)** (`\mathrm{Ce(III)}`) and ferroin, ferriin as names; species in equations upright
  (`\mathrm{HBrO_2}`, `\mathrm{BrO_3^-}`, `\mathrm{BrO_2^{\bullet}}` for the radical if you mark it; the
  registry writes BrO2: say once that it is a radical, BrO<sub>2</sub><sup>•</sup>, and keep one form).

**Collisions:**

- ***v* rate only;** the section writes no speeds (wave fronts move: write the speed in words if at all).
- **Species A, B, E, P, D upright** against italic quantities: no italic *A* (pre-exponential factor),
  *E* or *P* in this section.
- ***G* of the mixture against Δ<sub>r</sub>*G*:** say which; the second-law statement is about *G* of the whole
  closed mixture at constant *T* and *p* (5.1), not about Δ<sub>r</sub>*G*° of one step.
- ***K* the constant against K the kelvin** if you mention equilibrium constants in alt text: write the
  words.
- **° only for standard states.** No ° anywhere else (temperatures in the BZ demonstration: the source
  states none, so there is no °C to print; see §5).

**Terms** (`\term` once each): oscillating reaction (if it reads well), far from equilibrium (or "distance
from equilibrium"), open system only if 2.1 does not already define it (check; if it does, cite),
autocatalysis, positive feedback, negative feedback (or "delayed negative feedback"), Lotka–Volterra model,
limit cycle, Brusselator, phase plane, Belousov–Zhabotinsky reaction, FKN mechanism, critical bromide
concentration, Oregonator, target pattern, spiral wave. Do not `\term` intermediate (10.3), elementary
reaction, mechanism, steady-state approximation (10.5), Euler method (10.3), catalyst (11.2), second law
(4.1), Gibbs energy (5.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 11 and 12 values are in the registry (merged 2026-11-13). Read **in full**
`work/ch11/registry_values.md` (the keys and the derivations the registry agent checked) and its numbers
check `work/ch11/flags_registry.json` (0 errors, 6 should-fix, 5 suggestions; every finding concerns every
section; decide in your script how to handle any that touch you, and say so in your note). For
orientation: N2 carbonic anhydrase II against the diffusion limit; N3 water's self-diffusion at 37 °C; N5
carbonic anhydrase values third-hand; N6 the GFP radius's temperature. **Yours:**

- **N1 (should-fix): the units of the Oregonator *k*<sub>4</sub> do not close** (*k*<sub>R4</sub> stored in M⁻¹ s⁻¹,
  but *k*<sub>4</sub> = *k*<sub>R4</sub>[H⁺] is stated in M⁻¹ s⁻¹ too). Until the source is read, **do not print
  *k*<sub>R4</sub>, *k*<sub>4</sub> or any Oregonator rate constant**, and do not integrate the Oregonator in
  unscaled form. The scaled parameters *ε*, *ε*′ and *q* reproduce the printed values, but you do not need
  them: the outline says "the Oregonator named".
- **N4 (should-fix): the stored FKN constants are the revised set** (Tyson 1985; Field and Försterling
  1986, as cited by Field's 2007 article), not the constants of the original 1972 FKN paper or of Field
  and Noyes 1974, which used much larger HBrO<sub>2</sub> rate constants. In the text call them "current
  values of the rate constants" or give no attribution (there are no citations in the chapters anyway);
  never write that FKN measured them in 1972. In your note, record the primary references for the
  registry fix.
- **N11 (suggestion): the recipe's trailing zeros.** The registry stores 0.077, 0.02, 0.1 and 0.008 mol L⁻¹
  as JSON numbers; the source printed 77, 20, 100 and 8 mmol L⁻¹ (and 0.9 mol L⁻¹, 0.05 percent w/v). Print
  the source's form, written as strings in your script (or add a `printed` field to SB's registry entry
  and say so in your note), so that 100 mmol L⁻¹ keeps three figures.

Your keys:

- **The mechanism:** `kinetics.BZ_reaction.fkn_rate_constants_field` (rows R1–R6 with R5a, each with the
  step as printed, forward and reverse constants and units): R1 Br⁻ + HOBr + H⁺ ⇌ Br<sub>2</sub> + H<sub>2</sub>O;
  R2 Br⁻ + HBrO<sub>2</sub> + H⁺ ⇌ 2 HOBr (*k*<sub>f</sub> = 3 × 10⁶ M⁻² s⁻¹); R3 Br⁻ + BrO<sub>3</sub>⁻ + 2 H⁺ ⇌ HOBr +
  HBrO<sub>2</sub> (2 M⁻³ s⁻¹); R4 2 HBrO<sub>2</sub> ⇌ HOBr + BrO<sub>3</sub>⁻ + H⁺ (flag N1); R5 HBrO<sub>2</sub> + BrO<sub>3</sub>⁻ + H⁺ ⇌
  Br<sub>2</sub>O<sub>4</sub> + H<sub>2</sub>O (*k*<sub>f</sub> = 42 M⁻² s⁻¹); R5a Br<sub>2</sub>O<sub>4</sub> ⇌ 2 BrO<sub>2</sub>; R6 Ce(III) + BrO<sub>2</sub> +
  H⁺ ⇌ Ce(IV) + HBrO<sub>2</sub>. The organic steps (bromination of malonic acid; Ce(IV) oxidizing malonic and
  bromomalonic acid with release of Br⁻) are **not** in the table: the entry's conditions call the
  organic chemistry "the net step C … no fixed rate constant". Describe them in words and say "in
  outline". Note the table's R1–R6 numbering is Field's 2007 numbering, which differs from the 1972
  paper's; use the registry's names.
- **The Worked example's derive (recompute):** [Br⁻]<sub>crit</sub> = *k*<sub>R5</sub>[BrO<sub>3</sub>⁻]/*k*<sub>R2</sub> (the H⁺
  factors cancel because both steps carry one H⁺): with the recipe's 77 mmol L⁻¹ bromate, about
  1.1 × 10⁻⁶ mol L⁻¹ (script). The physics: HBrO<sub>2</sub> has two fates, reaction with Br⁻ (R2, which removes
  it) or with BrO<sub>3</sub>⁻ (R5, the start of its autocatalytic production); they are equally fast when
  *k*<sub>R2</sub>[Br⁻] = *k*<sub>R5</sub>[BrO<sub>3</sub>⁻]. Above the critical value bromide wins and autocatalysis is
  suppressed; below it autocatalysis takes over. This is a statement about which of two competing steps
  is faster, a ratio of rates, and needs no steady-state assumption; say it that way.
- **The recipe:** `kinetics.BZ_reaction.recipe_songsaeng` (final concentrations of a 3 mL batch: H<sub>2</sub>SO<sub>4</sub>
  0.9 mol L⁻¹, KBrO<sub>3</sub> 77 mmol L⁻¹, KBr 20 mmol L⁻¹, malonic acid 100 mmol L⁻¹, (NH<sub>4</sub>)<sub>2</sub>Ce(NO<sub>3</sub>)<sub>6</sub>
  8 mmol L⁻¹, ferroin 0.05 percent w/v; all stocks in 0.9 mol L⁻¹ H<sub>2</sub>SO<sub>4</sub>; bromate, bromide and malonic
  acid mixed first, the catalysts last). **Two catalysts, cerium and ferroin, are present together**: say
  so, and do not describe the colors as those of cerium alone. **The temperature is not stated** (laboratory
  conditions): print no temperature, write "at room temperature" in words only, and say in a clause that
  the period depends on temperature without giving a number.
- **The periods:** `kinetics.BZ_reaction.period_stirred_songsaeng` (1.143 ± 0.017 min, stirred 3 mL vial)
  and `period_unstirred_songsaeng` (0.894 ± 0.006 min, unstirred). Registry derive: 68.6 s stirred. The
  periods were taken from all oscillations except the first (entry's conditions): the first cycle differs;
  do not explain why unless you can source it. The unstirred period is shorter: report it as measured; do
  not explain it beyond a hedged clause ("stirring is known to affect the period", only if you source it,
  otherwise say nothing).
- **The Oregonator:** `kinetics.BZ_reaction.oregonator_parameters_field` (model values; the entry
  names the variables X = HBrO<sub>2</sub>, Y = Br⁻, Z = Ce(IV), A = BrO<sub>3</sub>⁻, B = malonic acid). You need only
  the names and the fact that the model keeps three variables; flag N1 forbids its rate constants.
- **Model parameters (yours):** the Lotka–Volterra and Brusselator parameter values are chosen in your
  script (registry: "nothing stored"); print them through `\val` and call them chosen. Suggested:
  Brusselator [A] = 1 with [B] = 3 (beyond the threshold [B] = 1 + [A]² = 2, so a limit cycle) and a second
  run with [B] below 2 (a damped approach to the steady state) for contrast; Lotka–Volterra with all rate
  constants and [A] equal to 1 and three starting points.

**Missing.** No measured concentration–time trace of the BZ reaction (the period comes from a camera's
color channel; the trace is not stored), so no figure of measured oscillations; no wave speeds, no
wavelength of spirals, no temperature dependence of the period; no number of oscillations or lifetime of
a batch; no free-energy change of the overall BZ reaction; no historical sources for Belousov, Zhabotinsky,
Field, Kőrös, Noyes, Lotka, Volterra or Prigogine (the registry `history` section has none). A value you
need that is not there is proposed in your note with its source and added to SB's registry with full
source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s113-…}`
from `compute/ch11/ch11_03.py`. In matplotlib labels write ° and * as plain Unicode characters, never
mathtext.

## 6. Math to explain at first use

1. **Nonlinear rate equations solved numerically (Euler)**, where the Brusselator is first integrated.
   Math notes are per chapter, so repeat 10.3's method briefly (one to three sentences, citing 10.3): over
   a short step Δ*t* each concentration changes by its rate, evaluated with the values at the start of the
   step, times Δ*t*; the products [X]²[Y] make the equations nonlinear, which is why no formula solves them
   and stepping is the practical route. Add the one point that is new here: check a result by halving Δ*t*
   and making sure the period and the shape of the cycle do not change (numbers from the script). Do not
   re-explain the error analysis of 10.3.
2. **Reading a plot of one concentration against another (a phase plane, in words)**, where the
   Brusselator's [Y] is first plotted against its [X]. Each point is one state of the mixture; as time runs,
   the state moves along a curve (arrows give the direction); a point that does not move is a steady state, a
   curve that closes on itself is a repeating cycle, and a curve that spirals in is an approach to a steady
   state. One to four sentences. The phase plane is described in words and shown in the figure; no
   stability analysis, no eigenvalues, no Jacobian.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch08_04.tex` (a numerical method explained in prose with a Math note and a table of its steps,
no code), `book/src/ch04_01.tex` and `book/src/ch05_01.tex` (the second law and *G*; read them to cite
them, not to repeat them), `book/src/ch02_01.tex` (open, closed and isolated systems),
`book/src/ch05_04.tex` (an In practice box), `book/src/ch01_04.tex` (a third-party image with `\figphoto`,
alt text and a long description; an A look back box), their practice and solution files, and
`book/compute/ch08/ch08_04.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 1–9. Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch11_03.tex` | replace the placeholder; starts `\section{Oscillating reactions}\label{sec-ch11-oscillations}` (numbers as 11.3) |
| `SB/src/ch11_03_practice.tex` | `\practicegroup{sec-ch11-oscillations}`, then `\practiceitem{prc-ch11-osc-…}{…}` and `\challengeitem{chl-ch11-osc-…}{…}` |
| `SB/src/ch11_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch11/ch11_03.py` | every number; writes `SB/compute/out/ch11_03.tex`, figures, CSV; the Euler integration of the Brusselator is computed here, checked against an accurate integrator (scipy's `solve_ivp` with tight tolerances, or Euler with a step ten times smaller), and the Lotka–Volterra cycles from the exact conserved quantity (below) |
| `SB/figures/` | figures named `ch11_03_*`; TikZ sources (if any) in `SB/figures/src/`; a third-party photograph, if used, in `SB/figures/thirdparty/` with its `registry/images.json` record |
| `work/ch11/11-03/draft/writer_note.md` | your note, including where a runnable Brusselator example would go |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P11.n and C11.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `osc-`: `eq-ch11-osc-…`, `fig-ch11-osc-…`,
`tab-ch11-osc-…`, `ex-ch11-osc-…`, `der-ch11-osc-…`, `prc-ch11-osc-…`, `chl-ch11-osc-…`. `\val` keys start
with `s113-`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do
not edit the chapter file `SB/src/ch11.tex`, the placeholders for 11.1 and 11.2, the opener, Chapters
0–10, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`,
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s113/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch11\.S3|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s113/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s113/src/ch11_03.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener,
about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit
tools. Wide displays: the reaction equations with charges and H⁺, the Brusselator rate equations and the
Euler step written for both species are wide; set them as `align` lines (reactions in `align*` with
`\rightleftharpoons` or `\longrightarrow`) and check the 320 px reflow. The FKN table (process, step,
what it does; perhaps one rate-constant column) needs a marked header row, at most four or five columns,
and must reflow; long reaction equations in table cells may need to wrap: check them at 320 px. Check
that MathML reads BrO<sub>3</sub>⁻, HBrO<sub>2</sub>, Ce(IV) and ⇌ sensibly, and that ions keep their charges. If you use a
photograph, it goes through `\figphoto` with alt text and a long description. Wait for every build to
finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order (the outline fixes the order of the content):

- **A clock that runs downhill: the second law, as text.** Lead with the phenomenon and a number: a
  stirred BZ mixture runs through one red–blue–red cycle about every 69 seconds (the stirred period,
  script), again and again. Then the argument, citing 4.1, 5.1 and 8.1: in a closed vessel at constant *T* and *p*
  the Gibbs energy of the whole mixture only falls; the overall reaction (bromate oxidizing and brominating
  malonic acid, in words; no overall balanced equation, none is stored) runs one way throughout; what
  oscillates are the concentrations of intermediates, which the second law does not constrain step by step.
  Close to equilibrium a closed mixture relaxes without oscillating (10.3's relaxation, cite; hedge the
  general statement as a result for reactions in which every step is reversible with equal forward and
  reverse rates at equilibrium), so oscillations need a mixture far from equilibrium: an open system fed
  with fresh reactants (a flow reactor, in words; 2.1 for the term), which can oscillate indefinitely, or a
  closed batch whose reactants are in such excess that it stays far from equilibrium for many cycles and
  then winds down.
- a **Common misconception** worded as the wrong idea: "Many students think that an oscillating reaction
  runs forward and backward in turn, so that half the time it would have to climb uphill in Gibbs energy."
  Reply: the intermediates rise and fall while the reactants are consumed in one direction only; number:
  the bromide concentration swings back and forth across a critical value near a micromole per liter
  (from the Worked example's script value; do not attach that value to HBrO<sub>2</sub>, whose levels are not
  stored), while bromate starts at 77 mmol L⁻¹, tens of thousands of times
  more (ratio from the script), so each cycle consumes a small share of it and the mixture drifts steadily
  toward equilibrium. Answer with "not X but rather Y" if it reads naturally (`spec/voice_textbook.md` §1
  item 3).
- **A product that makes more of itself: autocatalysis and feedback, as text.** Autocatalysis: a species
  that speeds its own formation (A + X → 2 X has rate *k*[A][X], so X grows exponentially while A lasts,
  10.2's exponential with the sign reversed; one line). Positive feedback alone gives a burst, not a cycle;
  a cycle needs a negative feedback that removes the autocatalyst or blocks its production, and that acts
  with a delay. In BZ (preview in one sentence, the mechanism comes later): HBrO<sub>2</sub> is the autocatalyst,
  bromide the inhibitor, and the oxidized catalyst, by producing bromide from the organic acid, the delayed
  negative feedback. Contrast with 10.5's chain reactions in one clause at most (a chain carrier is
  regenerated, not multiplied, unless the chain branches).
- **Cycles that remember where they started: the Lotka–Volterra model, about half a page, as text with
  Figure 1(a).** Steps A + X → 2 X (*k*<sub>1</sub>), X + Y → 2 Y (*k*<sub>2</sub>), Y → P (*k*<sub>3</sub>), [A] constant;
  the rate equations (`eq-ch11-osc-lv`); the steady state ([X] = *k*<sub>3</sub>/*k*<sub>2</sub>, [Y] =
  *k*<sub>1</sub>[A]/*k*<sub>2</sub>). Its flaw: every starting point lies on its own closed cycle, so the amplitude
  is set by the initial conditions and any disturbance moves the mixture to a different cycle, which never
  returns; there is no limit cycle, and real chemical oscillators do not behave this way (the BZ period and
  amplitude return after a disturbance: say so only as the property a good model must have, not as a
  measured fact unless sourced). It was proposed as a chemical model and is also known from population
  biology: one clause, and names or dates only with a `history` entry. **Compute the Lotka–Volterra
  cycles from the exact conserved quantity** (*k*<sub>2</sub>[X] − *k*<sub>3</sub> ln[X] + *k*<sub>2</sub>[Y] − *k*<sub>1</sub>[A]
  ln[Y] is constant along each cycle: draw its level curves), **not with Euler**: Euler steps do not conserve
  it, and the computed cycles spiral outward, an artifact of the method that would look like a property of
  the model. If you want to show that artifact as a lesson about step size, do it in a Challenge, labeled.
- **A cycle that forgets: the Brusselator, as text with Math notes 1 and 2 and Figures 1(b) and 2.** Steps
  A → X, 2 X + Y → 3 X (the autocatalytic step, termolecular: a model, not a real elementary step; say so),
  B + X → Y + D, X → E; the scaled rate equations (`eq-ch11-osc-bru`); the steady state [X] = [A],
  [Y] = [B]/[A] (one line: set both rates to zero); the result, stated without derivation, that the steady
  state gives way to a limit cycle when [B] > 1 + [A]²; the Euler step written for the two species
  (`eq-ch11-osc-euler`) with a stated Δ*t* and, if useful, a short table of the first steps (step, *t*,
  [X], [Y]) from the script. The phase plane (Math note 2): trajectories started inside and outside the
  loop wind onto the same closed curve, the **limit cycle**, whose size and period are set by [A] and
  [B], not by where the mixture started: the property that the Lotka–Volterra model lacks and that real
  oscillators show. Below the threshold the trajectory spirals into the steady state (the contrast run).
- **The Belousov–Zhabotinsky reaction: the experiment, as text.** What is mixed (the recipe in words with
  its concentrations from the registry; the two catalysts; sulfuric acid); what is seen (a stirred
  solution that turns blue and back to red in a regular rhythm, ferroin red when reduced, its oxidized
  form ferriin blue; the period stirred and unstirred, script); that oscillations begin only after the
  bromide added at the start has fallen low (hedged as the mechanism's explanation of the delay, which
  the next paragraph gives; no time for it, none is stored); that a closed batch eventually stops. History
  only as allowed below.
- **Bromide switches the clock: the FKN mechanism in outline, as text with Table 1.** Three processes,
  told in order in sentences of ordinary length (`spec/voice_textbook.md` §5: "First, … Then, …"), with
  the table carrying the steps: **Process A** (bromide high): bromate is reduced by bromide (R3), HBrO<sub>2</sub>
  is removed by bromide (R2), HOBr and Br<sub>2</sub> (R1) brominate malonic acid; bromide is consumed.
  **Process B** (bromide below the critical value): HBrO<sub>2</sub> reacts with bromate (R5), the product splits
  into two BrO<sub>2</sub> radicals (R5a), and each oxidizes Ce(III) (and ferroin) while becoming HBrO<sub>2</sub> (R6),
  so one HBrO<sub>2</sub> yields two: the autocatalysis; it is limited by the disproportionation of HBrO<sub>2</sub>
  (R4). **Process C**: the oxidized catalyst oxidizes malonic acid and bromomalonic acid, which releases
  bromide and returns the catalyst to its reduced form; bromide rises above the critical value and Process
  A takes over again (organic chemistry in outline; the registry's "net step C"). Table
  `tab-ch11-osc-fkn` (columns: process, step as an equation, what it does), caption finding first ("Bromide
  decides which of two routes HBrO<sub>2</sub> takes"). The table may carry the forward constants of R2 and R5
  only, which the Worked example uses, with units; no R4 constant (flag N1).
- a **Worked example** (`ex-ch11-osc-crit`): "At what bromide concentration does the clock switch?" The
  two fates of HBrO<sub>2</sub>, equal rates, [Br⁻]<sub>crit</sub> = *k*<sub>R5</sub>[BrO<sub>3</sub>⁻]/*k*<sub>R2</sub>
  (`eq-ch11-osc-crit`), the recipe's bromate, about 1 µmol L⁻¹ (script); the H⁺ factors cancel (say why).
  What the student would ask: how far must bromide fall from the 20 mmol L⁻¹ added at the start? (A factor
  of about 2 × 10⁴, script: Process A must consume nearly all of it before the first oscillation.) Your turn:
  [Br⁻]<sub>crit</sub> for the bromate concentration of the Oregonator parameter set (0.06 mol L⁻¹), or for the
  recipe with half the bromate (answer in brackets).
- **The Oregonator, named, in two or three sentences.** A model that keeps three variables of the FKN
  mechanism, HBrO<sub>2</sub>, Br⁻ and the oxidized catalyst, with bromate and the organic acid held constant,
  and reproduces the oscillations; its names and history only with a `history` entry; no equations and no
  rate constants (flag N1).
- **Waves, one paragraph, with optional Figure 3.** In an unstirred thin layer the oxidation does not
  happen everywhere at once: it starts at a few points and spreads as a front, because the autocatalyst
  produced in one region diffuses into its neighbor and triggers the autocatalysis there (in words, no
  pointer to Chapter 12). Fronts that start repeatedly from one point form concentric rings, target
  patterns; a broken front curls into a rotating spiral. Behind each front the medium needs time to recover
  before the next can pass, so colliding fronts annihilate rather than pass through each other (hedged; no
  speeds, none are stored).
- an **In practice** box (`\begin{practice}{…}`, for example "A clock in a vial"): running the BZ
  reaction as a demonstration with the stored recipe (final concentrations; bromate, bromide and malonic
  acid first, catalysts last; 3 mL vial); what to watch for (color, period); the stirred and unstirred
  periods as measured (script); that the period depends on temperature and stirring (no number for
  temperature). One clause on safety in general terms (bromate is a strong oxidizer; the mixture releases
  bromine; work in a fume hood), only if you can state it without numbers; no disposal instructions. Do not
  repeat the mechanism here.
- *(optional)* **A look back**, only if you add checked `history` entries: at most four sentences on how
  the reaction was found and first explained, with names and years from the sources. Candidate open sources
  to check (not yet in the registry): A. M. Zhabotinsky, "Belousov–Zhabotinsky reaction", Scholarpedia
  (2007); A. T. Winfree, "The prehistory of the Belousov–Zhabotinsky oscillator", J. Chem. Educ. 61, 661
  (1984); R. J. Field's Scholarpedia article "Oregonator" (already the registry's source for the constants).
  The story of the discovery is often retold with errors and embellishments: state only what a source
  states, and no anecdotes. If the box would push the section over the box limit or the word band, put two
  sentences in the experiment paragraph instead and skip the box. A look back is "at most about one per
  chapter"; Chapter 11 has no other.

Box count: Common misconception, Worked example, In practice, optional A look back, plus two Math notes;
no two of a type adjacent.

**Errors to avoid in the BZ text** (each is a common simplification that the editor-in-chief will catch):
calling bromide the autocatalyst (HBrO<sub>2</sub> is; bromide is the inhibitor); writing that bromate oxidizes
Ce(III) directly (the BrO<sub>2</sub> radical does, R6); writing R5 as giving two BrO<sub>2</sub> in one step without
saying that R5 and R5a are combined; calling ferroin "only an indicator" in a recipe where it also catalyzes;
saying the mixture oscillates around equilibrium or that the reaction "reverses"; saying that cerium's
oxidation state "is the clock" without the bromide control; writing a single balanced overall equation for
the BZ reaction (none is stored; the organic products are many); attributing the stored constants to the
1972 paper (flag N4); giving a temperature, wave speed or batch lifetime that the registry does not hold;
saying that the Oregonator is "the BZ mechanism" (it is a reduced model of it); calling the Brusselator's
termolecular step a real elementary reaction.

**History and images.** The outline allows "a historical image only if a free one exists"; the rule is at
most one per section, only where the text already tells that history, never a bare portrait
(`spec/figures_and_accessibility.md` §1, §1a). Options, in order of preference: (1) a photograph of target
patterns or spiral waves in a thin BZ layer, used in the waves paragraph (Figure 3); this is not history,
so it needs no history in the text, but every §1a rule applies: read the license on the file page itself
(Wikimedia Commons has several BZ photographs; many are CC BY-SA, which is "case by case, unmodified
only": propose rather than use), look at the image for watermarks, record it in `registry/images.json`,
and write alt text and a long description; (2) a free image of Belousov's or Zhabotinsky's apparatus or
an early photograph of the reaction, only together with a sourced A look back. If you cannot verify a
license, propose the image in your note instead. You may also note, as a proposal for the orchestrator,
that the editor-in-chief may have photographs of his own he could release under CC BY; do not ask him
yourself.

Figures (two, a third optional):

1. **Two kinds of cycle** (`fig-ch11-osc-cycles`), two panels compared directly, both phase planes ([Y]
   against [X], scaled units): (a) Lotka–Volterra, three closed cycles from three starting points (level
   curves of the conserved quantity), the steady state marked; (b) the Brusselator beyond the threshold,
   two trajectories, one started near the steady state and one far outside, both winding onto the same
   limit cycle (from the script's integration; arrows for the direction of time). Message: in (a) each
   start keeps its own cycle; in (b) every start ends on one cycle. Brand colors with distinct dash
   patterns; labels on the plot; "computed from the model with the parameters stated".
2. **Euler steps through a limit cycle** (`fig-ch11-osc-euler`): [X] and [Y] of the Brusselator against
   scaled time from the Euler integration with the stated Δ*t*, with the accurate solution as a thin line
   (or a second Euler run with half the step), over two or three periods; optionally a second panel with
   the run below the threshold, damping into the steady state. Message: the concentrations repeat with a
   fixed period, and the Euler result agrees with the accurate one at this step (the difference in period,
   from the script, in the caption).
3. *(optional)* **Waves in a thin layer** (`fig-ch11-osc-waves`): a third-party photograph through
   `\figphoto`, as above.

Each figure with caption (finding first; "computed from the model" or the photograph's description), alt
text and long description through `\val` where numbers appear, and CSV of the plotted data (for the model
figures).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: add R5, R5a and twice R6 and show that the net step turns one
HBrO<sub>2</sub> into two while oxidizing two Ce(III), balanced in atoms and charge; the critical bromide
concentration for a stated bromate concentration and how it changes if bromate is doubled; the
steady state of the Lotka–Volterra model for chosen constants, and a check that the conserved quantity has
the same value at two points of one cycle given by the script; one or two Euler steps of the Brusselator by
hand from a stated point with a stated Δ*t*, compared with the script's values (Math skill); whether the
Brusselator oscillates for stated [A] and [B] (the threshold) and where its steady state lies; the number
of oscillations in ten minutes for the stirred and the unstirred vial, and the percent difference of the
periods; reading a phase-plane figure: which of two given trajectories is a damped approach and which a
limit cycle, and why. Challenges 1–3, for example: show by differentiation (chain rule, d ln *x*/d*t* =
(1/*x*) d*x*/d*t*) that the Lotka–Volterra quantity is constant along every solution (Math skill); show that
over one full Lotka–Volterra cycle the time averages of [X] and [Y] equal their steady-state values
(integrate d ln[X]/d*t* over a period, which is zero); the Euler artifact: integrate the Lotka–Volterra
model with two step sizes in the script, give the student the conserved quantity after one cycle for each,
and ask why it grows and how fast with the step (interpretation, numbers from the script). Each with a full
worked solution whose numbers come from the compute script. Vary contexts within the topic (the BZ
reaction, model systems, a demonstration). Avoid mechanisms in general and the steady-state approximation
as a topic (10.5), catalysts and enzymes (11.2), diffusion and wave speeds (Chapter 12), and the examples
the other sections own (§2).
