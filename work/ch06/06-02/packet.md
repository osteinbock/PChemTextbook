# Section packet: 6.2 When two phases coexist

Chapter 6 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited, Chapter 4 is with its editors and Chapter 5
is being written; you work only in your sandbox `sandboxes/s62/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 6.1, 6.3 and 6.4 are written at the same time in
`sandboxes/s61/`, `s63/` and `s64/`; the orchestrator merges all four into `book/` afterward. In
SB, Chapters 1–3 are real; Chapters 4 and 5 may still be heading-only placeholders.

## 1. Assignment

- **Section:** 6.2 *When two phases coexist*, Chapter 6 *Phase equilibria of pure substances*,
  the second of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 700 words on why coexisting phases have equal chemical potentials, 900 on
  *μ*<sub>B</sub> against temperature (the slopes −*S*<sub>m</sub>, the plot, why solids melt and
  liquids boil, the Math note), 800 on pressure (the slopes *V*<sub>m</sub>, which way a crossing
  moves, why low pressure favors sublimation), 800 on the neighborhood of a transition
  (Δ<sub>trs</sub>*G* as a straight line in *T*, metastable phases), boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 6.2 | When two phases coexist | 4 | Equal chemical potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope *V*<sub>m</sub>); why solids melt and liquids boil | Comparing slopes of lines |

  The outline writes a bare *μ*; that is its shorthand. Write *μ*<sub>B</sub> or the formula as
  label (notation.md §3, §8; see §4 below).
- **Chapter idea** (the opener stub `SB/src/ch06_opener.tex`, written by the orchestrator; do not
  edit it): "Pressure cookers, freeze-drying, supercritical extraction and the melting of
  glaciers are all read off one diagram." Section 6.1 draws the diagram; this section explains
  why each region belongs to one phase and why the lines lie where the chemical potentials of two
  phases are equal. It is the bridge from Chapter 5's chemical potential to everything else in the
  chapter.

## 2. Neighbors

**Who owns what in Chapter 6.** All four sections are written at the same time. In SB, Sections
6.1, 6.3 and 6.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch06-diagrams}`, `Section~\ref{sec-ch06-boundaries}` and
`Section~\ref{sec-ch06-surfaces}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Phase and phase transition; the diagrams of water, carbon dioxide and carbon; phase boundaries, vapor pressure, boiling point; triple and critical points; supercritical fluids; "two phases along a line, three at a point" in words | 6.1 |
| **Equal *μ*<sub>B</sub> in coexisting phases, from the flow of matter toward lower *μ*<sub>B</sub>; the stable phase as the one with the lowest *μ*<sub>B</sub>; (∂*μ*<sub>B</sub>/∂*T*)<sub>*p*</sub> = −*S*<sub>m</sub> and (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*</sub> = *V*<sub>m</sub> applied to solid, liquid and gas; the plot of *μ*<sub>B</sub> against *T*; why the solid is stable at low *T* and the gas at high *T*; the crossing as the transition temperature; which way pressure moves a crossing (water against an ordinary substance); why a gas line falls below the liquid line at low pressure (sublimation); Δ<sub>trs</sub>*G* ≈ Δ<sub>trs</sub>*S*(*T*<sub>trs</sub> − *T*) near a transition; metastable phases** | **6.2** |
| Clapeyron equation (derived from your equal *μ*<sub>B</sub> along a boundary); slopes of the lines in numbers; Clausius–Clapeyron; boiling point at altitude; pressure melting and skating | 6.3 |
| Surface tension; Laplace pressure; capillary rise; Kelvin equation; nucleation and why supersaturation is needed | 6.4 |

So in this section: number the equality of chemical potentials (suggested `eq-ch06-coe-equal`)
and the two slopes for one phase (`eq-ch06-coe-dmudt`, `eq-ch06-coe-dmudp`), because Sections 6.3
and 6.4 build on them and will cite this section by number until the merge. **Stop before the
Clapeyron equation**: you may say which way a crossing moves when the pressure rises and why (the
phase with the smaller *V*<sub>m</sub> gains), but not how far; d*p*/d*T* or d*T*/d*p* in numbers,
and the step "d*μ*<sub>B</sub>(s) = d*μ*<sub>B</sub>(l) along the line", are Section 6.3's. Do not
draw or describe the phase diagram itself (6.1); cite it. Metastable phases are yours in terms of
*μ*<sub>B</sub> (a supercooled liquid has the higher chemical potential and persists); why it
persists, the barrier to forming a small piece of the new phase, is Section 6.4's: one clause and a
pointer.

**Overlap with Chapters 4 and 5 to avoid** (cite only by section label; their equation labels are
not yet merged):

- 4.2 (`sec-ch04-entropy`) owns Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub> and
  Trouton's rule, and computes the total entropy change when supercooled water freezes (a three-step
  reversible path). Use the entropy of transition by citing 4.2; do not re-derive it, and do not
  redo the supercooled-water entropy bookkeeping: your view of the same event is that
  *μ*<sub>B</sub>(l) exceeds *μ*<sub>B</sub>(s) below the melting point, by about
  Δ<sub>fus</sub>*S* times the supercooling.
- 4.4 (`sec-ch04-thirdlaw`) owns *S*<sub>m</sub>° > 0 and the jump in *S*<sub>m</sub>° between
  phases (its table); you use that order, *S*<sub>m</sub>(s) < *S*<sub>m</sub>(l) <
  *S*<sub>m</sub>(g), citing it.
- 5.1 (`sec-ch05-gibbs`) gives the crossover temperature *T* = Δ*H*/Δ*S* at which Δ*G* changes
  sign, and says in one sentence that it estimates a transition temperature. Do not re-teach it;
  your crossing of two *μ*<sub>B</sub> lines is the picture behind it, and your
  Δ<sub>trs</sub>*G* ≈ Δ<sub>trs</sub>*S*(*T*<sub>trs</sub> − *T*) is the same estimate written
  around the crossing (say so in one sentence).
- 5.3 (`sec-ch05-gtp`) owns (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and (∂*G*/∂*p*)<sub>*T*</sub> = *V*
  and their sizes for one substance in one phase, including *G*<sub>m</sub> of a liquid or solid
  rising almost linearly with pressure, *V*<sub>m</sub>(*p* − *p*°). It was told to leave the
  comparison of phases to you. Take the slopes from 5.3 by citation and state them per mole for
  *μ*<sub>B</sub>; the comparison, the plot with three lines and the crossings are yours.
- 5.4 (`sec-ch05-fugacity`) defines *μ*<sub>B</sub> = *G*<sub>m</sub> for a pure substance and
  shows with one gas in two vessels that matter moves toward lower *μ*<sub>B</sub>; it also gives
  the ideal-gas *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*p*/*p*°). Apply the same argument
  to two phases in a short Derivation; do not repeat the two-vessel story.

- **6.1 Phases and phase diagrams** (`sec-ch06-diagrams`, parallel), outline row: "Phase and phase
  transition; phase diagrams of water, CO<sub>2</sub> and carbon; triple and critical points;
  supercritical fluids", Math note "Reading a log-scaled axis".
- **6.3 Phase boundaries** (`sec-ch06-boundaries`, parallel), outline row: "Clapeyron equation;
  Clausius–Clapeyron equation for vapor pressure; boiling point at altitude; the misconception that
  pressure melting explains ice skating", Math notes "Separating variables; integrating
  d*p*/*p*".
- **6.4 Drops, bubbles, and capillary rise** (`sec-ch06-surfaces`, parallel), outline row:
  "Surface tension; Laplace pressure inside drops and bubbles; capillary rise; the Kelvin equation
  and why nucleation needs supersaturation", Math note "Geometry of a sphere (area, volume, their
  derivatives)". It uses your equal *μ*<sub>B</sub> for a drop and its vapor and your
  "metastable".

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction."
  (*V*<sub>m</sub> = *RT*/*p*, `eq-ch01-ide-vm`, for the molar volume of the vapor.)
- 2.3 (`sec-ch02-heatcap`): "Heat supplied at constant volume equals the change in internal energy
  and at constant pressure the change in enthalpy $H=U+pV$; the heat capacities are the slopes of
  $U$ and $H$ against temperature." Its Math note "derivative as a slope" is the model for yours.
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard
  states; because enthalpy is a state function, they change sign when a process is reversed and add
  as their equations add." Δ<sub>trs</sub>*H*, Δ<sub>vap</sub>*H* = *H*<sub>m</sub>(g) −
  *H*<sub>m</sub>(l), Δ<sub>fus</sub>*H*, their values at the triple point of water.

**After this section (forward links).** Chapter 7 lowers the chemical potential of a solvent by
dissolving a solute and reads freezing-point depression and boiling-point elevation off the same
*μ*<sub>B</sub>–*T* plot (Section 7.3). That is the natural forward pointer, in one sentence at the
end of the *μ*–*T* discussion; at most one outside Chapter 6 (`spec/voice_textbook.md` §6.4).
Pointers to Sections 6.1, 6.3 and 6.4 are fine, one or two each.

## 3. Prerequisites the reader brings

General chemistry: phase changes take up or release heat; Δ*G* = Δ*H* − *T*Δ*S*. Chapter 3:
transition enthalpies. Chapter 4: *S*<sub>m</sub> > 0; the transition entropy; the order of molar
entropies of solid, liquid and gas. Chapter 5: *μ*<sub>B</sub> = *G*<sub>m</sub> for a pure
substance; matter flows to lower *μ*<sub>B</sub>; the two slopes of *G*; the ideal-gas
*μ*<sub>B</sub>(*p*). Section 6.1: what a phase, a phase boundary and a triple point are, and the
shape of water's diagram.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *μ*<sub>B</sub>, the chemical potential, **always
with a species label** (§3, §8; a bare *μ* is the reduced mass of Part III, *μ*<sub>JT</sub> the
Joule–Thomson coefficient). For a generic substance write *μ*<sub>B</sub> (`\mu_\mathrm{B}`), for
water `\mu_\mathrm{H_2O}`, and add the phase in parentheses: *μ*<sub>B</sub>(s),
*μ*<sub>B</sub>(l), *μ*<sub>B</sub>(g); *μ*<sub>B</sub>° for the standard chemical potential (as
5.4 writes it). *S*<sub>m</sub>, *V*<sub>m</sub>, *H*<sub>m</sub> with the phase in parentheses
(`S_\mathrm{m}(\mathrm{l})`, `\Vm(\mathrm{s})`; check that `\Vm` takes an argument cleanly, or write
`V_\mathrm{m}`); *S*<sub>m</sub>° for standard values. Δ<sub>trs</sub>*H*, Δ<sub>trs</sub>*S*,
Δ<sub>fus</sub>, Δ<sub>vap</sub>, Δ<sub>sub</sub> on the Δ (§1; Chapter 3's and 4's forms), and
Δ<sub>trs</sub>*G*, the chemical potential of the new phase minus that of the old, written for
named phases, for example Δ<sub>fus</sub>*G* = *μ*<sub>B</sub>(l) − *μ*<sub>B</sub>(s). The transition
quantities are molar by Chapter 3's convention (Δ<sub>vap</sub>*H* = *H*<sub>m</sub>(g) −
*H*<sub>m</sub>(l)), without a subscript m; say so once if Δ<sub>trs</sub>*V* appears. *p*,
*T*, *p*° = 1 bar, *R*.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 6 writers
use the same forms; the chapter reader collects one batch):

- *T*<sub>trs</sub> for the temperature of a transition, as Section 4.2 writes it
  (`T_\mathrm{trs}`); name which one in words. **Never** *T*<sub>b</sub> (beside the Boyle
  temperature *T*<sub>B</sub>), *T*<sub>f</sub> (f is "final"), *T*<sub>m</sub> (reads as molar),
  or *T*<sub>c</sub> for anything but the critical temperature.
- *p*\* for the vapor pressure of a pure liquid or solid (`p^*`), if you need it; Section 5.4's
  packet deferred the superscript \* to Chapter 7, but Chapter 6 needs it first, and the Chapter 6
  batch proposes it.
- For two generic phases, prefer named phases. If you must be general, write "phase 1" and "phase 2"
  in words or *μ*<sub>B</sub>(1), *μ*<sub>B</sub>(2), as Section 5.4 does for two vessels; do not
  use *α* and *β* as phase labels, because *α* is the expansion coefficient (Section 2.5) and
  *β* is 1/*k*<sub>B</sub>*T* in Part V.

**Collisions:** *S* is entropy and never a supersaturation ratio (6.4 writes *p*/*p*\*). The
superscript ° is only the standard state: the value at a transition is not "°" unless it is at
*p*° = 1 bar (normal boiling points are at 1 atm; say which pressure your data refer to, as 4.2
does). *γ* is not yours. *A* is the Helmholtz energy only.

**Terms** (`\term` once each): metastable (the one new term this section needs; "supercooled" and
"superheated" may be used in plain words). Do not `\term` chemical potential (5.4), phase, phase
boundary, triple point, vapor pressure (6.1), entropy of transition, Trouton's rule (4.2), Gibbs
energy (5.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 6 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch06/registry_values.md`, and the
registry agent's numbers check is `work/ch06/flags_registry.json`. Read **both in full**: a
finding there may concern every section. If either file is missing when you start, say so in your
note and add the values you need yourself, with sources.

