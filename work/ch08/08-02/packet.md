# Section packet: 8.2 Shifting an equilibrium

Chapter 8 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–6 are merged and edited and Chapter 7 is with its editors; you work
only in your sandbox `sandboxes/s82/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 8.1, 8.3 and 8.4 are written at the same time in `sandboxes/s81/`, `s83/`
and `s84/`; the orchestrator merges all four into `book/` afterward. In SB, Chapters 1–6 are real;
Chapter 7 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 8.2 *Shifting an equilibrium*, Chapter 8 *Chemical equilibrium*, the second of four
  sections. (Title renamed and checked against the four commercial texts, `spec/CHANGELOG.md`,
  2026-11-12; keep it as written.)
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 600 words on changes of composition (adding or removing a species, the sign of
  Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*) after the change), 900 on pressure (why *K* does not depend on
  it, how *Q* does through Δ*ν*<sub>g</sub>, the mole-fraction quotient at equilibrium, inert gases,
  the Quick example), 600 on Le Chatelier's principle as a summary, its misconception box and the
  catalyst, 1,100 on temperature (the van 't Hoff equation from Section 5.3, the Math note, the
  figure, the Worked example, the ammonia trade-off in words).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 8.2 | Shifting an equilibrium | 4 | Pressure and composition, reasoned through *Q* and *K* (Le Chatelier only as a summary; a catalyst does not shift *K*); temperature and the van 't Hoff equation | d ln *K*/d(1/*T*) as a slope |

- **Chapter idea** (the opener stub `SB/src/ch08_opener.tex`, written by the orchestrator; do not
  edit it): "The yield of ammonia that feeds half the world, the pH of blood and the energy budget of
  a cell are all set by equilibrium constants computed from tables." This section explains the two
  levers an ammonia plant pulls, pressure and temperature, and why they pull in the directions they
  do: pressure changes *Q*, temperature changes *K*.

## 2. Neighbors

**Who owns what in Chapter 8.** All four sections are written at the same time. In SB, Sections
8.1, 8.3 and 8.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch08-constant}`, `Section~\ref{sec-ch08-solution}` and
`Section~\ref{sec-ch08-compositions}`, never to their equations, figures or boxes. (Earlier
placeholders in `book/` carried the labels `sec-ch08-response` and `sec-ch08-composition`, and
Section 5.3 still cites `sec-ch08-response` for you; the orchestrator renames that citation at the
merge. If your SB shows the old labels, references print as ?? in your build; say so in your note
and do not edit the placeholders or Chapter 5.)

| Topic | Owner |
| --- | --- |
| The Gibbs energy against the extent of reaction; Δ<sub>r</sub>*G* = (∂*G*/∂*ξ*)<sub>*T*,*p*</sub>; Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*) and the direction of change; activities in *K*; *K* of reversed and combined equations | 8.1 |
| **The response to adding or removing a reactant or product, reasoned through *Q* against *K*; removing a product to drive a reaction; why *K* does not depend on the total pressure (it is defined at *p*°) while *Q* of a gas reaction does, through Δ*ν*<sub>g</sub>; the equilibrium mole-fraction quotient changing as (*p*/*p*°)<sup>−Δ*ν*<sub>g</sub></sup>; inert gases at constant volume and at constant pressure; Le Chatelier's principle as a qualitative summary of *Q* against *K*, and a case where its naive reading fails; a catalyst changes rates, not *K*; the van 't Hoff equation from the Gibbs–Helmholtz equation, its integrated form, ln *K* against 1/*T*, Δ<sub>r</sub>*H*° from the slope; the Clausius–Clapeyron equation as its special case; the ammonia trade-off between yield and rate, in words and with *K* values** | **8.2** |
| *K*<sub>a</sub>, *K*<sub>b</sub>, *K*<sub>w</sub>, p*K*<sub>a</sub>, pH, buffers; solubility products with activity coefficients; coupled reactions; the biochemical standard state | 8.3 |
| Extent-of-reaction tables; solving for the equilibrium composition (closed form and numerical); compositions against *p* and *T*; simultaneous equilibria; ammonia synthesis at converter conditions, nonideal gases at high pressure; Haber–Bosch | 8.4 |

So in this section: start from Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*) and the fact that *K* depends only
on temperature (Section 8.1; display the relation once, unnumbered, citing the section). Number the
pressure dependence of *Q* for ideal gases (suggested `eq-ch08-shf-qp`), the van 't Hoff equation in
differential form (`eq-ch08-shf-vth`) and integrated with constant Δ<sub>r</sub>*H*°
(`eq-ch08-shf-vthint`); the other sections will cite them after the merge. **Do not compute an
equilibrium composition**: every pressure argument here is about the direction of change and the
factor by which a quotient must change, never about how many moles end up where (8.4 owns
extent tables and the solution). That is also how you keep Section 5.3's promise, which reads: the
converters "also run at high pressure, which favors a reaction in which four moles of gas become two;
Section~\ref{sec-ch08-response} makes that argument quantitative". The quantitative argument is the
factor (*p*/*p*°)<sup>2</sup> on the mole-fraction quotient; the resulting yields are 8.4's. Do not
write *K*<sub>a</sub>, *K*<sub>sp</sub> or pH (8.3); *K*<sub>w</sub> at body temperature, which uses
your equation, is listed as an exercise in 8.3, so leave it there.

