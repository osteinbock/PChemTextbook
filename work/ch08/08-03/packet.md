# Section packet: 8.3 Equilibria in solution and in biochemistry

Chapter 8 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–6 are merged and edited and Chapter 7 is with its editors; you work
only in your sandbox `sandboxes/s83/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 8.1, 8.2 and 8.4 are written at the same time in `sandboxes/s81/`, `s82/`
and `s84/`; the orchestrator merges all four into `book/` afterward. In SB, Chapters 1–6 are real;
Chapter 7 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 8.3 *Equilibria in solution and in biochemistry*, Chapter 8 *Chemical equilibrium*,
  the third of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 900 words on acids and bases (*K*<sub>a</sub> from Δ<sub>r</sub>*G*°, the Math note,
  p*K*<sub>a</sub>, pH with activities, *K*<sub>w</sub>, the weak-acid estimate, buffers and the figure),
  400 on the In practice box (blood), 800 on solubility products with activity coefficients (the
  Worked example, the salt effect and the common-ion effect), 1,100 on coupled reactions and the
  biochemical standard state (ATP hydrolysis, the transformed standard value, the Gibbs energy at
  cellular concentrations, the misconception).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 8.3 | Equilibria in solution and in biochemistry | 4 | Acids and bases from Δ<sub>r</sub>*G*°; solubility products with activity coefficients; coupled reactions; the biochemical standard state (ATP hydrolysis) | Base-10 and natural logarithms |

  The outline's "Decisions" item 6 kept the biochemical standard state for students headed toward
  biochemistry and medicine, at a cost of about one page; spend that page on it.
- **Chapter idea** (the opener stub `SB/src/ch08_opener.tex`, written by the orchestrator; do not
  edit it): "The yield of ammonia that feeds half the world, the pH of blood and the energy budget of
  a cell are all set by equilibrium constants computed from tables." This section delivers the second
  and third of those promises: the pH of blood from one acid–base equilibrium and the breathing that
  sets it, and the energy budget of a cell from the Gibbs energy of ATP hydrolysis at the
  concentrations a cell actually holds.

## 2. Neighbors

**Who owns what in Chapter 8.** All four sections are written at the same time. In SB, Sections
8.1, 8.2 and 8.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch08-constant}`, `Section~\ref{sec-ch08-shifting}` and
`Section~\ref{sec-ch08-compositions}`, never to their equations, figures or boxes. (Earlier
placeholders in `book/` carried the labels `sec-ch08-response` and `sec-ch08-composition`. If your
SB still shows them, the reference prints as ?? in your build; say so in your note and do not edit
the placeholders.)

