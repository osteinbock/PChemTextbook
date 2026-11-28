# Section packet: 3.2 Standard enthalpies of formation

Sprint wave 2, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 1 and 2 are written and edited; you work only in your sandbox
`sandboxes/s32/` (called SB below), a copy of `book/` prepared by the orchestrator. Sections 3.1
and 3.3 are written at the same time in `sandboxes/s31/` and `sandboxes/s33/`; the orchestrator
merges all three into `book/` afterward.

## 1. Assignment

- **Section:** 3.2 *Standard enthalpies of formation*, Chapter 3 *Thermochemistry*, the second of
  three sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Not a floor, but aim for the target: in wave 1 four of six writers ended below the lower
  edge. The section has two halves of about equal weight: formation enthalpies and their use
  (definition, reference states, the sum, a table, fuels and foods, a reactor), then bond
  enthalpies (what they are, how to estimate with them, where they fail).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 3.2 | Standard enthalpies of formation | 4 | Δ<sub>r</sub>*H*° from Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits (misconception: breaking bonds releases energy) | — |

- **Chapter idea:** the energy content of fuels and foods, and the heat a reactor must remove,
  come from a short table of formation enthalpies. This section is where that table appears, so
  it carries the chapter's promise: show that the table answers both questions (energy per gram of
  a fuel or a food; heat released per metric ton of a product). The opener is
  `SB/src/ch03_opener.tex` (an orchestrator stub); do not edit it.

## 2. Neighbors

