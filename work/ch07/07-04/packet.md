# Section packet: 7.4 Phase diagrams of binary mixtures

Chapter 7 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–5 are merged (Chapter 5's chapter editor is still polishing it) and
Chapter 6 is with its section editors; you work only in your sandbox `sandboxes/s74/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 7.1–7.3 and 7.5 are written at the
same time in `sandboxes/s71/`, `s72/`, `s73/` and `s75/`; the orchestrator merges all five into
`book/` afterward. In SB, Chapters 1–5 are real; Chapter 6 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 7.4 *Phase diagrams of binary mixtures*, Chapter 7 *Mixtures and solutions*, the
  fourth of five sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. The outline
  itself calls this section tight (its "Decisions for the editor-in-chief", item 7): seven topics
  in four pages, so every topic gets one figure panel or one number, not both a figure and a box. A
  fair split: about 900 words on the pressure–composition and temperature–composition diagrams of an
  ideal pair, tie lines and the lever rule with its Math note and the Worked example; 400 on
  fractional distillation; 650 on azeotropes with the misconception and the In practice box; 350 on
  partially miscible liquids; 450 on simple eutectics; 450 on the phase rule (Derivation and its
  use on the section's diagrams and on Chapter 6's). If you run long, shorten partially miscible
  liquids to one paragraph with one number, not the phase rule.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 7.4 | Phase diagrams of binary mixtures | 4 | Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes; partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2 | Lever rule as a mass balance |

- **Chapter idea** (the opener stub `SB/src/ch07_opener.tex`, written by the orchestrator; do not
  edit it): "Almost all chemistry happens in mixtures, from blood plasma to a distillation column;
  their thermodynamics rests on one idea, the chemical potential of each component." The
  distillation column of that sentence is yours: equal chemical potentials of each component in the
  liquid and the vapor fix both compositions at each temperature, and a column climbs the diagram
  one step at a time.

## 2. Neighbors

**Who owns what in Chapter 7.** All five sections are written at the same time. In SB, Sections
7.1–7.3 and 7.5 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch07-partial}`, `Section~\ref{sec-ch07-ideal}`,
`Section~\ref{sec-ch07-colligative}` and `Section~\ref{sec-ch07-activities}`, never to their
equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Partial molar volume; chemical potential in a mixture; Gibbs–Duhem equation | 7.1 |
| Mixing functions; Raoult's law *p*<sub>A</sub> = *x*<sub>A</sub>*p*<sub>A</sub>\* and the total vapor pressure of an ideal solution against its composition (the straight lines); *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub>; Henry's law; positive and negative deviations shown, named and explained qualitatively | 7.2 |
| Boiling-point elevation and freezing-point depression of a dilute solution, ln *x*<sub>A</sub> and its small-*x* approximation; osmosis | 7.3 |
| **The vapor's composition *y*<sub>A</sub> over a liquid of composition *x*<sub>A</sub>; pressure–composition diagram with liquid and vapor curves; temperature–composition diagram at fixed pressure; tie lines; the lever rule; fractional distillation and theoretical plates; azeotropes, minimum- and maximum-boiling, tied to positive and negative deviations; partially miscible liquids and the critical solution temperature; simple eutectics (liquidus curves, eutectic point, the salt–water limit of road salt); the phase rule derived and applied, including to one component** | **7.4** |
| Activity and activity coefficient (the numbers behind the deviations); ionic solutions; Debye–Hückel | 7.5 |

So in this section: take Raoult's law and the straight total-pressure line from Section 7.2 (display
the law once, unnumbered, citing the section) and add the vapor. Number the vapor composition
(suggested `eq-ch07-bin-y`), the lever rule (`eq-ch07-bin-lever`) and the phase rule
(`eq-ch07-bin-phaserule`). Do not re-derive Raoult's law or the mixing functions, and do not
quantify deviations with activity coefficients (7.5); in this section an azeotrope follows from a
maximum or minimum in the measured total vapor pressure, shown or described. For the liquidus
curves of the eutectic diagram, the equation ln *x*<sub>A</sub> = −(Δ<sub>fus</sub>*H*/*R*)(1/*T*
− 1/*T*<sub>A</sub>\*) is the freezing-point equation of Section 7.3 before its small-*x*
approximation; cite the section and display it unnumbered, or say in words that each liquidus curve
continues the freezing-point depression of Section 7.3 to high concentrations. Do not re-teach
freezing-point depression.

**Chapter 6** (with its editors; cite only by section label, never its equations, figures or
numbers). 6.1 (`sec-ch06-diagrams`) reads the one-component diagrams and states, in words only and
without the formula or the term "degrees of freedom", that a single phase fills an area, two phases
coexist along a line and three only at a point. Its packet reserved the general phase rule *F* =
*C* − *P* + 2 and the `\term` degrees of freedom for you: derive the rule and show in two sentences
that for one component it gives exactly 6.1's statement. 6.2 (`sec-ch06-criterion`) states that each
substance has the same chemical potential in coexisting phases, the condition your phase-rule count
uses. 6.1 also `\term`s phase, phase diagram, phase boundary, triple point; do not `\term` them.

**Chapters 1–5.** Cite Chapters 1–4 with `\ref`, and Chapter 5 by section label (its equation
labels may change while its chapter editor polishes). Section 1.1 (`sec-ch01-ideal`) gives
*p*<sub>B</sub> = *y*<sub>B</sub>*p* for a gas mixture (`eq-ch01-ide-partial`), which with Raoult's
law gives the vapor's composition; its key idea, verbatim: "At low pressure every gas obeys $pV=nRT$,
whatever its molecules are; in a mixture, each gas contributes a partial pressure in proportion to
its mole fraction." Section 5.1 (`sec-ch05-gibbs`) gives Δ*G* = Δ*H* − *T*Δ*S*, the one line you
need for why two liquids separate on cooling (a positive enthalpy of mixing outweighs the entropy of
mixing, Section 7.2, at low temperature).

- **7.1 Partial molar quantities** (`sec-ch07-partial`, parallel), outline row: "Partial molar
  volume; chemical potential in a mixture; Gibbs–Duhem equation", Math note "Partial derivatives
  at constant composition".
- **7.2 Ideal mixtures and ideal solutions** (`sec-ch07-ideal`, parallel), outline row: "Gibbs
  energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law", Math note
  "*x* ln *x* and why it is negative for 0 < *x* < 1". It `\term`s Raoult's law, ideal solution,
  positive and negative deviation; it does not compute the vapor's composition, which is yours.
- **7.3 Colligative properties** (`sec-ch07-colligative`, parallel), outline row: "Boiling-point
  elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and
  dialysis", Math note "Approximations for small *x*: ln(1 − *x*) ≈ −*x*". Its packet sends the
  question "why does road salt stop working below a certain temperature" to your eutectic.
- **7.5 Real solutions and activities** (`sec-ch07-activities`, parallel), outline row: "Activity
  and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient;
  Debye–Hückel limiting law", Math note "Square roots and log of a power". One pointer from your
  azeotrope paragraph to 7.5, where the deviations get numbers, is natural.

**After this section (forward links).** Pointers to 7.2, 7.3 and 7.5 are fine, one or two each.
Outside Chapter 7 none is needed (`spec/voice_textbook.md` §6.4).

## 3. Prerequisites the reader brings

General chemistry: distillation as a laboratory technique, "like dissolves like", oil and water do
not mix, the 95 percent limit of distilled ethanol perhaps heard of; road salt. Chapter 1: partial
pressures and mole fractions of gases. Chapter 5: Δ*G* = Δ*H* − *T*Δ*S*. Chapter 6: reading a
phase diagram, equal chemical potentials, "line and point" in words. Sections 7.2 and 7.3: Raoult's
law and deviations from it; freezing-point depression.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *n*; *x*<sub>A</sub> for the mole fraction
in a liquid (or solid) phase, *y*<sub>A</sub> in the vapor (§3); *p*<sub>A</sub> the partial pressure
of A (1.1); *μ*<sub>A</sub> **always with a species label** and the phase in parentheses (§3, §8), if
you write it in the phase-rule count; Δ<sub>fus</sub>*H*, Δ<sub>mix</sub>*H* (§1).

**Not in notation.md; use these forms and mention them in your note** (the five Chapter 7 writers
use the same forms; the chapter reader collects one batch):

- **Species labels A and B**, upright, A the more volatile component in vapor–liquid diagrams (say
  which at the start); for named mixtures the formula as the label, *x*<sub>C<sub>6</sub>H<sub>6</sub></sub>.
  The upright subscript A is a label and never the Helmholtz energy.
- **Superscript \* for a pure substance**, continuing Chapter 6's *p*\*: *p*<sub>A</sub>\* the vapor
  pressure of pure A, ***T*<sub>A</sub>\*** the boiling point (or, in the eutectic paragraph, the
  freezing point) of pure A at the pressure of the diagram (`T_\mathrm{A}^*`), the transition named
  in words. **Never** *T*<sub>b</sub>, *T*<sub>f</sub>, *T*<sub>m</sub> (beside the Boyle temperature
  *T*<sub>B</sub>, "final", "molar").
- ***z*<sub>A</sub>** for the overall mole fraction of A in the whole two-phase system (`z_\mathrm{A}`;
  the chemical-engineering form), so that the lever rule reads *n*(l)(*z*<sub>A</sub> −
  *x*<sub>A</sub>) = *n*(g)(*y*<sub>A</sub> − *z*<sub>A</sub>), with *n*(l), *n*(g) the amounts in the
  liquid and the vapor. Collision to report: Section 7.5 writes charge numbers of ions as
  *z*<sub>+</sub>, *z*<sub>−</sub> and Chapter 9 a bare *z* for electrons transferred; none meets
  *z*<sub>A</sub> in one section. If you find the letter confusing, propose the alternative in your
  note, but use *z*<sub>A</sub> in the draft so the chapter stays consistent.
- For **two liquid phases** (partially miscible liquids) or a solid and a liquid, name the phases in
  words ("the water-rich layer") and write their compositions with the phase in parentheses,
  *x*<sub>B</sub>(water-rich); never *α* and *β* as phase labels (*α* is the expansion coefficient of
  Section 2.5, *β* is 1/*k*<sub>B</sub>*T* in Part V), and not primes.
- **The phase rule's letters, as the outline gives them: *F*** the number of degrees of freedom
  (the number of intensive variables that can be changed independently without changing the number
  of phases), ***C*** the number of components, ***P*** the number of phases, all italic. Collisions
  to report: *F* is the Faraday constant (§2; Chapter 9), *C* the third virial coefficient (§3;
  Chapter 1; heat capacities always carry a subscript), and *P* differs from the pressure *p* only
  by case, which a screen reader may not announce. So: never write *p* and *P* in one equation or one
  sentence without naming each in words, write "the number of phases *P*" at every use in prose,
  and write the variant at fixed pressure as *F* = *C* − *P* + 1 with the reason in words, not as a
  new symbol (*F*′ would meet the prime of *B*′, *C*′).
- **Antoine coefficients** (the registry's `antoine_webbook`, log₁₀(*p*/bar) = *A* − *B*/(*T* +
  *C*)) stay inside the compute script: their letters collide with the Helmholtz energy, the virial
  coefficients and your *C*. The text gives vapor pressures as numbers and says that the boiling
  temperatures of mixtures were found numerically.