| Topic | Owner |
| --- | --- |
| Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*); activities in *K* (solute *γ*<sub>B</sub>*b*<sub>B</sub>/*b*°, solvent ≈ 1, pure solids 1); *K* of reversed and combined equations | 8.1 |
| Composition, pressure and Le Chatelier through *Q* and *K*; catalysts; the van 't Hoff equation | 8.2 |
| **Acid and base constants *K*<sub>a</sub>, *K*<sub>b</sub> from Δ<sub>r</sub>*G*°; *K*<sub>w</sub>; p*K*<sub>a</sub> and pH defined through activities; *K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub>; the pH of a weak acid with the small-ionization approximation, checked; buffers and the Henderson–Hasselbalch form; the blood buffer (In practice); solubility products from Δ<sub>r</sub>*G*° and with mean activity coefficients; the salt effect and the common-ion effect; coupled reactions; exergonic and endergonic; the biochemical standard state and Δ<sub>r</sub>*G*′°; ATP hydrolysis at standard and at cellular conditions; the Math note on base-10 and natural logarithms** | **8.3** |
| Extent-of-reaction tables; numerical solution; simultaneous equilibria (including, if it chooses, the exact pH of a weak acid with water's own ions); ammonia; Haber–Bosch | 8.4 |

So in this section: start from Δ<sub>r</sub>*G*° = −*RT* ln *K* and the activities of a solute, a
solvent and a pure solid (Section 8.1; display the first once, unnumbered, citing the section).
Number p*K*<sub>a</sub> in terms of Δ<sub>r</sub>*G*° (suggested `eq-ch08-eqs-pka`), the definition of
pH (`eq-ch08-eqs-ph`), the solubility product with *γ*<sub>±</sub> (`eq-ch08-eqs-ksp`), the
Henderson–Hasselbalch form (`eq-ch08-eqs-hh`) and the relation between Δ<sub>r</sub>*G*′° and
Δ<sub>r</sub>*G*° for a reaction that releases protons (`eq-ch08-eqs-prime`), if you derive it; the other
sections will cite them after the merge. Keep the acid–base algebra at the level of one equilibrium
and one approximation, checked with a number: the exact pH with water's own ions, cubic or quartic
equations and simultaneous acid equilibria are 8.4's method (one clause pointing there, if needed).
Do not move any constant with temperature by the van 't Hoff equation in the text (8.2); one exercise
may do it for *K*<sub>w</sub> at body temperature, citing Section 8.2 by label. No cell potentials or
pH electrodes (Chapter 9).

**Chapter 8's shared examples, so that no calculation is done twice.** N<sub>2</sub>O<sub>4</sub> and
ammonia belong to 8.1, 8.2 and 8.4; the solution and biochemical examples are yours alone. **One
rule for the whole chapter:** a Δ<sub>r</sub>*G*° at 298.15 K from the registry is printed to
0.01 kJ mol⁻¹ (or to the precision of the tabulated Δ<sub>f</sub>*G*° values, if those carry fewer
decimals), and *K* is computed from the printed Δ<sub>r</sub>*G*° and printed to two significant
figures; p*K*<sub>a</sub> and pH are printed to two decimals (two decimals of a logarithm match two
significant figures of the constant). Where you compute Δ<sub>r</sub>*G*° from Δ<sub>f</sub>*H*° and
*S*° (as Section 5.1 did), say so in your note.

**Overlap with Chapters 1–6 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 3.2 (`sec-ch03-formation`) owns formation values and the reference states of the elements. The
  convention that the aqueous proton has zero Δ<sub>f</sub>*H*°, Δ<sub>f</sub>*G*° and *S*° is not
  stated in Chapters 1–6: state it here in one or two sentences (why a convention is needed: a solution
  must stay neutral, so only sums over ions of zero total charge can be measured, the same argument as
  7.5's for single-ion activity coefficients).
- 3.3 (`sec-ch03-calorimetry`) has a Quick example on the neutralization enthalpy,
  H⁺(aq) + OH⁻(aq) → H<sub>2</sub>O(l), measured in a coffee-cup calorimeter against the value at
  infinite dilution; it writes the proton as `\mathrm{H^+(aq)}`, the form you keep. The reverse
  reaction is water's autoprotolysis, so its Δ<sub>r</sub>*H*° (recomputed from the registry, not read
  from 3.3's keys) is the one the body-temperature exercise needs; cite 3.3 in one clause there.
- 5.1 (`sec-ch05-gibbs`) owns Δ<sub>r</sub>*G*° = Σ<sub>B</sub>*ν*<sub>B</sub>Δ<sub>f</sub>*G*°(B)
  (`eq-ch05-gib-rg`), the maximum non-expansion work −Δ*G* (`eq-ch05-gib-wnonexp`) and its muscle
  example in words; ATP is the cell's way of storing that work: one clause, citing 5.1.
- 6.1 (`sec-ch06-diagrams`) has a Math note on logarithmic axes that mentions pH as −log₁₀ of the
  hydrogen-ion concentration in passing. You define pH properly, through the activity, and cite 6.1's
  note for reading log scales; do not repeat it.
- 4.1 (`sec-ch04-spontaneous`) wrote log₁₀ in the text and gave ln of a product and of a power in its
  Math note; 2.2 the rules for logarithms. Your Math note is the base change, not those rules.

**Chapter 7** (with its editors; cite only by section label, never its equations, figures or
numbers). From the Chapter 7 packets:

- **7.5 Real solutions and activities** (`sec-ch07-activities`) `\term`s activity, activity
  coefficient, mean activity coefficient, ionic strength, ionic atmosphere and the Debye–Hückel limiting
  law, and owns *a*<sub>B</sub> = *γ*<sub>B</sub>*b*<sub>B</sub>/*b*°, *γ*<sub>±</sub> with
  *ν*<sub>+</sub>, *ν*<sub>−</sub>, *I* = ½Σ<sub>J</sub>*b*<sub>J</sub>*z*<sub>J</sub><sup>2</sup>, and
  log₁₀ *γ*<sub>±</sub> = −*A*<sub>DH</sub>|*z*<sub>+</sub>*z*<sub>−</sub>|(*I*/*b*°)<sup>1/2</sup> with
  a dimensionless *A*<sub>DH</sub>. Its packet left the full Math note on base-10 and natural logarithms
  to you (it switches bases with one clause). Use its forms and its limits of validity (a good guide
  below about 0.01 mol kg⁻¹ for a 1:1 salt, lower for doubly charged ions); state the law in your
  Worked example as "the Debye–Hückel limiting law of Section 7.5", unnumbered, and do not re-teach it.
  Its water-activity In practice box (food) is not yours; do not return to food preservation.