**Who owns what in Chapter 3.** All three sections are written at the same time. In SB, Sections
3.1 and 3.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch03-transitions}` and `Section~\ref{sec-ch03-calorimetry}`, never to their
equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Standard state, standard pressure *p*°, the one mention of the plimsoll ⦵, the conventional temperature | 3.1 |
| Enthalpies of vaporization, fusion and sublimation | 3.1 |
| Reaction enthalpy per mole of reaction; signed stoichiometric numbers *ν*<sub>B</sub> and the Math note on signed sums; the term "standard enthalpy of combustion" | 3.1 |
| Hess's law; Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U* (Δ*ν*<sub>g</sub>*RT*) | 3.1 |
| **Δ<sub>f</sub>*H*°, reference states of the elements, Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), the table, fuel and food values per gram, the heat of an industrial reaction at 298.15 K** | **3.2** |
| **Bond dissociation enthalpy, mean bond enthalpy, enthalpy of atomization, estimates and their limits** | **3.2** |
| Calorimetry (bomb, constant pressure, DSC); temperature dependence of Δ*H* (Kirchhoff's law), including the ammonia synthesis at reactor temperature | 3.3 |

So in this section: use Hess's law and the sign convention of *ν*<sub>B</sub> with a pointer to
Section 3.1 and at most a clause of reminder, never a second Math note on sums; use the standard
state without redefining it and without the plimsoll; all values at 298.15 K, with no
temperature dependence; say nothing about how the tabulated values were measured beyond one
sentence pointing to Section 3.3. For the "heat a reactor must remove" choose a reaction other
than the ammonia synthesis, which Section 3.3 carries to reactor temperature (for example the
oxidation of SO2 to SO3 for sulfuric acid, or methanol from CO and H2, whichever the registry
supports).

- **3.1 Transition and reaction enthalpies** (`sec-ch03-transitions`, parallel), outline
  row: "Standard states; enthalpies of transition; reaction enthalpy; Hess's law;
  Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U*", Math note "Stoichiometric sums with signed
  coefficients". It defines *ν*<sub>B</sub> (negative for reactants) and Σ<sub>B</sub>.
- **3.3 Calorimetry and Kirchhoff's law**
  (`sec-ch03-calorimetry`, parallel), outline row: "Bomb and constant-pressure calorimetry;
  differential scanning calorimetry (protein unfolding); Kirchhoff's law". It may use
  Δ<sub>f</sub>*H*° values from the registry with a pointer to your section; state your central
  relation in a numbered equation with a clear label (suggested `eq-ch03-frm-sum`).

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

Chapter 2 already defines **exothermic** and **endothermic** with `\term` (Section 2.1; do not
`\term` them again) and has a Common misconception on enthalpy as "the heat a substance
contains" (Section 2.3). Section 2.1's statement that a state-function change measured along one
path holds for every other path is what makes a formation route legitimate; cite it if useful.

**After Chapter 3 (do not teach):** Section 5.1 (standard Gibbs energies of formation: no
Δ<sub>f</sub>*G*°, and no claim that a negative Δ<sub>f</sub>*H*° makes a compound "stable"
against decomposition; say "lower enthalpy than its elements" instead); Chapter 7 and 9
(ions in solution and the convention for Δ<sub>f</sub>*H*°(H⁺, aq): leave aqueous ions out);
Part III (why bonds have the strengths they have: no orbitals, no bond orders beyond "single,
double, triple"; `spec/style_guide.md` §1). Biochemistry beyond enthalpy (ATP and Gibbs energy)
is Section 8.3: if the misconception box uses a biological case, keep it to enthalpy. At most one
forward pointer outside Chapter 3, and preferably none (`spec/voice_textbook.md` §6.4).

## 3. Prerequisites the reader brings

General chemistry: balanced equations, Lewis structures with single, double and triple bonds,
probably a table of "heats of formation" used as a recipe, and bond energies met once. Chapter 1:
molar mass in use (Section 1.1). Chapter 2, labels you may cite: `eq-ch02-cap-h`
(*H* = *U* + *pV*), `eq-ch02-cap-qp` (Δ*H* = *q*<sub>*p*</sub>), `eq-ch02-sys-firstlaw`. Section
3.1 (by section number only): standard state, Hess's law, *ν*<sub>B</sub>, Δ<sub>r</sub>*H* per
mole of reaction, Δ<sub>vap</sub>*H* (needed to move a bond-enthalpy estimate, which holds for
gases, to a liquid).

## 4. Notation (`spec/notation.md`)

*H*, *U*, *T*, *R*, *n*, Δ<sub>r</sub>*H*°, Δ<sub>f</sub>*H*° (process subscripts upright on
the Δ, §1), species in parentheses after the symbol: Δ<sub>f</sub>*H*°(CO<sub>2</sub>, g),
written `\Delta_\mathrm{f}H^\circ(\mathrm{CO_2,g})`. *ν*<sub>B</sub> signed stoichiometric
number, §3. Molar mass *M* and mass *m* as Chapter 1 prints them (pending in the Chapter 1 batch,
usable). Δ<sub>vap</sub>*H* (§1).

**Standard state:** superscript ° written `^\circ`, the form all three Chapter 3 writers use, so
that the editor can change it globally; no macro exists and you do not define one. The plimsoll
⦵ is mentioned once in the book, in Section 3.1, not here.

**Not in notation.md, propose in your note** (Sections 3.1 and 3.3 use the same forms):
Δ<sub>c</sub>*H*° for combustion, `\Delta_\mathrm{c}H^\circ`; Δ<sub>at</sub>*H*° for atomization
(IUPAC "at"), if you use a symbol for it. For bond enthalpies there is no symbol in notation.md,
and *D* is taken (diffusion coefficient in Part II, dissociation energy *D*<sub>0</sub> in Part
IV): write "the mean C–H bond enthalpy" in words, or propose a symbol in your note. Write bonds in
text mode with an en dash (C--H), C=O and N≡N, and check in the HTML that a screen reader does
not announce the bond as "minus" (a bond written as `\mathrm{C-H}` in math does exactly that).

**Collisions to avoid:** the subscript f means "final" (§3) as well as "formation" on the Δ;
never put a formation subscript anywhere but on the Δ. *c*, *a*, *b* are taken (speed of light;
van der Waals constants; the heat-capacity coefficients *c*<sub>0</sub> … of Section 2.3). *D* is
taken (above). For a specific enthalpy of combustion per gram use words and Δ<sub>c</sub>*H*°/*M*,
not a new letter. Do not invent a symbol silently and do not edit `spec/`.

**Terms:** `\term` once each: standard enthalpy of formation (with "often called the heat of
formation", once, `spec/style_guide.md` §6), reference state, bond dissociation enthalpy, mean
bond enthalpy, enthalpy of atomization if you name it. Do not `\term` standard enthalpy of
combustion (3.1), standard state (3.1) or calorimetry (3.3).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 3 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch03/registry_values.md`, and the
registry agent's own numbers check is `work/ch03/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: Δ<sub>f</sub>*H*°(298.15 K) of about
eight to twelve compounds for a table (H2O(l) and H2O(g), CO2, CO, CH4, a liquid fuel such as
octane, ethanol, glucose and a fat or fatty acid, NH3 or the species of your reactor reaction,
benzene); Δ<sub>f</sub>*H*° of the gaseous atoms H, C, N, O (CODATA Key Values) and of the OH
radical, so that the compute script **derives** bond enthalpies from formation enthalpies (the
H–H bond from 2Δ<sub>f</sub>*H*°(H, g); the mean C–H bond from the atomization of methane; the
first and second O–H bonds of water from H2O, OH, O and H, which shows why a "mean" bond enthalpy
is a mean) instead of copying a table of mean bond enthalpies from a textbook; molar masses
(`species.<formula>.molar_mass`); Δ<sub>vap</sub>*H* where a bond estimate is moved to a liquid.
A needed value that is missing is added by you to `SB/registry/data.json` with its exact source
(CODATA Key Values for Thermodynamics, NIST Chemistry WebBook, or the CRC Handbook table, with
conditions) and reported in your note; never typed. Any derived quantity is described in the
registry entry's `derive` field. Every number, including 298.15 K and 1 bar, alt text and
solutions, reaches the text through `\val{s32-…}` from `compute/ch03/ch03_02.py`.

