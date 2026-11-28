# Section packet: 11.1 Energetic collisions and the activated complex

Chapter 11 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapters 0 and 10
are being written in parallel. You work only in your sandbox `sandboxes/s111/` (called SB below), a
copy of `book/` prepared by the orchestrator. Sections 11.2 and 11.3 are written at the same time in
`sandboxes/s112/` and `s113/`; the orchestrator merges them into `book/` afterward. In SB, Chapters
1–9 are real; Chapters 0 and 10 may be placeholders, and the other two Chapter 11 sections are
heading-only placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part II belongs to semester 1, and
quantum mechanics stays out (outline header): energy barriers, the Boltzmann factor and the activated
complex are described in plain words and with the Maxwell–Boltzmann distribution of Section 1.2; no
energy levels, partition functions, zero-point energies, vibrational frequencies of the activated
complex or tunneling. The Eyring equation is stated in its thermodynamic form only.

## 1. Assignment

- **Section:** 11.1 *Energetic collisions and the activated complex*, Chapter 11 *Collisions,
  catalysts and feedback*, the first of three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 650 words on reactive collisions between unlike molecules (the
  pair cross-section, reduced mass and relative speed, the collision-theory rate constant); 450 on
  the Worked example; 650 on the fraction of energetic collisions (text, Math note, Derivation); 550 on
  the steric factor with its table; 600 on the activated complex, the reaction coordinate and the
  potential-energy surface with the figure; 250 on the misconception; 550 on the Eyring equation with
  Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* read from data (Quick example); 300 on the solvent cage and
  diffusion control.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 11.1 | Energetic collisions and the activated complex | 5 | Reactive collisions from the collision frequency of Section 1.2; collision cross-section; the fraction of collisions with enough energy, exp(−*E*<sub>a</sub>/*RT*), from the Maxwell–Boltzmann distribution; the steric factor and why collision theory overestimates *A* for complex molecules; the activated complex and the reaction coordinate (a potential-energy surface as a picture, in words); the Eyring equation stated in thermodynamic form, *k* = (*k*<sub>B</sub>*T*/*h*) exp(−Δ<sup>‡</sup>*G*/*RT*), with Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* read from data (derived in Chapter 25); reactions in solution: the solvent cage and diffusion control, in words (rate constant in Section 12.2) | The Boltzmann factor as a fraction of molecules; order-of-magnitude estimates; ln of a product |

  The title was renamed by the title check (it was "Molecular collisions and the activation barrier",
  close to Engel & Reid's "Molecular Collisions"). Avoid these subsection headings (Atkins 18A–18C and
  Engel & Reid, from memory, not from a checked contents page; the style checker checks): "Collision
  theory" alone, "Reactive collisions", "The steric requirement", "Transition-state theory",
  "Thermodynamic aspects", "The Eyring equation" alone if a fuller heading reads as well, "Reactions in
  solution", "Diffusion control", "Activated complex theory". Standard names are acceptable under the
  title principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better
  ("Only a few collisions carry enough energy", "Orientation matters", "The top of the pass").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch11_opener.tex` is the
  orchestrator's, do not edit it): "the Haber–Bosch catalyst, the enzymes that digest food and the
  chemical clocks that keep circadian time all work by changing the path a reaction takes, not its end
  point." This section supplies the path: it explains the Arrhenius parameters that Section 10.4
  measured, *E*<sub>a</sub> as the energy a collision must bring and *A* as how often molecules meet in a
  usable orientation, and it introduces the activated complex at the top of the pass, whose Gibbs
  energy fixes the rate constant. Sections 11.2 (a catalyst lowers that pass) and 11.3 build on it.

## 2. Neighbors

**Who owns what in Chapter 11.** All three sections are written at the same time. In SB the other two
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch11-catalysis}` and `Section~\ref{sec-ch11-oscillations}`, never to their equations,
figures or boxes. Chapter 10 is being written in parallel as well; cite its sections only by label
(`sec-ch10-rates`, `sec-ch10-time`, `sec-ch10-sequence`, `sec-ch10-arrhenius`,
`sec-ch10-mechanisms`), never their equations, figures or `\val` keys. Chapter 12 is written in the
same wave (`sec-ch12-gases`, `sec-ch12-liquids`).

| Topic | Owner |
| --- | --- |
| Rate *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, rate laws, orders, *k* and its units, the molecule-unit conversion; OH + CH<sub>4</sub> in excess methane (*k*<sub>obs</sub>) | 10.1 |
| First, second and zero order; half-life; zero order of a saturated enzyme or surface, in words | 10.2 |
| *K* = *k*<sub>f</sub>/*k*<sub>r</sub>; intermediate; rate-determining step; the Euler method (`eq-ch10-seq-euler` after the merge); H⁺ + OH⁻ recombination constant and the relaxation of water | 10.3 |
| The Arrhenius equation, *E*<sub>a</sub> and *A*, the general definition *E*<sub>a</sub> = *RT*² d ln *k*/d*T*, the energy profile in words ("top of the barrier", no activated complex), *E*<sub>a,f</sub> − *E*<sub>a,r</sub>; OH + CH<sub>4</sub>'s Arrhenius plot (IUPAC and Berg data), its curvature attributed to an *A* that grows with *T* "without explaining why" (yours and Chapter 25's) | 10.4 |
| Elementary reactions, molecularity, pre-equilibrium, the steady-state approximation, Lindemann–Hinshelwood (a collision energizes a molecule) | 10.5 |
| **Reactive collisions between unlike molecules from Section 1.2's collision frequency: the pair diameter *d*<sub>AB</sub>, the cross-section *σ* = π*d*<sub>AB</sub>², the reduced mass and mean relative speed of a pair (delivering 1.2's sentence that "a mixture of two gases needs the cross-section and relative speed of each pair of molecules"); the collision-theory rate constant; the fraction of collisions with enough energy, exp(−*E*<sub>min</sub>/*RT*), from the Maxwell–Boltzmann distribution (Math note on the Boltzmann factor; Derivation); the steric factor *P* and why collision theory overestimates *A* (F + CH<sub>4</sub>, F + H<sub>2</sub>, OH + CH<sub>4</sub>); the activated complex, the reaction coordinate and the potential-energy surface (picture, in words); the activated complex is not an intermediate (misconception); the Eyring equation in thermodynamic form; Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S* read from data (uncatalyzed hydrolysis of sucrose and other sugars, Quick example); *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction in solution (ln of a product, Math note); the solvent cage, encounters and diffusion control, in words, with the encounter-limited ceiling in water as a number** | **11.1** |
| A catalyst opens a lower-barrier path and leaves *K* unchanged; acid catalysis of sucrose hydrolysis (it uses your uncatalyzed rate constant for the rate enhancement); Langmuir and ammonia synthesis; Michaelis–Menten, *k*<sub>cat</sub>/*K*<sub>M</sub> against the encounter ceiling (it cites your number); inhibition | 11.2 |
| Oscillating reactions: second law, autocatalysis and feedback, Lotka–Volterra, the Brusselator by Euler, the BZ reaction | 11.3 |
| Fluxes in gases: Fick's first law, viscosity and thermal conduction from the mean free path | 12.1 |
| Fick's second law, the random walk, Stokes–Einstein, the diffusion-controlled rate constant *k*<sub>d</sub> = 8*RT*/3*η* derived (it delivers your pointer), H⁺ + OH⁻ and carbonic anhydrase against it | 12.2 |

So in this section: cite 1.2 for *σ* = π*d*², *z*, *v*<sub>rel</sub> = √2 *v*<sub>mean</sub> for one gas
and the Maxwell–Boltzmann distribution (`eq-ch01-spd-sigma`, `eq-ch01-spd-z-general`,
`eq-ch01-spd-mb`, `fig-ch01-spd-mb`; these labels are final); 10.1 for *k* and the molecule-unit
conversion, 10.4 for the Arrhenius equation and the general definition of *E*<sub>a</sub> (one clause
each; do not re-teach them). Display the Arrhenius equation once, unnumbered, citing 10.4. Number the
collision-theory rate constant (suggested `eq-ch11-cls-coll`), the mean relative speed of a pair
(`eq-ch11-cls-vrel`), the fraction of energetic collisions (`eq-ch11-cls-frac`), the rate constant with
the steric factor (`eq-ch11-cls-steric`), the Eyring equation (`eq-ch11-cls-eyring`) and its split into
Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* (`eq-ch11-cls-eyringhs`); 11.2, 11.3 and 12.2 will cite them after
the merge.

**Chapter 11's shared examples, so that no calculation is done twice.** Yours: F + CH<sub>4</sub>,
F + H<sub>2</sub> and OH + CH<sub>4</sub> as collision-theory cases (only the JPL pre-exponential factors
and activation temperatures; 10.1 and 10.4 own OH + CH<sub>4</sub>'s rate law, its Arrhenius plot and
the IUPAC and Berg values); the uncatalyzed hydrolysis of sucrose, trehalose, glucose, fructose and the
two glycosides (Wolfenden's Table 1) as the Eyring examples; the encounter-limited ceiling in water at
25 °C as one number. Others': acid-catalyzed sucrose hydrolysis, invertase, carbonic anhydrase,
dihydropteroate synthase, the Langmuir isotherm, ammonia synthesis (11.2); the BZ reaction and its
models (11.3); H⁺ + OH⁻ (10.3 owns the number; 12.2 compares it with *k*<sub>d</sub>; you may name it as a
reaction that runs at the encounter limit, citing 10.3, without explaining why it is even faster).

**One set of rules for the whole chapter** (all three packets carry them):

- **Rate convention.** As in Chapter 10: *k* refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; every *k* is
  printed with its reaction written out. The registry follows the IUPAC and JPL conventions
  (`work/ch10/registry_values.md`, "Rate convention").
- **Units.** Concentrations in mol L⁻¹; first-order *k* in s⁻¹; second-order in L mol⁻¹ s⁻¹. Gas-phase
  rate constants are stored in molecule units (cm³ molecule⁻¹ s⁻¹), printed in math mode
  (`$\mathrm{cm^3\,molecule^{-1}\,s^{-1}}$`) with the mol L⁻¹ value beside them at first use, citing
  10.1 for the conversion. Never "M" as a unit (the registry's "M" means mol L⁻¹). Energies of activation
  in kJ mol⁻¹: the registry stores Wolfenden's kcal mol⁻¹; convert with `standards.cal_th` and print kJ
  only.
- **Temperatures.** JPL values are for "298 K": write 298 K. Wolfenden's sugar data are at 25 °C: write
  "25 °C (298 K)". The water viscosity is stored at 298.15 K; write the temperature as stored.
- **Measured against computed.** Rate constants and Arrhenius parameters are measured (evaluated); the
  collision-theory *A*, steric factors and Eyring rate constants are computed, and the text and
  captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **1.2** (`sec-ch01-speeds`) owns the kinetic model, the Maxwell–Boltzmann distribution
  (`eq-ch01-spd-mb`, `fig-ch01-spd-mb`), the mean speed (`eq-ch01-spd-vmean`), and, in the subsection
  "Collisions and the mean free path", the terms collision cross-section and collision frequency,
  *σ* = π*d*² (`eq-ch01-spd-sigma`), *z* = *σv*<sub>rel</sub>*N*/*V* (`eq-ch01-spd-z-general`), the
  cylinder figure (`fig-ch01-spd-cylinder`) and the collision diameters from viscosity
  (`tab-ch01-spd-collisions`). Read that subsection before you write: you extend it to two different
  molecules (the pair diameter, the reduced mass, the relative speed of a pair) and to collisions per
  unit volume, and you do not redraw the cylinder. 1.2's text also says that "processes that need fast
  molecules, such as reactions that occur only in energetic collisions, respond steeply to heating";
  10.4 delivers that remark in words, you give it its exponential form.
- **4.1** (`sec-ch04-spontaneous`) has *S* = *k*<sub>B</sub> ln *W*; you may use it in one clause to read a
  negative Δ<sup>‡</sup>*S* (fewer arrangements at the top of the pass), hedged as an interpretation.
- **5.1** (`sec-ch05-gibbs`) owns *G* = *H* − *TS*; Δ<sup>‡</sup>*G* = Δ<sup>‡</sup>*H* − *T*Δ<sup>‡</sup>*S* is
  its analog for the pass (one clause, citing 5.1). 5.1 also owns the misconception that a negative
  Δ<sub>r</sub>*G*° means a fast reaction; do not repeat it.
- **8.1** (`sec-ch08-constant`): *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); the Eyring equation has the same shape
  with Δ<sup>‡</sup>*G* in place of Δ<sub>r</sub>*G*° (an analogy to the simpler case, one sentence). Do not
  claim that the activated complex is in a true equilibrium with the reactants; say that the theory
  treats it as if it were (a hedged clause, without the quantum content of Chapter 25).

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.3 (`sec-ch00-estimates`) covers
estimates and approximations, and Section 0.2 (`sec-ch00-calculus`) exponentials and logarithms. You may
cite one of them once; never their content.

**What Chapter 10 will establish** (written in parallel; cite only by section label): 10.1: *k*, its
units and the molecule-unit conversion. 10.4: *k* = *A* exp(−*E*<sub>a</sub>/*RT*), *E*<sub>a</sub> =
*RT*² d ln *k*/d*T*, the energy profile in words, and the remark that *A* may itself depend on *T*. 10.5:
elementary reactions (the collision picture applies to an elementary bimolecular step only; say so once).

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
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
item 4): at most one, delivered by its target. Spend it on the outline's "(rate constant in Section 12.2)":
in the solvent-cage paragraph, state the encounter-limited ceiling for small neutral molecules in water
at 25 °C as a number (computed in your script from *k*<sub>d</sub> = 8*RT*/(3*η*) with the stored water
viscosity, but do not display the formula) and say that Section~\ref{sec-ch12-liquids} derives it.
12.2 delivers it; 11.2 cites your number. **No pointer to Chapter 25**: state the Eyring equation as a
result that this section does not derive, and stop; a promise chapters away means little to the reader
(§6 item 4), and the pointer budget is spent. No pointer to 11.2 or 11.3 either.

## 3. Prerequisites the reader brings

General chemistry: collision theory in words (molecules must collide with enough energy and the right
orientation), an energy diagram with a hump, the idea that catalysts lower it. Calculus: exponentials,
logarithms, integration by substitution (Chapter 0 is the refresher). Chapter 1: the kinetic model, the
Maxwell–Boltzmann distribution, mean speed, collision cross-section, collision frequency and mean free
path (1.2). Chapters 4, 5 and 8: *S* = *k*<sub>B</sub> ln *W*, *G* = *H* − *TS*, *K* = exp(−Δ<sub>r</sub>*G*°/*RT*).
Chapter 10 (parallel): rate constants and units, the Arrhenius equation and *E*<sub>a</sub> =
*RT*² d ln *k*/d*T*, elementary reactions.

## 4. Notation (`spec/notation.md`)

**Listed:** ***k*** rate constant, ***E*<sub>a</sub>, *A*** (§4, with the collision rule in §8),
**Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S*** (§4; Δ<sup>‡</sup> on the Δ, §1: write
`\Delta^\ddagger G`), ***k*<sub>B</sub>, *h*, *N*<sub>A</sub>, *R*** (§2), ***T***, ***p***, ***μ*** reduced mass
(plain, §8), ***K***, Δ<sub>r</sub>*G*° (§1, §3), *σ*, *z*, *d*, *λ*, *v*<sub>rel</sub>, *v*<sub>mean</sub>, *N*/*V* as
Section 1.2 writes them (1.2 uses *σ* for the collision cross-section; notation.md §3 lists *σ* as the
Lennard-Jones size parameter, see the collisions below).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 11 writers use
the same forms where they overlap; the chapter reader collects one batch in the format of
`spec/notation.md` §9; the outline's Decision 7 names *σ*, *P*, *k*<sub>cat</sub>, [E]<sub>0</sub>, [S],
*k*<sub>d</sub>, *J*, *λ* as symbols to propose):

- ***d*<sub>A</sub>, *d*<sub>AB</sub>** (`d_\mathrm{A}`, `d_\mathrm{AB}`), the collision diameter of one
  species and of a pair, *d*<sub>AB</sub> = (*d*<sub>A</sub> + *d*<sub>B</sub>)/2; A and B upright subscripts
  standing for the two reactants, or the formulas themselves (`d_\mathrm{F}`, `d_\mathrm{CH_4}`).
- ***σ*** = π*d*<sub>AB</sub>² for a pair, 1.2's symbol and term (do not `\term` it again).
- ***v*<sub>rel</sub>** = (8*k*<sub>B</sub>*T*/π*μ*)<sup>1/2</sup>, the mean relative speed of a pair, with
  ***μ*** = *m*<sub>A</sub>*m*<sub>B</sub>/(*m*<sub>A</sub> + *m*<sub>B</sub>) the reduced mass (molecular
  masses *m*, as 1.2 writes them); for two identical molecules it reduces to 1.2's √2 *v*<sub>mean</sub>
  (say so: the limiting case).
- ***E*<sub>min</sub>** (`E_\mathrm{min}`), the least molar energy of approach along the line of centers
  that a collision must carry (per molecule *E*<sub>min</sub>/*N*<sub>A</sub>, written out; no *ε*). Do not
  write *E*<sub>0</sub> (it reads like Chapter 9's *E*° and *E*) or *ε*<sub>0</sub> (vacuum permittivity).
- ***P*** (capital, italic), the steric factor, *P* = *A*/*A*<sub>coll</sub>; ***A*<sub>coll</sub>**
  (`A_\mathrm{coll}`), the pre-exponential factor collision theory predicts.
- ***E***, an energy of a colliding pair, only as a dummy variable inside the Derivation; elsewhere an
  energy is written in words.

**Collisions:**

- ***σ* the cross-section against *σ* the Lennard-Jones size parameter:** the registry's diameters
  (`kinetics.collision_parameters.lennard_jones_svehla`, field `sigma`, in Å) are Lennard-Jones size
  parameters. In this section they are used as collision diameters *d*<sub>A</sub>, and the text calls
  them "collision diameters from a fit of the measured viscosity with a more complete model of the
  forces", never *σ*. *σ* means π*d*<sub>AB</sub>² only. Print diameters in nm (convert Å in the script).
  Note in one clause that they differ slightly from the hard-sphere diameters of
  Table~\ref{tab-ch01-spd-collisions} (N<sub>2</sub>: 0.3798 nm against 0.3702 nm in the registry's check),
  because each comes from its own model; use one set per table, never both in one table.
- ***v* speed against *v* rate (notation.md §8: never two in one section):** this section needs speeds
  (*v*<sub>rel</sub>, *v*<sub>mean</sub>), so it writes **no rate symbol *v***. Write a rate as "the rate,
  *k*[F][CH<sub>4</sub>]" or in words.
- ***A* the pre-exponential factor against species A:** italic *A* is the factor only; species are real
  formulas, or upright A and B as subscripts of *d*, *m*. No absorbance, no Helmholtz energy.
- ***P* steric factor against *p* pressure:** capital italic *P* versus lowercase italic *p*; in alt text
  write "steric factor" in words.
- ***k* against *k*<sub>B</sub>:** Boltzmann always with the subscript, including in
  *k*<sub>B</sub>*T*/*h*.
- ***K* the constant against K the kelvin:** in alt text write "equilibrium constant" in words and spell
  "kelvin".
- ***E*<sub>a</sub> and *E*<sub>min</sub> against *E*:** never a bare *E* outside the Derivation (Chapter
  9's cell potential).
- **° only for standard states.** Δ<sup>‡</sup>*G* is written without °, as notation.md §4 lists it; for
  the first-order reactions of this section no standard concentration enters the Eyring equation (say so
  in a clause, and use only first-order data with it).
- ***h*** is Planck's constant as a constant in *k*<sub>B</sub>*T*/*h*, not quantum mechanics (outline,
  Decision 2); name it once as "Planck's constant" without a pointer.

**Terms** (`\term` once each): collision theory, steric factor, activated complex (with "transition
state" named once as the common alternative for the configuration at the top of the pass,
`spec/style_guide.md` §6), reaction coordinate, potential-energy surface, Eyring equation, Gibbs energy
of activation (enthalpy and entropy of activation in the same sentence or the next), solvent cage,
encounter (or "encounter pair"), diffusion control (or "diffusion-controlled reaction"; 12.2 terms the
diffusion-controlled rate constant). Do not `\term` collision cross-section, collision frequency, mean
free path, Maxwell–Boltzmann distribution (1.2), rate constant (10.1), activation energy,
pre-exponential factor, Arrhenius equation (10.4), elementary reaction (10.5), intermediate (10.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 11 and 12 values are in the registry (merged 2026-11-13). Read **in full**
`work/ch11/registry_values.md` (the keys and the derivations the registry agent checked) and its numbers
check `work/ch11/flags_registry.json` (0 errors, 6 should-fix, 5 suggestions; every finding concerns every
section; decide in your script how to handle any that touch you, and say so in your note). For
orientation: N1 the Oregonator *k*<sub>4</sub> units; N2 carbonic anhydrase II is 49 times below the
diffusion limit, not "within an order of magnitude"; N3 water's self-diffusion at 37 °C; N4 the 1972 and
1974 FKN constants differ from the stored set; N5 carbonic anhydrase values third-hand without pH; N6
the GFP radius's temperature. **Yours: N7** (the sucrose half-life of 440 years follows from the printed
*k* = 5 × 10⁻¹¹ s⁻¹, not from the Eyring value 6.0 × 10⁻¹¹ s⁻¹; say which *k* any half-life comes from),
**N8** (the anhydrocellobiitol row does not close, Δ‡*H* − *T*Δ‡*S* = 37.5 against the printed 37.9 kcal
mol⁻¹: do not use it for a Δ‡*G* = Δ‡*H* − *T*Δ‡*S* example), **N9** (Svehla's σ for F, O and OH are
estimates, for H from viscosity data; if you say where a diameter comes from, follow the corrected
wording).

Your keys:

- **Collision diameters:** `kinetics.collision_parameters.lennard_jones_svehla` (13 rows; you need F
  2.968 Å, H<sub>2</sub> 2.827 Å, OH 3.147 Å, CH<sub>4</sub> 3.758 Å; others for Practice items). The F and OH
  values are estimates (flag N9): say "estimated" in a clause where you use them, or in the table note.
- **Rate parameters (JPL Evaluation 20, one evaluation for all three reactions):**
  `kinetics.F_CH4.arrhenius_jpl` (*A* = 1.6 × 10⁻¹⁰ cm³ molecule⁻¹ s⁻¹, *E*/*R* = 260 K, 139–423 K) and
  `k_298_jpl` (6.7 × 10⁻¹¹); `kinetics.F_H2.arrhenius_jpl` (1.4 × 10⁻¹⁰, 500 K, 77–765 K) and `k_298_jpl`
  (2.6 × 10⁻¹¹); `kinetics.OH_CH4.arrhenius_jpl` (2.45 × 10⁻¹², 1775 K, 178–2025 K) and `k_298_jpl`
  (6.3 × 10⁻¹⁵). Registry derive (recompute): at 298 K, *A*<sub>coll</sub> = 3.03 × 10⁻¹⁰ (F + CH<sub>4</sub>),
  4.91 × 10⁻¹⁰ (F + H<sub>2</sub>), 3.27 × 10⁻¹⁰ (OH + CH<sub>4</sub>) cm³ molecule⁻¹ s⁻¹; *P* = 0.53, 0.29,
  0.0075. **Watch:** 10.4 prints the IUPAC and Berg pre-exponential factors for OH + CH<sub>4</sub>
  (1.85 × 10⁻¹² and 2.0 × 10⁻¹²), not JPL's 2.45 × 10⁻¹². Use JPL for all three rows of your table (one
  source per table) and say in a clause that evaluations of *A* for OH + CH<sub>4</sub> differ by tens of
  percent, which does not change a steric factor of order 10⁻²; never print the IUPAC value beside it.
  JPL's *E*/*R* is not the general *E*<sub>a</sub> of 10.4 at every temperature (OH + CH<sub>4</sub> curves);
  over the stated range the two-parameter form is what you compare.
- **Molar masses:** `species.CH4.molar_mass`, `species.H2.molar_mass`; **F and OH have none**
  (`species.OH` exists without a molar mass; there is no `species.F`). Propose in your note and add to SB's
  registry, with source, the IUPAC standard atomic weights you need (CIAAW, "Standard atomic weights",
  for H, O and F, with the year of the table), and build the molar masses of F and OH from them in the
  script. Do not type them.
- **Eyring data:** `kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden` (six rows: *k* at 25 °C,
  Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, *T*Δ<sup>‡</sup>*S* in kcal mol⁻¹; sucrose 5 × 10⁻¹¹ s⁻¹, 31.4, 27.3,
  −4.1). Registry derive: Δ<sup>‡</sup>*H* = 114.2 kJ mol⁻¹, Δ<sup>‡</sup>*S* = −57.5 J K⁻¹ mol⁻¹,
  Δ<sup>‡</sup>*G* = 131.4 kJ mol⁻¹; *k* = (*k*<sub>B</sub>*T*/*h*) exp(−Δ<sup>‡</sup>*G*/*RT*) = 6.0 × 10⁻¹¹ s⁻¹
  against the printed 5 × 10⁻¹¹ (the difference comes from rounding the kcal values; say so in a clause:
  a 0.1 kcal mol⁻¹ rounding of Δ<sup>‡</sup>*G* changes *k* by about 18 percent, computed in the script);
  *t*<sub>1/2</sub> = 439 years from the printed *k* (flag N7). The rates were measured at elevated
  temperatures in sealed vessels and extrapolated to 25 °C along Arrhenius lines (the entry's
  conditions): say "extrapolated to 25 °C" once. Rows to avoid: anhydrocellobiitol (N8) for any Δ‡*G* = Δ‡*H* − *T*Δ‡*S*
  closure; glucose's *T*Δ‡*S* disagrees with the paper's text (registry "Missing" note): use glucose only
  for *k* and Δ‡*G*, if at all. Constants: `constants.k_B`, `constants.h`, `constants.N_A`,
  `standards.cal_th`.
- **Water viscosity for the encounter ceiling:** `species.H2O.viscosity_298K_1bar` (890.02 µPa s at
  298.15 K). Registry derive: 8*RT*/(3*η*) = 7.43 × 10⁹ L mol⁻¹ s⁻¹; print it to two figures as "about
  7 × 10⁹" only if your script rounds it so, as an order of the ceiling, with the pointer to 12.2.
- **H⁺ + OH⁻** (`kinetics.H_OH_recombination.k_25C_eigen`, 1.4 × 10¹¹ L mol⁻¹ s⁻¹): only if you name it as
  an encounter-limited reaction, citing 10.3; why it exceeds the neutral ceiling is 12.2's.

**Missing.** No collision diameter for O<sub>3</sub> (so no alkene + ozone example; OH + CH<sub>4</sub> is the
low-steric-factor case); no rate data for a reaction between two large molecules (so "complex molecules"
rests on OH + CH<sub>4</sub>, and the text says that larger reactants have smaller factors still only if you
add a sourced example); no gas-phase Eyring data with a standard state; no solvent-cage lifetimes or
geminate-recombination data (keep the cage in words). A value you need that is not there is proposed in
your note with its source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s111-…}`
from `compute/ch11/ch11_01.py`. Values earlier chapters printed are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

1. **The Boltzmann factor as a fraction of molecules**, where the exponential first appears as a
   fraction of collisions. The factor exp(−*E*/*RT*) compares how many pairs have a given energy with how
   many have none of it; for a distribution whose tail falls as this factor, the fraction beyond a
   threshold is the factor itself, so each additional *RT* of required energy divides the fraction by e
   (about 2.7). One to four sentences, with the size of *RT* at 298 K from the script. Precision: the
   simple statement "the fraction of molecules with kinetic energy above *E* is exp(−*E*/*RT*)" is **false**
   for the full three-dimensional kinetic energy of 1.2's distribution (that fraction carries an extra
   factor that grows with *E*/*RT*). What is exactly exp(−*E*<sub>min</sub>/*RT*) is the fraction of
   collisions, counted by how often they happen, whose energy of approach along the line of centers exceeds
   *E*<sub>min</sub>. Write it that way, and let the Derivation show it.
2. **Order-of-magnitude estimates**, where the Boltzmann factor and *A*<sub>coll</sub> first give numbers
   that span many powers of ten: keep the exponent, round the mantissa, and compare powers of ten
   (for example how many of the 10⁹-or-so collisions per second of a molecule in air are energetic enough
   for OH + CH<sub>4</sub>, from the script). One to three sentences; cite Section~\ref{sec-ch00-estimates}
   in a clause if you like.
3. **ln of a product**, where the Eyring equation is split into an entropy factor and an enthalpy factor,
   ln *k* = ln(*k*<sub>B</sub>*T*/*h*) + Δ<sup>‡</sup>*S*/*R* − Δ<sup>‡</sup>*H*/*RT*, and where *E*<sub>a</sub> =
   Δ<sup>‡</sup>*H* + *RT* follows from 10.4's *E*<sub>a</sub> = *RT*² d ln *k*/d*T* (the *T* in the prefactor
   contributes *RT*; one line, d ln *T*/d*T* = 1/*T*). ln(*ab*) = ln *a* + ln *b* and ln e<sup>*x*</sup> = *x*.
   One to three sentences; 10.1 and 10.2 have their own logarithm notes, but Math notes are per chapter.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (read the subsection "Collisions and the mean free path" and its Worked example
`ex-ch01-spd-n2` in full: the form of a kinetic-theory calculation in SI units with `align*` lines, and the
physics you extend), `book/src/ch05_01.tex` (*G* = *H* − *TS*), `book/src/ch08_01.tex` (*K* from
Δ<sub>r</sub>*G*°, for the analogy), `book/src/ch04_03.tex` (a Derivation box and a figure with alt text and a
long description), their practice and solution files, and `book/compute/ch01/ch01_02.py` (molecular masses,
SI units, the hard-sphere conversion). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–9. Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch11_01.tex` | replace the placeholder; starts `\section{Energetic collisions and the activated complex}\label{sec-ch11-collisions}` (numbers as 11.1) |
| `SB/src/ch11_01_practice.tex` | `\practicegroup{sec-ch11-collisions}`, then `\practiceitem{prc-ch11-cls-…}{…}` and `\challengeitem{chl-ch11-cls-…}{…}` |
| `SB/src/ch11_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch11/ch11_01.py` | every number; writes `SB/compute/out/ch11_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch11_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch11/11-01/draft/writer_note.md` | your note |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P11.n and C11.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `cls-`: `eq-ch11-cls-…`, `fig-ch11-cls-…`,
`tab-ch11-cls-…`, `ex-ch11-cls-…`, `der-ch11-cls-…`, `prc-ch11-cls-…`, `chl-ch11-cls-…`. `\val` keys start
with `s111-`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do
not edit the chapter file `SB/src/ch11.tex`, the placeholders for 11.2 and 11.3, the opener, Chapters
0–10, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`,
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s111/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch11\.S1|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). Mind that `/^Ch1\./` would not match
`Ch11.` but an unanchored `Ch1` would. The `static` preview server (`ROOT/.claude/launch.json`, port
8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s111/book_print.pdf --pages a-b` from ROOT with your
section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s111/src/ch11_01.tex` and
meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words).
Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the
pair relative speed with the reduced mass, the collision-theory rate constant with numbers in it, the
Derivation's integral and the Eyring split with numbers are long; set them as `align` lines and check
the 320 px reflow. The steric-factor table (reaction, *d*<sub>AB</sub>/nm, *A*<sub>coll</sub>, *A*, *P*) needs a
marked header row, at most five or six columns and quantity-calculus headings with the molecule unit in
math mode; check that its numeric cells right-align in HTML. Check that MathML reads Δ<sup>‡</sup> sensibly
(write `\Delta^\ddagger G`; listen to it once in the HTML if you can, and say in your note how it is read),
*k*<sub>B</sub>*T*/*h*, the reduced mass and *E*<sub>min</sub>. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **Reactive collisions between unlike molecules, as text.** Lead with a concrete case and a number: a
  fluorine atom and a methane molecule in a gas at 298 K meet at a rate that collision theory computes
  from their sizes and masses, and the measured rate constant, 6.7 × 10⁻¹¹ cm³ molecule⁻¹ s⁻¹ (from the
  script), is about half of that collision rate times the energetic fraction. Extend 1.2: a molecule of A
  sweeps a cylinder of cross-section *σ* = π*d*<sub>AB</sub>² through molecules of B; the mean relative
  speed of a pair is (8*k*<sub>B</sub>*T*/π*μ*)<sup>1/2</sup> (`eq-ch11-cls-vrel`; state it as the result of
  averaging 1.2's distribution over both molecules, and check the limit of identical molecules, √2
  *v*<sub>mean</sub>, against 1.2); collisions per unit volume and time are *σv*<sub>rel</sub>(*N*<sub>A</sub>/*V*)(*N*<sub>B</sub>/*V*);
  if every collision with enough energy reacted, the rate constant in molecule units would be
  *σv*<sub>rel</sub> times the energetic fraction (`eq-ch11-cls-coll`), and *A*<sub>coll</sub> = *σv*<sub>rel</sub>.
  Say once that this picture applies to an elementary bimolecular step (10.5's term, cite) and that it
  ignores the forces between the molecules before contact.
- a **Worked example** (`ex-ch11-cls-fch4`): "How often do fluorine atoms and methane meet?" From the
  stored diameters and molar masses, *d*<sub>AB</sub>, *σ*, *μ*, *v*<sub>rel</sub> and *A*<sub>coll</sub> at
  298 K in cm³ molecule⁻¹ s⁻¹ and in L mol⁻¹ s⁻¹ (citing 10.1 for the conversion), then *P* =
  *A*/*A*<sub>coll</sub> with JPL's *A*. Method, Answer with every number from the script, the printed result
  following from the printed inputs. What the student would ask: why is *P* less than 1 for a single atom
  hitting a nearly round molecule? (Only collisions that bring F toward a C–H bond lead to HF; a clause,
  hedged.) Your turn: F + H<sub>2</sub>, the lightest partner, *A*<sub>coll</sub> and *P* (answer in
  brackets).
- **The fraction of energetic collisions, as text with Math note 1 and a Derivation.** The physical
  picture first: only a pair that approaches with at least *E*<sub>min</sub> along the line joining the
  centers can rearrange its bonds; glancing blows carry their energy sideways. Then the result
  (`eq-ch11-cls-frac`): that fraction is exp(−*E*<sub>min</sub>/*RT*). A number: for OH + CH<sub>4</sub> at
  298 K, with *E*<sub>min</sub> taken as JPL's *E*/*R* times *R*, about 3 in 1,000 collisions; at 308 K about
  20 percent more (script). Meaning: the exponential, not the slowly rising *v*<sub>rel</sub>, makes rate
  constants climb steeply with temperature, which delivers 1.2's remark and explains 10.4's equation
  (`k = A_coll exp(−E_min/RT)` has the Arrhenius form). One honest clause: because *v*<sub>rel</sub> grows as
  *T*<sup>1/2</sup>, 10.4's general definition gives *E*<sub>a</sub> = *E*<sub>min</sub> + *RT*/2, a
  difference of about 1.2 kJ mol⁻¹ at 298 K (script) that this section's comparisons neglect (it changes a
  steric factor by a factor e<sup>1/2</sup> ≈ 1.6, computed, not the conclusion).
- a **Derivation** (`der-ch11-cls-fraction`, "Counting the energetic collisions"; may be skipped on a
  first reading). Assumptions first: hard spheres, no forces before contact, reaction whenever the
  energy of approach along the line of centers reaches *E*<sub>min</sub>. Steps: (1) from 1.2's
  distribution written for a pair, the relative speeds of colliding pairs, weighted by how often each
  collides (proportional to *v*<sub>rel</sub>), are distributed as *E* e<sup>−*E*/*RT*</sup> in the molar
  relative energy *E* = *N*<sub>A</sub>*μv*<sup>2</sup>/2 (one line with d*E* = *N*<sub>A</sub>*μv* d*v*);
  (2) a pair with energy *E* reacts only if it strikes nearly head-on, which leaves the fraction
  1 − *E*<sub>min</sub>/*E* of the cross-section (state as the geometry of the line of centers, one
  sentence, or show it with the impact parameter in a sketch if it stays short; no new symbol beyond
  *b* if you need one, defined in the box only); (3) the integral
  ∫<sub>*E*<sub>min</sub></sub><sup>∞</sup>(*E* − *E*<sub>min</sub>)e<sup>−*E*/*RT*</sup>d*E* divided by
  ∫<sub>0</sub><sup>∞</sup>*E*e<sup>−*E*/*RT*</sup>d*E*, done by the substitution *u* = *E* − *E*<sub>min</sub>,
  gives exp(−*E*<sub>min</sub>/*RT*) exactly (name the rule at each elementary step); units check at the end.
  If the box runs past about 350 words, keep steps (1) and (3) and state step (2). Check every step
  symbolically yourself.
- **The steric factor, as text with a table.** Collision theory gives *A*<sub>coll</sub> of a few times
  10⁻¹⁰ cm³ molecule⁻¹ s⁻¹ for all three reactions, because sizes and masses vary little; the measured
  *A* varies from about half of that (F + CH<sub>4</sub>) to less than 1 percent of it (OH + CH<sub>4</sub>).
  Table `tab-ch11-cls-steric` (reaction, *d*<sub>AB</sub>/nm, *A*<sub>coll</sub> and *A* in
  cm³ molecule⁻¹ s⁻¹ as mantissa columns with a common power of ten in the heading if that reads well, *P*),
  caption finding first ("Only a small share of energetic collisions reacts when the attacking group must
  meet a bond end-on"), one source per table (JPL; diameters Svehla, F and OH estimated, in the table
  note). Meaning: *P* lumps everything the hard-sphere picture leaves out, orientation first; the more
  atoms the partners have, the narrower the set of useful approaches, which is why collision theory
  overestimates *A* for complex molecules. Hedge the interpretation, not the numbers. Same target, CH<sub>4</sub>,
  two attackers: the comparison isolates the attacker (the registry's point).
- **The activated complex and the potential-energy surface, as text with Figure 2.** The picture: for
  an atom transfer such as F + H<sub>2</sub> → HF + H with the three atoms in a line, the potential energy
  depends on two distances; drawn as a map, it shows a valley of reactants, a valley of products and a
  pass between them. The lowest path over the pass is the reaction coordinate; the configuration at the
  top of the pass is the activated complex (term; "transition state" once). In words, without energy
  levels: along the path the energy has a maximum, across the path a minimum. Hence the activated complex
  is not a molecule that can be put in a bottle.
- a **Common misconception** worded as the wrong idea: "Many students picture the activated complex as a
  short-lived intermediate, like the B of a sequence A → B → C." Reply: an intermediate (10.3's term) sits in
  a valley and lasts as long as its own reactions allow; the activated complex sits at the top of the pass,
  where nothing holds it, and it is crossed in about the time *h*/(*k*<sub>B</sub>*T*), a fraction of a
  picosecond at 298 K (script; present it as the time scale the Eyring prefactor sets, hedged, without
  vibrations). Optional; if the section runs long, cut this box to three sentences in the text.
- **The Eyring equation, as text with Math note 3 and a Quick example.** State it (`eq-ch11-cls-eyring`)
  as the result of transition-state theory, which treats the activated complex as if it were in
  equilibrium with the reactants and crosses the pass at a universal rate *k*<sub>B</sub>*T*/*h*; the
  analogy with *K* = exp(−Δ<sub>r</sub>*G*°/*RT*) of 8.1 in one sentence; Δ<sup>‡</sup>*G* = Δ<sup>‡</sup>*H* −
  *T*Δ<sup>‡</sup>*S* (citing 5.1) and the split (`eq-ch11-cls-eyringhs`) with Math note 3; then
  *E*<sub>a</sub> = Δ<sup>‡</sup>*H* + *RT* for a first-order reaction in solution, so an Arrhenius plot gives
  Δ<sup>‡</sup>*H* (one line with 10.4's definition). Limiting case: Δ<sup>‡</sup>*G* = 0 gives *k* =
  *k*<sub>B</sub>*T*/*h*, about 6 × 10¹² s⁻¹ at 298 K (script), the fastest a first-order step could go.
  Meaning of a negative Δ<sup>‡</sup>*S*: the pass is narrow, fewer arrangements at the top than in the
  reactants (4.1's *W*, hedged as an interpretation; for sucrose, water molecules may be organized around
  the reacting site: say "may" or leave it out).
- a **Quick example**: sucrose in water at 25 °C (298 K), uncatalyzed. From Δ<sup>‡</sup>*H* = 114.2 kJ mol⁻¹
  and Δ<sup>‡</sup>*S* = −57.5 J K⁻¹ mol⁻¹ (converted in the script from the stored kcal values, printed
  values only), Δ<sup>‡</sup>*G* and *k*, compared with the measured 5 × 10⁻¹¹ s⁻¹ (rounding clause, flag N7),
  and the half-life of about 440 years from the measured *k*. Three to five lines. 11.2 uses the same
  uncatalyzed *k* for the rate enhancement of acid and enzyme; do not compute any catalyzed value here.
- **Reactions in solution: the solvent cage and diffusion control, in words.** In a liquid, two solute
  molecules that have met are held together by the surrounding solvent molecules for many collisions
  (an encounter); a reaction with a high barrier makes many attempts per encounter, so its rate is set by
  the barrier as in a gas, while a reaction that succeeds at almost every encounter is limited by how fast
  the partners diffuse together: diffusion control. Give the ceiling for neutral molecules of similar
  size in water at 25 °C as one number from the script (about 7 × 10⁹ L mol⁻¹ s⁻¹) with the one pointer
  to Section~\ref{sec-ch12-liquids}, which derives it, and H⁺ + OH⁻ (10.3's constant, cite) as a reaction
  that runs at or above it. No cage lifetimes, no numbers of collisions per encounter (not in the
  registry), no explanation of why H⁺ + OH⁻ exceeds the ceiling (12.2's).

Box count: Worked example, Derivation, Common misconception (optional), Quick example, plus three Math
notes; no two of a type adjacent. If you drop the misconception, three boxes remain.

**History.** None needed, and no historical image. Names (Eyring, Evans, Polanyi, Arrhenius, Trautz,
Lewis) only with a checked `history` entry in the registry; the equation's name is enough.

Figures (two; a third only if it carries a message the others do not):

1. **Only the tail reacts** (`fig-ch11-cls-energy`): the distribution of collision energies (the
   flux-weighted *E* e<sup>−*E*/*RT*</sup> of the Derivation, normalized) at 298 K and at a higher stated
   temperature (for example 400 K, chosen), with *E*<sub>min</sub> of OH + CH<sub>4</sub> marked by a thin
   vertical line and the tail beyond it shaded for both; or the fraction exp(−*E*<sub>min</sub>/*RT*) against
   *T* on a log axis for the three reactions. Pick the one with one clear message: "a modest warming
   multiplies the energetic tail". Axes in quantity calculus (*E*/(kJ mol⁻¹)); computed, and the caption
   says "computed from the Maxwell–Boltzmann distribution". Brand colors with distinct dash patterns;
   labels on the plot.
2. **A pass between two valleys** (`fig-ch11-cls-surface`), two panels compared directly: (a) a contour
   map of the potential energy of a collinear atom transfer A + BC → AB + C against the two distances
   A–B and B–C, with the reactant valley, the product valley, the lowest path (dashed) and the saddle
   point marked "activated complex"; (b) the potential energy along that path, the reaction coordinate,
   with its maximum at the activated complex. **Computed from a model function chosen to show the shape
   (a LEPS-type or other smooth surface with stated, invented parameters in the script), not from any real
   molecule**, and the caption says so in its second sentence; no numbers on the energy axis (model
   units), no energy levels. Keep labels in plain words. This is a schematic in effect: it gets a human
   editor's review, and an unclear one is cut (`spec/figures_and_accessibility.md` §1); if the surface does
   not read clearly at column width, draw only panel (b) as a TikZ schematic and describe the surface in
   words. Its long description must let a screen-reader user follow the path from valley over the pass
   to valley.

Each figure with caption (finding first), alt text and long description through `\val` where numbers
appear, and CSV of the plotted data (for the model surface, the path profile only).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: *A*<sub>coll</sub> and *P* for OH + CH<sub>4</sub> from the stored
diameters and the JPL *A* (if not used in the text), with the mol L⁻¹ value; the fraction
exp(−*E*<sub>min</sub>/*RT*) for OH + CH<sub>4</sub> at 298 K and at a stated colder temperature of the upper
troposphere (chosen), and the factor between them (order of magnitude; do not compute lifetimes or
rate constants that 10.4 owns); how many *RT* of required energy cut the energetic fraction to one in a
million (Math skill: logarithms of the Boltzmann factor); the mean relative speed of a pair against
√2 *v*<sub>mean</sub> for identical molecules (the limiting case, with numbers for N<sub>2</sub> + N<sub>2</sub> and
F + H<sub>2</sub>); the Eyring rate constant and half-life of trehalose at 25 °C from its Δ<sup>‡</sup>*G*, and
Δ<sup>‡</sup>*S* from *T*Δ<sup>‡</sup>*S*; for fructose against sucrose, which factor of the split
(`eq-ch11-cls-eyringhs`) makes fructose faster, with numbers (ln of a product); *E*<sub>a</sub> from
Δ<sup>‡</sup>*H* for sucrose; the encounter ceiling compared with a measured second-order constant from
Chapter 10 to decide whether a reaction could be diffusion controlled (only with a constant whose units
and conditions fit, in solution). Challenges 1–3, for example: from *k* ∝ *T*<sup>1/2</sup> exp(−*E*<sub>min</sub>/*RT*)
show with 10.4's definition that *E*<sub>a</sub> = *E*<sub>min</sub> + *RT*/2, and find how much the steric
factor of OH + CH<sub>4</sub> changes when this is taken into account (Math skill); the half-life of sucrose at
body temperature, 37 °C (310 K), from Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* taken as constant (an
extrapolation; say so), against 25 °C; the Derivation's integral done for the full kinetic energy instead
of the line-of-centers energy, to show that the fraction of collisions with relative energy above
*E*<sub>min</sub> is (1 + *E*<sub>min</sub>/*RT*)exp(−*E*<sub>min</sub>/*RT*), larger than the line-of-centers
fraction, and why the reaction cares about the latter (only with a clean, checked derivation). Each with
a full worked solution whose numbers come from the compute script. Vary contexts (the atmosphere, food
chemistry, biology, the laboratory). Avoid Arrhenius plots and *E*<sub>a</sub> from two temperatures
(10.4), mechanisms and the steady state (10.5), catalysts and enzymes (11.2), and the examples the other
sections own (§2).