- **7.2** (`sec-ch07-ideal`): Henry's law for CO<sub>2</sub> in water; if your blood box needs the
  solubility of CO<sub>2</sub>, cite the section for the law and take the clinical coefficient from
  the registry.
- **7.3** (`sec-ch07-colligative`) uses *K*<sub>b</sub> for the ebullioscopic constant. Your
  *K*<sub>b</sub> is the base constant; the two never meet in one section, so do not mention boiling
  points here.

**Chapters 1–6, key ideas you build on, verbatim:**

- 3.2 (`sec-ch03-formation`): "The standard enthalpy of any reaction follows from the standard
  enthalpies of formation of its reactants and products; mean bond enthalpies give rougher estimates
  where no tabulated value exists."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."

**After this section (forward links).** Pointers to 8.1, 8.2 and 8.4 are fine, one each at most.
Outside Chapter 8 none is needed (`spec/voice_textbook.md` §6.4); if you use one, Chapter 9 for pH
measured as a voltage, in one clause.

## 3. Prerequisites the reader brings

General chemistry: Brønsted acids and bases; *K*<sub>a</sub>, *K*<sub>b</sub>, *K*<sub>w</sub>, pH,
pOH, p*K*<sub>a</sub> as formulas with concentrations; ICE tables and the "x is small" approximation;
buffers and the Henderson–Hasselbalch equation; *K*<sub>sp</sub> and molar solubility; the common-ion
effect; ATP as the cell's energy currency. Chapter 2: logarithm rules (2.2). Chapter 3: formation
values. Chapter 4: log₁₀ in the text and ln of a power (4.1). Chapter 5: Δ<sub>r</sub>*G*° from
formation values; −Δ*G* as the most non-expansion work. Chapter 6: reading a log scale (6.1). Chapter 7:
activities, *γ*<sub>±</sub>, ionic strength, the Debye–Hückel limiting law, Henry's law. Section 8.1:
*K* and Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*) with activities.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***K***, ***Q*** (§3); Δ<sub>r</sub>*G*,
Δ<sub>r</sub>*G*°, Δ<sub>f</sub>*G*°; ***a*<sub>B</sub>, *γ*<sub>B</sub>*** always with a species label,
for ions the formula as the label (*a*<sub>H<sup>+</sup></sub>, `a_{\mathrm{H^+}}`); ***b*<sub>B</sub>**
molality, ***c*<sub>B</sub>** or **[B]** concentration (§3; [ATP] reads naturally in the biochemistry
part); *ν*<sub>B</sub> signed stoichiometric number with B as the running label in reaction sums (the
brief's *ν*<sub>J</sub> is the same symbol); *R*, *T*, *p*° = 1 bar.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 8 writers
use the same forms; the chapter reader collects one batch):

- ***K*<sub>a</sub>, *K*<sub>b</sub>, *K*<sub>w</sub>, *K*<sub>sp</sub>**, upright descriptive
  subscripts (`K_\mathrm{a}`, `K_\mathrm{b}`, `K_\mathrm{w}`, `K_\mathrm{sp}`), each a thermodynamic
  equilibrium constant in the sense of Section 8.1 (dimensionless, in activities). Name them once in
  words: acid ionization constant (acidity constant), base ionization constant, the ion product of water
  (autoprotolysis constant), solubility product.
- **p*K*<sub>a</sub>, pH**, with an upright p (`\mathrm{p}K_\mathrm{a}`, `\mathrm{pH}`): p is an
  operator, −log₁₀, not the pressure *p* (italic). pH = −log₁₀ *a*<sub>H<sup>+</sup></sub> (IUPAC's
  definition through the activity); pOH only if you need it.
