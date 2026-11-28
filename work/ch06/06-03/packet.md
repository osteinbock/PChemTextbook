# Section packet: 6.3 Phase boundaries

Chapter 6 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited, Chapter 4 is with its editors and Chapter 5
is being written; you work only in your sandbox `sandboxes/s63/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 6.1, 6.2 and 6.4 are written at the same time in
`sandboxes/s61/`, `s62/` and `s64/`; the orchestrator merges all four into `book/` afterward. In
SB, Chapters 1–3 are real; Chapters 4 and 5 may still be heading-only placeholders.

## 1. Assignment

- **Section:** 6.3 *Phase boundaries*, Chapter 6 *Phase equilibria of pure substances*, the third
  of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 900 words on the Clapeyron equation (Derivation, meaning, the slopes of the three
  lines of water in numbers), 900 on the Clausius–Clapeyron equation (approximations, the Math
  notes, the integrated form, the test against measured vapor pressures), 700 on boiling at
  altitude and in a pressure cooker, 700 on pressure melting, glaciers and skating, boxes
  included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 6.3 | Phase boundaries | 4 | Clapeyron equation; Clausius–Clapeyron equation for vapor pressure; boiling point at altitude; the misconception that pressure melting explains ice skating | Separating variables; integrating d*p*/*p* |

- **Chapter idea** (the opener stub `SB/src/ch06_opener.tex`, written by the orchestrator; do not
  edit it): "Pressure cookers, freeze-drying, supercritical extraction and the melting of
  glaciers are all read off one diagram." Section 6.1 draws the lines; this section computes their
  slopes from two measured quantities, the enthalpy and the volume of transition, and with them
  answers three of the four questions of that sentence in numbers: the pressure cooker,
  freeze-drying and the glacier.

## 2. Neighbors

**Who owns what in Chapter 6.** All four sections are written at the same time. In SB, Sections
6.1, 6.2 and 6.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch06-diagrams}`, `Section~\ref{sec-ch06-criterion}` and
`Section~\ref{sec-ch06-surfaces}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Phase and phase transition; the diagrams of water, carbon dioxide and carbon; vapor pressure, boiling point (normal and standard); triple and critical points; supercritical fluids; the log-axis Math note | 6.1 |
| Equal *μ*<sub>B</sub> in coexisting phases; (∂*μ*<sub>B</sub>/∂*T*)<sub>*p*</sub> = −*S*<sub>m</sub>, (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*</sub> = *V*<sub>m</sub> compared across phases; the *μ*<sub>B</sub>–*T* plot; which way pressure moves a crossing (qualitatively); metastable phases | 6.2 |
| **The Clapeyron equation d*p*/d*T* = Δ<sub>trs</sub>*H*/(*T*Δ<sub>trs</sub>*V*), derived from equal *μ*<sub>B</sub> along a boundary; the slopes of the melting, vaporization and sublimation lines in numbers (why melting lines are steep, why water's leans backward, why the sublimation line is steeper than the vaporization line at the triple point); the Clausius–Clapeyron equation for vapor pressure and sublimation pressure, its three approximations and its integrated form; ln *p*\* against 1/*T*; boiling point at altitude and in a pressure cooker; sublimation pressure of ice and freeze-drying; pressure melting under a glacier; the skating misconception** | **6.3** |
| Surface tension; Laplace pressure; capillary rise; Kelvin equation; nucleation and superheating | 6.4 |

So in this section: start from Section 6.2's statement that the chemical potentials of two
coexisting phases are equal (cite the section, display the equality unnumbered) and from the
slopes d*μ*<sub>B</sub> = *V*<sub>m</sub> d*p* − *S*<sub>m</sub> d*T* of each phase (Section 5.3
per mole, Section 6.2 by phase; display once, unnumbered). Number the Clapeyron equation
(suggested `eq-ch06-bnd-clapeyron`), the Clausius–Clapeyron equation (`eq-ch06-bnd-cc`) and its
integrated form (`eq-ch06-bnd-ccint`); Section 6.4 and Chapter 7 will cite them. Take
Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub> from Section 4.2 by citation. Do not
redraw the phase diagram (6.1), and do not re-explain why the stable phase has the lowest chemical
potential (6.2). Superheating and the bumping of a boiling liquid are Section 6.4's (bubbles need
an excess pressure); your boiling point is the equilibrium one.

**Overlap with Chapters 3–5 to avoid** (cite only by section label; their equation labels are not
yet merged): 3.1 owns the transition enthalpies and the normal boiling point in words; 3.3 owns
Kirchhoff's law, which tells how Δ<sub>vap</sub>*H* changes with temperature (one clause where you
explain the curvature of ln *p*\* against 1/*T*; no new derivation). 4.2 owns
Δ<sub>trs</sub>*S* and Trouton's rule, which with your integrated equation estimates a vapor
pressure from a boiling point alone (a good problem; cite 4.2). 5.3 integrates d*p*/*p* for the
ideal-gas Gibbs energy, but Chapter 6 is a new chapter, so your Math note gives the integral again
in a sentence or two (`spec/formatting.md` §5a, first use in each chapter). The van 't Hoff
equation, d ln *K*/d(1/*T*), is Section 8.2's: the vapor pressure is your only "ln of something
against 1/*T*"; no equilibrium constant.

- **6.1 Phases and phase diagrams** (`sec-ch06-diagrams`, parallel), outline row: "Phase and phase
  transition; phase diagrams of water, CO<sub>2</sub> and carbon; triple and critical points;
  supercritical fluids", Math note "Reading a log-scaled axis". It `\term`s vapor pressure and
  boiling point; it says which way water's melting line leans, but not how steeply. If you plot
  *p*\* on a logarithmic axis, cite its Math note in one clause.
- **6.2 When two phases coexist** (`sec-ch06-criterion`, parallel), outline row: "Equal chemical
  potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope *V*<sub>m</sub>);
  why solids melt and liquids boil", Math note "Comparing slopes of lines". It says that pressure
  lowers the melting point of ice, without saying by how much: the "how much" is yours.
- **6.4 Drops, bubbles, and capillary rise** (`sec-ch06-surfaces`, parallel), outline row:
  "Surface tension; Laplace pressure inside drops and bubbles; capillary rise; the Kelvin equation
  and why nucleation needs supersaturation", Math note "Geometry of a sphere (area, volume, their
  derivatives)".

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction."
  (*V*<sub>m</sub> = *RT*/*p*, `eq-ch01-ide-vm`, the vapor's molar volume in Clausius–Clapeyron.)
- 1.4 (`sec-ch01-vdw`): the critical point, where the vapor and liquid become one phase and the
  enthalpy of vaporization falls to zero; the reason the Clausius–Clapeyron approximation fails near
  it (one clause).
- 2.2 (`sec-ch02-work`) and 2.4 (`sec-ch02-adiabatic`): ∫d*x*/*x* = ln *x* and the rules for
  logarithms (2.2's Math notes); separating variables (2.4's Math note, `der-ch02-adi-rev`). Your
  Math notes repeat them briefly for Chapter 6, citing those sections.
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard
  states; because enthalpy is a state function, they change sign when a process is reversed and add
  as their equations add." Δ<sub>vap</sub>*H*, Δ<sub>fus</sub>*H*, Δ<sub>sub</sub>*H* =
  Δ<sub>fus</sub>*H* + Δ<sub>vap</sub>*H* at the triple point of water (`eq-ch03-trn-sub`), the
  table of enthalpies of vaporization at the normal boiling point (`tab-ch03-trn-vap`).
- 3.3 (`sec-ch03-calorimetry`): "A calorimeter turns a temperature rise into a reaction energy,
  $\Delta U$ at constant volume and $\Delta H$ at constant pressure, and Kirchhoff's law carries
  $\Delta_\mathrm{r}H^\circ$ to other temperatures through the reaction heat capacity." Its
  *T*<sub>1</sub>, *T*<sub>2</sub> are the model for your two temperatures.

**After this section (forward links).** Chapter 7 uses the Clausius–Clapeyron equation for
boiling-point elevation (Section 7.3) and vapor pressures for Raoult's law (Section 7.2). At most
one forward pointer outside Chapter 6 (`spec/voice_textbook.md` §6.4); none is needed. Pointers to
Sections 6.1, 6.2 and 6.4 are fine, one or two each.

## 3. Prerequisites the reader brings

General chemistry: water boils at a lower temperature on a mountain; vapor pressure rises steeply
with temperature; the Clausius–Clapeyron equation may have been seen as a formula to plug into,
without its approximations. Chapter 1: the ideal gas law. Chapter 2: separating variables,
∫d*x*/*x*, the power rule for integrals. Chapter 3: transition enthalpies, Kirchhoff's law.
Chapter 4: Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub>, Trouton's rule. Chapter 5:
d*G* = *V* d*p* − *S* d*T*, *μ*<sub>B</sub> = *G*<sub>m</sub>. Sections 6.1 and 6.2: the
diagram, vapor pressure, boiling point, equal chemical potentials.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *R*; *μ*<sub>B</sub> **always with a
species label** and the phase in parentheses, *μ*<sub>B</sub>(l), *μ*<sub>B</sub>(g) (§3, §8);
*S*<sub>m</sub>, *V*<sub>m</sub>, *H*<sub>m</sub> with the phase in parentheses; process
subscripts on the Δ: Δ<sub>trs</sub>*H*, Δ<sub>trs</sub>*S*, Δ<sub>trs</sub>*V* and
Δ<sub>vap</sub>, Δ<sub>fus</sub>, Δ<sub>sub</sub> (§1; Chapter 3's and 4's forms). Transition
quantities are molar by Chapter 3's convention (Δ<sub>vap</sub>*H* = *H*<sub>m</sub>(g) −
*H*<sub>m</sub>(l)), so Δ<sub>trs</sub>*V* = *V*<sub>m</sub>(new phase) − *V*<sub>m</sub>(old
phase) in m³ mol⁻¹; say this once, because the units of the Clapeyron slope depend on it.
*T*<sub>1</sub>, *T*<sub>2</sub> for two temperatures (3.3's form). *p*° = 1 bar; ° only for
standard states.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 6 writers
use the same forms; the chapter reader collects one batch):

- ***p*\*** for the vapor pressure of the pure liquid (or the sublimation pressure of the pure
  solid), `p^*`, written as a function where two temperatures meet: *p*\*(*T*<sub>1</sub>),
  *p*\*(*T*<sub>2</sub>), never *p*\*<sub>1</sub> or *p*<sub>1</sub>\*. The Clapeyron equation is
  written with a plain *p*, because it holds on every boundary, the melting line included; the
  Clausius–Clapeyron equation with *p*\*, because it is about the vapor pressure. Section 5.4's
  packet deferred the superscript \* to Chapter 7; Chapter 6 needs it first and proposes it.
- *T*<sub>trs</sub> for the temperature of a transition, as Section 4.2 writes it; name the
  transition in words. **Never** *T*<sub>b</sub> (beside the Boyle temperature *T*<sub>B</sub>),
  *T*<sub>f</sub> (f is "final"), *T*<sub>m</sub>, or *T*<sub>c</sub> for anything but the critical
  temperature.
- *ρ* for mass density, *g* for the acceleration of free fall (registry `standards.g_n`), *h* for
  the thickness of an ice sheet or a height, if you write the weight of a column, *ρgh*
  (hydrostatic pressure, explained in one clause where you use it). These are shared with Section
  6.4, which proposes them: *h* is the Planck constant in notation.md §2 and *g* the degeneracy or
  *g*-factor, neither of which appears in Part I. Otherwise write the thickness and the pressure in
  words with `\val`.

**Collisions:** subscript f is "final" and Δ<sub>f</sub> "formation": use *T*<sub>1</sub>,
*T*<sub>2</sub> (not *T*<sub>i</sub>, *T*<sub>f</sub>) in the integrated equation. *θ* is the
Celsius temperature (1.1); write everyday temperatures as "121 °C" in text with kelvin alongside,
and do not introduce a symbol for them. *A* is the Helmholtz energy only: write the blade's contact
area in words. *S* is entropy only. *K* does not appear (Chapter 8). *γ* is not yours.

**Terms** (`\term` once each): Clapeyron equation, Clausius–Clapeyron equation, sublimation
pressure (if 6.1 has not used it; check its outline row: 6.1 terms vapor pressure and boiling
point). Do not `\term` vapor pressure, boiling point, triple point (6.1), enthalpy of
vaporization (3.1), entropy of transition, Trouton's rule (4.2), metastable (6.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 6 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch06/registry_values.md`, and the
registry agent's numbers check is `work/ch06/flags_registry.json`. Read **both in full**: a
finding there may concern every section. If either file is missing when you start, say so in your
note and add the values you need yourself, with sources.

