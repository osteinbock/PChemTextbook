# Section packet: 11.2 How catalysts and enzymes lower the barrier

Chapter 11 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapters 0 and 10
are being written in parallel. You work only in your sandbox `sandboxes/s112/` (called SB below), a
copy of `book/` prepared by the orchestrator. Sections 11.1 and 11.3 are written at the same time in
`sandboxes/s111/` and `s113/`; the orchestrator merges them into `book/` afterward. In SB, Chapters
1–9 are real; Chapters 0 and 10 may be placeholders, and the other two Chapter 11 sections are
heading-only placeholders. Your prompt carries the common block `work/prompts/writer_common_v4.md`;
where this packet and the rule files differ, the rule files win. Part II belongs to semester 1, and
quantum mechanics stays out (outline header): barriers and adsorption are described in plain words, with
no energy levels, orbitals or electronic structure of surfaces.

## 1. Assignment

- **Section:** 11.2 *How catalysts and enzymes lower the barrier*, Chapter 11 *Collisions, catalysts
  and feedback*, the second of three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 350 words on what a catalyst does and does not change; 300 on the
  misconception; 450 on acid catalysis of sucrose hydrolysis; 400 on the Langmuir isotherm (the
  outline's "about half a page", with Math note 1) and 250 on ammonia synthesis; 750 on the
  Michaelis–Menten mechanism (text and Derivation); 400 on the Worked example (*k*<sub>cat</sub>/*K*<sub>M</sub>
  and the encounter ceiling); 450 on linearized plots and the nonlinear fit (Math note 2, figure); 650 on
  competitive inhibition with the In practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 11.2 | How catalysts and enzymes lower the barrier | 5 | A catalyst opens a lower-barrier path and leaves *K* unchanged (misconception: a catalyst shifts the equilibrium); homogeneous acid catalysis; heterogeneous catalysis in words: adsorption, the Langmuir isotherm in about half a page, ammonia synthesis; enzymes: the Michaelis–Menten mechanism through the steady state; *K*<sub>M</sub>, *k*<sub>cat</sub> and *k*<sub>cat</sub>/*K*<sub>M</sub> as the measure of efficiency, with its diffusion limit; linearized plots and why they distort errors; competitive inhibition and drug design | A saturating (hyperbolic) function and its two limits; fitting a nonlinear model to data (static code and a figure, a candidate for the interactives pass) |

  **Static code is not possible.** The book has no code environment (no listings package in the tagged
  build). So: show the fitting method in the text, as a Math note and a figure that compares the
  nonlinear fit with a linearized fit of the same data, with the fitted parameters from the script; write
  no code in the section. Name in your writer note where a runnable example would go (which paragraph,
  what it would let a student change: the data, the weighting, the starting guesses, the linearization)
  for the interactives pass.

  The title was renamed by the title check (it was "Catalysis and enzymes", close to Levine's "Enzyme
  Catalysis"). Avoid these subsection headings (Atkins 17F–19C, Engel & Reid 20, Levine, from memory, not
  from a checked contents page; the style checker checks): "Homogeneous catalysis", "Heterogeneous
  catalysis", "Enzymes", "Enzyme catalysis", "Enzyme kinetics", "The Michaelis–Menten mechanism" alone
  if a fuller heading reads as well, "The analysis of complex mechanisms", "Adsorption and desorption",
  "The Langmuir isotherm" alone, "Inhibition", "Competitive inhibition" alone. Standard names are
  acceptable under the title principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics
  are better ("A faster path to the same end point", "Molecules on a surface", "An enzyme that saturates",
  "When the drug and the substrate compete").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch11_opener.tex` is the
  orchestrator's, do not edit it): "the Haber–Bosch catalyst, the enzymes that digest food and the
  chemical clocks that keep circadian time all work by changing the path a reaction takes, not its end
  point." This section is the core of that sentence: a catalyst provides a pass lower than the
  uncatalyzed one (11.1's activated complex and Δ<sup>‡</sup>*G*), so both directions speed up by the same
  factor and *K* stays; an enzyme does it with a binding step that saturates, and a drug that competes for
  the binding site slows it.

## 2. Neighbors

**Who owns what in Chapter 11.** All three sections are written at the same time. In SB the other two
are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch11-collisions}` and `Section~\ref{sec-ch11-oscillations}`, never to their equations,
figures or boxes. Chapter 10 is being written in parallel as well; cite its sections only by label
(`sec-ch10-rates`, `sec-ch10-time`, `sec-ch10-sequence`, `sec-ch10-arrhenius`,
`sec-ch10-mechanisms`), never their equations, figures or `\val` keys. Chapter 12 is written in the
same wave (`sec-ch12-gases`, `sec-ch12-liquids`).

| Topic | Owner |
| --- | --- |
| Rate *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*, rate laws, orders, *k* and its units; isolation and *k*<sub>obs</sub> (pseudo-first-order conditions) | 10.1 |
| First, second and zero order; half-life ln 2/*k*; zero order of a saturated enzyme or catalyst surface, in words (you give it its mechanism) | 10.2 |
| *K* = *k*<sub>f</sub>/*k*<sub>r</sub> for an elementary reversible step; intermediate; rate-determining step | 10.3 |
| The Arrhenius equation, *E*<sub>a</sub>, *E*<sub>a</sub> and *A* from two temperatures; the energy profile in words; *E*<sub>a,f</sub> − *E*<sub>a,r</sub> and the reaction energy | 10.4 |
| Elementary reactions, mechanisms, pre-equilibrium, **the steady-state approximation and the conditions under which it holds** (it may point to you as its one forward pointer; you deliver it by deriving Michaelis–Menten with it) | 10.5 |
| Reactive collisions, the steric factor, the activated complex and the reaction coordinate, the Eyring equation with Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S*; the **uncatalyzed** hydrolysis of sucrose and other sugars (Wolfenden's Table 1; *k* = 5 × 10⁻¹¹ s⁻¹ at 25 °C and its half-life of about 440 years); the solvent cage and diffusion control in words, with the **encounter ceiling in water at 25 °C as a number** (about 7 × 10⁹ L mol⁻¹ s⁻¹, with a pointer to 12.2) | 11.1 |
| **A catalyst opens a lower-barrier path and leaves *K* unchanged (misconception, from the kinetic side); acid catalysis of sucrose hydrolysis (*v* = *k*[H⁺][sucrose], *k*<sub>obs</sub> at a stated pH, the rate enhancement over 11.1's uncatalyzed constant, the lowering of Δ<sup>‡</sup>*G*); adsorption and the Langmuir isotherm (CO<sub>2</sub> and N<sub>2</sub> on zeolite H–Y; Math note on the saturating function); ammonia synthesis over iron, in words; enzymes: the Michaelis–Menten mechanism through the steady state (Derivation), *K*<sub>M</sub>, *k*<sub>cat</sub>, *k*<sub>cat</sub>/*K*<sub>M</sub> and its ceiling (carbonic anhydrase II, invertase, Worked example); the rate enhancement and proficiency of invertase; linearized plots and why they distort errors, the nonlinear fit (Math note, figure); competitive inhibition (sulfamethoxazole and dihydropteroate synthase; resistance enzymes; In practice)** | **11.2** |
| Oscillating reactions; autocatalysis (a product that catalyzes its own formation; do not discuss autocatalysis here beyond one clause, if any) | 11.3 |
| The diffusion-controlled rate constant *k*<sub>d</sub> = 8*RT*/3*η* derived; H⁺ + OH⁻ and carbonic anhydrase compared with it (12.2 cites your *k*<sub>cat</sub>/*K*<sub>M</sub>) | 12.2 |

So in this section: cite 10.1 for *k*<sub>obs</sub> and units, 10.2 for zero order and half-lives, 10.3 for
*K* = *k*<sub>f</sub>/*k*<sub>r</sub>, 10.5 for the steady-state approximation, 11.1 for Δ<sup>‡</sup>*G* (Eyring),
the uncatalyzed sucrose constant and the encounter ceiling (one clause each; do not re-teach them).
Number the Langmuir isotherm (suggested `eq-ch11-cat-langmuir`), the Michaelis–Menten equation
(`eq-ch11-cat-mm`), *K*<sub>M</sub> in terms of the rate constants (`eq-ch11-cat-km`) and the rate with a
competitive inhibitor (`eq-ch11-cat-inhib`); 11.3 and 12.2 may cite them after the merge.

**Chapter 11's shared examples, so that no calculation is done twice.** Yours: acid-catalyzed sucrose
hydrolysis; invertase, trehalase and β-amylase (Wolfenden's Table 2); carbonic anhydrase II;
dihydropteroate synthase and sulfamethoxazole (and the resistance enzymes); the Langmuir parameters for
zeolite Y; ammonia synthesis as heterogeneous catalysis (in words). Others': the uncatalyzed sugar
hydrolyses, their Eyring parameters and the encounter ceiling (11.1: recompute the uncatalyzed
*k* and the ceiling in your own script from the same registry keys; do not recompute Δ<sup>‡</sup>*H* or
Δ<sup>‡</sup>*S* for the uncatalyzed reaction, which 11.1 prints); F + CH<sub>4</sub>, F + H<sub>2</sub>,
OH + CH<sub>4</sub> (11.1); the BZ reaction (11.3); H⁺ + OH⁻ (10.3; 12.2 compares it with *k*<sub>d</sub>).

**One set of rules for the whole chapter** (all three packets carry them):

- **Rate convention.** As in Chapter 10: *k* refers to *v* = (1/*ν*<sub>J</sub>) d[J]/d*t*; every *k* is
  printed with its reaction written out. For an enzyme, *v* is the rate of product formation per unit
  volume at the start of the reaction (an initial rate, 10.1's term), in mol L⁻¹ s⁻¹.
- **Units.** Concentrations in mol L⁻¹ (mmol L⁻¹ and µmol L⁻¹ where the data are given so); first-order
  *k* and *k*<sub>cat</sub> in s⁻¹; second-order constants and *k*<sub>cat</sub>/*K*<sub>M</sub> in L mol⁻¹ s⁻¹
  (convert the dihydropteroate synthase values, stored in s⁻¹ mmol⁻¹ L); pressures in bar; amounts
  adsorbed in mol kg⁻¹. Never "M" as a unit (the registry's "M", "mM" and "µM" mean mol L⁻¹, mmol L⁻¹,
  µmol L⁻¹).
- **Temperatures.** Write the temperature each value was measured at: sucrose acid catalysis at 30 °C
  (303 K), the uncatalyzed constant at 25 °C (298 K), dihydropteroate synthase at 37 °C (310 K), the Langmuir
  parameters evaluated at a temperature you state. The enzyme parameters of Wolfenden's Table 2 and of
  carbonic anhydrase II have **no stated temperature or pH** in the stored sources (flags N5 and the
  Table 2 conditions): do not supply one.
- **Measured against computed.** Rate constants, *K*<sub>M</sub>, *k*<sub>cat</sub>, *K*<sub>i</sub> and the Langmuir
  parameters are measured or fitted by their authors; curves, apparent constants, rate enhancements and
  barrier lowerings are computed, and the text and captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **8.2** (`sec-ch08-shifting`) already answers "a better catalyst gives more ammonia at equilibrium",
  in its subsection "Le Chatelier's principle and catalysts", **from the thermodynamic side**: a catalyst
  enters neither Δ<sub>r</sub>*G*° nor *Q*, it speeds the forward and reverse reactions by the same factor,
  and a catalyst that shifted *K* would let a piston turn heat from one reservoir into work, which the
  Kelvin statement forbids. Read that paragraph. Your misconception box must not repeat the ammonia yield
  or the perpetual-motion argument; it answers from the kinetic side (below) and cites 8.2 in one clause.
- **8.4** (`sec-ch08-compositions`) owns the industrial ammonia synthesis: its operating temperature and
  pressure over a catalyst, the conversion, and the Haber and Bosch history (`materials.haber_bosch`;
  registry `history` entries `haber-pressure-catalyst`, `bosch-basf-oppau-1913`). Cite 8.4 for the
  conditions in a clause; do not retell the history or recompute the equilibrium.
- **8.3** (`sec-ch08-solution`) owns pH; you write [H⁺] from a stated pH, citing 8.3 in a clause, and
  treat [H⁺] = 10<sup>−pH</sup> mol L⁻¹ as the dilute-solution approximation (one clause).
- **1.2** owns the kinetic model; the Langmuir isotherm needs nothing from it beyond "molecules strike the
  surface at a rate proportional to the pressure" (one clause, citing 1.2).

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) reviews
functions and their limits; you may cite it once; never its content.

**What Chapter 10 and Section 11.1 will establish** (written in parallel; cite only by section label):
10.1: *k*<sub>obs</sub> under pseudo-first-order conditions, initial rates. 10.2: zero order of a saturated
enzyme or surface, in words; the half-life. 10.3: *K* = *k*<sub>f</sub>/*k*<sub>r</sub>. 10.4: the energy
profile in words and the two-temperature form of the Arrhenius equation. 10.5: the steady-state
approximation (an intermediate whose concentration stays small and changes slowly; its rate of change is
set to zero) and the conditions under which it holds. 11.1: the activated complex, the Eyring equation
*k* = (*k*<sub>B</sub>*T*/*h*) exp(−Δ<sup>‡</sup>*G*/*RT*) for a first-order reaction, the uncatalyzed sucrose
constant at 25 °C, the encounter ceiling in water at 25 °C, diffusion control in words.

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
- 8.4 (`sec-ch08-compositions`): "Writing every amount in terms of the extent of reaction turns each
  equilibrium constant into an equation in the extents, and the root inside the allowed interval gives
  the equilibrium composition."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). **Prefer none.** 11.1 already points to 12.2 for the encounter ceiling; you cite 11.1's number,
which needs no pointer. Do not preview oscillations (11.3) or diffusion (Chapter 12).

**Later chapters** (no pointers): 11.3 autocatalysis; 12.2 compares carbonic anhydrase with *k*<sub>d</sub>;
Chapter 21 photochemistry; Chapter 25 transition-state theory. Surfaces beyond the Langmuir isotherm stay
out of version 1 (outline, Decision 6).

## 3. Prerequisites the reader brings

General chemistry: a catalyst is not consumed and lowers the activation energy; enzymes as biological
catalysts with an active site; the lock-and-key picture as a phrase; pH. Algebra: solving a linear
equation for one unknown; fractions and their limits (Chapter 0 is the refresher). Chapter 8: *K* and
Δ<sub>r</sub>*G*°, the catalyst paragraph of 8.2, the ammonia synthesis of 8.4, pH (8.3). Chapter 10
(parallel): rate laws, *k*<sub>obs</sub>, zero order, *K* = *k*<sub>f</sub>/*k*<sub>r</sub>, the energy profile, the
steady-state approximation. Section 11.1 (parallel): the activated complex, Δ<sup>‡</sup>*G* and the Eyring
equation, the encounter ceiling.

## 4. Notation (`spec/notation.md`)

**Listed:** ***v*** rate (§4), ***k***, ***K*<sub>M</sub>** Michaelis constant (§4), ***K***, ***Q*** (§3),
Δ<sub>r</sub>*G*° (§1), **Δ<sup>‡</sup>*G*** (§4), ***c*<sub>B</sub> or [B]** (§3), ***R***, ***T***, ***p***,
***k*<sub>B</sub>**, ***h***, ***E*<sub>a</sub>** (§4).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 11 writers use
the same forms where they overlap; the chapter reader collects one batch in the format of
`spec/notation.md` §9; the outline's Decision 7 names *k*<sub>cat</sub>, [E]<sub>0</sub> and [S]):

- **[E], [S], [ES], [P], [I], [EI]**, species labels upright (E enzyme, S substrate, ES the complex, P
  product, I inhibitor); **[E]<sub>0</sub>** the total enzyme concentration (subscript 0 as in Chapter 10's
  initial values; say once that here it is the total, constant during the run).
- ***k*<sub>1</sub>, *k*<sub>−1</sub>, *k*<sub>cat</sub>** (`k_1`, `k_{-1}`, `k_\mathrm{cat}`) for E + S ⇌ ES
  and ES → E + P (10.5 writes *k*<sub>−1</sub> for the reverse of step 1; keep that form).
- ***v*<sub>max</sub>** (`v_\mathrm{max}`) = *k*<sub>cat</sub>[E]<sub>0</sub>, if you need a name for the
  plateau; otherwise write *k*<sub>cat</sub>[E]<sub>0</sub> throughout.
- ***K*<sub>i</sub>** (`K_\mathrm{i}`), the dissociation constant of EI (the inhibition constant), in
  µmol L⁻¹ as stored; ***K*<sub>M,app</sub>** (`K_\mathrm{M,app}`) the apparent Michaelis constant with
  inhibitor.
- ***k*<sub>cat</sub>/*K*<sub>M</sub>**, the specificity constant (`\term`, with "catalytic efficiency" named
  once as the common alternative, `spec/style_guide.md` §6).
- ***k*<sub>obs</sub>** (10.1's form) for the pseudo-first-order constant of acid-catalyzed hydrolysis at a
  fixed pH; ***k*<sub>H</sub>** (`k_\mathrm{H^+}` or `k_\mathrm{H}`) for the second-order catalytic constant in
  *v* = *k*<sub>H</sub>[H⁺][sucrose]; ***k*<sub>non</sub>** (`k_\mathrm{non}`) for the uncatalyzed constant
  (Wolfenden's name; 11.1 writes it as *k* for sucrose in water: say once that it is the same constant).
- ***θ***, the fraction of surface sites occupied (fractional coverage); ***b*** (italic), the Langmuir
  constant in bar⁻¹ (the registry's name); ***n*<sub>sat</sub>**, the amount adsorbed at saturation per
  kilogram of adsorbent (mol kg⁻¹) if you print it; Δ<sub>ads</sub>*U* (`\Delta_\mathrm{ads}U`) only if you
  show the temperature dependence of *b* (the registry stores −Δ*U*<sub>b</sub> = +23.31 kJ mol⁻¹ for CO<sub>2</sub>
  on H–Y: adsorption releases energy, so Δ<sub>ads</sub>*U* is negative; mind the sign).

**Collisions:**

- ***θ* coverage against *θ* Celsius temperature** (notation.md §1, provisional): the section writes
  Celsius temperatures only as numbers with °C, never as *θ*; then *θ* means coverage only. Say so in
  your note.
- ***b* Langmuir against *b* van der Waals** (Chapter 1): different chapters; no van der Waals *b* here.
- ***K*<sub>M</sub>, *K*<sub>i</sub>, *K*:** never write a bare *K* for a Michaelis or inhibition constant;
  *K*<sub>M</sub> and *K*<sub>i</sub> are concentrations with units, *K* is dimensionless. ***K* against K the
  kelvin:** in alt text write "equilibrium constant" or "Michaelis constant" in words and spell "kelvin".
- ***v* rate only:** this section writes no speeds (molecules strike the surface: in words).
- **E the enzyme against *E*<sub>a</sub> and *E*:** E upright as a species label only inside brackets or
  equations; activation energy always *E*<sub>a</sub>; no bare italic *E*.
- **P the product against *P* the steric factor (11.1) and *p* pressure:** P upright inside brackets only;
  no steric factor in this section.
- **I the inhibitor:** upright, inside brackets; never italic *I* (no current or intensity here).
- **[E]<sub>0</sub> versus [S]<sub>0</sub>:** if you write the initial substrate concentration, [S]<sub>0</sub>; the
  approximation [S] ≈ [S]<sub>0</sub> when [S]<sub>0</sub> ≫ [E]<sub>0</sub> and only a small fraction has reacted
  (state it).
- **° only for standard states.**

**Terms** (`\term` once each): catalyst (if not already a general-chemistry word you can use plainly;
`\term` it once with its definition: a substance that speeds a reaction and is regenerated), homogeneous
catalysis, heterogeneous catalysis, adsorption, Langmuir isotherm, fractional coverage, enzyme, substrate,
active site, Michaelis–Menten mechanism (or equation), Michaelis constant, turnover number (with
*k*<sub>cat</sub>), specificity constant, Lineweaver–Burk plot (if you name it; "double-reciprocal plot"
once), competitive inhibition, inhibition constant. Do not `\term` activation energy (10.4), activated
complex, Gibbs energy of activation, diffusion control (11.1), steady-state approximation (10.5), initial
rate, rate law (10.1), zero-order reaction (10.2), equilibrium constant (8.1), autocatalysis (11.3).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 11 and 12 values are in the registry (merged 2026-11-13). Read **in full**
`work/ch11/registry_values.md` (the keys and the derivations the registry agent checked) and its numbers
check `work/ch11/flags_registry.json` (0 errors, 6 should-fix, 5 suggestions; every finding concerns every
section; decide in your script how to handle any that touch you, and say so in your note). For
orientation: N1 the Oregonator *k*<sub>4</sub> units; N3 water's self-diffusion at 37 °C; N4 the 1972 and 1974
FKN constants; N6 the GFP radius's temperature; N7–N11 suggestions. **Yours: N2** (carbonic anhydrase II:
*k*<sub>cat</sub>/*K*<sub>M</sub> = 1.5 × 10⁸ L mol⁻¹ s⁻¹ is **about 50 times below** the encounter ceiling of
7.4 × 10⁹ L mol⁻¹ s⁻¹, between one and two orders of magnitude; never write "within an order of magnitude"
or "at the diffusion limit"; the registry's `derive` string still says "within an order of magnitude":
do not copy it) and **N5** (the CA II *k*<sub>cat</sub> and *K*<sub>M</sub> are quoted third-hand, from a review via
an open 2019 paper; the measurement's pH and temperature are not known; the "25 °C" in the entry's
conditions belongs to the authors' own assays, not to these values: print no temperature or pH for them).
Optional: if you can read an open primary measurement for human CA II (the check suggests Khalifah, J.
Biol. Chem. 246, 2561 (1971), open at JBC), add its *k*<sub>cat</sub>, *K*<sub>M</sub>, pH and temperature to SB's
registry with full source and use them instead; say which in your note.

Your keys:

- **Acid catalysis:** `kinetics.sucrose_hydrolysis.k_acid_30C_vyas` (*k*<sub>H</sub> = 4.0 × 10⁻⁴ L mol⁻¹ s⁻¹ at
  30 °C, *v* = *k*<sub>H</sub>[H⁺][sucrose]; calculated by its authors from a 1994 data set, not a new
  measurement: "measured" is still fair for an evaluated value, but do not call it a direct measurement),
  `kinetics.sucrose_hydrolysis.Ea_acid_vyas` (99 ± 2.0 kJ mol⁻¹). Registry derive: *k*<sub>obs</sub> =
  4.0 × 10⁻⁵ s⁻¹ at pH 1 (*t*<sub>1/2</sub> = 4.81 h); at pH 7, 4.0 × 10⁻¹¹ s⁻¹, close to the uncatalyzed
  5 × 10⁻¹¹ s⁻¹ at 25 °C. **Temperatures differ** (30 °C against 25 °C): bring the acid constant to 25 °C
  with the stored *E*<sub>a</sub> and 10.4's two-temperature form (a factor of about 0.52, script) before you
  divide by the uncatalyzed constant (rate enhancement about 4 × 10⁵ at pH 1, script), or state both
  temperatures and say the comparison is approximate. Then the lowering of Δ<sup>‡</sup>*G*, *RT* ln of the
  ratio at 298 K (about 32 kJ mol⁻¹, script), using 11.1's Eyring equation: the ratio of two first-order
  constants at one temperature depends only on the difference of the two Δ<sup>‡</sup>*G* (one line).
- **Uncatalyzed constant:** `kinetics.sucrose_hydrolysis.uncatalyzed_wolfenden` (sucrose row, *k* =
  5 × 10⁻¹¹ s⁻¹ at 25 °C, pH 8.1), recomputed in your script; cite 11.1 for it.
- **Enzymes of sugar hydrolysis:** `kinetics.glycoside_hydrolases.wolfenden_2008_table2` (invertase:
  *k*<sub>cat</sub> = 1.0 × 10⁴ s⁻¹, *K*<sub>M</sub> = 2.5 × 10⁻² mol L⁻¹, printed *k*<sub>cat</sub>/*K*<sub>M</sub> =
  4.2 × 10⁵ L mol⁻¹ s⁻¹, *k*<sub>non</sub> = 5 × 10⁻¹¹ s⁻¹, proficiency 8 × 10¹⁵ L mol⁻¹; trehalase and
  β-amylase rows too; the table is headed pH 8.1, and the enzyme parameters' temperatures are not given).
  Registry derive: *k*<sub>cat</sub>/*K*<sub>M</sub> from the printed *k*<sub>cat</sub> and *K*<sub>M</sub> is 4.0 × 10⁵,
  not the printed 4.2 × 10⁵ (source rounding): **print the value computed from the inputs you print**,
  and say nothing of the 4.2 in the text (note it in your writer note); rate enhancement
  *k*<sub>cat</sub>/*k*<sub>non</sub> = 2.0 × 10¹⁴ (invertase; the lowering of Δ<sup>‡</sup>*G*, *RT* ln 2.0 × 10¹⁴, about
  82 kJ mol⁻¹ at 298 K, "taking both constants as valid near room temperature", hedged because the
  enzyme's temperature is not stated); proficiency (*k*<sub>cat</sub>/*K*<sub>M</sub>)/*k*<sub>non</sub> = 8.0 × 10¹⁵ L mol⁻¹.
  Invertase splits sucrose, the reaction of 11.1's uncatalyzed constant, so the two compare directly.
- **Carbonic anhydrase II:** `kinetics.carbonic_anhydrase_II.kcat_angeli` (1.4 × 10⁶ s⁻¹) and `K_M_angeli`
  (9.3 mmol L⁻¹), CO<sub>2</sub> + H<sub>2</sub>O → HCO<sub>3</sub>⁻ + H⁺, human enzyme (flags N2, N5 above). Registry
  derive: *k*<sub>cat</sub>/*K*<sub>M</sub> = 1.5 × 10⁸ L mol⁻¹ s⁻¹.
- **Encounter ceiling** (11.1's number; recompute): `species.H2O.viscosity_298K_1bar` with 8*RT*/(3*η*) =
  7.43 × 10⁹ L mol⁻¹ s⁻¹ at 298.15 K. Do not display the formula (12.2 derives it); print the number as
  11.1 does and cite 11.1. Say in a clause that real encounter rates also depend on the size and charge of
  the partners, so the ceiling is a guide, not a sharp line.
- **Competitive inhibition:** `kinetics.dihydropteroate_synthase.venkatesan_2023_table1` (six rows,
  37 °C, pH 7.5; *E. coli* DHPS: *K*<sub>M</sub>(pABA) = 7.82 µmol L⁻¹, *k*<sub>cat</sub> = 0.38 s⁻¹, *K*<sub>i</sub>(SMX)
  = 5.15 µmol L⁻¹; the resistance enzymes Sul1–Sul3 with *K*<sub>i</sub> of 374–735 µmol L⁻¹ and nearly the same
  *K*<sub>M</sub> and *k*<sub>cat</sub> for pABA; two mutants, Sul1 F178G and Sul3 F177G, with *K*<sub>i</sub> back near
  3–4 µmol L⁻¹; each with standard deviations; SMX is also a substrate, `K_M_SMX`, `kcat_SMX`). Registry
  derive: *K*<sub>M,app</sub> = 83.7 µmol L⁻¹ at 50 µmol L⁻¹ SMX; Sul1/Ec *K*<sub>i</sub> ratio = 143;
  *k*<sub>cat</sub>/*K*<sub>M</sub>(Ec, pABA) = 48.6 s⁻¹ mmol⁻¹ L (= 4.86 × 10⁴ L mol⁻¹ s⁻¹). **Precision:**
  sulfamethoxazole competes with pABA for the same site and is itself turned over slowly (the stored
  `kcat_SMX`): write "competes with pABA for the active site", which is true, and do not say that it
  "blocks the enzyme permanently" or "binds irreversibly". A clinical concentration of SMX is not stored:
  50 µmol L⁻¹ is the registry's illustrative choice, so state any inhibitor concentration you use as
  chosen for illustration. What the mutants show (a single phenylalanine is what lets Sul enzymes tell
  the drug from the substrate) is the authors' interpretation: hedge it ("the data suggest").
- **Langmuir:** `kinetics.langmuir_zeolite_Y.ssl_parameters_azzan` (nine rows: *n*<sub>sat</sub>, *b*<sub>0</sub>
  stored × 10⁻⁷ bar⁻¹, −Δ*U*<sub>b</sub>; CO<sub>2</sub>/H–Y: 5.86 mol kg⁻¹, 370.44 × 10⁻⁷ bar⁻¹, 23.31 kJ mol⁻¹), with
  *b* = *b*<sub>0</sub> exp(−Δ*U*<sub>b</sub>/*RT*), i.e. *b*<sub>0</sub> exp(+23 310 J mol⁻¹/*RT*) for CO<sub>2</sub>. Registry
  derive at 298.15 K: *b* = 0.449 bar⁻¹ (CO<sub>2</sub>), *θ* = 0.310 at 1 bar, 1.82 mol kg⁻¹, half coverage at
  2.23 bar; N<sub>2</sub>: *b* = 1.88 × 10⁻³ bar⁻¹ (linear in *p* at 1 bar). The authors report that this
  single-site model fits CO<sub>2</sub> on H–Y and N<sub>2</sub> and H<sub>2</sub> on all three zeolites well, CO<sub>2</sub> on
  Na–Y poorly near saturation: use only the well-fitted rows, and say "fitted" for the parameters. The
  zeolite here adsorbs; it is not catalyzing anything in these data. Write the Langmuir isotherm as the
  model of adsorption that heterogeneous catalysis builds on, and the CO<sub>2</sub>/N<sub>2</sub> contrast as a
  number (the ratio of the two *b*, about 240, script), without claiming an application the registry does
  not hold.
- **Ammonia synthesis:** `materials.haber_bosch` (operating conditions over iron; 8.4's), and
  `species.NH3.janaf_gibbs_table` only if you need *K* at the operating temperature (8.2 and 8.4 print it;
  recompute, do not read their keys). No activation energy over iron or turnover data are stored: keep the
  catalysis in words (N<sub>2</sub> and H<sub>2</sub> adsorb on iron, the triple bond is broken on the surface,
  NH<sub>3</sub> leaves; the surface offers a path whose highest pass is far lower than that of breaking N≡N
  in the gas), hedged where it describes a mechanism.

**Missing.** No Michaelis–Menten data set of initial rates at several [S] (see below); no catalytic
converter data (so no In practice box on converters); no activation energy over iron; no acid-catalysis
constant for another substrate; no turnover numbers of surface catalysts. The registry note points to an
open historical data set: Johnson and Goody's translation of Michaelis and Menten's 1913 paper
(Biochemistry 50, 8264 (2011), free in PMC) reproduces their invertase–sucrose table (sucrose
20.8–333 mmol L⁻¹) and their constant of 16.7 mmol L⁻¹. A value you need that is not there is proposed in
your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s112-…}`
from `compute/ch11/ch11_02.py`. Values earlier chapters printed are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

1. **A saturating (hyperbolic) function and its two limits**, at the Langmuir isotherm, its first use
   in the chapter: *θ* = *bp*/(1 + *bp*) is close to *bp* while *bp* ≪ 1 (the denominator is nearly 1),
   approaches 1 when *bp* ≫ 1 (the 1 in the denominator no longer matters), and equals ½ at *p* = 1/*b*.
   One to four sentences; the Michaelis–Menten equation later has the same shape with [S] for *p* and
   1/*K*<sub>M</sub> for *b*: say so in one clause there, and do not explain the limits a second time
   (`spec/voice_textbook.md` §6.5). The limits deliver 10.2's statement that a saturated surface or enzyme
   reacts at zero order (cite in a clause).
2. **Fitting a nonlinear model to data**, where *K*<sub>M</sub> and *k*<sub>cat</sub> are read from initial rates.
   The best values are those that make the sum of the squared differences between measured and computed
   rates as small as possible; for the Michaelis–Menten equation no formula gives them, so a computer
   adjusts the two parameters step by step from a starting guess until the sum stops falling. A
   linearized plot turns the equation into a straight line, but it also transforms the scatter: taking
   1/*v* stretches the small, least certain rates at low [S] into the points that decide the slope. One to
   four sentences; the figure shows the consequence with numbers from the script.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch08_02.tex` (read the subsection "Le Chatelier's principle and catalysts" in full, so that you
do not repeat it), `book/src/ch08_04.tex` (a numerical method explained in prose with a Math note and a
table, no code; the ammonia synthesis you cite), `book/src/ch05_04.tex` (an In practice box),
`book/src/ch04_03.tex` (a Derivation box), `book/src/ch07_03.tex` (a biological application with numbers),
their practice and solution files, and `book/compute/ch08/ch08_04.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9. Do not borrow the
voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch11_02.tex` | replace the placeholder; starts `\section{How catalysts and enzymes lower the barrier}\label{sec-ch11-catalysis}` (numbers as 11.2) |
| `SB/src/ch11_02_practice.tex` | `\practicegroup{sec-ch11-catalysis}`, then `\practiceitem{prc-ch11-cat-…}{…}` and `\challengeitem{chl-ch11-cat-…}{…}` |
| `SB/src/ch11_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch11/ch11_02.py` | every number; writes `SB/compute/out/ch11_02.tex`, figures, CSV; the nonlinear and linearized fits are computed here (scipy's `curve_fit` or a few lines of Gauss–Newton if scipy is not available in SB's Python; say which in your note) |
| `SB/figures/` | figures named `ch11_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch11/11-02/draft/writer_note.md` | your note, including where a runnable fitting example would go |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P11.n and C11.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `cat-`: `eq-ch11-cat-…`, `fig-ch11-cat-…`,
`tab-ch11-cat-…`, `ex-ch11-cat-…`, `der-ch11-cat-…`, `prc-ch11-cat-…`, `chl-ch11-cat-…`. `\val` keys start
with `s112-`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do
not edit the chapter file `SB/src/ch11.tex`, the placeholders for 11.1 and 11.3, the opener, Chapters
0–10, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`,
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s112/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch11\.S2|Ch11|Ch11\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a
server you did not start. Run `python -I tools/column_gaps.py sandboxes/s112/book_print.pdf --pages a-b`
from ROOT with your section's printed pages and fix any column that ends more than 10 percent of the text
height short because of your content. Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s112/src/ch11_02.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph
opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wide displays: the Michaelis–Menten equation with its *K*<sub>M</sub>, the Derivation's
mass balance and steady-state lines, the inhibited rate and any line with numbers and units in it; set them
as `align` lines and check the 320 px reflow. Any table (for example the enzymes of Wolfenden's Table 2:
enzyme, *k*<sub>cat</sub>/s⁻¹, *K*<sub>M</sub>/(mol L⁻¹), *k*<sub>cat</sub>/*K*<sub>M</sub>, *k*<sub>non</sub>) needs a marked header
row, at most five or six columns and quantity-calculus headings; one source per table (do not add CA II to
Wolfenden's rows); check that numeric cells right-align in HTML. Check that MathML reads [E]<sub>0</sub>,
*k*<sub>cat</sub>/*K*<sub>M</sub>, *k*<sub>−1</sub> and ⇌ (write `\rightleftharpoons`) sensibly, and that "pABA" and
"SMX" are spelled out at first use (*para*-aminobenzoic acid, sulfamethoxazole) in text and alt text. Wait
for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **What a catalyst changes, as text.** Lead with a concrete case and a number: sucrose in water at
  25 °C has a half-life of about 440 years (11.1's constant, cite), yet in a solution at pH 1 it is half
  gone in a few hours (script, at 30 °C or brought to 25 °C, say which), and the enzyme invertase splits it
  faster still. Then the principle: a catalyst takes part in the reaction and is regenerated, so it opens
  a different path whose highest pass (11.1's activated complex) lies lower; the end points, reactants and
  products, are the same, so Δ<sub>r</sub>*G*° and *K* are unchanged.
- a **Common misconception** worded as the wrong idea: "Many students expect a good catalyst to push a
  reaction further toward products." 8.2 answered it with thermodynamics (cite in one clause, do not
  repeat). Answer here with kinetics: the catalyzed path lowers the pass by the same amount seen from
  either side, so by the Eyring equation (11.1, cite) the forward and reverse rate constants of a step grow
  by the same factor exp(δ/*RT*), where δ is the lowering of Δ<sup>‡</sup>*G* (write it in words, or propose a
  symbol), and *K* = *k*<sub>f</sub>/*k*<sub>r</sub> (10.3, cite) is unchanged; the equilibrium is reached sooner,
  not moved. One number: the factor for the acid catalysis of sucrose at pH 1 (script). Notice that sucrose
  hydrolysis lies so far toward products that the reverse rate is not measurable; say the argument holds
  for every step, and do not claim a measured reverse rate.
- **Homogeneous acid catalysis, as text.** The rate law *v* = *k*<sub>H</sub>[H⁺][sucrose]: the acid appears
  in the rate law but not in the overall equation; at fixed pH, *k*<sub>obs</sub> = *k*<sub>H</sub>[H⁺] (10.1's
  pseudo-first order, cite), so the half-life grows tenfold with each unit of pH (script for pH 1, and the
  pH-7 value close to the uncatalyzed one: at neutral pH the acid path and the spontaneous path contribute
  comparably). The rate enhancement at pH 1 and the lowering of Δ<sup>‡</sup>*G* (about 32 kJ mol⁻¹, script,
  with the temperature correction made explicit). In words, hedged: the proton attaches to the oxygen that
  links the two sugar rings, which makes that bond easier to break. Optional Figure 1 (below).
- **Molecules on a surface: adsorption and the Langmuir isotherm, as text with Math note 1 and Figure 2**
  (about half a page). Assumptions first: identical sites, one molecule per site, no interaction between
  occupied sites. Adsorption at a rate proportional to *p* and to the empty fraction, desorption at a rate
  proportional to the occupied fraction; equal at equilibrium, so *θ* = *bp*/(1 + *bp*)
  (`eq-ch11-cat-langmuir`); Math note 1 for the limits. Numbers: CO<sub>2</sub> on zeolite H–Y at 298.15 K
  covers about 31 percent of the sites at 1 bar and half of them at about 2.2 bar, while N<sub>2</sub> on the
  same zeolite stays in the linear regime (ratio of the *b* values, script). Then the link to catalysis: a
  reaction of an adsorbed molecule runs at a rate proportional to *θ*, first order in the gas at low
  pressure and zero order when the surface is full (10.2, cite).
- **Ammonia synthesis over iron, in words.** The catalyst does not change the equilibrium of 8.2 and 8.4
  (cite both) but lets the converter reach it at a temperature where *K* still allows a useful yield;
  N<sub>2</sub> and H<sub>2</sub> adsorb, the triple bond breaks on the iron, NH<sub>3</sub> forms and leaves. Hedge
  mechanism statements; no numbers beyond 8.4's conditions (cite, do not reprint), because none are stored.
- **The Michaelis–Menten mechanism, as text with a Derivation.** E + S ⇌ ES (*k*<sub>1</sub>, *k*<sub>−1</sub>),
  ES → E + P (*k*<sub>cat</sub>). The result first in words: an enzyme behaves like a surface with one site, so
  the rate saturates; then the equation (`eq-ch11-cat-mm`) with *K*<sub>M</sub> = (*k*<sub>−1</sub> +
  *k*<sub>cat</sub>)/*k*<sub>1</sub> (`eq-ch11-cat-km`); the same shape as the Langmuir isotherm (one clause, no
  second explanation of the limits). Limits with meaning: at [S] ≪ *K*<sub>M</sub> the rate is
  (*k*<sub>cat</sub>/*K*<sub>M</sub>)[E]<sub>0</sub>[S], second order, and *k*<sub>cat</sub>/*K*<sub>M</sub> measures how
  well the enzyme catches substrate; at [S] ≫ *K*<sub>M</sub> it is *k*<sub>cat</sub>[E]<sub>0</sub>, zero order in S,
  and *k*<sub>cat</sub> is the turnover number. *K*<sub>M</sub> is the substrate concentration of half-maximal
  rate; it equals the dissociation constant of ES only when *k*<sub>cat</sub> ≪ *k*<sub>−1</sub> (say so; a
  frequent error is to call *K*<sub>M</sub> a binding constant without that condition).
- a **Derivation** (`der-ch11-cat-mm`, "Rate of an enzyme that saturates"; may be skipped on a first
  reading). Assumptions first: [S]<sub>0</sub> ≫ [E]<sub>0</sub>, so free substrate barely changes in the early
  run and [S] ≈ [S]<sub>0</sub>; initial rates, so the reverse of the product step is negligible; the
  steady-state approximation for ES after a brief start (10.5, cite; it holds because [ES] ≤ [E]<sub>0</sub> is
  small compared with [S]). Steps: d[ES]/d*t* = *k*<sub>1</sub>[E][S] − (*k*<sub>−1</sub> + *k*<sub>cat</sub>)[ES] = 0;
  the mass balance [E] = [E]<sub>0</sub> − [ES]; solve the linear equation for [ES] (name the step);
  *v* = *k*<sub>cat</sub>[ES]; divide numerator and denominator by *k*<sub>1</sub>. Units check at the end.
- a **Worked example** (`ex-ch11-cat-ca`): "How close does carbonic anhydrase come to the encounter
  limit?" From the stored *k*<sub>cat</sub> and *K*<sub>M</sub> of human carbonic anhydrase II: the rate per
  enzyme molecule at a stated CO<sub>2</sub> concentration (chosen, said to be illustrative), the specificity
  constant, and its ratio to 11.1's encounter ceiling (about 50, flag N2). Method, Answer. What the student
  would ask: could any enzyme beat the ceiling? (No: *k*<sub>cat</sub>/*K*<sub>M</sub> = *k*<sub>1</sub>*k*<sub>cat</sub>/(*k*<sub>−1</sub>
  + *k*<sub>cat</sub>) is at most *k*<sub>1</sub>, the rate constant of binding, which cannot exceed the rate of
  encounter; a clause on size and charge, flagged as approximate.) Your turn: invertase's specificity
  constant from its *k*<sub>cat</sub> and *K*<sub>M</sub>, and how far below the ceiling it lies (answer in
  brackets). Do not print a temperature or pH for the CA II values.
- **Reading *K*<sub>M</sub> and *k*<sub>cat</sub> from data, as text with Math note 2 and Figure 3.** Initial rates
  at several substrate concentrations; the nonlinear fit (Math note 2); the double-reciprocal plot
  1/*v* = (*K*<sub>M</sub>/*k*<sub>cat</sub>[E]<sub>0</sub>)(1/[S]) + 1/(*k*<sub>cat</sub>[E]<sub>0</sub>) (unnumbered or numbered if
  a Practice item cites it); why it distorts the errors, shown by the fitted values of the two methods on
  the same data (script). **The data set:** preferably real data, either Michaelis and Menten's 1913
  invertase–sucrose rates from the open translation named in §5 (add them to SB's registry with full source
  and the conditions; their own constant of 16.7 mmol L⁻¹ is a historical fit, so if you show it, say that
  modern fits of the same numbers differ, only if your script shows it), or another open data set you can
  source. If no real set can be added, simulate one from the stored DHPS or invertase constants with a
  stated, constant relative scatter and a fixed random seed, label it "simulated" in the caption and the
  text, and flag that choice in your writer note for the editor-in-chief; never present simulated points
  as measured. If you tell Michaelis and Menten's history at all, one sentence, each fact in a `history`
  registry entry with a checked source (the translation's introduction is open); no image.
- **Competitive inhibition, as text, then the In practice box.** E + I ⇌ EI with *K*<sub>i</sub>; the inhibitor
  and substrate compete for the same site, so the rate is the Michaelis–Menten form with *K*<sub>M</sub>
  multiplied by (1 + [I]/*K*<sub>i</sub>) (`eq-ch11-cat-inhib`; state the result, the steady-state
  derivation with one more balance term is a Challenge), and *k*<sub>cat</sub>[E]<sub>0</sub> unchanged: enough
  substrate still outcompetes the inhibitor. Number: *E. coli* DHPS at a chosen 50 µmol L⁻¹
  sulfamethoxazole has *K*<sub>M,app</sub> about 84 µmol L⁻¹ against 7.8 without (script).
- an **In practice** box (`\begin{practice}{…}`, for example "Sulfa drugs and the enzymes that ignore
  them"): drug design by competitive inhibition. Sulfamethoxazole resembles pABA, the substrate that
  bacterial DHPS uses to build folate (one clause; say "on the way to folate" without claims about human
  metabolism unless you add a source); with the drug present the bacterial enzyme slows (a number from
  `eq-ch11-cat-inhib` at a chosen pABA concentration); the resistance enzymes Sul1–Sul3 bind pABA as well as
  DHPS does (*K*<sub>M</sub>, *k*<sub>cat</sub> nearly equal) but bind the drug roughly 70 to 140 times more weakly
  (the *K*<sub>i</sub> ratios of Sul3 and Sul1, script; do not write "over a hundred" for all three), so the same drug concentration barely slows them (a number). One sentence
  on the mutants, hedged. Figure 4 can carry it.

Box count: Common misconception, Derivation, Worked example, In practice, plus two Math notes; no two of
a type adjacent.

**History.** None needed. No historical image (Michaelis and Menten's history is told in at most one
sentence, if at all, and needs no picture; the editor-in-chief's rule is "never a bare portrait").

Figures (three, a fourth only if it carries a message the others do not):

1. *(optional)* **A lower pass to the same valley** (`fig-ch11-cat-profile`): Gibbs energy against the
   reaction coordinate for the uncatalyzed and the acid-catalyzed (pH 1) hydrolysis of sucrose at 25 °C,
   the two passes drawn to scale from the Δ<sup>‡</sup>*G* values the script computes with the Eyring equation
   (11.1, cite), the reactant level shared. No Δ<sub>r</sub>*G*° of sucrose hydrolysis is stored, so the product
   level is drawn below the reactants without scale, and the caption says so. TikZ schematic; it gets a
   human editor's review, and an unclear one is cut. Drop it first if the section runs long.
2. **A surface that fills up** (`fig-ch11-cat-langmuir`): fractional coverage *θ* against *p*/bar, 0 to
   about 10 bar, for CO<sub>2</sub> and N<sub>2</sub> on zeolite H–Y at 298.15 K, computed from the fitted Langmuir
   parameters; the half-coverage pressure of CO<sub>2</sub> marked; the initial slope *b* of CO<sub>2</sub> as a thin
   dashed line. Message: CO<sub>2</sub> saturates toward one, N<sub>2</sub> stays on its straight initial line. Brand
   colors with distinct dash patterns; labels on the plot.
3. **The same data, two fits** (`fig-ch11-cat-fit`), two panels compared directly: (a) initial rate
   against [S] with the data points (and error bars if the data have them or if simulated with a stated
   scatter), the nonlinear fit and the curve from the linearized fit; (b) the double-reciprocal plot of the
   same data, error bars transformed, with the straight line of the linearized fit. Message: the
   low-concentration points, the least certain, dominate the straight-line fit, and its *K*<sub>M</sub> and
   *k*<sub>cat</sub> differ from the nonlinear ones (numbers in the caption from the script). "Measured" or
   "simulated" in the caption, as the case is.
4. *(optional, for the In practice box)* **A drug that resistance enzymes ignore** (`fig-ch11-cat-inhib`):
   rate per enzyme against [pABA] (µmol L⁻¹) at 37 °C for *E. coli* DHPS without and with a chosen
   sulfamethoxazole concentration, and Sul1 with the same concentration, computed from the stored
   constants. Message: the drug shifts the bacterial enzyme's curve far to the right and leaves the
   resistance enzyme's nearly where it was.

Each figure with caption (finding first; "computed from the fitted parameters" or "measured"), alt text
and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the half-life of sucrose at 30 °C in a solution of pH 2, and the
pH at which the acid path and the spontaneous path contribute equally (with the temperature caveat); the
coverage of N<sub>2</sub> and of H<sub>2</sub> on H–Y at 1 bar and 298.15 K and the pressure at which CO<sub>2</sub> covers 90
percent of the sites (Math skill: the limits of a saturating function); the fraction of its maximum rate
at which invertase works at a stated sucrose concentration (chosen), and the concentration needed for 90
percent; the lowering of Δ<sup>‡</sup>*G* by trehalase from its *k*<sub>cat</sub> and the trehalose *k*<sub>non</sub>
(hedged as for invertase); *K*<sub>M</sub> and *k*<sub>cat</sub>[E]<sub>0</sub> read from the slope and intercept of a given
double-reciprocal line (Math skill; numbers from the script); *K*<sub>M,app</sub> of Sul1 and of Sul1 F178G at
the chosen sulfamethoxazole concentration, and what the two numbers say about the resistance mechanism.
Challenges 1–3, for example: derive `eq-ch11-cat-inhib` with the steady state for ES and the equilibrium
E + I ⇌ EI, and show that *k*<sub>cat</sub>[E]<sub>0</sub> is unchanged; dissociative adsorption of H<sub>2</sub> on a metal
(H<sub>2</sub> + 2 sites ⇌ 2 H(ads)) gives *θ* = (*bp*)<sup>1/2</sup>/(1 + (*bp*)<sup>1/2</sup>), with its two limits and
how a plot would tell it from the simple isotherm (no stored *b* needed; state that values are
illustrative); show that *k*<sub>cat</sub>/*K*<sub>M</sub> ≤ *k*<sub>1</sub> and that the ratio approaches *k*<sub>1</sub> when
*k*<sub>cat</sub> ≫ *k*<sub>−1</sub>, then estimate how fast carbonic anhydrase must bind CO<sub>2</sub> at the least,
compared with the encounter ceiling. Each with a full worked solution whose numbers come from the compute
script. Vary contexts (food chemistry, medicine, the environment, industry). Avoid temperature dependence
beyond the one correction (10.4), the steady state as a topic (10.5), the Eyring derivation and
collision theory (11.1), autocatalysis (11.3), diffusion (Chapter 12), and the examples the other
sections own (§2).