- **H⁺(aq)** for the hydrated proton throughout, with one sentence that it stands for
  H<sub>3</sub>O⁺ and larger clusters; 8.4 follows this choice if it writes an acid equilibrium.
  Water's activity in *K*<sub>a</sub> and *K*<sub>w</sub> is set to 1 (dilute solution, Section 8.1),
  said once.
- ***b*°** = 1 mol kg⁻¹ and ***c*°** = 1 mol L⁻¹ (`b^\circ`, `c^\circ`), from the Chapter 7 batch; in
  dilute water *b*<sub>B</sub>/*b*° and *c*<sub>B</sub>/*c*° agree to within the density of water, which
  the biochemical tables (on the concentration scale) rely on; one sentence.
- ***γ*<sub>±</sub>, *ν*<sub>+</sub>, *ν*<sub>−</sub>, *z*<sub>+</sub>, *z*<sub>−</sub>, *I*,
  *A*<sub>DH</sub>** exactly as Section 7.5 writes them (Chapter 7 batch). For a dissolution reaction
  such as AgCl(s) ⇌ Ag⁺ + Cl⁻ the stoichiometric numbers of the ions equal *ν*<sub>+</sub> and
  *ν*<sub>−</sub>; say so once if you write *K*<sub>sp</sub> = (*γ*<sub>±</sub>…)<sup>*ν*</sup>; never a
  bare *ν* other than 7.5's *ν* = *ν*<sub>+</sub> + *ν*<sub>−</sub>.
- **The biochemical standard state:** Δ<sub>r</sub>*G*′° (`\Delta_\mathrm{r}G'^\circ`), the
  transformed standard reaction Gibbs energy at a stated pH (and, for the registry's tables, pMg and
  ionic strength), and Δ<sub>f</sub>*G*′° for the tabulated values; Δ<sub>r</sub>*G*′ (no degree sign)
  at actual cellular concentrations; *K*′ for the apparent equilibrium constant, if you need it. The
  prime is IUBMB–IUPAC usage; it marks a transformed quantity, not a derivative. pMg, like pH, has an
  upright p.
- **log₁₀** written `\log_{10}`, as Section 4.1 does; ln for natural logarithms.

**Collisions:**

- ***K*<sub>b</sub>** is the base ionization constant here and the ebullioscopic constant in
  Section 7.3; they never meet in one section (do not mention boiling points). If *K*<sub>b</sub> would
  appear only once, you may write "*K*<sub>a</sub> of the ammonium ion" instead and avoid it.
- ***K* the constant against K the kelvin.** The constant is always italic *K*; the unit is
  `\kelvin` inside `\SI`. In alt text and long descriptions (plain text), write "equilibrium constant"
  in words or "pKa" and spell the unit "kelvin" in any sentence that also holds a constant.
- **p as operator against *p* as pressure:** upright p in pH, p*K*<sub>a</sub>, pMg; italic *p* for
  pressure (the blood box has both: write the CO<sub>2</sub> partial pressure as
  *p*<sub>CO<sub>2</sub></sub>, italic, never "pCO₂" as clinicians do, and say once that clinicians
  write it so).
- ***I*** is the ionic strength (7.5); no other meaning in Part I. ***γ*** always with a label.
  ***A*** bare is the Helmholtz energy; the Debye–Hückel constant keeps its subscript.
- ***θ*** is the Celsius temperature: write "37 °C (310 K)" in words with kelvin alongside, without the
  symbol.
- **Units:** concentrations in mol L⁻¹ and mmol L⁻¹ (`spec/formatting.md` §7 keeps M for the solutions
  chapter, so write mol L⁻¹ here); pressures in kPa or bar, with the clinical mmHg named once as the
  unit clinicians use, converted (§7 allows atm and Torr only when explaining conversions).

**Terms** (`\term` once each): acid ionization constant (or acidity constant), p*K*<sub>a</sub> (if it
reads well as a term), ion product of water (or autoprotolysis constant), pH (defined through the
activity; general chemistry knows the word, but the definition is new), buffer (if used),
Henderson–Hasselbalch equation, solubility product, salt effect, common-ion effect, coupled reactions,
exergonic and endergonic (one sentence), biochemical standard state. Do not `\term` activity, activity
coefficient, mean activity coefficient, ionic strength, Debye–Hückel limiting law (7.5), equilibrium
constant, reaction quotient (8.1), standard Gibbs energy of formation (5.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 8 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch08/registry_values.md`, and the
registry agent's numbers check is `work/ch08/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of H⁺(aq) and
OH⁻(aq) (the conventions stated in their entries), of H<sub>2</sub>O(l), K⁺(aq) and Cl⁻(aq), and of
NaCl(s); the elements' entropies; **ATP, ADP, P<sub>i</sub> and H<sub>2</sub>O**: Δ<sub>f</sub>*G*′° and
Δ<sub>f</sub>*H*′° at 298.15 K, pH 7, pMg 3 and ionic strength 0.25 mol L⁻¹ (IUBMB–IUPAC tables; each
"reactant" is the sum of its ionic and magnesium-bound species), from which Δ<sub>r</sub>*G*′° of ATP
hydrolysis follows by Eq. 5.x. Compute it in your script and print what the registry gives; **do not
quote a familiar textbook value from memory**, because the commonly quoted number belongs to other
conditions (say so in one clause if a reader might know the other number). From the Chapter 7 fill:
`H2O.debye_huckel_A_hamer_wu` (the Debye–Hückel constant of water) and
`NaCl.activity_osmotic_hamer_wu` (measured *γ*<sub>±</sub> of NaCl), with the water's relative
permittivity. *R* from `gas_constant()` in `SB/compute/registry.py`. Likely needs, from the Chapter 8
fill: Δ<sub>f</sub>*G*° (or Δ<sub>f</sub>*H*° and *S*°) at 298.15 K of acetic acid and acetate in water,
and acetic acid's measured p*K*<sub>a</sub>, for the comparison; the measured p*K*<sub>w</sub> at
298.15 K (and Δ<sub>r</sub>*H*° of water's autoprotolysis, for the body-temperature exercise); the
formation values of AgCl(s) and Ag⁺(aq) (or of the sparingly soluble salt you choose) and its measured
*K*<sub>sp</sub> or solubility; for blood, from one clinical or physiology source: normal arterial
*p*<sub>CO<sub>2</sub></sub>, plasma bicarbonate, the solubility coefficient of CO<sub>2</sub> in plasma
and the apparent p*K*′ of the CO<sub>2</sub>/HCO<sub>3</sub>⁻ pair at 37 °C, and the normal pH range;
for the cell, measured concentrations of ATP, ADP and P<sub>i</sub> in one named tissue (one cited
source); for the coupled reaction, Δ<sub>f</sub>*G*′° of glucose and glucose 6-phosphate (or of glutamate,
ammonium and glutamine) from the same IUBMB–IUPAC tables, at the same conditions as ATP.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s83-…}` from `compute/ch08/ch08_03.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Small constants go into scientific notation in math mode: write the
mantissa and the exponent as two keys, because `sig()` returns plain decimals. Write 298.15 K only
where the exact standard temperature is meant; a converted temperature keeps the decimals of its input
(`spec/formatting.md` §7): 37 °C is 310 K. Values earlier chapters printed are recomputed from the
registry in your own script, never read from their `\val` keys. In matplotlib labels write ° as the
Unicode character.

## 6. Math to explain at first use

1. **Base-10 and natural logarithms** (the outline's Math note; Section 7.5 left the full note to
   you), at p*K*<sub>a</sub> = Δ<sub>r</sub>*G*°/(*RT* ln 10): a number is 10 to the power of its
   log₁₀ and e to the power of its ln, and 10 = e<sup>ln 10</sup>, so ln *x* = (ln 10) log₁₀ *x*, with
   ln 10 ≈ 2.303 (from the script); at 298.15 K, *RT* ln 10 is about 5.7 kJ mol⁻¹ (from the script), so
   each 5.7 kJ mol⁻¹ of Δ<sub>r</sub>*G*° is one unit of p*K*<sub>a</sub> and each pH unit changes the
   Gibbs energy of a proton-releasing reaction by that amount. One to four sentences. Chapter 9's Math
   note on the factor 2.303 will repeat it briefly there (the per-chapter rule); do not anticipate it.
2. **The small-ionization approximation** for a weak acid, explained in the text in one or two
   sentences, not a second Math note: dropping *x* beside the initial concentration turns a quadratic
   into a square root; check it by the ratio *x*/*c* afterward (one number). The quadratic itself and
   its numerical solution are 8.4's.
