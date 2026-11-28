# Section packet: 6.1 Phases and phase diagrams

Chapter 6 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited, Chapter 4 is with its editors and Chapter 5
is being written; you work only in your sandbox `sandboxes/s61/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 6.2, 6.3 and 6.4 are written at the same time in
`sandboxes/s62/`, `s63/` and `s64/`; the orchestrator merges all four into `book/` afterward. In
SB, Chapters 1–3 are real; Chapters 4 and 5 may still be heading-only placeholders.

## 1. Assignment

- **Section:** 6.1 *Phases and phase diagrams*, Chapter 6 *Phase equilibria of pure substances*,
  the first of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 700 words on phase and phase transition (with polymorphs and the forms of carbon),
  1,100 on the phase diagram of water (the three lines, vapor pressure and boiling point, the
  triple point, the backward-leaning melting line, the Math note), 700 on carbon dioxide (dry ice,
  liquid carbon dioxide in a cylinder), 900 on the critical point and supercritical fluids, 600
  on carbon, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 6.1 | Phases and phase diagrams | 5 | Phase and phase transition; phase diagrams of water, CO<sub>2</sub> and carbon; triple and critical points; supercritical fluids | Reading a log-scaled axis |

- **Chapter idea** (the opener stub `SB/src/ch06_opener.tex`, written by the orchestrator; do not
  edit it): "Pressure cookers, freeze-drying, supercritical extraction and the melting of
  glaciers are all read off one diagram." This section draws that diagram for three substances and
  teaches the student to read it; Sections 6.2 and 6.3 explain why its lines lie where they do,
  and Section 6.4 why a new phase is slow to appear.

## 2. Neighbors

**Who owns what in Chapter 6.** All four sections are written at the same time. In SB, Sections
6.2, 6.3 and 6.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch06-criterion}`, `Section~\ref{sec-ch06-boundaries}` and
`Section~\ref{sec-ch06-surfaces}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| **Phase and phase transition; polymorphs (ices, graphite and diamond); the phase diagram as a map of the stable phase in the *p*–*T* plane; phase boundaries as the vapor-pressure, melting and sublimation curves; vapor pressure and boiling point (normal and standard) read off the diagram; triple point; the critical point as the end of the liquid–vapor line and the path around it; supercritical fluids; the diagrams of water, carbon dioxide and carbon; "two phases along a line, three at a point" for one substance, in words** | **6.1** |
| Equal *μ*<sub>B</sub> in coexisting phases; (∂*μ*<sub>B</sub>/∂*T*)<sub>*p*</sub> = −*S*<sub>m</sub> and (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*</sub> = *V*<sub>m</sub> used to compare phases; *μ*<sub>B</sub> against *T* for solid, liquid and gas; why solids melt and liquids boil; which way pressure moves a crossing; Δ<sub>trs</sub>*G* near a transition; metastable phases | 6.2 |
| Clapeyron equation; the slopes of the three lines in numbers; Clausius–Clapeyron and its integrated form; boiling point at altitude and in a pressure cooker; sublimation pressure and freeze-drying in numbers; pressure melting, glaciers and the skating misconception | 6.3 |
| Surface tension; Laplace pressure; capillary rise; Kelvin equation; nucleation and why supersaturation is needed | 6.4 |

So in this section the diagram is **read**, not explained. Say that each region shows the phase
that is stable there and that Section 6.2 gives the criterion (equal chemical potentials), in one
sentence. Describe the slopes qualitatively ("the melting line of water leans backward, so
squeezing ice at constant temperature can melt it") and leave their size to Section 6.3: no
Clapeyron equation, no d*p*/d*T* number, no Clausius–Clapeyron, no ln *p* against 1/*T*. The
general phase rule *F* = *C* − *P* + 2 belongs to Section 7.4; for one substance state the
content in words (a single phase fills an area, two phases coexist along a line, three only at a
point), without the formula and without the word "degrees of freedom" as a `\term`. Why a liquid
can be cooled below its freezing point is Section 6.2's (metastability) and 6.4's (nucleation);
one clause at most here.

**Overlap with Chapter 1 to avoid.** Section 1.4 already `\term`s critical point, critical
temperature and critical constants, draws van der Waals isotherms of carbon dioxide with their
loops (`fig-ch01-vdw-isotherms`), describes condensation at the vapor pressure as a flat stretch
of an isotherm, tabulates critical constants (`tab-ch01-vdw-critical`), and has a Common
misconception box ("any gas turns into a liquid if it is compressed hard enough") that ends by
naming a supercritical fluid in words. Do not re-teach the isotherms, the loops or the
equal-area construction, and do not repeat that misconception. Your job is the other view of the
same point: on the *p*–*T* diagram the liquid–vapor line simply stops at the critical point, so a
liquid can be turned into a gas without ever boiling by going around it. You `\term` supercritical
fluid (1.4 only named it) and give it the numbers that 1.4 did not (density of supercritical carbon
dioxide against its pressure, from the registry isotherm at 320 K). Cite 1.4 for *T*<sub>c</sub>,
*p*<sub>c</sub> and recompute any value you print from the registry in your own script.

- **6.2 When two phases coexist** (`sec-ch06-criterion`, parallel), outline row: "Equal chemical
  potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope *V*<sub>m</sub>);
  why solids melt and liquids boil", Math note "Comparing slopes of lines".
- **6.3 Phase boundaries** (`sec-ch06-boundaries`, parallel), outline row: "Clapeyron equation;
  Clausius–Clapeyron equation for vapor pressure; boiling point at altitude; the misconception
  that pressure melting explains ice skating", Math notes "Separating variables; integrating
  d*p*/*p*". It uses your term "vapor pressure" and your log-axis Math note by citing your section.
- **6.4 Drops, bubbles, and capillary rise** (`sec-ch06-surfaces`, parallel), outline row:
  "Surface tension; Laplace pressure inside drops and bubbles; capillary rise; the Kelvin equation
  and why nucleation needs supersaturation", Math note "Geometry of a sphere (area, volume, their
  derivatives)".

**Chapters 4 and 5** (with their editors or being written; cite only by section label, never their
equations or figures): 4.2 (`sec-ch04-entropy`) entropies of transition Δ<sub>trs</sub>*S* =
Δ<sub>trs</sub>*H*/*T*<sub>trs</sub> and Trouton's rule; 4.3 (`sec-ch04-carnot`) a supercritical
coal-fired power plant, whose steam is above its critical point (a one-clause link back, if you
want it); 4.4 (`sec-ch04-thirdlaw`) the residual entropy of ice; 5.1 (`sec-ch05-gibbs`) the
crossover temperature Δ*H*/Δ*S* at which Δ*G* changes sign, which it applies to melting and
boiling in a sentence; **5.3 (`sec-ch05-gtp`) opens with diamond and graphite: at 298.15 K
diamond has the higher Gibbs energy, and it computes the pressure above which diamond becomes the
stable form (its own registry values `C.Vm_298_s_diamond`, `C.dHf_298_s_diamond`)**. Your carbon
diagram shows that pressure as a point on the graphite–diamond line; cite Section 5.3 for how it
was obtained and do not redo the calculation. 5.4 (`sec-ch05-fugacity`) defines the chemical
potential *μ*<sub>B</sub> = *G*<sub>m</sub> of a pure substance.

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction." It
  defines the kelvin through the triple point of water and `\term`s Celsius temperature *θ*.
- 1.4 (`sec-ch01-vdw`): "Correcting the ideal gas law for the size of molecules and for their
  attractions gives the van der Waals equation, which predicts a critical temperature above which
  no compression produces a liquid." (`fig-ch01-vdw-isotherms`, `tab-ch01-vdw-critical`, the
  historical photograph `fig-ch01-vdw-leiden`.)
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard
  states; because enthalpy is a state function, they change sign when a process is reversed and add
  as their equations add." It `\term`s enthalpy of transition (Δ<sub>trs</sub>*H*), of
  vaporization, fusion and sublimation, gives their values at the triple point of water, and
  defines the normal boiling point in words as the temperature at which the liquid boils under
  1 atm (`tab-ch03-trn-vap`).

**After this section (forward links).** Chapter 7 draws phase diagrams of binary mixtures and
states the phase rule (Section 7.4). At most one forward pointer outside Chapter 6
(`spec/voice_textbook.md` §6.4), and none is needed. Pointers to Sections 6.2–6.4 are fine, one or
two each where the reader would otherwise ask "why".

## 3. Prerequisites the reader brings

General chemistry: solid, liquid and gas; "phase diagram" seen once as a picture, with the
triple point, often without the critical point; water boils at 100 °C. Chapter 1: pressure and
temperature as measured quantities, the ideal gas law, the critical point and supercritical fluid
in words (1.4). Chapter 3: transition enthalpies and the normal boiling point. Chapter 5: the
chemical potential of a pure substance, as a name (5.4). Logarithms: the reader knows log₁₀ from
general chemistry (pH) but may never have read a logarithmic axis.

## 4. Notation (`spec/notation.md`)

**Listed:** *p*, *T*, *V*, *n*; *V*<sub>m</sub> (`\Vm`); *p*<sub>c</sub>, *T*<sub>c</sub>,
*V*<sub>c</sub> for the critical constants (§3, as 1.4 prints them); *p*° = 1 bar (`p^\circ`);
Δ<sub>vap</sub>*H*, Δ<sub>fus</sub>*H*, Δ<sub>sub</sub>*H* and Δ<sub>trs</sub> as Chapter 3
writes them; *μ*<sub>B</sub>, the chemical potential, **always with a species label** (§3, §8:
a bare *μ* is the reduced mass of Part III); you need it at most in one sentence. *θ* is the
Celsius temperature (§1, provisional; 1.1 `\term`s it): write everyday temperatures as
"100 °C (373.15 K)" with K alongside (`spec/formatting.md` §7), and use *θ* only if you write a
Celsius quantity in an equation.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 6 writers
use the same forms; the chapter reader collects one batch):

- ***p*\*** for the vapor pressure of a pure liquid or solid (`p^*`), written as a function where
  the temperature matters, *p*\*(*T*). Section 5.4's packet deferred the superscript \* to
  Chapter 7, but Chapter 6 needs a vapor pressure first; the Chapter 6 batch proposes *p*\* so that
  Chapter 7 can continue it in Raoult's law. Where the pressure on a melting line is meant, it is
  just *p*.
- *T*<sub>trs</sub> for the temperature of a transition, as Section 4.2 writes it
  (`T_\mathrm{trs}`); name which transition in words. **Never** *T*<sub>b</sub> (it sits beside
  the Boyle temperature *T*<sub>B</sub>), *T*<sub>f</sub> (f is "final", Δ<sub>f</sub>
  "formation"), or *T*<sub>c</sub> for anything but the critical temperature.
- The triple point in words with `\val` ("the triple point of water, 273.16 K and …"). If you
  need symbols, propose *T*<sub>tp</sub>, *p*<sub>tp</sub> (upright subscript); not
  *T*<sub>3</sub> or *T*<sub>t</sub>.
- Phase labels in parentheses, (s), (l), (g), as Chapter 3 writes them; name polymorphs in words
  (ice Ih, ice III, graphite, diamond). Do not use *α*, *β* as phase labels: *α* is the expansion
  coefficient (2.5), and the section has named phases throughout.

**Collisions:** *θ* is Celsius here; Section 6.4 uses *θ* for a contact angle, which is allowed
only because the two never meet in one section, so do not mention contact angles. *ρ* for mass
density is not in notation.md; Chapter 1 wrote "amount density" in words. If you print a density
of supercritical carbon dioxide, give it in g mL⁻¹ or mol L⁻¹ with words ("its density is …"),
or propose *ρ* in your note. *Z* is the compression factor (1.3); a comparison of the
supercritical density with the ideal-gas density is *Z*, cite 1.3. *A* is the Helmholtz energy
only. *γ* is not yours (Chapter 2's heat-capacity ratio; 6.4's surface tension).

**Terms** (`\term` once each): phase, phase transition, polymorph (if used), phase diagram, phase
boundary, vapor pressure, boiling point (with normal and standard boiling point at 1 atm and 1 bar
in the same sentence), melting point, sublimation (if not already a term, check
`SB/src/ch03_01.tex`; 3.1 terms the enthalpy of sublimation, not sublimation), triple point,
supercritical fluid. Do not `\term` critical point, critical temperature, critical constants
(1.4), enthalpy of transition or of vaporization, fusion, sublimation (3.1), chemical potential
(5.4), metastable (6.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 6 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch06/registry_values.md`, and the
registry agent's numbers check is `work/ch06/flags_registry.json`. Read **both in full**: a
finding there may concern every section. If either file is missing when you start, say so in your
note and add the values you need yourself, with sources.

