# Section packet: 4.3 Heat engines and the Carnot cycle

Chapter 4 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited; you work only in your sandbox
`sandboxes/s43/` (called SB below), a copy of `book/` prepared by the orchestrator once Chapter 3
is merged. Sections 4.1, 4.2 and 4.4 are written at the same time in `sandboxes/s41/`, `s42/` and
`s44/`; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 4.3 *Heat engines and the Carnot cycle*, Chapter 4 *Entropy and the arrow of change*,
  the third of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 600 words on heat engines and efficiency, 1,100 on the Carnot cycle and its
  efficiency (with the Derivation and the Math note), 700 on why no engine can do better, 700 on
  the statements of the second law and the Clausius inequality, 600 on refrigerators and heat
  pumps, 300 for the In practice box, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 4.3 | Heat engines and the Carnot cycle | 5 | Carnot cycle; maximum efficiency 1 − *T*<sub>c</sub>/*T*<sub>h</sub>; refrigerators and heat pumps; Clausius inequality; statements of the second law | Cyclic integrals: a state function returns to its start |

  Write the efficiency as 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub>, not with *T*<sub>c</sub>
  (§4 below explains why).
- **Chapter idea** (the opener stub `SB/src/ch04_opener.tex`, written by the orchestrator; do not
  edit it): "The first law would allow a cold cup of coffee to heat itself up; the second law
  explains why it never does, and sets the limit on every engine and power plant." This section
  carries the second half of that promise: the limit on every engine and power plant, with a
  real plant's numbers against its limit.

## 2. Neighbors

**Who owns what in Chapter 4.** All four sections are written at the same time. In SB, Sections
4.1, 4.2 and 4.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch04-spontaneous}`, `Section~\ref{sec-ch04-entropy}` and
`Section~\ref{sec-ch04-thirdlaw}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Direction of change; microstates; *S* = *k*<sub>B</sub> ln *W*; not "disorder"; Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T* for surroundings that keep their temperature; Δ*S*<sub>tot</sub> ≥ 0, `\term`ed there as the second law; heat flowing from hot to cold between two large bodies | 4.1 |
| d*S* = đ*q*<sub>rev</sub>/*T*; entropy as a state function; Δ*S* for isothermal expansion, heating, transitions; Trouton's rule; Δ*S*<sub>tot</sub> of a finite body cooling | 4.2 |
| **Heat engines, efficiency *η*, heat reservoirs; the Carnot cycle of an ideal gas and its efficiency; why no engine between the same two reservoirs does better, whatever its working substance; refrigerators and heat pumps and their coefficients of performance; the Kelvin and Clausius statements of the second law and their link to Δ*S*<sub>tot</sub> ≥ 0; the Clausius inequality d*S* ≥ đ*q*/*T*<sub>sur</sub>; real power plants and heat pumps against their limits; the history of Carnot's 1824 book** | **4.3** |
| Third law; absolute entropies; residual entropy; *S*<sub>m</sub>°; Δ<sub>r</sub>*S*° | 4.4 |

