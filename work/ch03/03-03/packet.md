# Section packet: 3.3 Calorimetry and Kirchhoff's law

Sprint wave 2, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 1 and 2 are written and edited; you work only in your sandbox
`sandboxes/s33/` (called SB below), a copy of `book/` prepared by the orchestrator. Sections 3.1
and 3.2 are written at the same time in `sandboxes/s31/` and `sandboxes/s32/`; the orchestrator
merges all three into `book/` afterward.

## 1. Assignment

- **Section:** 3.3 *Calorimetry and Kirchhoff's law*, Chapter 3
  *Thermochemistry*, the last section of the chapter.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Not a floor, but aim for the target: in wave 1 four of six writers ended below the lower
  edge. A fair split is about 1,100 words on bomb and constant-pressure calorimetry, 800 on
  differential scanning calorimetry, 1,100 on Kirchhoff's law with its Math note, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 3.3 | Calorimetry and Kirchhoff's law | 4 | Bomb and constant-pressure calorimetry; differential scanning calorimetry (protein unfolding); Kirchhoff's law | Integrating Δ*C*<sub>*p*</sub>(*T*) |

- **Chapter idea:** the energy content of fuels and foods, and the heat a reactor must remove,
  come from a short table of formation enthalpies. This section shows where the numbers in that
  table come from (calorimeters) and how to carry them from 298.15 K to the temperature at which a
  reactor or a cell actually runs. The opener is `SB/src/ch03_opener.tex` (an orchestrator stub);
  do not edit it.

## 2. Neighbors