Already in the registry: critical constants of water and carbon dioxide (`H2O.Tc`, `pc`,
`CO2.Tc`, `pc`); the triple-point temperature of water (`standards.T_triple_water`); carbon
dioxide's saturation curve from 220 K up (`CO2.saturation_curve`, vapor pressure with liquid and
vapor amount densities) and its 320 K isotherm through the supercritical range
(`CO2.isotherm_320K`, amount density against pressure with NIST phase labels; read its
`phase_note`); molar volumes of graphite and diamond (`C.Vm_298_s`, `C.Vm_298_s_diamond`); the
standard atmosphere (`standards.atm`). Likely needs, from the Chapter 6 fill: the triple-point
pressure of water; the IAPWS equations or tables for water's vapor-pressure, melting and
sublimation curves (for a computed diagram from the triple point to the critical point, and the
melting line of ice Ih up to its meeting with ice III); the triple point of carbon dioxide and its
sublimation curve below it (the sublimation point at 1 atm); the graphite–diamond–liquid triple
point and the graphite–diamond boundary of carbon from a checked source. A carbon diagram drawn
without a sourced boundary is not allowed: if the registry has none, describe carbon's diagram in
words with the few sourced points and Section 5.3's pressure, and say so in your note. Conditions
for the In practice box (supercritical carbon dioxide extraction, for example decaffeination) need
a source in `materials`, or describe them in words without numbers. *R* comes from
`gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, axis ranges, alt text and solutions, reaches the text through
`\val{s61-…}` from `compute/ch06/ch06_01.py`. Round with the shared `sig()` in
`SB/compute/registry.py` (never a local copy); printed results follow from printed inputs. Write
273.16 K for the triple point and 298.15 K only where the exact standard temperature is meant; a
converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values Section
1.4 printed (critical constants) are recomputed from the registry in your own script, never read
from 1.4's `\val` keys; check that they agree.

## 6. Math to explain at first use

1. **Reading a log-scaled axis** (the outline's Math note), at the first diagram with a
   logarithmic pressure axis (water's pressures run from a few hundred pascals at the triple point
   to about two hundred bar at the critical point): equal distances along the axis are equal
   factors, not equal differences; each labeled tick is ten times the one below; a point halfway
   between two ticks is about 3.2 times the lower one (√10), not 5 times; a straight line on such
   an axis is an exponential, which is why the vapor-pressure curve looks straighter than on a
   linear axis. One to four sentences, at the place the reader first needs them. Section 6.3 cites
   it for ln *p*\* against 1/*T*.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_04.tex` (the critical point; a historical photograph with `\figphoto`, caption
finding first, alt text and long description; a misconception box), `book/src/ch03_01.tex`
(transitions, a table), `book/src/ch02_03.tex` (`fig-ch02-cap-gases`, a data plot with CSV and a
long description), their `_exercises.tex` and `_solutions.tex`, and `book/compute/ch01/ch01_04.py`
and `ch01_03.py` (reading NIST isotherms and saturation data from the registry, CSV). The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–3.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch06_01.tex` | replace the placeholder; starts `\section{Phases and phase diagrams}\label{sec-ch06-diagrams}` (numbers as 6.1) |
| `SB/src/ch06_01_exercises.tex` | starts `\exgroup{sec-ch06-diagrams}`, then exercises and problems |
| `SB/src/ch06_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch06/ch06_01.py` | every number; writes `SB/compute/out/ch06_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch06_01_*`; TikZ sources in `SB/figures/src/`; a historical image in `SB/figures/thirdparty/` |
| `work/ch06/06-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `pha-`: `eq-ch06-pha-…`, `fig-ch06-pha-…`,
`tab-ch06-pha-…`, `ex-ch06-pha-…`, `der-ch06-pha-…`, `exr-ch06-pha-…`. `\val` keys start with
`s61-`. Do not edit the chapter file `SB/src/ch06.tex`, the placeholders for 6.2–6.4, the opener,
Chapters 1–5, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s61/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch6\.S1|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s61/src/ch06_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it: phase
diagrams crowd their labels near the triple point, so check that no label touches a line, and that
the figure reads at one-column width (3.25 in) or goes full width.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back. The section introduces no new
quantitative relation, so a Worked example is not required; one that reads numbers off a diagram
and the registry is welcome if it fits the budget. Likely:

- a **Quick example**: reading the water diagram at one condition, for example the state of
  water at the pressure of a freeze-dryer chamber (a sourced condition, or a pressure chosen
  below the triple-point pressure and named as such) when it is warmed from 250 K, and why ice
  there passes straight to vapor; the sublimation pressure itself in numbers is Section 6.3's;
- a **Common misconception**, worded as the wrong idea. Choose one:
  (a) "Many students think a liquid boils at one fixed temperature, water at 100 °C." The reply:
  a liquid boils where its vapor pressure equals the pressure above it; the normal boiling point
  is one point on the vapor-pressure line, read at 1 atm; water at the triple-point pressure
  boils near 273 K, and at the critical pressure near 647 K (numbers from the registry). How far
  altitude lowers it is Section 6.3's; at most one clause here.
  (b) "Many students picture a supercritical fluid as a very hot gas." The reply: its density at
  extraction conditions approaches that of the liquid (from `CO2.isotherm_320K`, against the
  saturated liquid density in `CO2.saturation_curve`), and it dissolves substances as a liquid
  solvent does, while it fills its container as a gas does. Use (b) only if the In practice box is
  not on supercritical carbon dioxide, so that the two do not say the same thing; do not repeat
  1.4's misconception on compression;
- an **In practice** box (`\begin{practice}{…}`): supercritical carbon dioxide as a solvent, for
  example decaffeination of coffee beans or extraction of hops, with the critical point of carbon
  dioxide, the density at an extraction condition from the 320 K isotherm, and the reason it
  leaves no solvent residue (lower the pressure and the fluid becomes a gas). Conditions and
  applications need a `materials` source; without one, use the isotherm and describe the
  application in words;