So in this section: take Δ*S*<sub>tot</sub> ≥ 0 and Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T* from
Section 4.1 and d*S* = đ*q*<sub>rev</sub>/*T* from Section 4.2, citing them by section number, and
do not re-derive or re-`\term` them. You show that the Carnot cycle returns the entropy of its
working gas to its start (∮đ*q*<sub>rev</sub>/*T* = 0), which confirms Section 4.2's claim that *S* is
a state function; say so in one sentence rather than reproving it. "Second law of
thermodynamics" is 4.1's term; you `\term` the **Kelvin statement** and the **Clausius statement**
and show that each follows from Δ*S*<sub>tot</sub> ≥ 0 (and the reverse, in a sentence or two).
The Clausius inequality is yours alone: 4.2 handles irreversible processes by computing along a
reversible path and does not state it. No absolute entropies (4.4) and no Gibbs energy or
"maximum non-expansion work" (Chapter 5).

- **4.1 Spontaneous change and molecular arrangements** (`sec-ch04-spontaneous`, parallel),
  outline row: "Direction of change; entropy as the number of accessible microstates, *S* =
  *k*<sub>B</sub> ln *W* (brief; developed in Chapter 23); not 'disorder'; entropy of the
  surroundings; Δ*S*<sub>tot</sub> ≥ 0", Math notes "Logarithm of a product; counting
  arrangements".
- **4.2 Entropy changes in physical processes** (`sec-ch04-entropy`, parallel), outline row:
  "d*S* = d*q*<sub>rev</sub>/*T*; expansion, heating and phase transitions; Trouton's rule and its
  exceptions", Math note "∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>)". It owns the misconception
  that the system's entropy must rise in a spontaneous change.
- **4.4 Entropy at absolute zero and above** (`sec-ch04-thirdlaw`, parallel), outline row:
  "Third law; entropies from heat-capacity data (Debye *T*<sup>3</sup> law); residual entropy (CO,
  ice); standard reaction entropies". It may mention that absolute zero cannot be reached; if you
  want the refrigerator's COP → 0 as *T*<sub>cold</sub> → 0, one clause, with no claim about the
  third law.

State your central results in numbered equations with clear labels (suggested
`eq-ch04-car-eta` for *η* = 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub> and `eq-ch04-car-clausius` for
the inequality), because Chapter 5 will cite them.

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
- 2.4 Adiabatic processes (`sec-ch02-adiabatic`): "In an adiabatic change the work alone changes
  the internal energy, so a gas warms when compressed and cools when it does work as it expands;
  on a reversible path an ideal gas keeps $pV^\gamma$ constant."
- 2.5 How internal energy and enthalpy depend on conditions (`sec-ch02-dependence`): "In a real
  substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a throttled
  real gas changes its temperature because its enthalpy depends on pressure."

**Chapter 3 Thermochemistry** (merged into SB before you start; cite only as `Section~\ref{…}`,
because its equation labels may have changed at the merge): 3.1 Transition and reaction
enthalpies (`sec-ch03-transitions`; renamed 2026-11-12), scope "Standard states; enthalpies of
transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U*"; 3.2 Standard
enthalpies of formation (`sec-ch03-formation`), "Δ<sub>r</sub>*H*° from Δ<sub>f</sub>*H*°; mean bond
enthalpies as estimates and their limits"; 3.3 Calorimetry and the temperature dependence of
reaction enthalpies (`sec-ch03-calorimetry`), "Bomb and constant-pressure calorimetry; differential
scanning calorimetry (protein unfolding); Kirchhoff's law". Chapter 3 gives the heat of combustion
of a fuel (Δ<sub>c</sub>*H*°, `\term`ed in 3.1 and used in 3.2 for fuel values per gram), which is
the *q*<sub>hot</sub> of a fuel-fired plant: a problem can chain the two.

**After this section (forward links).** Chapter 5 uses the Clausius inequality at constant *T* and
*p* (or *V*) to define the Gibbs and Helmholtz energies and maximum work; do not anticipate it.
Chapter 9 (fuel cells) contrasts a cell with a heat engine; no pointer needed. At most one forward
pointer outside Chapter 4 (`spec/voice_textbook.md` §6.4), and preferably none. Pointers to
Sections 4.1, 4.2 and 4.4 are fine, one or two.

## 3. Prerequisites the reader brings

General chemistry and physics: an engine burns fuel and turns some of the heat into motion;
probably the phrase "no engine is 100 percent efficient" with no reason attached. Section 4.1:
Δ*S*<sub>tot</sub> ≥ 0 and Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T*; Section 4.2: d*S* =
đ*q*<sub>rev</sub>/*T*. Chapter 2: the sign convention (*w* is work done **on** the system,
`eq-ch02-sys-firstlaw`); reversible isothermal work of an ideal gas, *w* = −*nRT*
ln(*V*<sub>f</sub>/*V*<sub>i</sub>) (`eq-ch02-wrev`, Derivation `der-ch02-wrev`), with Δ*U* = 0 so
*q* = −*w*; reversible adiabatic change of an ideal gas, *T*<sub>f</sub>/*T*<sub>i</sub> =
(*V*<sub>i</sub>/*V*<sub>f</sub>)<sup>*R*/*C*<sub>*V*,m</sub></sup> (`eq-ch02-adi-tv`), and
*w* = *nC*<sub>*V*,m</sub>Δ*T* (`eq-ch02-adi-w`); adiabats are steeper than isotherms
(`fig-ch02-adi-curves`); the work as the area under the *p*(*V*) curve (2.2's Math note near
`eq-ch02-work`, `fig-ch02-work-area`); the state-function Math note of 2.1 (Δ*U* depends only on
the end states). The diesel engine of Section 2.4 (`ex-ch02-adi-diesel`, registry entry
`materials.diesel_engine`) is a real engine the reader has already met.