**Who owns what in Chapter 3.** All three sections are written at the same time. In SB, Sections
3.1 and 3.2 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch03-transitions}` and `Section~\ref{sec-ch03-formation}`, never to their
equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Standard state, *p*°, the one mention of the plimsoll ⦵, the conventional temperature | 3.1 |
| Enthalpies of vaporization, fusion and sublimation (at one temperature each) | 3.1 |
| Reaction enthalpy per mole of reaction; *ν*<sub>B</sub> and the Math note on signed sums; the term "standard enthalpy of combustion" | 3.1 |
| Hess's law; **Δ<sub>r</sub>*H* = Δ<sub>r</sub>*U* + Δ*ν*<sub>g</sub>*RT*** (derived there) | 3.1 |
| Δ<sub>f</sub>*H*°, Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), tables, fuel values, bond enthalpies | 3.2 |
| **Calorimeters: bomb (constant volume), constant pressure, calibration, DSC; temperature dependence of any Δ*H* (Kirchhoff's law, Δ<sub>r</sub>*C*<sub>*p*</sub>°); the ammonia synthesis at reactor temperature** | **3.3** |

So in this section: you **use** the relation between Δ<sub>r</sub>*H* and Δ<sub>r</sub>*U* to turn
a bomb measurement into an enthalpy, stated in one line with "Section 3.1" and its assumptions
(gases ideal, volumes of condensed phases neglected), without deriving it; you **use**
Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B) to get the starting value at 298.15 K, in
one line with "Section 3.2". The sign convention of *ν*<sub>B</sub> is Section 3.1's Math note; your
own Math note is the integral of Δ*C*<sub>*p*</sub>(*T*), not the sum. When the editor merges the
chapter, these one-line statements will gain equation references; write them so that a reference
can be added without rewording.

- **3.1 Transition and reaction enthalpies** (`sec-ch03-transitions`, parallel), outline
  row: "Standard states; enthalpies of transition; reaction enthalpy; Hess's law;
  Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U*", Math note "Stoichiometric sums with signed
  coefficients".
- **3.2 Standard enthalpies of formation** (`sec-ch03-formation`, parallel), outline row:
  "Δ<sub>r</sub>*H*° from Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits
  (misconception: breaking bonds releases energy)". It treats fuel and food values per gram and
  an industrial reaction other than ammonia at 298.15 K.

**Chapter 2, Key ideas verbatim** (all real in SB; cite with `\ref`):

- 2.1 Systems, work and heat (`sec-ch02-systems`): "Energy crosses the boundary of a closed
  system only as heat or as work; the change in internal energy is their sum, $\Delta U=q+w$,
  although $q$ and $w$ themselves depend on the path."
- 2.2 Expansion work and reversibility (`sec-ch02-work`): "The work a gas does while expanding
  depends on the path; of all isothermal expansions between two states, the reversible one,
  during which the external pressure matches the gas pressure at every stage, yields the most
  work."
- 2.3 Heat capacity and enthalpy (`sec-ch02-heatcap`): "Heat supplied at constant volume equals
  the change in internal energy and at constant pressure the change in enthalpy $H=U+pV$; the
  heat capacities are the slopes of $U$ and $H$ against temperature."
- 2.4 Adiabatic processes (`sec-ch02-adiabatic`; renamed by the editor-in-chief, 2026-11-12): "In an
  adiabatic change the work alone changes the internal energy, so a gas warms when compressed and
  cools when it does work as it expands; on a reversible path an ideal gas keeps $pV^\gamma$
  constant."
- 2.5 How internal energy and enthalpy depend on conditions (`sec-ch02-dependence`): "In a real
  substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a throttled
  real gas changes its temperature because its enthalpy depends on pressure."

**Chapter 2 did much of your groundwork; build on it, do not repeat it.** Section 2.3 has
Δ*U* = *q*<sub>*V*</sub> (`eq-ch02-cap-qv`, already mentions "a reaction in a closed steel
vessel"), Δ*H* = *q*<sub>*p*</sub> (`eq-ch02-cap-qp`), *C*<sub>*p*</sub> as the slope of *H*
(`eq-ch02-cap-cp`), the heat-capacity polynomial (`eq-ch02-cap-poly`, coefficients in
`tab-ch02-cap-coeffs`), Δ*H* as the integral of *C*<sub>*p*</sub> (`eq-ch02-cap-dh-int`), the
integrated polynomial (`eq-ch02-cap-dh-poly`), the Worked example on heating CO2
(`ex-ch02-cap-co2`), and a Math note with the power rule. Kirchhoff's law is `eq-ch02-cap-dh-int`
applied to the difference between products and reactants, and its polynomial form is
`eq-ch02-cap-dh-poly` with each coefficient replaced by its signed sum Σ*ν*<sub>B</sub>*c*<sub>*k*</sub>(B):
say that and cite those equations rather than integrating the polynomial again. Section 2.3 also
has the misconception "Δ*H* is the heat in any process" and Section 2.1 the "heat in a body"
one; yours is different (§10). Section 2.1 writes electrical work in words, as voltage times
current times time; do the same for electrical calibration (no symbols for current or voltage,
which are only proposed in the Chapter 2 batch).

**After Chapter 3 (do not teach):** Sections 4.2 and 4.4 (entropies from heat capacities:
no ∫*C*<sub>*p*</sub>/*T* here); Section 8.2 (the van 't Hoff equation and the temperature
dependence of *K*: the DSC peak shape comes from an equilibrium between folded and unfolded
protein, but do not derive it or write an equilibrium constant; one sentence that the shape
follows from a two-state model is enough). Quantum ideas stay qualitative
(`spec/style_guide.md` §1): "unfolding exposes nonpolar groups to water, which raises the heat
capacity" is the level. At most one forward pointer outside Chapter 3, and preferably none
(`spec/voice_textbook.md` §6.4).

## 3. Prerequisites the reader brings

General chemistry: coffee-cup calorimetry with *q* = *mc*Δ*T*, which this section restates with
the book's symbols (a heat capacity times a temperature change, not *c* for specific heat;
see §4). Chapter 1: the ideal gas law (`eq-ch01-ide-law`). Chapter 2 as above, plus
`eq-ch02-sys-firstlaw`, `eq-ch02-cap-h`, `eq-ch02-cap-cpcv`, `der-ch02-cap-cpcv`. Section 3.1
(by number): standard state, reaction enthalpy, *ν*<sub>B</sub>, Δ<sub>r</sub>*H* versus
Δ<sub>r</sub>*U*, transition enthalpies. Section 3.2 (by number): Δ<sub>f</sub>*H*° and the sum.

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *U*, *H*, *q*, *w*, *q*<sub>*V*</sub>, *q*<sub>*p*</sub>,
*C*<sub>*p*</sub>, *C*<sub>*V*</sub>, *C*<sub>*p*,m</sub>, subscripts i and f, Δ<sub>r</sub>*H*°,
Δ<sub>r</sub>*U*, Δ<sub>f</sub>*H*° (§1, §3); *ν*<sub>B</sub> signed stoichiometric number (§3).
Mass *m* and molar mass *M* as Chapter 1 prints them (pending in the Chapter 1 batch, usable).
The reduced temperature *τ* = *T*/(1000 K) and the coefficients *c*<sub>0</sub>, *c*<sub>1</sub>,
*c*<sub>2</sub>, *c*<sub>3</sub>, *c*<sub>−2</sub> exactly as Section 2.3 prints them (pending in
`spec/notation.md` §9 and the Chapter 2 batch, which already names Kirchhoff's law in Section 3.3
as a use); for the reaction write Δ*c*<sub>*k*</sub> = Σ*ν*<sub>B</sub>*c*<sub>*k*</sub>(B) and
propose it in your note.

**Standard state:** superscript ° written `^\circ`, as in `\Delta_\mathrm{r}H^\circ(T)` and
`\Delta_\mathrm{r}C_p^\circ`, the form all three Chapter 3 writers use, so that the editor can
change it globally; no macro exists and you do not define one. No plimsoll here (Section 3.1 has
the book's one mention).

**Not in notation.md, propose in your note** (Sections 3.1 and 3.2 use the same forms):
Δ<sub>c</sub>*H*°, Δ<sub>c</sub>*U* for combustion (`\Delta_\mathrm{c}U`); Δ*ν*<sub>g</sub> =
Σ*ν*<sub>B</sub> over the gaseous species (`\Delta\nu_\mathrm{g}`, a pure number, so that
Δ<sub>c</sub>*H* − Δ<sub>c</sub>*U* = Δ*ν*<sub>g</sub>*RT* in J mol⁻¹; not Δ*n*<sub>g</sub>);
Δ<sub>r</sub>*C*<sub>*p*</sub>° = Σ*ν*<sub>B</sub>*C*<sub>*p*,m</sub>°(B) (follows the Δ<sub>r</sub>
rule; list it anyway); *C*<sub>cal</sub> for the heat capacity of a calorimeter, upright
subscript (2.3's bare *C* is pending and collides with the third virial coefficient in Part I, so
always use the subscript). For protein unfolding: an enthalpy of unfolding Δ<sub>unf</sub>*H* and
heat-capacity change Δ<sub>unf</sub>*C*<sub>*p*</sub> if you need symbols (propose them), and the
unfolding (midpoint) temperature **in words** or with a proposed symbol, but **not
*T*<sub>m</sub>**: the subscript m means "molar" (§1), so *T*<sub>m</sub> would read as a molar
temperature. "Excess heat capacity" of the DSC curve in words.

**Collisions to avoid:** no *c* for specific heat capacity (*c* is the speed of light, and the
*c*<sub>*k*</sub> are taken by the polynomial); write *q* = *C*<sub>*p*</sub>Δ*T* or
*m*/*M* × *C*<sub>*p*,m</sub>Δ*T*. *t* for time is pending (Chapter 1 batch); use it only if the
DSC scan rate needs it, otherwise write "per minute". Generic variables in the Math note are
*x*, *y*, *z* (Chapter 2 batch, §C), never *a*, *b*. Do not invent a symbol silently and do not
edit `spec/`.

**Terms:** `\term` once each: calorimeter (or calorimetry), bomb calorimeter, calorimeter heat
capacity (or calorimeter constant: pick one name and keep it), differential scanning calorimetry,
Kirchhoff's law, reaction heat capacity if you name Δ<sub>r</sub>*C*<sub>*p*</sub>°. Do not `\term`
standard enthalpy of combustion (3.1) or enthalpy of formation (3.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 3 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch03/registry_values.md`, and the
registry agent's own numbers check is `work/ch03/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: the certified specific energy of
combustion of benzoic acid (the calibration standard, a Δ<sub>c</sub>*U* per gram under bomb
conditions) and its molar mass; Δ<sub>c</sub>*H*° of one or two samples (a food such as sucrose or
glucose, or naphthalene) with molar masses; *C*<sub>*p*,m</sub> of liquid water for the
constant-pressure calorimeter and for the bomb's water bath; one solution or neutralization
enthalpy with its concentration; Δ<sub>f</sub>*H*° of NH3 and the heat-capacity polynomials
(`species.<formula>.cp_shomate`, NIST Shomate form) of N2, H2 and NH3, plus liquid water and water
vapor if you carry Δ<sub>vap</sub>*H* from 298.15 K to the boiling point; for DSC, the midpoint
temperature, calorimetric enthalpy of unfolding and heat-capacity change of one well-studied small
protein (lysozyme or ribonuclease A, with pH and source). The registry already holds `cp_shomate`
for N2, CO2, Ar, O2 and He. A needed value that is missing is added by you to
`SB/registry/data.json` with its exact source (NIST Chemistry WebBook, NIST SRM certificate, a
peer-reviewed DSC study or the CRC Handbook, with conditions) and reported in your note; never
typed. *R* comes from `gas_constant()` in `SB/compute/registry.py`. Every number, including
298.15 K, the chosen reactor temperature, sample masses, alt text and solutions, reaches the
text through `\val{s33-…}` from `compute/ch03/ch03_03.py`.