Already in the registry: water's saturation data at the triple point, 298.15 K and the normal
boiling point (`H2O.saturation_enthalpies`: *p*\* in bar and the molar enthalpies of the coexisting
liquid and vapor, so Δ<sub>vap</sub>*H* at each), the enthalpy of ice at the triple point
(`ice_enthalpy_triple_point`, per kilogram), liquid densities; carbon dioxide's saturation curve
and enthalpy of sublimation (`CO2.saturation_curve`, `CO2.dHsub`); benzene's and ethanol's
enthalpies of vaporization and fusion; `standards.g_n`, `standards.atm`; the US standard atmosphere
(`materials.us_standard_atmosphere`, with its lapse rate and constants, from which the compute
script finds the pressure at an altitude; give the reader the pressure, not the formula). Likely
needs, from the Chapter 6 fill: water's vapor pressure from the triple point to near the critical
point (IAPWS, for the figure and the test of the approximation); the densities of ice Ih and liquid
water at the melting point; the sublimation pressure of ice at a freeze-dryer shelf temperature
(IAPWS) to test your estimate; the altitude of the place in your Worked example (a source in
`materials`); the gauge pressure of a pressure cooker (a cited standard or manufacturer
document); the thickness of an ice sheet (a cited survey). For the skating misconception, a
skater's mass and the contact area of a blade are chosen conditions: put them in the compute script
as stated assumptions, say in the text that they are typical values, and keep them round, or take
them from a registry source. *R* comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s63-…}` from `compute/ch06/ch06_03.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Write 298.15 K only where the exact standard temperature is meant;
a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values Chapters
3 and 4 printed are recomputed from the registry in your own script, never read from their `\val`
keys.