## 4. Notation (`spec/notation.md`)

**Listed:** *p*, *V*, *T*, *n*, *R*; *U*, *S*; *q*, *w* (to the system), *q*<sub>rev</sub>,
*w*<sub>rev</sub> (§3); đ*q*, đ*w* as `$\dbar q$`, `$\dbar w$` (settled 2026-11-12);
*C*<sub>*V*,m</sub>; subscripts i and f.

**Not in notation.md; use these forms and propose them in your note** (all four Chapter 4 writers
use the same forms):
- ***T*<sub>hot</sub> and *T*<sub>cold</sub>** for the temperatures of the hot and cold
  reservoirs (`T_\mathrm{hot}`, `T_\mathrm{cold}`), and ***q*<sub>hot</sub>, *q*<sub>cold</sub>**
  for the heat the working substance receives from each (`q_\mathrm{hot}`, `q_\mathrm{cold}`; so
  *q*<sub>cold</sub> < 0 for an engine). The outline's *T*<sub>c</sub> and *T*<sub>h</sub> are
  not used: *T*<sub>c</sub> is the critical temperature (notation.md §3, Chapter 1, and again in
  Chapter 6), and a reader of Chapter 6 who meets a supercritical power-plant boiler would see one
  symbol with two meanings. Your numbered equation is therefore *η* = 1 −
  *T*<sub>cold</sub>/*T*<sub>hot</sub>.
- ***η*** for efficiency, *η* = −*w*/*q*<sub>hot</sub> (the IUPAC Green Book symbol for
  efficiency). notation.md lists *η* only as viscosity, in Part II; the collision rule of
  notation.md §8 allows two meanings in different parts, so propose *η* with that collision row.
  With *w* the work done on the engine, the work it delivers is −*w*, so the minus sign belongs
  in the definition; say this once, plainly, because it is the place a student most often loses
  a sign.