**Chapter 8's shared examples, so that no calculation is done twice.** Dinitrogen tetroxide,
N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2 NO<sub>2</sub>(g): 8.1 gives its *K* at 298.15 K and its *G*(*ξ*)
curve; you move *K* with temperature (the Worked example); 8.4 computes its composition at stated
pressures. Ammonia, N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) ⇌ 2 NH<sub>3</sub>(g): 8.1 gives *K* at
298.15 K; you give the pressure factor, the nitrogen counterexample and the ln *K* against 1/*T*
figure; 8.4 computes compositions at converter conditions and tells the Haber–Bosch story.
**One rule for the whole chapter:** Δ<sub>r</sub>*G*° at 298.15 K comes from the registry's
Δ<sub>f</sub>*H*° and *S*° by Δ<sub>r</sub>*G*° = Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°, as
Section 5.1 did; it is printed to 0.01 kJ mol⁻¹, and *K* is computed from the printed
Δ<sub>r</sub>*G*° and printed to two significant figures. Above 298.15 K the ammonia values come from
the JANAF Gibbs-energy table in the registry; your figure may plot the JANAF values at every
temperature, including 298.15 K, if its caption names the source, and a *K*(298.15 K) printed in the
text follows the chapter rule.

**Overlap with Chapters 3–6 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 3.1 (`sec-ch03-transitions`) defines Δ*ν*<sub>g</sub> = Σ<sub>B (gas)</sub>*ν*<sub>B</sub>
  (`eq-ch03-trn-dnug`); use it, do not redefine it.
- 3.3 (`sec-ch03-calorimetry`) owns Kirchhoff's law (`eq-ch03-cal-kirchhoff`, `eq-ch03-cal-const`)
  and computed Δ<sub>r</sub>*H*° of the ammonia synthesis at a converter temperature of 700 K
  (`ex-ch03-cal-ammonia`); the slight curvature of your ln *K* plot is that change of
  Δ<sub>r</sub>*H*° with temperature (one sentence, citing 3.3).
- 5.3 (`sec-ch05-gtp`) owns the Gibbs–Helmholtz equation for a reaction,
  d(Δ<sub>r</sub>*G*°/*T*)/d*T* = −Δ<sub>r</sub>*H*°/*T*<sup>2</sup> (`eq-ch05-gtp-ghr`), its
  integrated forms with constant Δ<sub>r</sub>*H*° (`eq-ch05-gtp-ghint`) and with constant
  Δ<sub>r</sub>*C*<sub>*p*</sub>° (`eq-ch05-gtp-ghcp`), the remark that the slope of
  Δ<sub>r</sub>*G*°/*T* against 1/*T* is Δ<sub>r</sub>*H*°, and the Example "The ammonia synthesis at
  converter temperature" (`ex-ch05-gtp-ammonia`), which computed Δ<sub>r</sub>*G*° at 700 K and at
  400 K. Your van 't Hoff equation is Eq. 5.x with Δ<sub>r</sub>*G*°/*T* = −*R* ln *K*: say so, and do
  not re-derive Gibbs–Helmholtz or redo the ammonia Δ<sub>r</sub>*G*° at 700 K. Turning 5.3's numbers
  into *K* is fine in one sentence ("Δ<sub>r</sub>*G*° of Section 5.3 at 700 K corresponds to *K* = …",
  recomputed in your script from the registry), but your Worked example uses another reaction.
- 5.1 (`sec-ch05-gibbs`) found the crossover temperature of the lime reaction from
  Δ<sub>r</sub>*H*°/Δ<sub>r</sub>*S*° (`eq-ch05-gib-cross`, `ex-ch05-gib-lime`); with constant
  Δ<sub>r</sub>*H*° the integrated van 't Hoff equation gives the same temperature for *K* = 1, a
  one-sentence consistency check if you mention it.
- 6.3 (`sec-ch06-boundaries`) owns the Clapeyron and Clausius–Clapeyron equations, the integrated
  form (`eq-ch06-bnd-ccint`) and the plot of ln *p*\* against 1/*T* with slope
  −Δ<sub>vap</sub>*H*/*R* (`fig-ch06-bnd-vapor`). Vaporization is a reaction with *K* = *p*\*/*p*°
  (Section 8.1), so the Clausius–Clapeyron equation is the van 't Hoff equation for it: one or two
  sentences, citing 6.3, as the bridge into the temperature part. Do not redraw 6.3's figure.

**Chapter 7** (with its editors; cite only by section label). 7.2 (`sec-ch07-ideal`) owns the
chemical potential of a gas in an ideal mixture, *μ*<sub>B</sub> = *μ*<sub>B</sub>° +
*RT* ln(*p*<sub>B</sub>/*p*°), and 1.1 (`sec-ch01-ideal`) owns *p*<sub>B</sub> =
*y*<sub>B</sub>*p* (`eq-ch01-ide-partial`), the two steps that put the total pressure into *Q*. 7.5
(`sec-ch07-activities`) owns activities; your pressure argument assumes ideal gases (say so once;
the departure at hundreds of bar is 8.4's).

**Chapters 1–6, key ideas you build on, verbatim:**

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are; in a
  mixture, each gas contributes a partial pressure in proportion to its mole fraction."
- 3.3 (`sec-ch03-calorimetry`): "A calorimeter turns a temperature rise into a reaction energy,
  $\Delta U$ at constant volume and $\Delta H$ at constant pressure, and Kirchhoff's law carries
  $\Delta_\mathrm{r}H^\circ$ to other temperatures through the reaction heat capacity."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 5.3 (`sec-ch05-gtp`): "Gibbs energy falls with rising temperature at a rate equal to the entropy and
  rises with pressure at a rate equal to the volume, which is large only for gases."
- 6.3 (`sec-ch06-boundaries`): "The slope of a coexistence line is the enthalpy of transition divided
  by the temperature and the volume of transition; the logarithm of a vapor pressure falls almost
  linearly with $1/T$."

**After this section (forward links).** Pointers to 8.1 (start), 8.3 and 8.4 (the compositions your
arguments predict) are fine, one each at most. Outside Chapter 8 you may spend the one allowed
forward pointer (`spec/voice_textbook.md` §6.4) on kinetics, in the catalyst paragraph: *K* is the
ratio of the forward and reverse rate constants, Chapter 10 (one clause). None other.

## 3. Prerequisites the reader brings

General chemistry: Le Chatelier's principle as a rule of thumb; *Q* against *K*; "a catalyst speeds
up a reaction"; exothermic and endothermic; the Haber process by name. Chapter 1: partial pressures
and mole fractions. Chapter 3: Δ*ν*<sub>g</sub>, reaction enthalpies, Kirchhoff's law. Chapter 5: the
Gibbs–Helmholtz equation for a reaction and its integrated forms. Chapter 6: the Clausius–Clapeyron
equation and the plot of ln *p*\* against 1/*T*. Chapter 7: the chemical potential of a gas in a
mixture. Section 8.1: Δ<sub>r</sub>*G* = *RT* ln(*Q*/*K*), *K* = exp(−Δ<sub>r</sub>*G*°/*RT*),
activities of gases, *K* depends only on *T*.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***K***, ***Q*** (§3; dimensionless);
Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*°, Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*S*°, Δ<sub>r</sub>*C*<sub>*p*</sub>°
(process subscript on the Δ, §1); ***ν*<sub>B</sub>*** signed stoichiometric number and *ξ* extent
of reaction (§3; `\term`ed in 3.1), with B as the running label in sums over the species of a
reaction, as in `eq-ch03-trn-rh` and `eq-ch05-gib-rg` (the brief's *ν*<sub>J</sub> is the same
symbol); Δ*ν*<sub>g</sub> (Section 3.1, `\Delta\nu_\mathrm{g}`); *p* total pressure, *p*<sub>B</sub>
partial pressure, *p*° = 1 bar; *x*<sub>B</sub> or *y*<sub>B</sub> for gas mole fractions (Section 1.1
writes *y*<sub>B</sub> for a gas mixture; use *y*<sub>B</sub> here for consistency with 1.1, or
*x*<sub>B</sub> if 8.4's tables need it, and say which in your note); *n*<sub>B</sub>, *n* amounts;
*V*, *T*, *R*.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 8 writers
use the same forms; the chapter reader collects one batch):

- **Functional forms** for a constant at two temperatures: *K*(*T*), *K*(*T*<sub>1</sub>),
  *K*(*T*<sub>2</sub>), as Chapter 6 wrote *p*\*(*T*<sub>1</sub>); or *K*<sub>1</sub>,
  *K*<sub>2</sub> if you define them in words. Do not use subscripts that look like
  *K*<sub>a</sub>, *K*<sub>b</sub> (8.3's acid and base constants).
- **The mole-fraction quotient** at equilibrium, if you need a symbol: ***K*<sub>*y*</sub>**
  (`K_y`, italic *y* because it names the mole fraction), defined in words once as the quotient of
  equilibrium mole fractions, not a thermodynamic constant (it changes with *p*). If one sentence in
  words carries the argument, use no symbol.
- **No new symbol for the degree of dissociation.** *α* is the expansion coefficient (Section 2.5);
  you do not need a dissociated fraction anyway.

**Collisions:**

- ***K* the constant against K the kelvin.** The constant is always italic *K* in math mode; the unit
  is always `\kelvin` inside `\SI`. In alt text and long descriptions (plain text, read aloud) write
  "equilibrium constant K" at the first mention and spell the unit "kelvin" in any sentence that also
  holds the constant. Your figure's axes are ln *K* and 1/*T*: label the horizontal axis in quantity
  calculus with the unit spelled through siunitx in captions, for example "1000 K/*T*" or
  "*T*⁻¹/(10⁻³ K⁻¹)", and keep "ln *K*" in matplotlib math (italic); check that the long description
  says "inverse temperature in units of one per thousand kelvin" or similar, never "K" for both.
- **van 't Hoff's two equations.** Section 7.3 `\term`s "van 't Hoff equation" for the osmotic
  pressure, Π = *c*<sub>B</sub>*RT*. Yours is a different equation with the same name. `\term` it
  as `\term{van 't Hoff equation}` all the same (the index entry then lists both places, which is
  correct), and say in one clause that van 't Hoff's name is also on the osmotic-pressure law of
  Section 7.3 (cite by section label). Never call yours the "van 't Hoff isochore" or "isobar".
- ***Q*** is the reaction quotient; *q* is heat. ***ν*<sub>B</sub>** always with a label; a bare *ν*
  is a frequency (Parts III–IV). ***A*** is the Helmholtz energy only (the Arrhenius *A* is Part II's;
  do not write a rate law). ***θ*** is the Celsius temperature: write "100 °C (373 K)" in words with
  kelvin alongside, without the symbol.

**Terms** (`\term` once each): Le Chatelier's principle, van 't Hoff equation (see above), catalyst
only if not yet `\term`ed in Chapters 1–6 (check with a grep; general chemistry knows the word, so
plain text is fine). Do not `\term` reaction quotient, equilibrium constant, reaction Gibbs energy
(8.1), Gibbs–Helmholtz equation (5.3), Clausius–Clapeyron equation (6.3), extent of reaction,
stoichiometric number (3.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 8 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch08/registry_values.md`, and the
registry agent's numbers check is `work/ch08/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of NO<sub>2</sub>(g)
and N<sub>2</sub>O<sub>4</sub>(g) (JANAF); NH<sub>3</sub>: Δ<sub>f</sub>*H*°, *S*°, `janaf_table`
(Δ<sub>f</sub>*H*°(*T*) and *C*<sub>*p*</sub>) and **`janaf_gibbs_table`** (Δ<sub>f</sub>*G*°(*T*)
from 298.15 K to 1000 K, elements in their reference states, so Δ<sub>r</sub>*G*° of the synthesis is
twice the tabulated value at each temperature); *S*° of N<sub>2</sub> and H<sub>2</sub>; CaCO<sub>3</sub>,
CaO, CO<sub>2</sub> formation data; `materials.dry_air` (composition, including the CO<sub>2</sub>
mole fraction). *R* comes from `gas_constant()` in `SB/compute/registry.py`. A trial with these
values gives *K* ≈ 0.15 for N<sub>2</sub>O<sub>4</sub> ⇌ 2 NO<sub>2</sub> at 298.15 K, with
Δ<sub>r</sub>*H*° ≈ +57 kJ mol⁻¹, and for the ammonia synthesis a *K* that falls by roughly ten
orders of magnitude between 298.15 K and 700 K; orders of magnitude for planning, not numbers to type.
Likely needs, from the Chapter 8 fill: measured equilibrium constants (or JANAF Gibbs energies of
formation) of N<sub>2</sub>O<sub>4</sub> and NO<sub>2</sub> at a few temperatures between about 250 K
and 400 K, to test the Worked example's constant-enthalpy estimate; for exercises, one measured pair
of *K* values at two temperatures for a reaction in a new context (a gas-phase or biochemical
reaction from one evaluated source); if you mention the purge of argon in an ammonia loop, a source
for the argon content of the synthesis gas (or keep it in words without a number).

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s82-…}` from `compute/ch08/ch08_02.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Large and small *K* go into scientific notation in math mode: write
the mantissa and the exponent as two keys, because `sig()` returns plain decimals. A factor such as
(*p*/*p*°)<sup>2</sup> at 200 bar is computed by the script, not typed. Write 298.15 K only where the
exact standard temperature is meant; a converted temperature keeps the decimals of its input
(`spec/formatting.md` §7): 0 °C is 273 K and 100 °C is 373 K. Values earlier chapters printed
(Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*G*° of ammonia at 700 K, the lime crossover) are recomputed from
the registry in your own script, never read from their `\val` keys. In matplotlib labels write ° as the
Unicode character.