- optionally, a **historical image** (`spec/figures_and_accessibility.md` §1, §1a): Thomas
  Andrews's isotherms of carbon dioxide (1869), the measurement that established the critical
  point, as a numbered figure with `\figphoto`, **only if** your text already tells that history
  in a sentence or two (Andrews, carbon dioxide, the year, and that above about 31 °C no pressure
  produced a separate liquid), the history has a checked source in the registry's `history`
  section, and the file page shows a license you can verify (an 1869 journal figure should be
  public domain; check the page and look for watermarks). Record it in `SB/registry/images.json`.
  Not a portrait. Chapter 1 already shows a historical photograph near the critical point (the
  Leiden helium liquefier), so make Andrews's figure teach the *p*–*T* view (the flat stretches
  shrinking to the critical point), and if the license cannot be verified propose it in your note
  instead. This is the chapter's one historical image; Sections 6.2–6.4 add none.

Figures (two or three, each one message): (1) the phase diagram of water with a logarithmic
pressure axis from below the triple point to above the critical point, computed from the registry
(IAPWS), with the three lines, the triple point and the critical point marked, and a dashed
horizontal line at 1 atm meeting the normal melting and boiling points; message: three areas, three
lines meeting at one point, and a vapor-pressure line that stops. (2) The phase diagram of carbon
dioxide on the same kind of axis; message: the triple point lies above 1 atm, so at 1 atm the solid
passes straight to vapor (dry ice), and a cylinder at room temperature holds liquid under its vapor
pressure. Water and carbon dioxide may be panels (a) and (b) of one full-width figure, because the
comparison (the leaning of the melting line, the triple point above or below 1 atm) is the point.
(3) Carbon, pressure in GPa on a linear axis against temperature, only from a sourced boundary;
message: diamond is the stable form only at high pressure, and the pressure Section 5.3 computed at
298.15 K lies on the graphite–diamond line. Label regions and points directly, no legend; the
supercritical region is labeled but not fenced by lines, because no phase boundary separates it
from the liquid or the gas (dotted guides at *T*<sub>c</sub> and *p*<sub>c</sub> must be described
as guides, not boundaries, in the caption and long description). Each figure with caption (finding
first, "computed from the IAPWS equations" or "measured"), alt text and long description through
`\val`, and CSV of the plotted data. On a log axis, check that the HTML long description gives
the pressures in numbers, not as positions.