3. **Powers in *K*<sub>sp</sub>**: for a salt with *ν* ions, *K*<sub>sp</sub> carries *γ*<sub>±</sub>
   to the power *ν* (Section 7.5's geometric mean; cite it, one clause).

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_01.tex` (Δ<sub>r</sub>*G*° from tables in a Worked example; −Δ*G* as useful work, the
muscle in words), `book/src/ch05_04.tex` (a Common misconception answered with a number and an In
practice box: the closest model for the box pair here), `book/src/ch06_01.tex` (the Math note on a
logarithmic axis and a figure with a log scale), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch05/ch05_01.py`. For a computed curve with CSV and a long description:
`fig-ch05-fug-phi` in `book/src/ch05_04.tex`. The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 1–6. The voice file's §5 sample includes a cooking
story; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch08_03.tex` | replace the placeholder; starts `\section{Equilibria in solution and in biochemistry}\label{sec-ch08-solution}` (numbers as 8.3) |
| `SB/src/ch08_03_exercises.tex` | starts `\exgroup{sec-ch08-solution}`, then exercises and problems |
| `SB/src/ch08_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch08/ch08_03.py` | every number; writes `SB/compute/out/ch08_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch08_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch08/08-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `eqs-`: `eq-ch08-eqs-…`, `fig-ch08-eqs-…`,
`tab-ch08-eqs-…`, `ex-ch08-eqs-…`, `der-ch08-eqs-…`, `exr-ch08-eqs-…`. `\val` keys start with
`s83-`. Cross-reference an exercise with `\ref{exr-ch08-eqs-…}` (prints as E8.n; it works in both
editions). Do not edit the chapter file `SB/src/ch08.tex`, the placeholders for 8.1, 8.2 and 8.4,
the opener, Chapters 1–7, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are those the style files define: `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback`
and `mathnote`. No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s83/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch8\.S3|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s83/src/ch08_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
*K*<sub>sp</sub> with activity coefficients, the ATP hydrolysis with its quotient of concentrations,
and the relation between Δ<sub>r</sub>*G*′° and Δ<sub>r</sub>*G*° are wide: set them as `align` lines
and check the 320 px reflow; check also that MathML reads the upright p of pH and p*K*<sub>a</sub>, the
prime in Δ<sub>r</sub>*G*′°, and the ion charges (H⁺, OH⁻, Ag⁺) sensibly in the HTML. Wait for every
build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Acids and bases, as text with the Math note.** For HA(aq) ⇌ H⁺(aq) + A⁻(aq),
  *K*<sub>a</sub> = *a*<sub>H<sup>+</sup></sub>*a*<sub>A<sup>−</sup></sub>/*a*<sub>HA</sub> =
  exp(−Δ<sub>r</sub>*G*°/*RT*), and p*K*<sub>a</sub> = Δ<sub>r</sub>*G*°/(*RT* ln 10). One acid computed
  from formation values against its measured p*K*<sub>a</sub> (acetic acid, if the registry holds its
  aqueous values; the agreement depends on the tables' precision, which is the honest lesson: a
  few kJ mol⁻¹ is a whole p*K*<sub>a</sub> unit). pH = −log₁₀ *a*<sub>H<sup>+</sup></sub>, and in dilute
  solution close to −log₁₀(*c*<sub>H<sup>+</sup></sub>/*c*°), with one number for the difference the
  activity coefficient makes (Section 7.5's law at a stated ionic strength). The weak-acid estimate with
  its check. *K*<sub>a</sub>*K*<sub>b</sub> = *K*<sub>w</sub> for a conjugate pair, from adding the two
  equations (Section 8.1's product rule for combined equations), in one sentence or an exercise.
- a **Quick example** (2–5 lines): *K*<sub>w</sub> and the pH of pure water at 298.15 K from the
  registry's Δ<sub>f</sub>*H*° and *S*° of H<sub>2</sub>O(l) and OH⁻(aq) (the proton's values zero by
  convention): Δ<sub>r</sub>*G*°, *K*<sub>w</sub>, pH of neutral water, against the measured
  p*K*<sub>w</sub> (registry).
- an **In practice** box (`\begin{practice}{…}`): the bicarbonate buffer of blood. CO<sub>2</sub>
  dissolved in plasma and bicarbonate form a buffer whose pH follows the Henderson–Hasselbalch form,
  pH = p*K*′ + log₁₀([HCO<sub>3</sub>⁻]/[CO<sub>2</sub>]), with [CO<sub>2</sub>] from the arterial
  *p*<sub>CO<sub>2</sub></sub> and the solubility coefficient (Henry's law, Section 7.2), all clinical
  registry values at 37 °C. Numbers: the ratio of about twenty, the computed pH against the normal
  range. Say in one clause that p*K*′ is an apparent constant on the concentration scale at the ionic
  strength of plasma, so the activity coefficients are folded into it (a fair use of Section 7.5's
  idea). The consequence that matters: the lungs set *p*<sub>CO<sub>2</sub></sub> and the kidneys the
  bicarbonate, so breathing faster or slower moves blood pH within minutes (one number: the pH after a
  stated change of *p*<sub>CO<sub>2</sub></sub>, from the script).
- **Solubility, as text before the box**: *K*<sub>sp</sub> = *a*<sub>M</sub>*a*<sub>X</sub> for a 1:1
  salt with the solid's activity 1 (Section 8.1); from formation values against the measured value. With
  *γ*<sub>±</sub>: *K*<sub>sp</sub> = *γ*<sub>±</sub><sup>2</sup>(*b*<sub>M</sub>/*b*°)(*b*<sub>X</sub>/*b*°).
  Inert ions raise the ionic strength, lower *γ*<sub>±</sub> and so raise the solubility (the salt
  effect); a common ion lowers it far more (the common-ion effect).
- a **Worked example**: the solubility of silver chloride (or the salt the registry supports) in pure
  water, in a stated dilute solution of an inert salt such as KNO<sub>3</sub>, and in a solution of
  NaCl of the same molality; what changes is the dissolved salt (§6.9 of the voice file). Method: in
  pure water the ionic strength is tiny and *γ*<sub>±</sub> ≈ 1; with the added salt the ionic strength
  is set by that salt (the dissolved AgCl adds negligibly, checked with one number), *γ*<sub>±</sub>
  from Section 7.5's limiting law, then the solubility; with NaCl, the chloride is mostly the added
  chloride. Answer: a rise of some percent with the inert salt, a fall by orders of magnitude with the
  common ion (numbers from the script). Keep the ionic strengths in the limiting law's range (7.5's
  limits). Your turn: the same salt in a solution of a salt with doubly charged ions at the same
  molality (larger ionic strength, larger salt effect), or BaSO<sub>4</sub> if the registry holds it,
  with one sentence on why a barium sulfate suspension is safe to drink for X-ray imaging although
  Ba²⁺ is toxic (the low solubility; only if the registry supports the numbers).
- **Coupled reactions and the biochemical standard state, as text.** Exergonic and endergonic named
  once. A reaction with Δ<sub>r</sub>*G* > 0 runs when coupled to one with a larger negative
  Δ<sub>r</sub>*G* through a shared intermediate, so that the sum has Δ<sub>r</sub>*G* < 0: adding
  equations adds their Gibbs energies and multiplies their *K* (Section 8.1). Then the biochemical
  standard state: biochemists take pH 7 (a hydrogen-ion activity of 10⁻⁷) instead of activity 1 as the
  standard for H⁺, and tabulate transformed values at stated pH, pMg and ionic strength; for a reaction
  that releases *n* protons, Δ<sub>r</sub>*G*′° = Δ<sub>r</sub>*G*° + *n RT* ln 10<sup>−7</sup>, about
  *n* × 40 kJ mol⁻¹ lower at 298.15 K (computed; the Math note's 5.7 kJ mol⁻¹ per pH unit, times seven).
  Derive it in two lines from Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*, or as a short
  **Derivation** box if the box count allows (then drop the Quick example to text). Then ATP hydrolysis:
  Δ<sub>r</sub>*G*′° from the registry's Δ<sub>f</sub>*G*′° values; the coupled phosphorylation of
  glucose (or the glutamine synthesis), whose Δ<sub>r</sub>*G*′° is positive alone and negative when
  coupled (numbers from the same tables).
- a **Common misconception**, worded as the wrong idea: "Many students take the standard value
  Δ<sub>r</sub>*G*′° of ATP hydrolysis to be the Gibbs energy a cell actually gets from each ATP." The
  reply is a number: at the measured concentrations of ATP, ADP and P<sub>i</sub> in a named tissue
  (registry), Δ<sub>r</sub>*G*′ = Δ<sub>r</sub>*G*′° + *RT* ln *Q* is far more negative (computed),
  because the cell keeps ATP far above its equilibrium ratio, and that distance from equilibrium, not the
  standard value, is what powers the cell (one sentence linking to −Δ*G* as useful work, Section 5.1).
  Use body temperature in the *RT* ln *Q* term or say that 298.15 K is used for both terms; be
  consistent and say which.

Box count: Quick example, In practice, Worked example, Common misconception, at most four, no two of a
type adjacent.

**History.** None needed, and no historical image: the section tells no history.

Figures (one, or two at most): (1) the fractions of an acid and its conjugate base against pH,
computed for acetic acid (or the acid of your text) at 298.15 K with activity coefficients set to 1
(stated in the caption), the p*K*<sub>a</sub> marked, and the band one pH unit either side shaded or
marked as the buffer range. Message: at pH = p*K*<sub>a</sub> the acid is half dissociated, and each pH
unit changes the ratio of the two forms tenfold, which is why a buffer works within about one unit of
its p*K*<sub>a</sub>. Two curves, brand colors with distinct dash patterns (`spec/figures_and_accessibility.md`
§3), labels on the plot. (2) Optional: the solubility of the Worked example's salt against the molality
of added inert salt and of added common-ion salt, on a logarithmic axis (Section 6.1's Math note),
computed with the limiting law up to the edge of its range. Message: an inert salt raises the
solubility a little, a common ion lowers it by orders of magnitude. Each figure with caption (finding
first, "computed" for lines, "measured" for data), alt text and long description through `\val`, and
CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: p*K*<sub>a</sub> from a stated Δ<sub>r</sub>*G*° and the reverse,
and the Δ<sub>r</sub>*G*° difference between two acids one p*K*<sub>a</sub> unit apart (Math skill:
ln and log₁₀); *K*<sub>b</sub> of ammonia from *K*<sub>a</sub> of the ammonium ion and *K*<sub>w</sub>
(Section 8.1's combined equations); the pH of a stated household solution of a weak acid or base with
the approximation and its check; the pH of neutral water at body temperature (310 K) from *K*<sub>w</sub>
and its Δ<sub>r</sub>*H*° by the van 't Hoff equation (citing Section 8.2 by label), and why neutral is
then not pH 7; the solubility of a sparingly soluble mineral (a carbonate or sulfate the registry holds)
in pure water and in seawater's ionic strength, with one sentence on why the limiting law is a poor guide
there; Δ<sub>r</sub>*G*′ of ATP hydrolysis in a second tissue or under a stated change of [P<sub>i</sub>]
(exercise, cellular energy); how many moles of ATP a stated endergonic biosynthetic step needs at the
cell's Δ<sub>r</sub>*G*′. Problems 1–3, for example: derive Δ<sub>r</sub>*G*′° − Δ<sub>r</sub>*G*° for a
reaction that releases *n* protons and evaluate it for ATP hydrolysis, explaining why the transformed
values are the ones biochemists use; the buffer capacity of the blood's bicarbonate pair against a stated
acid load, with the lungs holding *p*<sub>CO<sub>2</sub></sub> fixed and with them not doing so; the
solubility of a salt in a solution of an inert salt, iterated because the dissolved salt adds to the ionic
strength when it is not sparingly soluble (two or three rounds, numbers from the script). Each with a
full worked solution whose numbers come from the compute script. Vary contexts (medicine and physiology,
food and household chemistry, geochemistry and oceans, cell biology, the laboratory). Avoid temperature
dependence beyond the one *K*<sub>w</sub> exercise (8.2), exact solutions of polynomials and simultaneous
equilibria (8.4), cell potentials and pH electrodes (Chapter 9), and food preservation by water activity
(7.5).