Already in the registry, from Chapters 3–5: water's standard molar entropies of liquid and gas at
298.15 K (`H2O.S_298_l`, `S_298_g`), its formation enthalpies, the enthalpies of the three phases
at the triple point (`H2O.saturation_enthalpies`, `ice_enthalpy_triple_point`), heat capacities
(`cp_liquid_298K_1bar`, `cp_liquid_triple_point`, the JANAF gas tables `janaf_table_gas` and
`janaf_gibbs_table_gas`), the residual entropy of ice (`ice_zero_point_entropy`), liquid
densities (`liquid_density_isobar_1bar`, `liquid_density_isotherm_298K`); benzene's enthalpy of
fusion and liquid density. Likely needs, from the Chapter 6 fill: the density of ice Ih at
273.15 K and of liquid water there (for *V*<sub>m</sub>(s) and *V*<sub>m</sub>(l)); the molar
entropy of ice near its melting point (from 4.4's data or a table); the density of one solid that
is denser than its liquid (benzene, or another common substance) for the contrast with water. *R*
comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s62-…}` from `compute/ch06/ch06_02.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs. Write 298.15 K only where the
exact standard temperature is meant, 273.15 K for the normal melting point of water at 1 atm only if
the registry says so; a converted temperature keeps the decimals of its input
(`spec/formatting.md` §7). Values Chapters 4 and 5 also use are recomputed from the registry in your
own script, never read from their `\val` keys.