**Collisions:** *A* is the Helmholtz energy only. *K* does not appear (Chapter 8). *θ* is the
Celsius temperature: write "78.2 °C (351.3 K)" in words with kelvin alongside, without the symbol;
axes in kelvin (`spec/formatting.md` §7), a Celsius secondary axis only if it reads cleanly. *γ* is
not yours. *S* is entropy only.

**Terms** (`\term` once each): pressure–composition diagram (or vapor-pressure diagram),
temperature–composition diagram, tie line, lever rule, fractional distillation, theoretical plate,
azeotrope, partially miscible, critical solution temperature (upper; the lower in a clause),
eutectic (with eutectic point or eutectic composition in the same sentence), liquidus (if used),
phase rule, component, degrees of freedom. Do not `\term` phase, phase diagram, phase boundary,
triple point (6.1), Raoult's law, positive and negative deviation (7.2), freezing-point depression
(7.3).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 7 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch07/registry_values.md`, and the
registry agent's numbers check is `work/ch07/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry: benzene's and ethanol's vapor pressures as WebBook Antoine parameters
(`C6H6.antoine_webbook`, `C2H5OH.antoine_webbook`), water's vapor-pressure curve
(`H2O.vapor_pressure_curve`), enthalpies of fusion of benzene, ethanol and water,
`standards.atm`; toluene (`C7H8`) has only an enthalpy of vaporization. Likely needs, from the
Chapter 7 fill: toluene's vapor pressure (the same source type as benzene's; 7.2 needs it too);
measured temperature–composition (vapor–liquid) data for ethanol–water at 1 atm and the azeotrope's
composition and temperature at two or more pressures (to answer the misconception); one
maximum-boiling azeotrope (hydrochloric acid–water, or acetone–chloroform) with its composition and
temperature; the mutual solubility curve of one partially miscible pair and its upper critical
solution temperature (phenol–water, or hexane–methanol); one simple eutectic system with measured
eutectic temperature and composition and the fusion data of both components (an organic pair whose
liquidus the ideal equation describes well, or a metal pair); the sodium chloride–water eutectic
temperature and composition (and the hydrate that freezes out there); for the In practice box, the
ethanol content of a fermentation broth and the water limit of fuel-grade ethanol (a cited standard).
*R* comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s74-…}` from `compute/ch07/ch07_04.py`. The boiling temperature of an ideal mixture at a fixed
pressure has no closed form: solve *x*<sub>A</sub>*p*<sub>A</sub>\*(*T*) + *x*<sub>B</sub>*p*<sub>B</sub>\*(*T*)
= *p* numerically in the script (bisection or a library root finder), and say in the text that the
curve was found this way (numerical solution is Section 8.4's Math note; one clause here). Round with
the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs (a
composition read off a tie line and an amount from the lever rule are computed from the same numbers
the reader sees). Write 298.15 K only where the exact standard temperature is meant; a converted
temperature keeps the decimals of its input (`spec/formatting.md` §7). Values earlier chapters
printed are recomputed from the registry in your own script, never read from their `\val` keys. In
matplotlib labels write ° as the Unicode character.

## 6. Math to explain at first use

1. **Lever rule as a mass balance** (the outline's Math note), right after the tie line: the amount
   of A in the whole system equals the amount in the liquid plus the amount in the vapor,
   *n z*<sub>A</sub> = *n*(l)*x*<sub>A</sub> + *n*(g)*y*<sub>A</sub>, with *n* = *n*(l) + *n*(g);
   substituting *n* and collecting terms gives *n*(l)(*z*<sub>A</sub> − *x*<sub>A</sub>) =
   *n*(g)(*y*<sub>A</sub> − *z*<sub>A</sub>), which is the balance of a seesaw whose arms are the two
   pieces of the tie line. One to four sentences; the result is numbered in the text after it.
2. **Eliminating *p* between Raoult's and Dalton's laws** to get *y*<sub>A</sub> =
   *x*<sub>A</sub>*p*<sub>A</sub>\*/*p*: one line of algebra in the text, each step named; then one
   sentence on why *y*<sub>A</sub> > *x*<sub>A</sub> for the more volatile component (the ratio of
   vapor pressures).
3. **Counting variables and equations** for the phase rule: explain in the Derivation, in words, why
   the number of free variables is the number of variables minus the number of independent equations
   that link them (one sentence, with a two-unknown, one-equation example if it helps); no Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_04.tex` (reading curves on a diagram, a Worked example built on a figure),