Exercises 4–8, practicing the section's ideas and the log-axis reading inside chemical questions
(a "(Math skill)" label only where it really helps), for example: the phase of water at a few
stated (*T*, *p*) points, read from the diagram and checked against the registry; why dry ice
sublimes at 1 atm and at what pressure liquid carbon dioxide can exist at all; the pressure in a
carbon dioxide cylinder at 298 K and why it does not depend on how full the cylinder is (vapor
pressure from `CO2.saturation_curve`); how many factors of ten separate the triple-point and
critical pressures of water, and the pressure halfway between two labeled ticks (Math skill);
a path that turns liquid water into vapor without boiling, stated as the conditions it passes
through; the density of carbon dioxide at 320 K and a chosen supercritical pressure compared with
the ideal-gas value at the same conditions, as *Z* (Section 1.3); the ratio of the standard and
normal boiling points' pressures and why the two boiling points of water differ by a fraction of
a kelvin (the size of the difference itself is Section 6.3's; give it only from registry data, not
from Clausius–Clapeyron). Problems 1–3, for example: how the density of carbon dioxide at 320 K
changes between 70 and 100 bar compared with the change between 1 and 30 bar, and why this
sensitivity makes supercritical extraction tunable; reading the carbon diagram (if drawn) for the
conditions under which diamond is stable, and why diamonds made under those conditions survive at
room pressure (one sentence: the conversion is slow; no rates); what a sealed tube of water,
filled to its critical density and heated through 647 K, would show (the meniscus fading), from
the registry's critical constants and saturation densities. Each with a full worked solution
whose numbers come from the compute script. Vary contexts (food and pharmaceutical processing,
geology, gas cylinders, power plants, the laboratory). Avoid Clapeyron and Clausius–Clapeyron
(6.3), the *μ*–*T* plot (6.2), surfaces and nucleation (6.4), and mixtures and the phase rule
formula (Chapter 7).