## 6. Math to explain at first use

1. **d ln *K*/d(1/*T*) as a slope** (the outline's Math note), at the van 't Hoff equation: on a plot
   of ln *K* against 1/*T* the slope is d ln *K*/d(1/*T*); the chain rule with d(1/*T*)/d*T* =
   −1/*T*<sup>2</sup> (Section 5.3's Math note gives the derivative; cite it) turns
   d ln *K*/d*T* = Δ<sub>r</sub>*H*°/*RT*<sup>2</sup> into d ln *K*/d(1/*T*) = −Δ<sub>r</sub>*H*°/*R*;
   a constant Δ<sub>r</sub>*H*° makes the plot a straight line, and because 1/*T* falls as *T* rises,
   a positive slope (exothermic) means *K* falls on heating. One to four sentences; Section 6.3's
   ln *p*\* plot is the precedent (cite it, do not repeat its Math note on separating variables).
2. **Integrating to the two-temperature form** in one clause, citing Section 5.3's integrated
   Gibbs–Helmholtz equation, of which it is the same equation divided by −*R*; no new Math note on
   ∫d*T*/*T*<sup>2</sup> (6.3's note gave it in this part of the book).
3. **A power of a ratio** in the pressure argument, (*p*/*p*°)<sup>Δ*ν*<sub>g</sub></sup>, collected
   from the factors (*y*<sub>B</sub>*p*/*p*°)<sup>*ν*<sub>B</sub></sup>: one clause naming the rule
   (powers of the same base multiply by adding exponents, Section 2.4's Math note).

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_03.tex` (the Gibbs–Helmholtz Derivation and the ammonia Worked example: the closest
model, and the text you build on), `book/src/ch06_03.tex` (a straight-line plot of a logarithm against
1/*T* with measured points and a computed line, `fig-ch06-bnd-vapor`, and a Worked example at two
temperatures), `book/src/ch05_04.tex` (a Common misconception answered with a number), their
`_exercises.tex` and `_solutions.tex`, and `book/compute/ch05/ch05_03.py` and
`book/compute/ch06/ch06_03.py` (reading the JANAF tables, a plot with a CSV and a long description).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters
1–6. The voice file's §5 sample includes a cooking story; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch08_02.tex` | replace the placeholder; starts `\section{Shifting an equilibrium}\label{sec-ch08-shifting}` (numbers as 8.2) |
| `SB/src/ch08_02_exercises.tex` | starts `\exgroup{sec-ch08-shifting}`, then exercises and problems |
| `SB/src/ch08_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch08/ch08_02.py` | every number; writes `SB/compute/out/ch08_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch08_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch08/08-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `shf-`: `eq-ch08-shf-…`, `fig-ch08-shf-…`,
`tab-ch08-shf-…`, `ex-ch08-shf-…`, `der-ch08-shf-…`, `exr-ch08-shf-…`. `\val` keys start with
`s82-`. Cross-reference an exercise with `\ref{exr-ch08-shf-…}` (prints as E8.n; it works in both
editions). Do not edit the chapter file `SB/src/ch08.tex`, the placeholders for 8.1, 8.3 and 8.4,
the opener, Chapters 1–7, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are those the style files define: `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback`
and `mathnote`. No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s82/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch8\.S2|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s82/src/ch08_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The reaction quotient of the ammonia synthesis written in mole fractions and total pressure, the
chain from d ln *K*/d*T* to d ln *K*/d(1/*T*), and the integrated van 't Hoff equation are wide: set
them as `align` lines and check the 320 px reflow. Wait for every build to finish before reporting.
Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Composition, as text with numbers.** Adding a species changes *Q*, not *K*, and the sign of
  *RT* ln(*Q*/*K*) gives the direction. One number: doubling the amount of NO<sub>2</sub> in an
  equilibrium mixture at constant volume multiplies *Q* by a computed factor and makes
  Δ<sub>r</sub>*G* = +*RT* ln(that factor), a definite push back toward N<sub>2</sub>O<sub>4</sub>.
  Removing a product keeps *Q* below *K*, so the reaction keeps running (one sentence; condensing
  ammonia out of the loop is 8.4's In practice, so name it only in passing).
- a **Quick example** (2–5 lines): the pressure factor for the ammonia synthesis. For ideal gases
  *Q* = *Q*<sub>*y*</sub>(*p*/*p*°)<sup>Δ*ν*<sub>g</sub></sup>; with Δ*ν*<sub>g</sub> = −2, at
  equilibrium the mole-fraction quotient must equal *K*(*p*/*p*°)<sup>2</sup>, so at a stated converter
  pressure (200 bar, the value 8.4 uses; put it in the script as a stated typical value) it is a computed
  factor (of order 4 × 10⁴) larger than at 1 bar. What that factor does to the yield is 8.4's. The text
  around the box: *K* is defined at *p*° and so cannot change with *p*; reactions with Δ*ν*<sub>g</sub>
  = 0 do not respond to pressure at all (one example from the registry, or in words); inert gas added at
  constant volume leaves every partial pressure and hence *Q* unchanged, while at constant total
  pressure it dilutes the reacting gases like a drop in pressure (one sentence each).
- a **Common misconception**, worded as the wrong idea: "Many students treat Le Chatelier's principle
  as a law that predicts every shift, so that adding more of a reactant always drives an equilibrium
  toward the products." The reply is a number, the textbook counterexample reasoned through *Q*: for
  the ammonia synthesis at constant *T* and total *p*, adding a little nitrogen raises *Q* (and the
  reaction runs backward, decomposing some ammonia) whenever the nitrogen mole fraction exceeds one
  half, because the added nitrogen also dilutes the hydrogen and the ammonia; give one stated mixture
  (in the script) and the computed fractional rise of *Q*. The principle is a summary of what *Q*
  against *K* usually gives, not a cause. Before the box, state Le Chatelier's principle once, in your
  own words, and `\term` it.
- **The catalyst, as text** (two or three sentences, no box, so that the two misconception topics do
  not stand back to back): a catalyst appears neither among the reactants nor among the products, so
  it changes neither Δ<sub>r</sub>*G*° nor *K*; it speeds the forward and the reverse reaction alike
  (the one forward pointer: *K* is the ratio of the two rate constants, Chapter 10), and a catalyst
  that moved *K* could be switched in and out to run a cycle that turns heat from one reservoir into
  work, which Section 4.3's second law forbids (one clause, cite it). If you find a sourced number that
  makes the catalyst a sharper misconception than Le Chatelier's, you may swap the two (box and text)
  and say so in your note.
- the **van 't Hoff equation**, as text or as a short **Derivation** (your choice; it is two lines from
  `eq-ch05-gtp-ghr`): ln *K* = −Δ<sub>r</sub>*G*°/*RT*, so d ln *K*/d*T* = −(1/*R*)
  d(Δ<sub>r</sub>*G*°/*T*)/d*T* = Δ<sub>r</sub>*H*°/*RT*<sup>2</sup>; then the Math note's slope form and
  the integrated form with constant Δ<sub>r</sub>*H*°. Assumptions stated (standard values at *p*°, so
  the derivative is an ordinary one, as in Section 5.3). Units at the end (K⁻¹ on both sides of the
  differential form; pure numbers in the integrated form). Then one or two sentences: vaporization
  has *K* = *p*\*/*p*°, so this is the Clausius–Clapeyron equation of Section 6.3. The van 't Hoff
  equation itself is exact for *K*; the approximations of Section 6.3 (an ideal vapor, a liquid whose
  volume and pressure dependence are neglected) are exactly the ones that turn *K* into *p*\*/*p*°
  (one clause).
- a **Worked example**: the brown gas in a sealed tube. A tube of N<sub>2</sub>O<sub>4</sub> and
  NO<sub>2</sub> darkens in hot water and pales in ice water, the classic demonstration. From *K* at
  298.15 K and Δ<sub>r</sub>*H*° (registry, recomputed by the chapter rule), find *K* at 0 °C (273 K)
  and 100 °C (373 K) with constant Δ<sub>r</sub>*H*°; what changes is the temperature (§6.9 of the voice
  file). Compare with measured or tabulated values if the registry holds them, and say whether the
  constant-enthalpy estimate is good over this range (Section 3.3's Kirchhoff argument in one clause).
  The question for the reader is direction and size, not composition (8.4). Your turn: the temperature
  at which *K* = 1 (then compare in one bracket with Δ<sub>r</sub>*H*°/Δ<sub>r</sub>*S*°, Section 5.1),
  or *K* at body temperature, whichever reads better;
- **the ammonia trade-off, as text with the figure**: *K* of the ammonia synthesis falls by many
  orders of magnitude between room temperature and 700 K, the converter temperature of Sections 3.3
  and 5.3 (numbers from the JANAF table); converters run hot for speed (Section 5.3 said so) and at high
  pressure to win back part of what the temperature costs (the Quick example's factor). Turn
  Section 5.3's Δ<sub>r</sub>*G*° at 700 K into *K* in one sentence if you like. Compositions: 8.4.

Box count: Quick example, Common misconception, (Derivation), Worked example, at most four, no two of
a type adjacent.

**History.** Optional, two sentences at most: van 't Hoff derived the temperature dependence of *K*
and Le Chatelier stated his principle in the 1880s. Only with checked registry sources (names,
years, publications). No historical image: a portrait is excluded, and no apparatus is involved.

Figures (one, or two at most): (1) ln *K* of the ammonia synthesis against 1/*T* from 298.15 K to
1000 K, points from the registry's JANAF Gibbs energies ("tabulated", not "measured"; JANAF values
are evaluated from measurements and spectroscopy), with the straight line of the integrated van 't Hoff
equation through the 298.15 K point with Δ<sub>r</sub>*H*° at 298.15 K (computed); the converter
temperature 700 K marked, and a secondary note or second axis of temperature in kelvin if it reads
cleanly. Message: ln *K* falls almost linearly with rising temperature, by the slope
−Δ<sub>r</sub>*H*°/*R*, so the exothermic synthesis loses many factors of ten in *K* on the way to the
converter; the slight bend is the temperature dependence of Δ<sub>r</sub>*H*° (Section 3.3). One
message per panel; brand colors for one or two series (`spec/figures_and_accessibility.md` §3). (2)
Optional: a schematic (TikZ) of *Q* and *K* on a logarithmic scale for the ammonia mixture, showing a
compression moving *Q* below *K* and a heating moving *K* below *Q*, if the text needs a picture of
the two levers; skip it if the text carries it. Each figure with caption (finding first,
"tabulated" or "computed"), alt text and long description through `\val`, and CSV of the plotted
data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the direction and Δ<sub>r</sub>*G* after a stated addition or
removal of one species from an equilibrium mixture (*Q* from the change, then the sign); whether
compression favors products for a stated reaction (Δ*ν*<sub>g</sub> from the equation; include one
with Δ*ν*<sub>g</sub> = 0 and one with a solid, CaCO<sub>3</sub>, where only the gas counts); argon
added to an equilibrium mixture at constant volume and at constant pressure; Δ<sub>r</sub>*H*° from
*K* measured at two temperatures (registry pair), and the sign checked against Le Chatelier's summary;
reading Δ<sub>r</sub>*H*° from the slope of ln *K* against 1/*T* (Math skill, if it helps: a slope with
its units); the normal boiling point of a liquid as the temperature where *K* = *p*\*/*p*° = 1, from the
van 't Hoff equation, against Section 6.3's Clausius–Clapeyron result (same number, one sentence on
why). Problems 1–3, for example: show for the ammonia synthesis at constant *T* and *p* that
(∂ ln *Q*/∂*n*<sub>N<sub>2</sub></sub>) is positive exactly when *y*<sub>N<sub>2</sub></sub> > 1/2 (the
misconception box generalized; partial derivative and logarithm rules); the lime kiln: the temperature
at which the equilibrium CO<sub>2</sub> pressure over CaCO<sub>3</sub> and CaO equals the CO<sub>2</sub>
partial pressure of air (registry), from the van 't Hoff equation with constant Δ<sub>r</sub>*H*°,
against Section 5.1's 1 bar crossover, and why the first is lower; the factor by which an
endothermic dissociation with Δ*ν*<sub>g</sub> = +1 responds to heating and to halving the pressure,
compared in one table. Each with a full worked solution whose numbers come from the compute script.
Vary contexts (fertilizer, the atmosphere and smog, building materials, the laboratory demonstration,
biochemistry if a registry pair exists). Avoid equilibrium compositions (8.4), acids, bases and
solubility (8.3), and redoing Section 5.3's Δ<sub>r</sub>*G*° at 700 K.

**Orchestrator note (2026-11-12, after the packet):** Section 7.3 also names a "van 't Hoff equation" (osmotic pressure). Do not use a bare \term{van 't Hoff equation} here; write `\opchemterm{van 't Hoff equation}\index{van 't Hoff equation!temperature dependence of $K$}` so the index keeps the two equations apart.