`book/src/ch03_02.tex` (a figure that carries an argument), `book/src/ch05_01.tex` (a table of sign
combinations, Δ*G* = Δ*H* − *T*Δ*S* reasoning), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch01/ch01_04.py` (numerical solution of a cubic in a compute script). For a data plot
with CSV and a long description: `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–5. Binary
phase diagrams are drawn alike in every textbook; draw yours from your own data and computation,
with your own labeling, and do not imitate a commercial figure's layout.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch07_04.tex` | replace the placeholder; starts `\section{Phase diagrams of binary mixtures}\label{sec-ch07-binary}` (numbers as 7.4) |
| `SB/src/ch07_04_exercises.tex` | starts `\exgroup{sec-ch07-binary}`, then exercises and problems |
| `SB/src/ch07_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch07/ch07_04.py` | every number; writes `SB/compute/out/ch07_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch07_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch07/07-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `bin-`: `eq-ch07-bin-…`, `fig-ch07-bin-…`,
`tab-ch07-bin-…`, `ex-ch07-bin-…`, `der-ch07-bin-…`, `exr-ch07-bin-…`. `\val` keys start with
`s74-`. Cross-reference an exercise with `\ref{exr-ch07-bin-…}` (prints as E7.n; it now works in
both editions). Do not edit the chapter file `SB/src/ch07.tex`, the placeholders for 7.1–7.3 and
7.5, the opener, Chapters 1–6, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s74/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch7\.S4|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s74/src/ch07_04.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The lever rule with its two products and the phase-rule count are wide: set them as `align` lines
and check the 320 px reflow. Wait for every build to finish before reporting. Render every figure
and look at it; phase diagrams with tie lines and labels in the regions crowd easily.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Worked example**: a benzene–toluene mixture of stated overall composition heated at 1 atm to a
  temperature between its bubble and dew points (from the figure's computed curves). What changes is
  the temperature (§6.9 of the voice file). Method: the tie line at that temperature gives
  *x*<sub>A</sub> and *y*<sub>A</sub>; the lever rule gives the fraction vaporized. Answer with both
  compositions and the two amounts. Your turn: a second temperature, or the composition of the first
  bubble of vapor when the liquid starts to boil (which is the first step of a distillation);
- a **Common misconception**, worded as the wrong idea: "Many students take an azeotrope to be a
  compound of its two components, because it boils at one temperature without changing its
  composition, as a pure substance does." The reply is a number: the composition of the
  ethanol–water azeotrope shifts with the pressure (registry values at two or more pressures), which
  a compound's composition never does, and it is not a ratio of small whole numbers. An azeotrope is
  the point where the liquid and vapor curves touch, so that the vapor has the same composition as
  the liquid; it follows from the positive deviation of Section 7.2;
- an **In practice** box (`\begin{practice}{…}`): fuel ethanol. A fermentation broth holds a few
  percent of ethanol (registry); distillation enriches it up to, but never past, the azeotrope, so
  the last water is removed by another means (adsorption on molecular sieves, or a third component
  that forms a new azeotrope), because fuel-grade ethanol may hold only a fraction of a percent of
  water (a cited standard). One consequence in one sentence: a better column cannot do it, because
  at the azeotrope the vapor carries no enrichment;
- a **Derivation**: the phase rule. Assumptions first (*C* components, *P* phases in equilibrium, no
  reactions among the components, every component present in every phase; say in one sentence that
  the result holds when a component is absent from a phase, because one variable and one equation
  drop together). Variables: *T*, *p* and *C* − 1 independent mole fractions in each phase, 2 +
  *P*(*C* − 1); equations: equal chemical potential of each component in every pair of phases
  (Section 6.2), *C*(*P* − 1); subtract to get *F* = *C* − *P* + 2. Then in the text: one component
  gives *F* = 3 − *P*, exactly Section 6.1's area, line and point; a binary at fixed pressure has
  *F* = 3 − *P*, so in a two-phase region of a temperature–composition diagram fixing the temperature
  fixes both compositions (the tie line), and at the eutectic point, with three phases, nothing can
  be varied.

Place the boxes so that the Worked example and the Derivation are not back to back. Partially
miscible liquids get one paragraph with one number (the critical solution temperature of one pair
and the compositions of the two layers at one temperature, from the registry) and the reason in
two sentences: below the critical solution temperature a positive enthalpy of mixing outweighs
−*T*Δ<sub>mix</sub>*S*, above it the entropy of mixing wins (Sections 5.1 and 7.2; a lower critical
solution temperature, as for triethylamine and water, in one clause if at all). The eutectic gets
the figure and a paragraph: each liquidus curve is a freezing-point curve of one component, the two
meet at the eutectic point, below which no liquid exists; road salt stops melting ice near the
sodium chloride–water eutectic temperature (registry; say in one clause that the solid there is ice
plus a hydrate of the salt, so the system is not quite a simple eutectic). Distillation gets a
paragraph on the stepped path on the temperature–composition diagram (each step a theoretical
plate), drawn as steps in Figure 1(b) if it stays readable, or described in words.

No historical image. Raoult and Konovalov, Gibbs (for the phase rule) may be named without history;
any date or biographical statement needs a checked registry source.

Figures (two or three): (1) the benzene–toluene pair, two panels: (a) pressure against composition
at one temperature, with the liquid (bubble) line from Raoult's law and the vapor (dew) curve, one tie
line marked; (b) temperature against composition at 1 atm, computed numerically, with one tie line
and, if it stays readable, the steps of a short distillation. Message of (a): the vapor is richer in
benzene than the liquid it leaves; of (b): heating a liquid mixture boils it over a range of
temperatures, and each vaporization and condensation moves the composition toward benzene. Label
the regions (liquid, vapor, liquid + vapor) on the plot. (2) Ethanol–water at 1 atm, measured,
temperature against composition, with the azeotrope marked; message: the liquid and vapor curves
touch at the azeotrope, so distillation stops there. (3) A simple eutectic: the two liquidus curves
computed from the ideal freezing-point equation (Section 7.3) with each component's fusion data,
and the measured eutectic point; message: each component's freezing point falls as the other is
added until both solids freeze out together at the eutectic point. Each figure with caption
(finding first, "measured" for data, "computed" for curves), alt text and long description through
`\val`, and CSV of the plotted data. If the page budget forces a choice, keep (1) and (2), and turn
(3) into numbers in the text.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the vapor's composition over a benzene–toluene liquid of stated
composition at a stated temperature; the amounts of liquid and vapor from the lever rule for a stated
overall composition and tie line (Math skill, if it helps: the lever rule as a mass balance); the
boiling point of a stated benzene–toluene mixture at 1 atm, found by trying temperatures until the
two vapor pressures add up to 1 atm (a table of three or four trials is the solution); the number of
degrees of freedom for water at its triple point, for a salt solution in equilibrium with ice, and
for a two-phase binary liquid at a fixed pressure; the masses of the two layers when stated masses of
phenol and water (or the registry's pair) are mixed at a stated temperature; the lowest temperature
at which sodium chloride can melt ice on a road, and why calcium chloride works at lower temperatures
(its eutectic, if the registry holds it). Problems 1–3, for example: the number of theoretical plates
needed to take a dilute benzene–toluene mixture to a stated purity, by stepping on the computed
diagram (the script does the stepping); how far the ideal eutectic computed from fusion data misses
the measured eutectic point, and what that says about the liquid (one clause pointing to 7.5); the
composition of the ethanol–water azeotrope at a reduced pressure (registry), and what that implies
for reaching pure ethanol by distilling under vacuum. Each with a full worked solution whose numbers come from the
compute script. Vary contexts (refining and fuels, distilled beverages, winter roads, metallurgy and
solders, pharmaceuticals, the laboratory). Avoid activity coefficients (7.5), the mixing functions
themselves (7.2) and dilute-solution colligative formulas (7.3).