**Two traps.** (1) A Shomate fit holds only within its range, and N2 has **two** sets that meet at
500 K (Section 2.3 says so); an integral from 298.15 K to a reactor temperature above 500 K is
split at the break, or the reactor temperature is kept inside one range for every species. Check
every species' range in the compute script. (2) A bomb experiment in the text is constructed: the
temperature rise is computed in the script from registry data and chosen inputs (mass, calorimeter
heat capacity). Present it as an example, not as a measurement someone made, and say so in your
note.

## 6. Math to explain at first use

1. **Integrating Δ*C*<sub>*p*</sub>(*T*)** (the outline's Math note): when each heat capacity is a
   polynomial in *τ*, so is their signed sum, term by term, and the integral of a sum is the sum
   of the integrals (power rule; the *τ*<sup>−2</sup> term gives −1/*τ*). Section 2.3 explained the
   power rule, but Math notes are repeated at first use in each chapter
   (`spec/formatting.md` §5a), so give it again in one to three sentences, here tied to the
   difference of polynomials, and cite `eq-ch02-cap-dh-poly` for the result rather than writing
   the five-term integral again. Include the limiting case: a constant Δ<sub>r</sub>*C*<sub>*p*</sub>°
   gives Δ<sub>r</sub>*H*°(*T*<sub>2</sub>) = Δ<sub>r</sub>*H*°(*T*<sub>1</sub>) +
   Δ<sub>r</sub>*C*<sub>*p*</sub>°(*T*<sub>2</sub> − *T*<sub>1</sub>).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in
the text (`spec/voice_textbook.md` §6.5). Kirchhoff's law in differential form,
dΔ<sub>r</sub>*H*°/d*T* = Δ<sub>r</sub>*C*<sub>*p*</sub>°, follows from `eq-ch02-cap-cp` applied to
every species; a total derivative suffices because the standard pressure is fixed (one sentence).

## 7. References to imitate for form, not content

`book/src/ch02_03.tex` (closest in content and form: the polynomial, the integral, the Math note,
a Worked example with a comparison against a constant-*C*<sub>*p*</sub> estimate, a figure with
`\figimage{…}{\val{…-alt}}{\val{…-long}}` and CSV), `book/src/ch02_05.tex` (the latest edited
wave-1 section; its TikZ apparatus schematic `book/figures/src/ch02_05_throttle.tex` with its
`_svg.tex` twin is the model for a calorimeter schematic), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch02/ch02_03.py` (reading `cp_shomate` and integrating it). The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch03_03.tex` | replace the placeholder; starts `\section{Calorimetry and Kirchhoff's law}\label{sec-ch03-calorimetry}` (numbers as 3.3) |
| `SB/src/ch03_03_exercises.tex` | starts `\exgroup{sec-ch03-calorimetry}`, then exercises and problems |
| `SB/src/ch03_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch03/ch03_03.py` | every number; writes `SB/compute/out/ch03_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch03_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch03/03-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `cal-`: `eq-ch03-cal-…`, `fig-ch03-cal-…`,
`tab-ch03-cal-…`, `ex-ch03-cal-…`, `der-ch03-cal-…`, `exr-ch03-cal-…`. `\val` keys start with
`s33-`. Do not edit the chapter file `SB/src/ch03.tex`, the placeholders for 3.1 and 3.2, the
opener, Chapters 1 and 2, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The only box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice`, `lookback`, `mathnote` and `	ryit`. The In practice box (`egin{practice}{title}`, a real application with a number attached) was added by the editor-in-chief on 2026-11-12 after this packet was written; use it where a real application fits (for example a fuel or food value, a reactor's heat load, a DSC measurement), within the four-box limit.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s33/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch3\.S3|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s33/src/ch03_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example
(this section introduces two quantitative relations, so two are reasonable, separated by text or
another box). Likely:

- a **Worked example** on bomb calorimetry: calibrate with benzoic acid to find
  *C*<sub>cal</sub>, burn a sample, obtain Δ<sub>c</sub>*U*, then Δ<sub>c</sub>*H* with
  Δ*ν*<sub>g</sub>*RT* (choose a sample with Δ*ν*<sub>g</sub> ≠ 0 so the correction is visible,
  and give its size in percent); the small corrections of real bomb work (fuse wire, nitric acid)
  in one sentence at most;
- a **Common misconception**, worded as the wrong idea: "Many students take the heat measured in
  a bomb calorimeter to be the enthalpy of combustion." The bomb is rigid, so the heat is
  *q*<sub>*V*</sub> = Δ<sub>c</sub>*U* (`eq-ch02-cap-qv`), and Δ<sub>c</sub>*H* follows only after
  the gas correction, with the number from your Worked example or a second sample;
- a **Quick example**: a constant-pressure (coffee-cup) measurement of a dissolution or
  neutralization enthalpy, or the enthalpy of unfolding read from the area under a DSC peak;
- a **Worked example** on Kirchhoff's law: Δ<sub>r</sub>*H*° of the ammonia synthesis carried from
  298.15 K to a reactor temperature chosen in the script (the heat a reactor must remove, the
  chapter's promise), with the full polynomial and with a constant
  Δ<sub>r</sub>*C*<sub>*p*</sub>° at 298.15 K compared, the difference in percent from the script.

DSC in the text: what the instrument records (the extra heat flow needed to keep the sample pan
in step with the reference pan as both are heated at a fixed rate), why the area under the peak is
the enthalpy of unfolding (`eq-ch02-cap-dh-int`), and why the baseline steps up (the unfolded
protein has the larger heat capacity), which makes the enthalpy of unfolding depend strongly on
temperature: a natural bridge to Kirchhoff's law.

Figures (two at most): a DSC thermogram of excess heat capacity against temperature, **computed**
in the script from the registry's unfolding parameters with a two-state model and labeled as such
in the caption (the caption says how it was made; `spec/style_guide.md` §10), with the peak area
and the baseline step marked; and optionally a TikZ schematic of a bomb calorimeter, or a plot of
Δ<sub>r</sub>*H*°(*T*) for the ammonia synthesis with the constant-Δ<sub>r</sub>*C*<sub>*p*</sub>°
line for comparison. One message per figure. Each with caption (finding first), alt text and long
description through `\val`, CSV for data plots.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really helps; OS, 2026-11-12), for example (integrating a two- or three-term
Δ<sub>r</sub>*C*<sub>*p*</sub>°(*T*), or showing that differentiating the integrated form returns
Δ<sub>r</sub>*C*<sub>*p*</sub>°), and problems 1–3, each with a full worked solution whose numbers
come from the compute script. Vary contexts (foods, fuels, a cold pack, a protein, a reactor). A
good problem: Δ<sub>vap</sub>*H* of water from 298.15 K to the normal boiling point with the
heat capacities of liquid and vapor, compared with the registry value there; another: a Kirchhoff
calculation across a phase change, which needs the transition enthalpy added at the transition
temperature (state the limit of Kirchhoff's law that this exposes).