## 6. Math to explain at first use

1. **Separating variables** (the outline's Math note), at the step from d*p*/d*T* =
   *p*Δ<sub>vap</sub>*H*/(*RT*<sup>2</sup>) to d*p*/*p* = (Δ<sub>vap</sub>*H*/*R*)
   d*T*/*T*<sup>2</sup>: gather every *p* with d*p* on one side and every *T* with d*T* on the
   other, then integrate each side between its own limits (Section 2.4 did the same for an
   adiabat; cite it). One or two sentences.
2. **∫d*p*/*p* = ln(*p*<sub>2</sub>/*p*<sub>1</sub>)** (the outline's Math note), in the same
   place: the integral of 1/*x* is ln *x*, and the difference of two logarithms is the logarithm of
   the ratio (Section 2.2). With it, in one clause, **∫d*T*/*T*<sup>2</sup> = −1/*T***, by the power
   rule read backward (Section 2.3). If the two notes fit in four sentences, make them one Math
   note; never restate the step in the text afterward.
3. **A logarithmic axis or ln *p*\* against 1/*T***: why the integrated equation is a straight line
   when ln *p*\* is plotted against 1/*T*, with slope −Δ<sub>vap</sub>*H*/*R*; one sentence in the
   text, not a Math note. Reading a log axis is Section 6.1's Math note; cite it in one clause.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (integrating d*p*/*p* with its Math notes, a Derivation),
`book/src/ch02_04.tex` (separating variables in a Derivation, `align` for two-line equations),
`book/src/ch03_03.tex` (two temperatures, a Worked example with Your turn), their
`_exercises.tex` and `_solutions.tex`, and `book/compute/ch03/ch03_03.py` and
`book/compute/ch02/ch02_04.py`. For a data plot with CSV and a long description:
`fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 2–3. The voice file's §5 sample includes a story
about cooking at high altitude; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch06_03.tex` | replace the placeholder; starts `\section{Phase boundaries}\label{sec-ch06-boundaries}` (numbers as 6.3) |
| `SB/src/ch06_03_exercises.tex` | starts `\exgroup{sec-ch06-boundaries}`, then exercises and problems |
| `SB/src/ch06_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch06/ch06_03.py` | every number; writes `SB/compute/out/ch06_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch06_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch06/06-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `bnd-`: `eq-ch06-bnd-…`, `fig-ch06-bnd-…`,
`tab-ch06-bnd-…`, `ex-ch06-bnd-…`, `der-ch06-bnd-…`, `exr-ch06-bnd-…`. `\val` keys start with
`s63-`. Do not edit the chapter file `SB/src/ch06.tex`, the placeholders for 6.1, 6.2 and 6.4, the
opener, Chapters 1–5, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s63/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch6\.S3|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s63/src/ch06_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Clapeyron equation with its two forms and the integrated Clausius–Clapeyron equation are wide:
set them as `align` lines and check the 320 px reflow. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: the Clapeyron equation. Assumptions first (one pure substance, two phases in
  equilibrium, moving along their boundary). Equal chemical potentials at every point of the line
  (Section 6.2) mean equal changes, d*μ*<sub>B</sub>(1) = d*μ*<sub>B</sub>(2); writing each as
  *V*<sub>m</sub> d*p* − *S*<sub>m</sub> d*T* and collecting terms gives d*p*/d*T* =
  Δ<sub>trs</sub>*S*/Δ<sub>trs</sub>*V*, and Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T* (Section
  4.2) gives the usual form. Units checked at the end (J mol⁻¹ over K m³ mol⁻¹ is Pa K⁻¹). The
  Clausius–Clapeyron step, with its three approximations stated one by one (the liquid's molar
  volume neglected beside the vapor's, the vapor ideal, Δ<sub>vap</sub>*H* constant over the
  range), follows in the text with the Math note, or closes the same box if it reads better;
- a **Worked example**: the boiling point of water at an altitude, for example a city such as
  Denver or La Paz (altitude from a registry source), with the pressure there from the US standard
  atmosphere, the integrated Clausius–Clapeyron equation from the normal boiling point, and a
  check against the measured vapor-pressure curve (IAPWS). State the question by what changes (the
  pressure, set by the altitude), `spec/voice_textbook.md` §6.9. Your turn: the temperature inside a
  pressure cooker, if the In practice box does not use it, or another place;
- a **Common misconception**, worded as the wrong idea: "Many people explain the glide of an ice
  skate by the pressure of the blade melting the ice beneath it." The reply is a number: the
  Clapeyron slope of the ice–water line lowers the melting point by only a fraction of a kelvin to a
  few kelvin under a skater's weight on a blade (chosen typical mass and contact area, stated as
  such), while skating works on ice tens of kelvin below its melting point. What does make ice
  slippery, friction warming the contact and a thin liquid-like layer on the ice surface that
  exists below the melting point, is stated in one or two plain sentences without attribution
  phrases ("scientists believe" is banned, `spec/style_guide.md` §8) and without more certainty than
  the physics has; if the registry holds a review source for it, fine, otherwise keep it to what the
  numbers show. Then the contrast that pressure melting is real where the pressure is large: the
  base of a thick ice sheet (a number, with *ρgh*), which is the glacier of the chapter idea;
- an **In practice** box (`\begin{practice}{…}`): the pressure cooker, its gauge pressure from a
  source, the absolute pressure, and the boiling temperature from the integrated equation, with the
  one consequence that matters (cooking times fall because the water is hotter). Or freeze-drying:
  the sublimation pressure of ice at a shelf temperature, from Δ<sub>sub</sub>*H*, against the
  chamber pressure, which must lie below it; if you choose freeze-drying here, put the pressure
  cooker in an exercise, and the other way around.

No historical image (6.1 holds the chapter's one candidate). Clapeyron and Clausius may be named
as the namesakes of the equations without history; any date or biographical statement needs a
checked registry source.

Figures (one or two): (1) the vapor pressure of water, measured (IAPWS), plotted as ln(*p*\*/*p*°)
against 1/*T* from the triple point toward the critical point, with the straight line of the
integrated Clausius–Clapeyron equation through the normal boiling point using Δ<sub>vap</sub>*H*
there; message: the line is nearly straight over the everyday range and bends away where
Δ<sub>vap</sub>*H* falls toward the critical point. Mark the normal boiling point and one or two
everyday temperatures; give the temperature in kelvin on a secondary top axis only if it reads
cleanly. (2) Optional: the slopes of the three lines of water at the triple point in numbers, as a
small table rather than a figure (melting line in bar per kelvin, negative; vaporization and
sublimation lines in pascals per kelvin, with the sublimation line the steeper), because a diagram
on a log axis hides how steep the melting line is. Each figure with caption (finding first,
"measured" for the IAPWS curve, "computed" for the line), alt text and long description through
`\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the slope d*T*/d*p* of the melting line of ice in kelvin
per bar, and the pressure that lowers the melting point by one kelvin; the same slope for a
substance whose solid is denser than its liquid (benzene, from registry densities), with its sign;
the enthalpy of vaporization of ethanol or benzene from its vapor pressures at two temperatures
(registry); the temperature in a pressure cooker or the sublimation pressure of ice in a
freeze-dryer (whichever the In practice box did not use); the vapor pressure of a liquid at 298 K
estimated from its normal boiling point alone with Trouton's rule (Section 4.2) and compared with the
measured value (Math skill, if it helps: separating variables and the integral of d*p*/*p*); the
pressure-melting point at the base of an ice sheet of a cited thickness; why the sublimation line of
carbon dioxide is steeper than its vaporization line at the triple point, from Δ<sub>sub</sub>*H*
and Δ<sub>vap</sub>*H*. Problems 1–3, for example: how far the integrated Clausius–Clapeyron
equation, anchored at the normal boiling point, misses the measured vapor pressure of water at
298.15 K and near 500 K, and which of the three approximations is to blame at each (Kirchhoff's law,
Section 3.3, for the changing Δ<sub>vap</sub>*H*); the skater with the blade's contact area halved
on an edge, and the temperature below which pressure melting could not work even then; the
temperature of the triple point of carbon dioxide estimated from where its integrated sublimation
and vaporization lines cross, against the registry value. Each with a full worked solution whose
numbers come from the compute script. Vary contexts (cooking, food and pharmaceutical
freeze-drying, glaciology, sports, the laboratory, weather). Avoid the diagrams themselves (6.1),
the *μ*<sub>B</sub>–*T* plot (6.2), bubbles, drops and superheating (6.4), and mixtures,
boiling-point elevation and *K* (Chapters 7 and 8).