- **Coefficient of performance.** notation.md has nothing. Propose a form in your note; a
  reasonable one is the abbreviation COP set upright (`\mathrm{COP}`), as engineers write it,
  with words to distinguish the two devices ("COP of a refrigerator", *q*<sub>cold</sub>/*w*;
  "COP of a heat pump", −*q*<sub>hot</sub>/*w*), or two subscripted forms if you prefer. Do not use
  *ε* (Lennard-Jones well depth, Chapter 1) or *β* (Part V).
- ***T*<sub>sur</sub>** (`T_\mathrm{sur}`) for the temperature of the surroundings in the Clausius
  inequality d*S* ≥ đ*q*/*T*<sub>sur</sub>, matching Δ*S*<sub>sur</sub> and Δ*S*<sub>tot</sub> of
  Section 4.1 (`\Delta S_\mathrm{sur}`, `\Delta S_\mathrm{tot}`). The temperature in the
  inequality is that of the body supplying the heat, not of the system, which may not even have a
  single temperature during an irreversible change; this is the step students most often get
  wrong, so state it at the equation.
- States of the cycle: number them 1 to 4 (*V*<sub>1</sub> … *V*<sub>4</sub>, upright digits as
  subscripts), as the build-test figure does; do not use letters (A is the Helmholtz energy, B a
  species label).

**Collisions:** *γ* is the heat-capacity ratio in Chapter 2 only (notation.md §3): write the
adiabats with the exponent *R*/*C*<sub>*V*,m</sub> of `eq-ch02-adi-tv`, not with *γ*. *T*<sub>c</sub>
is the critical temperature. *k* alone is the rate constant; you will hardly need
*k*<sub>B</sub>. The cyclic-integral sign is `\oint`; check that it renders in both editions and
that the HTML reads it sensibly (report in your note).

**Terms** (`\term` once each): heat engine, heat reservoir (or "reservoir"), efficiency, Carnot
cycle, refrigerator, heat pump, coefficient of performance, Kelvin statement, Clausius statement,
Clausius inequality. Do not `\term` entropy, second law of thermodynamics (4.1), adiabatic,
isothermal or reversible change (Chapter 2), thermodynamic temperature (Chapter 1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 4 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch04/registry_values.md`, and the
registry agent's numbers check is `work/ch04/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: the steam temperature and the
cooling-water (or condenser) temperature of a real steam or combined-cycle power plant and its
measured net efficiency (an official statistics source, such as a national energy agency's heat
rates, or a named plant's published data); the outdoor and indoor temperatures and the measured
or rated COP of a real heat pump (a standard rating condition from a published standard or a
government test program); optionally a geothermal or ocean-thermal plant for a small temperature
difference. The build test's steam-turbine numbers (`design_samples/book_test/compute/ch04/ch04_03.py`,
823 K and 303 K) were typed placeholders without a source: do not reuse them unless the registry
supplies a sourced value. *R* comes from `gas_constant()` in `SB/compute/registry.py`;
Δ<sub>c</sub>*H*° of a fuel from Chapter 3's entries. Values you choose for the ideal-gas cycle
(amount, reservoir temperatures, the volume ratio of the isothermal expansion, the gas's
*C*<sub>*V*,m</sub> as a multiple of *R*) are set in the compute script and reach the text through
`\val`. A needed value that is missing is added by you to `SB/registry/data.json` with its exact
source and reported in your note; never typed.

**History.** The registry's `history` section already holds `carnot-life` (Sadi Carnot,
1796–1832) and `carnot-reflexions` (*Réflexions sur la puissance motrice du feu*, 1824,
introduced the cycle), both from the MacTutor biography, checked 2026-11-11. Any other name or
date (Clausius, Kelvin, the caloric theory Carnot reasoned with) needs a checked source added to
`history` before it appears, or leave it out.

Every number, including temperatures, efficiencies in percent, alt text and solutions, reaches the
text through `\val{s43-…}` from `compute/ch04/ch04_03.py`. A converted temperature keeps the
decimals of its input (`spec/formatting.md` §7: 25 °C becomes 298 K, 20.0 °C becomes 293.2 K);
write 298.15 K only for the exact standard temperature. Percent with the sign and no space (63%).

## 6. Math to explain at first use

1. **Cyclic integrals: a state function returns to its start** (the outline's Math note). The
   symbol ∮ means an integral around a closed path that ends where it began; for a state function
   the change is final minus initial, so ∮d*U* = 0 and ∮d*S* = 0, while ∮đ*q* and ∮đ*w* need not
   vanish (the net work is the area enclosed by the cycle on a *p*–*V* diagram). Build on Section
   2.1's Math note on state functions and 2.2's on the area under *p*(*V*), citing them, without
   repeating them. Place it where you first write ∮.
2. The Carnot derivation uses the logarithm of a ratio and of a power (ln(*a*/*b*) = −ln(*b*/*a*),
   and the adiabats' power law turned into a ratio of volumes). Chapter 2 explained these (2.2,
   2.4); a technique is explained again briefly at its first use in each chapter
   (`spec/formatting.md` §5a), so if Sections 4.1 and 4.2 are not guaranteed to have done the same
   rule (they are written in parallel), give it in a one-sentence Math note inside the Derivation
   and mention it in your note so the chapter reader can remove a duplicate.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_04.tex` (adiabatic paths, a Derivation with Math notes, the diesel Worked example),
`book/src/ch02_02.tex` (reversible work, the area figure), `book/src/ch02_05.tex` (the latest
edited wave-1 section), the merged Chapter 3 sections in SB, their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch02/ch02_04.py`. For TikZ starting points, the book-level
build test has two Chapter 4 schematics that were made for this section:
`design_samples/book_test/figures/src/carnot.tex` (the cycle on a *p*–*V* diagram, curves exact
for an ideal gas) and `heat_engine.tex` with `heat_engine_values.tex` (an energy-flow diagram whose
arrow widths come from the compute script). Adapt them, do not copy them as they are: rename the
labels to *T*<sub>hot</sub>/*T*<sub>cold</sub>, have the compute script write every parameter the
figure uses (the TikZ file of the cycle types its own *γ* and temperature ratio), and build the SVG
through SB's `build_figures.ps1` with the `_svg.tex` twin and the dvisvgm driver
(`spec/figures_and_accessibility.md` §1), not with `dvisvgm --pdf` as the old header says. The
build test's `src/ch04.tex` prose and its look-back box with Carnot's portrait are not models: the
portrait is the kind of image the 2026-11-12 rule excludes, and an earlier Carnot portrait scan
carried watermarks. A TikZ figure with numeric labels: `book/figures/src/ch02_01_signs.tex` with
`ch02_01_values.tex`. A historical image in a figure: Figure `fig-ch02-sys-joule` in
`book/src/ch02_01.tex` (`\figphoto`, caption finding first, long description). The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch04_03.tex` | replace the placeholder; starts `\section{Heat engines and the Carnot cycle}\label{sec-ch04-carnot}` (numbers as 4.3) |
| `SB/src/ch04_03_exercises.tex` | starts `\exgroup{sec-ch04-carnot}`, then exercises and problems |
| `SB/src/ch04_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch04/ch04_03.py` | every number; writes `SB/compute/out/ch04_03.tex`, the figures' values files, figures, CSV |
| `SB/figures/` | figures named `ch04_03_*`; TikZ sources in `SB/figures/src/`; a historical image in `SB/figures/thirdparty/`, recorded in `SB/registry/images.json` |
| `work/ch04/04-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `car-`: `eq-ch04-car-…`, `fig-ch04-car-…`,
`tab-ch04-car-…`, `ex-ch04-car-…`, `der-ch04-car-…`, `exr-ch04-car-…`. `\val` keys start with
`s43-`. Do not edit the chapter file `SB/src/ch04.tex`, the placeholders for 4.1, 4.2 and 4.4, the
opener, Chapters 1–3, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`, defined 2026-11-12),
`lookback` and `mathnote`. No interactive elements during the sprint: no `tryit` and no `\tryit`
(a slider for *T*<sub>cold</sub>/*T*<sub>hot</sub> is a later idea; mention it in your note if you
like).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s43/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch4\.S3|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s43/src/ch04_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: the efficiency of the Carnot cycle of an ideal gas. Assumptions first
  (ideal gas, reversible steps, *C*<sub>*V*,m</sub> constant). The heats of the two isothermal
  steps from `eq-ch02-wrev`; the two adiabats from `eq-ch02-adi-tv`, which give
  *V*<sub>3</sub>/*V*<sub>2</sub> = *V*<sub>4</sub>/*V*<sub>1</sub> and hence
  *q*<sub>cold</sub>/*q*<sub>hot</sub> = −*T*<sub>cold</sub>/*T*<sub>hot</sub>; then ∮đ*q*<sub>rev</sub>/*T*
  = 0 (the Math note) and *η* = 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub>; units and limiting cases
  (*T*<sub>cold</sub> → *T*<sub>hot</sub>, *T*<sub>cold</sub> → 0) at the end. The general argument
  that no engine does better, from Δ*S*<sub>tot</sub> ≥ 0 for the two reservoirs over one cycle,
  belongs in the text, short, because it is the point of the section;
- a **Common misconception**, worded as the wrong idea: "Many students expect that a better
  engine design, with less friction, a different working gas or better materials, could beat the
  Carnot efficiency." The reply: the limit follows from the entropy the two reservoirs exchange,
  not from the gas or the mechanism; friction and fast heat transfer only lower *η* below it; the
  only levers are the two temperatures, which is why plants run their steam as hot as the steel
  allows. One number from the registry makes it concrete;
- a **Worked example**: a real power plant (registry temperatures and measured efficiency): its
  Carnot limit, the actual efficiency, the heat rejected to the cooling water per unit of
  electricity, with Your turn on a second plant or a different condenser temperature;
- an **In practice** box (`\begin{practice}{…}`): a heat pump heating a house, its rated COP
  against the Carnot limit at the same indoor and outdoor temperatures, and why it delivers more
  heat than the electrical work it uses without violating either law. If you put the heat pump in
  the Worked example instead, put the power plant here; the two applications are the ones the
  chapter idea promises.

**Historical image** (at most one; `spec/figures_and_accessibility.md` §1, §1a): the section
tells Carnot's question and his 1824 answer in two or three sentences of the running text (the
registry already supports this), so a page from *Réflexions sur la puissance motrice du feu* fits
the rule: preferably the plate with Carnot's own engine figure (a cylinder and piston between two
bodies at different temperatures), which teaches the idea; otherwise the title page. Not a
portrait. The 1824 edition is public domain everywhere, but check the license on the file page
itself (Wikimedia Commons or a library's digital collection), look at the scan for watermarks and
damage, record it in `SB/registry/images.json` (file, source URL, title, creator, date, license,
license URL, date checked, any crop), and set it with `\figphoto{file}{alt}{long description}` in
a figure, as Chapters 1 and 2 do, with a caption whose first sentence is a finding. If you cannot
verify the license, propose the image in your note instead. A look-back box is not needed; the
history sits in the text beside the figure.

Figures (two plus the optional image): the Carnot cycle on a *p*–*V* diagram, with the four steps
labeled, the heats in and out marked, and the enclosed area as the net work (one message: the
cycle turns part of *q*<sub>hot</sub> into work and must reject the rest); an energy-flow diagram
of an engine and, beside it, of a heat pump or refrigerator, with arrow widths from the compute
script (one message: work in or out is the difference of the two heats). If space is tight, drop
the second figure before the first. Each figure with caption (finding first), alt text and long
description through `\val`. Apparatus and flow schematics follow §4 of the figures spec (labels on
one side, no leader crossing an arrow, "Schematic, not to scale").

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the Carnot limit of a geothermal or ocean-thermal plant
from its two temperatures, and why it is small; the work and rejected heat of a Carnot engine
for a given *q*<sub>hot</sub>; the COP of a laboratory freezer or a cold room and the work to remove
a given heat; a heat pump's COP on a mild and on a cold day; the four heats and works of a
Carnot cycle of one mole of a monatomic ideal gas, with ∮đ*q*/*T* = 0 checked; testing an
inventor's claimed engine against the Clausius inequality or the Kelvin statement. Problems 1–3,
for example: heating a house with natural gas burned in a furnace versus electricity from a
gas-fired plant driving a heat pump, with Δ<sub>c</sub>*H*° from Section 3.2 (which delivers more
heat per mole of methane); the maximum work obtainable from a finite hot body cooling to the
temperature of its surroundings (the reservoir temperature changes, so the integral of Section 4.2
is needed); the diesel engine of Section 2.4 against the Carnot limit of its temperatures. Each
with a full worked solution whose numbers come from the compute script. Vary contexts (energy,
the laboratory, buildings, the atmosphere). Avoid absolute entropies (4.4) and anything that
needs the Gibbs energy (Chapter 5).