## 6. Math to explain at first use

1. **Comparing slopes of lines** (the outline's Math note), at the first plot of *μ*<sub>B</sub>
   against *T*: two straight lines that cross separate by the difference of their slopes times the
   distance from the crossing; the steeper-falling line is lower beyond the crossing and higher
   before it; so the phase whose *μ*<sub>B</sub> falls fastest, the one with the largest
   *S*<sub>m</sub>, wins at high temperature. Over a short stretch a curve is close to its tangent
   line, which is why straight lines suffice near a crossing (the derivative as a slope, Section
   2.3). One to four sentences.
2. **The derivative of *μ*<sub>B</sub> with respect to *T* at constant *p* as a slope**, if you
   find the reader needs it again: one clause citing Section 5.3, not a second Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_03.tex` (slopes read as physical quantities, a data figure with CSV and long
description `fig-ch02-cap-gases`, a Derivation box), `book/src/ch03_01.tex` (transitions,
Δ<sub>trs</sub> notation), `book/src/ch02_05.tex` (the latest edited wave-1 section, partial
derivatives in display), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch02/ch02_03.py` and `book/compute/ch03/ch03_03.py` (heat capacities from the
registry, integration over temperature). The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 2–3.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch06_02.tex` | replace the placeholder; starts `\section{When two phases coexist}\label{sec-ch06-criterion}` (numbers as 6.2) |
| `SB/src/ch06_02_exercises.tex` | starts `\exgroup{sec-ch06-criterion}`, then exercises and problems |
| `SB/src/ch06_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch06/ch06_02.py` | every number; writes `SB/compute/out/ch06_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch06_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch06/06-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `coe-`: `eq-ch06-coe-…`, `fig-ch06-coe-…`,
`tab-ch06-coe-…`, `ex-ch06-coe-…`, `der-ch06-coe-…`, `exr-ch06-coe-…`. `\val` keys start with
`s62-`. Do not edit the chapter file `SB/src/ch06.tex`, the placeholders for 6.1, 6.3 and 6.4, the
opener, Chapters 1–5, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s62/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch6\.S2|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s62/src/ch06_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Displays with phase labels in parentheses grow wide; set them as `align` lines and check the
320 px reflow. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: equal chemical potentials at equilibrium. Assumptions first (one pure
  substance, two phases, closed system, constant *T* and *p*). Transferring d*n* from phase 1 to
  phase 2 changes *G* by [*μ*<sub>B</sub>(2) − *μ*<sub>B</sub>(1)] d*n*; at constant *T* and *p*
  a spontaneous change lowers *G* (Section 5.1), so matter moves to the phase of lower
  *μ*<sub>B</sub>, and the two coexist only where the chemical potentials are equal. Cite 5.4 for
  the same step with two vessels; units checked at the end (J mol⁻¹ × mol);
- a **Worked example**: the *μ*<sub>B</sub> lines of water near 1 bar, in numbers. For example,
  from *S*<sub>m</sub> of ice, liquid and vapor, how much *μ*<sub>H<sub>2</sub>O</sub> of each
  phase changes over 10 K, and the gap between liquid and solid 10 K below the melting point,
  Δ<sub>fus</sub>*S* times the supercooling, compared with *RT* at that temperature; or the same
  for liquid and vapor around the boiling point. State the question by what changes (the
  temperature), `spec/voice_textbook.md` §6.9. Your turn on benzene or another substance;
- a **Quick example**: raising the pressure on ice and liquid water at the melting point by a
  chosen amount (for example 100 bar), *V*<sub>m</sub>Δ*p* for each phase in J mol⁻¹: the liquid's
  chemical potential rises less, because water is denser than ice, so the liquid is favored and the
  melting point falls. Which way only; how far is Section 6.3's;
- a **Common misconception**, worded as the wrong idea, for example "Many students expect the
  phase with the strongest attractions between molecules, the one with the lowest enthalpy, to be
  the stable one at every temperature." The reply is the *μ*<sub>B</sub>–*T* plot: the solid has the
  lowest *H*<sub>m</sub> and also the smallest *S*<sub>m</sub>, so its chemical potential falls most
  slowly with temperature and is overtaken, with numbers from the Worked example. Choose another
  only if it is a real one students hold (for example "a liquid at its boiling point has the same
  energy as its vapor").

No In practice box is expected here; an application with a number fits Sections 6.1, 6.3 and 6.4
better. No historical image (6.1 holds the chapter's one candidate).

Figures (one, perhaps two panels): (a) *μ*<sub>H<sub>2</sub>O</sub> of ice, liquid water and water
vapor against temperature at 1 bar from below the melting point to above the boiling point,
computed from the registry (entropies, enthalpies and heat capacities of the three phases, each
curve anchored so that the curves cross at the measured transition temperatures), plotted relative
to one reference value; message: the phase with the lowest chemical potential is stable, and the
order of the slopes (−*S*<sub>m</sub>) makes the solid give way to the liquid and the liquid to the
gas. Mark the two crossings and label the curves directly; the stable phase can be drawn solid and
the metastable stretches dashed, said in the caption. (b) Optional: the same at a pressure below the
triple-point pressure, where the vapor line, lowered by *RT* ln(*p*/*p*°) (Section 5.4's ideal-gas
*μ*<sub>B</sub>), falls below the liquid line everywhere, so ice sublimes; message: at low pressure
the liquid is never the lowest. The curves are nearly straight over this range; say in the caption
how they were computed and that the gas is taken as ideal. Each figure with caption (finding first),
alt text and long description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: by how much *μ*<sub>B</sub> of liquid ethanol and of its
vapor change when warmed by 5 K, from *S*<sub>m</sub>° values, and which falls faster; the chemical
potential gap driving the freezing of water supercooled by a chosen number of kelvin, as
Δ<sub>fus</sub>*S* times the supercooling, and the same for the condensation of steam
superheated by the same amount (larger, because Δ<sub>vap</sub>*S* is larger); which phase of a
substance gains more chemical potential when compressed by 1 kbar, and which way its melting point
therefore moves, for water and for a substance whose solid is denser (Math skill, if it helps:
comparing two slopes); the chemical potential of water vapor at a pressure below the triple point
relative to 1 bar, *RT* ln(*p*/*p*°), against the liquid–solid gap at the same temperature; checking
that Δ<sub>trs</sub>*G* ≈ Δ<sub>trs</sub>*S*(*T*<sub>trs</sub> − *T*) agrees with Δ*H* − *T*Δ*S*
of Section 5.1 at one temperature. Problems 1–3, for example: the *μ*<sub>B</sub> lines of a
substance from its tabulated entropies, and the temperature range over which the straight-line
estimate stays within a chosen fraction of the curved result; why a substance whose triple point
lies above 1 bar (carbon dioxide, Section 6.1) sublimes at 1 bar, argued with the vapor's
*RT* ln(*p*/*p*°); the gap between the chemical potentials of supercooled liquid and solid water at a
temperature reached in clouds, and what it means for the size of the work available to form ice
(no nucleation theory; that is 6.4's). Each with a full worked solution whose numbers come from the
compute script. Vary contexts (weather, food freezing, solvents, geology). Avoid the Clapeyron
equation and boundary slopes in numbers (6.3), reading the diagrams (6.1), surfaces and nucleation
(6.4), and mixtures, colligative properties and the phase rule (Chapter 7).