## 6. Math to explain at first use

The outline lists none. The signed sum Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B) is explained in
Section 3.1's Math note: point to it, do not repeat it (`spec/voice_textbook.md` §6.5). If you
divide by a molar mass to get kJ per gram, show the unit arithmetic once in the text, not in a
Math note.

## 7. References to imitate for form, not content

`book/src/ch02_03.tex` (a table with `\val` cells and a content-only `\tablenote`, a Quick
example, a Worked example, a Common misconception), `book/src/ch02_05.tex` (the latest edited
wave-1 section, with a table of registry data), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch02/ch02_03.py`, `book/compute/ch02/ch02_05.py`. For a figure whose alt text and
long description carry numbers: `\figimage{…}{\val{…-alt}}{\val{…-long}}` as in 2.3. Read the
parts of Chapter 2 you build on so nothing is taught twice. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch03_02.tex` | replace the placeholder; starts `\section{Standard enthalpies of formation}\label{sec-ch03-formation}` (numbers as 3.2) |
| `SB/src/ch03_02_exercises.tex` | starts `\exgroup{sec-ch03-formation}`, then exercises and problems |
| `SB/src/ch03_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch03/ch03_02.py` | every number; writes `SB/compute/out/ch03_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch03_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch03/03-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `frm-`: `eq-ch03-frm-…`, `fig-ch03-frm-…`,
`tab-ch03-frm-…`, `ex-ch03-frm-…`, `der-ch03-frm-…`, `exr-ch03-frm-…`. `\val` keys start with
`s32-`. Do not edit the chapter file `SB/src/ch03.tex`, the placeholders for 3.1 and 3.3, the
opener, Chapters 1 and 2, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The only box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice`, `lookback`, `mathnote` and `	ryit`. The In practice box (`egin{practice}{title}`, a real application with a number attached) was added by the editor-in-chief on 2026-11-12 after this packet was written; use it where a real application fits (for example a fuel or food value, a reactor's heat load, a DSC measurement), within the four-box limit.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s32/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch3\.S2|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s32/src/ch03_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), by taking the
  reactants apart into their elements in their reference states and building the products from
  them (Hess's law, Section 3.1), with a TikZ enthalpy diagram of the route (elements at zero);
  the assumption (all species in their standard states at one temperature) stated first;
- a **Worked example** that delivers the chapter's promise: the heat released per metric ton of
  product in an industrial reactor (not ammonia; see §2), or the enthalpy of combustion per gram
  of a fuel and of a food, with the state of the water (liquid or vapor) stated;
- a **Common misconception**, worded as the wrong idea: "Many students believe that breaking a
  chemical bond releases energy." Breaking a bond always takes energy; a reaction releases energy
  when the bonds formed are stronger in total than those broken. Use the combustion of methane
  with your derived bond enthalpies, or another case where students meet the wrong idea (fuels
  "storing energy in their bonds"); `spec/style_guide.md` §9;
- a **Quick example**: a reaction enthalpy estimated from mean bond enthalpies and compared with
  the value from the table, the difference in percent from the compute script.

On the limits of bond enthalpies, give numbers, not adjectives: the spread of the C–H or O–H value
between molecules, the estimate's error for one reaction, and a case where it fails badly
(benzene, a strained ring, or a liquid for which the enthalpy of vaporization must be added).

Figures and tables (two at most, besides the derivation's diagram if it is a figure): a **table**
of Δ<sub>f</sub>*H*° at 298.15 K, caption stating its point; and optionally a figure of the
specific enthalpy of combustion of fuels and foods per gram, with one message (the more oxygen a
fuel already carries, the less it releases per gram; hydrogen leads). Each figure with caption
(finding first), alt text and long description through `\val`, CSV for data plots.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really helps; OS, 2026-11-12), for example (rearranging the signed sum to find an unknown
Δ<sub>f</sub>*H*° from a measured Δ<sub>c</sub>*H*°, or scaling a reaction with fractional
coefficients), and problems 1–3, each with a full worked solution whose numbers come from the
compute script. Vary contexts (energy, foods and metabolism, materials, the atmosphere).
