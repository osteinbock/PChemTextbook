# Section packet: 9.3 Electrochemistry at work

Chapter 9 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–7 are merged (Chapter 7's chapter editor is still polishing it) and
Chapter 8 is with its checkers and editors; you work only in your sandbox `sandboxes/s93/` (called
SB below), a copy of `book/` prepared by the orchestrator. Sections 9.1 and 9.2 are written at the
same time in `sandboxes/s91/` and `s92/`; the orchestrator merges all three into `book/` afterward.
In SB, Chapters 1–7 are real; Chapter 8 may still be a heading-only placeholder. Your prompt carries
the common block `work/prompts/writer_common_v3.md`; where this packet and the rule files differ,
the rule files win.

## 1. Assignment

- **Section:** 9.3 *Electrochemistry at work*, Chapter 9 *Electrochemistry*, the third of three and
  the last section of Part I.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. Four topics share
  four pages, so each stays short. A fair split: about 250 words on the lead; 900 on batteries
  (what sets a cell's voltage and what sets its capacity, lead–acid, lithium-ion) with the misconception;
  450 on fuel cells with the Quick example; 750 on corrosion with the In practice box; 850 on
  concentration cells and nerve membranes with the Worked example.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 9.3 | Electrochemistry at work | 4 | Batteries (lead–acid, lithium-ion); fuel cells; corrosion; concentration cells and membrane potentials in nerve cells | — |

  The title check found it clear (`work/title_check_ch03-09.md`). Keep the subsection headings clear of
  commercial wording too: standard names alone ("Batteries", "Fuel cells", "Corrosion", "Concentration
  cells") are fine; avoid "Working galvanic cells" (Atkins) and long Engel & Reid-style headings such as
  "The electrochemistry of commonly used batteries".
- **Chapter idea** (the opener stub `SB/src/ch09_opener.tex`, written by the orchestrator; do not
  edit it): "Batteries, fuel cells, corrosion and every nerve impulse turn Gibbs energy into
  electrical work, or the reverse." Its "Before you start" reads "Chemical equilibrium (Chapter 8);
  activities (Section 7.5)." This section delivers all four promises, each with a number: a battery and
  a fuel cell turn a reaction's Gibbs energy into work, corrosion is the same chemistry running as a
  short-circuited cell, and a nerve cell holds its ions out of equilibrium so that their Gibbs energy
  appears as a membrane potential.

## 2. Neighbors

**Who owns what in Chapter 9.** All three sections are written at the same time. In SB, Sections
9.1 and 9.2 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch09-cells}` and `Section~\ref{sec-ch09-nernst}`, never to their equations, tables,
figures or boxes (9.2's table of standard potentials cannot be cited by number; take each value from
the registry, as below).

| Topic | Owner |
| --- | --- |
| Half-reactions; cells, electrodes, anode and cathode; galvanic and electrolytic cells; cell diagrams; *E* (right against left); the four electrode types; zero current; *F*, *z*; Δ<sub>r</sub>*G* = −*zFE* and Δ<sub>r</sub>*G*° = −*zFE*°; electrolysis; the Daniell cell; the misconception that a battery stores charge | 9.1 |
| Standard electrode potentials and the hydrogen-electrode convention; *E*° = *E*°<sub>right</sub> − *E*°<sub>left</sub>; the table and the series; combining half-reactions; the Nernst equation and the Math note on the factor 2.303; *K* from *E*°; reference electrodes; the glass electrode, pH and ion-selective electrodes; Δ<sub>r</sub>*S* and Δ<sub>r</sub>*H* from d*E*/d*T* | 9.2 |
| **Batteries: what sets the voltage of a cell and what sets its capacity and energy; primary and rechargeable cells; cells in series; the lead–acid cell; the lithium-ion cell (why lithium, why a nonaqueous electrolyte); the misconception that a higher voltage means more energy; fuel cells: the hydrogen–oxygen cell's voltage, its voltage under load and what the loss means, stacks; corrosion of iron as a short-circuited cell, the oxygen couple in neutral water, differential aeration, protection (In practice); concentration cells; the equilibrium potential of an ion across a membrane; resting and action potentials of nerve cells (Worked example)** | **9.3** |

So in this section: display Δ<sub>r</sub>*G* = −*zFE* once, unnumbered, citing Section 9.1, and the
Nernst equation once, unnumbered, citing Section 9.2; do not re-teach cells, diagrams, conventions,
standard potentials or the 2.303 Math note. Number the potential of a concentration cell (suggested
`eq-ch09-app-conc`) and the equilibrium potential of an ion across a membrane (`eq-ch09-app-mem`). No
temperature coefficients (9.2), no electrode kinetics beyond the words "the voltage lost at the
electrodes" (the overpotential has no symbol and no theory here; Part II does not treat it either).

**What Section 5.1 already did with fuel cells, so that nothing is repeated.** Its opening paragraph
compares a mole of hydrogen burned in a flame (heat −Δ*H*) with the same mole consumed in a fuel cell
(at most −Δ*G* as electrical work). Its subsection "Work other than expansion" names "the electrical
work of a battery or a fuel cell". Its In practice box "Fuel cells and the Carnot limit" gives the
hydrogen cell's thermodynamic efficiency limit Δ<sub>r</sub>*G*°/Δ<sub>r</sub>*H*°, the heat
−*T*Δ<sub>r</sub>*S*° that must leave even from a reversible cell, the reaction entropy, and the
comparison with a heat engine between the steam-plant temperatures of Section 4.3 (the fuel cell is not
bound by the Carnot limit because it never turns heat into work). A later paragraph does the same for a
methanol fuel cell. **So do not recompute the efficiency limit, the reversible heat, the Carnot
comparison or the methanol cell;** cite 5.1 in one clause for the limit. Yours is what 5.1 left out:
the cell's voltage, *E*° = −Δ<sub>r</sub>*G*°/*zF* (recomputed from the registry), why a working cell
gives much less under load (the voltage lost at the electrodes and in the electrolyte, in words), what
the operating voltage (registry) means for the electrical work per mole of hydrogen and for the heat
released, and why cells are stacked in series.

**Chapter 9's shared examples, so that no calculation is done twice.** The Daniell and copper–silver
cells and the electrolysis of the In practice box are 9.1's; the iron couples Fe³⁺/Fe²⁺ and Fe³⁺/Fe,
copper(I), silver bromide, the hydrogen–silver chloride cell and the glass electrode are 9.2's. Yours:
the hydrogen–oxygen cell and the 1.23 V of water (compute it once, for the fuel cell, and reuse it in
the battery paragraph if the order of your text needs it there first); the lead–acid and lithium-ion
cells and consumer cells; iron corrosion with Fe²⁺/Fe and O<sub>2</sub>/H<sub>2</sub>O and the zinc and
magnesium couples for protection; concentration cells; K⁺, Na⁺ and Cl⁻ (or Ca²⁺) across a nerve
membrane. **All three sections print standard electrode potentials from the same registry keys** (the
chapter's one table source). **One rule for the whole chapter:** Δ<sub>r</sub>*G*° at 298.15 K comes
from the registry's Δ<sub>f</sub>*H*° and *S*° of every species in the balanced reaction,
Δ<sub>r</sub>*G*° = Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°, printed to 0.1 kJ mol⁻¹; *E*° computed
from a printed Δ<sub>r</sub>*G*° is printed to 0.001 V; measured potentials are printed as the registry
gives them; computed membrane and Nernst potentials are printed to 1 mV; a difference between computed
and measured is printed in mV. *F* is computed as *eN*<sub>A</sub> from `constants.e` and
`constants.N_A` (unless `work/ch09/registry_values.md` names an *F* key, which then all three sections
use).

**Overlap with Chapters 1–7 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 2.1 (`sec-ch02-systems`) treats a battery as a system that does work and gives electrical work as
  voltage times current times time; one of its exercises charges a rechargeable battery (*w* > 0). Cite
  it in a clause for energy = charge × voltage; do not repeat its sign exercise.
- 5.1 (`sec-ch05-gibbs`): the fuel-cell material above, and the muscle as a machine bound by −Δ*G*.
- 4.3 (`sec-ch04-carnot`) writes the efficiency as *η*; 5.1 gives fuel-cell efficiencies in percent in
  words. If you state an efficiency, write it in percent in words, without a symbol (§4).
- 3.2 (`sec-ch03-formation`): fuels' enthalpies of combustion, if an exercise compares a battery's
  specific energy with gasoline's (recompute from the registry).
- 7.4 (`sec-ch07-binary`) writes the phase rule with *F*: never mention it.

**Chapter 7** (Section 7.5 is final in substance but its chapter editor is still polishing; cite it by
section label; the equation labels seen in `book/src/ch07_05.tex` today, `eq-ch07-act-mean`,
`eq-ch07-act-ionic` and `eq-ch07-act-dh`, may change, so prefer the section label):

- **7.5 Real solutions and activities** (`sec-ch07-activities`): activities and *γ*<sub>±</sub>, the
  limiting law and its range. The lead–acid cell's sulfuric acid (several mol kg⁻¹) is far outside that
  range: say so in one clause and keep the lead–acid voltage to its standard value and the measured
  open-circuit value (registry), without a Nernst calculation in activities. For a membrane, the
  activity coefficients of one ion inside and outside a cell are close enough to cancel in the ratio
  (one clause), so the equilibrium potential is written with concentrations.

**Chapter 8** (in its checkers and editors; cite only by section label, never its equations, figures or
numbers):

- **8.1** (`sec-ch08-constant`): Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; a reaction at
  equilibrium has Δ<sub>r</sub>*G* = 0, which is why a discharged cell reads zero (one clause, if used).
- **8.3** (`sec-ch08-solution`): pH through the activity; the biochemical standard state and ATP
  hydrolysis at cellular concentrations (Δ<sub>r</sub>*G*′). The sodium–potassium pump that restores a
  nerve cell's gradients runs on ATP: one clause citing 8.3; a problem may compare the pump's Gibbs
  energy per cycle with ATP's Δ<sub>r</sub>*G*′, recomputed in your own script from the registry keys
  8.3 uses (never from its `\val` keys), and citing 8.3 by label. Do not redo the blood buffer.

**What Sections 9.1 and 9.2 will establish** (written in parallel; cite only by section label): 9.1,
cells, cell diagrams in the form `$\mathrm{Zn(s)}\,|\,\mathrm{Zn^{2+}(aq)}\,\|\,…$`, *E* positive when the
reaction written with oxidation at the left runs as written, Δ<sub>r</sub>*G* = −*zFE*, *F* = *eN*<sub>A</sub>,
the misconception that a battery stores charge (so your misconception is about voltage and energy, and
the charge point is cited, not repeated); 9.2, the hydrogen-electrode scale, *E*°(Ox/Red), the
electrochemical series, the Nernst equation *E* = *E*° − (*RT*/*zF*) ln *Q* and the Nernst slope (59.16 mV
per decade at 298.15 K), the glass electrode described by its response only (so the physics of a membrane
that passes one ion is yours, and 9.2 may point to it once).

**Key ideas you build on, verbatim:**

- 2.1 (`sec-ch02-systems`): "Energy crosses the boundary of a closed system only as heat or as work;
  the change in internal energy is their sum, $\Delta U=q+w$, although $q$ and $w$ themselves depend
  on the path."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 7.5 (`sec-ch07-activities`, wording may still change): "Activities replace mole fractions and
  molalities in the chemical potentials of real solutions; ions have a measurable mean activity
  coefficient, which the Debye--Hückel law predicts at high dilution."

**After this section (forward links).** None. This is the last section of Part I, Part II treats no
electrochemistry (no electrode kinetics, no ionic conductivity in version 1), and
`spec/voice_textbook.md` §6 item 4 asks for pointers very sparingly. Backward references are free.

## 3. Prerequisites the reader brings

General chemistry: common batteries in outline (alkaline, lead–acid), rechargeable against single-use
cells; corrosion of iron, galvanizing and sacrificial anodes; the half-reactions of the
hydrogen–oxygen fuel cell. Biology: a neuron, its membrane, ion channels and the sodium–potassium pump
in outline. Physics: energy = charge × voltage, power = voltage × current. Chapter 2: electrical work
(2.1). Chapter 5: −Δ*G* as the most non-expansion work and 5.1's fuel-cell limits. Chapter 7: activities
and their range (7.5). Chapter 8: Δ<sub>r</sub>*G* at the actual composition (8.1), ATP (8.3). Sections
9.1 and 9.2 (parallel): cells, Δ<sub>r</sub>*G* = −*zFE*, standard potentials, the Nernst equation.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***E*, *E*°** (§3), ***z*** (§3), ***F*** (§2),
Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*°, Δ<sub>r</sub>*H*° (§1); ***a*<sub>B</sub>** with a species label;
***c*<sub>B</sub>** or **[B]** concentration (§3; [K⁺] reads naturally for physiology), in mmol L⁻¹;
*p*<sub>B</sub> partial pressure (*p*<sub>O<sub>2</sub></sub>), *p*° = 1 bar; *R*, *T*.

**Not in notation.md; use these forms and mention them in your note** (the three Chapter 9 writers use
the same forms; the chapter reader collects one batch):

- ***E*°(Ox/Red)** for a couple's standard electrode potential, oxidized form first with a slash, as
  9.2 writes it; **cell diagrams** in 9.1's form. Do not write *E*<sub>cell</sub>.
- **The charge number of an ion** across a membrane, *z*<sub>J</sub> with a label, 7.5's form
  (*z*<sub>K⁺</sub> = +1, `z_{\mathrm{K^+}}`; −1 for Cl⁻; +2 for Ca²⁺).
- ***E*<sub>mem</sub>**, the membrane potential, the potential inside the cell relative to outside
  (`E_\mathrm{mem}`; physiologists write *V*<sub>m</sub>, named once). Not *E*<sub>m</sub>: a subscript
  m means "molar" in this book (notation §1).
- ***E*<sub>K⁺</sub>, *E*<sub>Na⁺</sub>**, the equilibrium potential of an ion (physiologists also call it
  the Nernst or reversal potential, named once), `E_{\mathrm{K^+}}`, always with the charge.
- **Battery quantities without symbols.** A cell's capacity is the charge it can deliver, in C, with the
  milliampere hour of battery labels named once and converted (1 mA h = 3.6 C); its energy is in kJ,
  with the watt hour named once (1 W h = 3.6 kJ); specific energy in kJ kg⁻¹ or MJ kg⁻¹, with W h kg⁻¹
  named once. Write charge, current and power in words with their units: *Q* is the reaction quotient,
  *q* is heat, *I* is the ionic strength (7.5), *P* is unassigned (formatting §7 allows non-SI units
  only to explain a conversion, as 8.3 did for mmHg).

**Collisions:**

- **K⁺ against K the kelvin against *K* the constant.** This section has potassium ions, kelvin and
  perhaps an equilibrium constant in the same paragraphs. The ion always carries its charge (K⁺,
  `\mathrm{K^+}`); the unit is `\kelvin` inside `\SI`; the constant, if it appears at all, is italic
  *K*. In alt text and long descriptions, which are read aloud, write "potassium ion", "sodium ion",
  "kelvin" and "equilibrium constant" in words.
- ***z*** bare is the charge number of the cell reaction; an ion's charge number always carries a label.
- ***E*** is a potential, never an energy; a battery's energy is written in words.
- ***F*** is the Faraday constant only (never the phase rule of 7.4).
- ***η*** is the efficiency of Section 4.3 and is IUPAC's overpotential: use neither symbol; write
  efficiencies in percent in words and the overpotential as "the voltage lost at the electrodes".
- ***φ*** is the fugacity coefficient (5.4): do not write the membrane potential as a difference of
  inner potentials *φ*; *E*<sub>mem</sub> serves.
- **p as operator against *p* as pressure:** upright p in pH; italic *p*<sub>O<sub>2</sub></sub>.
- ***θ*** is the Celsius temperature: write "37 °C (310 K)" in words with kelvin alongside, without the
  symbol.

**Terms** (`\term` once each): battery (a set of cells connected in series, and in everyday use a single
cell; one sentence), primary cell and rechargeable (secondary) cell, capacity (of a cell), fuel cell,
corrosion, sacrificial anode, cathodic protection (if used), concentration cell, membrane potential,
equilibrium potential, resting potential, action potential. Do not `\term` cell potential, Faraday
constant, galvanic or electrolytic cell, anode, cathode (9.1), standard electrode potential, Nernst
equation (9.2), non-expansion work (5.1), activity (7.5).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 9 now; it is copied into SB before
you start. The keys for each section are listed in `work/ch09/registry_values.md`, and the registry
agent's numbers check is `work/ch09/flags_registry.json`. Read **both in full**: a finding there may
concern every section. If either file is missing when you start, say so in your note and add the values
you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of H<sub>2</sub>O(l),
H⁺(aq), OH⁻(aq), K⁺(aq) and Cl⁻(aq), of Fe<sub>2</sub>O<sub>3</sub>(s); *S*° of H<sub>2</sub>,
O<sub>2</sub>, Fe, Na, K and Al; the O<sub>2</sub> mole fraction of dry air (`materials.dry_air`);
`constants.e` and `constants.N_A`; ATP, ADP and P<sub>i</sub> (Chapter 8 fill, the keys Section 8.3
uses). Likely needs, from the Chapter 9 fill: the chapter's table of standard electrode potentials (one
source, shared), including Li⁺/Li, Mg²⁺/Mg, Zn²⁺/Zn, Fe²⁺/Fe, PbSO<sub>4</sub>/Pb, O<sub>2</sub>/H<sub>2</sub>O
and PbO<sub>2</sub>/PbSO<sub>4</sub>; Δ<sub>f</sub>*H*° and *S*° of Pb(s), PbO<sub>2</sub>(s),
PbSO<sub>4</sub>(s) and HSO<sub>4</sub>⁻(aq) or SO<sub>4</sub>²⁻(aq), if you compute the lead–acid
*E*° from formation values (otherwise from the two potentials); the measured open-circuit voltage of a
charged lead–acid cell; the nominal voltage and specific energy of a lithium-ion cell and the specific
energy of a lead–acid battery (one cited source each, such as a manufacturer's datasheet or a DOE or
review table); the rated voltage and capacity of an AA alkaline cell and of a coin cell (or a 9 V
battery), from manufacturers' datasheets; the operating voltage of a hydrogen fuel cell at a stated
current density (DOE or a review); for the In practice box, the charge per kilogram of a zinc,
aluminum or magnesium anode alloy and a design protection current density for steel in seawater (an
industry practice document); for the nerve, intracellular and extracellular concentrations of K⁺, Na⁺
and Cl⁻ (or Ca²⁺) in one named mammalian cell type, the measured resting potential and the peak of the
action potential, all from one physiology source; for a problem, the specific capacitance of a cell
membrane.

**Formation values of ions.** Never form Δ<sub>f</sub>*G*° of a single ion by subtracting element
entropies from its *S*° by hand. Write the balanced cell reaction, in which the charges cancel, and form
Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° from every species in it. For the hydrogen–oxygen cell,
H<sub>2</sub>(g) + ½ O<sub>2</sub>(g) → H<sub>2</sub>O(l) with *z* = 2, a trial gives *E*° ≈ 1.23 V; for
K⁺ at body temperature with typical neuron concentrations, *E*<sub>K⁺</sub> ≈ −90 mV; these are orders of
magnitude for your planning, not numbers to type.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s93-…}` from `compute/ch09/ch09_03.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (the chapter rule in §2). Small or
large numbers go into scientific notation in math mode: write the mantissa and the exponent as two
keys, because `sig()` returns plain decimals. Write 298.15 K only where the exact standard temperature
is meant; a converted temperature keeps the decimals of its input (`spec/formatting.md` §7): 37 °C is
310 K, and a membrane potential at body temperature uses 310 K. Values earlier chapters printed are
recomputed from the registry in your own script, never read from their `\val` keys. In matplotlib labels
write ° as the Unicode character and an asterisk as a plain *.

## 6. Math to explain at first use

The outline lists no Math note for this section, and none is needed: the logarithms are those of the
Nernst equation, whose factor 2.303 is Section 9.2's Math note for the chapter (do not repeat it; cite
9.2 in a clause where you first use the Nernst slope at 310 K). Two steps deserve a sentence each in the
text:

1. **The logarithm of a ratio** in a concentration cell and a membrane potential: ln(*c*<sub>out</sub>/*c*<sub>in</sub>)
   changes sign when the ratio passes 1, so the sign of the potential says which side holds more of the
   ion; a tenfold ratio is worth 61.5 mV at 310 K for a singly charged ion (from the script).
2. **Energy = charge × voltage** for a battery (Section 2.1), so the energy of a cell is its capacity times
   its voltage; one sentence, before the misconception.

## 7. References to imitate for form, not content

`book/src/ch05_01.tex` (the In practice box "Fuel cells and the Carnot limit", for what not to repeat and
for the form of an application box with numbers), `book/src/ch05_04.tex` (a Common misconception answered
with a number, beside an In practice box), `book/src/ch03_03.tex` (`fig-ch03-cal-bomb`, a TikZ schematic
made under the apparatus layout rule, if you draw the corrosion drop), `book/src/ch06_02.tex`
(`fig-ch06-coe-three`, a computed figure with marked levels and direct labels), their `_exercises.tex`
and `_solutions.tex`, and `book/compute/ch05/ch05_01.py`. The voice comes from `spec/voice_textbook.md`
(§5 samples, §6 what sounds wrong), not from Chapters 1–7. The voice file's §5 sample includes a cooking
story; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch09_03.tex` | replace the placeholder; starts `\section{Electrochemistry at work}\label{sec-ch09-applications}` (numbers as 9.3) |
| `SB/src/ch09_03_exercises.tex` | starts `\exgroup{sec-ch09-applications}`, then exercises and problems |
| `SB/src/ch09_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch09/ch09_03.py` | every number; writes `SB/compute/out/ch09_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch09_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch09/09-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `app-`: `eq-ch09-app-…`, `fig-ch09-app-…`,
`tab-ch09-app-…`, `ex-ch09-app-…`, `der-ch09-app-…`, `exr-ch09-app-…`. `\val` keys start with `s93-`.
Cross-reference an exercise with `\ref{exr-ch09-app-…}` (prints as E9.n; it works in both editions).
Do not edit the chapter file `SB/src/ch09.tex`, the placeholders for 9.1 and 9.2, the opener,
Chapters 1–8, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your note.
The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s93/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch9\.S3|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s93/src/ch09_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The lead–acid cell reaction (Pb + PbO<sub>2</sub> + 2 H⁺ + 2 HSO<sub>4</sub>⁻ → 2 PbSO<sub>4</sub> +
2 H<sub>2</sub>O), the oxygen couple's Nernst equation at pH 7 with *p*<sub>O<sub>2</sub></sub>, and the
membrane-potential derivation are wide: set them as `align` lines and check the 320 px reflow. Check also
that MathML reads the ion charges (K⁺, Na⁺, HSO<sub>4</sub>⁻), *E*<sub>K⁺</sub> and the units mA h and
W h sensibly in the HTML (`\SI` with `\milli\ampere\hour`; if LaTeXML renders the hour badly, say so in your
note). Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Batteries, as text.** What sets a cell's voltage is its chemistry: Δ<sub>r</sub>*G* per mole of
  electrons (9.1); what sets its capacity is how much reactant it holds; its energy is the product
  (§6 item 2). Primary and rechargeable cells; cells in series add their voltages (a battery, in the strict
  sense). The lead–acid cell: its two half-reactions, *E*° from the two standard potentials (or from
  formation values) and *z* = 2, six cells for the 12 V of a car battery, and the acid as a reactant, so
  the open-circuit voltage falls as the acid is used (measured value from the registry; the concentrated
  acid is beyond Section 7.5's law, one clause). The lithium-ion cell: lithium ions shuttle between
  graphite and a metal oxide while electrons take the wire; lithium is the lightest metal and has the most
  negative standard potential in the table (registry), which gives a high voltage per kilogram; water would
  be electrolyzed above about 1.23 V (computed once for this section), so the electrolyte is a lithium salt
  in an organic solvent. Its voltage is measured (registry), not computed: the electrode materials are not
  in the formation tables (one clause). Keep the chemistry of the electrodes qualitative (no band structure,
  `spec/style_guide.md` §1).
- a **Common misconception**, worded as the wrong idea: "Many people assume that a battery with a higher
  voltage stores more energy." The reply, with numbers from datasheets (registry): energy is capacity times
  voltage, so a 3 V coin cell holds a small fraction of the energy of a 1.5 V AA cell (numbers in kJ from
  the script, with W h named once), and a lithium-ion cell holds more per kilogram than a lead–acid cell
  mainly because its reactants are light, not only because its voltage is higher (specific energies from the
  registry). Cite Section 9.1 in a clause for the point that the charge is not stored; do not repeat it.
- **Fuel cells, as text** (respecting §2's list of what 5.1 did): a cell fed continuously with its
  reactants; the hydrogen–oxygen cell's half-reactions in acid; its *E*° from Δ<sub>r</sub>*G*° of liquid
  water (recomputed); under load the voltage falls to the operating value (registry) because of the voltage
  lost at the electrodes and in the electrolyte, and the electrical work per mole of hydrogen falls with it
  in proportion, the rest of −Δ<sub>r</sub>*H*° leaving as heat; 5.1's efficiency limit cited in one
  clause, not recomputed. One sentence that an electrolyzer runs the same reaction backward (9.1's
  electrolysis, cited).
- a **Quick example** (2–5 lines): a fuel-cell stack. *E*° and the operating voltage per cell, the number
  of cells in series for a stated stack voltage, and the electrical work and the heat per mole of hydrogen
  at the operating voltage, all from the script.
- **Corrosion, as text.** Rusting iron is a galvanic cell whose anode and cathode lie on the same piece of
  metal, short-circuited through the metal itself: Fe → Fe²⁺ + 2 e⁻ where the metal dissolves, and
  O<sub>2</sub> reduced where the water holds oxygen. The driving potential from the Nernst equation (cited,
  9.2) for the oxygen couple in neutral water at air's *p*<sub>O<sub>2</sub></sub> (registry mole fraction)
  against Fe²⁺/Fe at a stated low Fe²⁺ activity (say which value and why; corrosion engineers take
  10⁻⁶ as the threshold), from the script. Salt water speeds corrosion because it carries the ionic current
  between anode and cathode (in words; no conductivity theory). A water drop on iron is an oxygen
  concentration cell: the oxygen-rich rim becomes the cathode and the metal under the center dissolves,
  so the pit forms where oxygen is scarce (a figure, optional; it also prepares the concentration cells
  below). Passivation (the oxide films of aluminum and stainless steel) in one sentence.
- an **In practice** box (`\begin{practice}{…}`): protecting steel. Coatings, galvanizing (a zinc layer
  that corrodes first, because Zn²⁺/Zn lies below Fe²⁺/Fe in the series, so a scratch does not rust; tin
  plate, above iron, makes a scratch worse, one sentence), and sacrificial anodes of zinc, aluminum or
  magnesium bolted to ship hulls, pipelines and household water heaters. One number: the mass of anode
  consumed per year for a stated protected area at the design current density, from the anode's charge
  per kilogram (registry) or from *zF* and the molar mass (both from the script, with current written in
  words); one clause on impressed-current protection.
- **Concentration cells and nerve membranes, as text with the Worked example.** A concentration cell has
  the same couple on both sides, so *E*° = 0 and the Nernst equation leaves only the ratio of activities
  (`eq-ch09-app-conc`; one example, such as a silver or copper concentration cell, or the drop's oxygen
  cell above). A membrane that lets only one kind of ion through is such a cell without electrodes: ions
  cross until the electrical work of moving a mole of them through the membrane potential, *z*<sub>J</sub>*F*
  times *E*<sub>mem</sub> (9.1's charge times potential), balances the Gibbs energy of the concentration
  difference, *RT* ln(*c*<sub>out</sub>/*c*<sub>in</sub>); setting the sum to zero gives the equilibrium
  potential (`eq-ch09-app-mem`; derive it in three or four lines, stating the sign convention, inside
  relative to outside, and that activity coefficients cancel in the ratio). A nerve cell at rest sits
  near the potassium equilibrium potential because its membrane at rest passes mainly K⁺; when sodium
  channels open, the potential swings toward the sodium equilibrium potential, and that swing is the
  action potential (in words with the measured peak from the registry; no Hodgkin–Huxley equations and
  no Goldman equation, at most one clause naming that the resting value is a weighted compromise between
  the ions' equilibrium potentials). The sodium–potassium pump restores the gradients at the cost of ATP
  (one clause, Section 8.3). The cell's gradients are its battery, recharged by metabolism: one sentence
  that ties back to the chapter idea.
- a **Worked example**: the equilibrium potentials of a nerve cell. *E*<sub>K⁺</sub> and *E*<sub>Na⁺</sub>
  at 310 K from the registry's concentrations, against the measured resting potential and the peak of the
  action potential (differences in mV). What the student would ask: why is the inside of a resting nerve
  cell negative? Your turn: the equilibrium potential of Cl⁻ (*z*<sub>J</sub> = −1) or of Ca²⁺
  (*z*<sub>J</sub> = +2, a large ratio and half the slope per decade), with the answer in brackets.

Box count: Common misconception, Quick example, In practice, Worked example; four, no two of a type
adjacent. If the text reads better with lithium-ion cells as the In practice box, move corrosion
protection into the text and keep four boxes.

**History.** None needed, and no historical image: the section tells no history (no Galvani, no
Hodgkin and Huxley beyond a name, and then only with a registry source).

Figures (one, or two at most): (1) the potentials of a nerve cell on one vertical axis, computed and
measured: *E*<sub>K⁺</sub>, *E*<sub>Cl⁻</sub> (if used), the measured resting potential, the measured
action-potential peak and *E*<sub>Na⁺</sub>, at 310 K, as labeled levels or short horizontal bars, with a
zero line. Message: at rest the membrane sits near the potassium equilibrium potential, and during an
impulse it swings toward the sodium one. Computed values as one style, measured ones as another, both
named in the caption ("computed from the Nernst equation", "measured"), brand colors with distinct dash
patterns or markers (`spec/figures_and_accessibility.md` §3), direct labels, axis "Membrane potential,
*E*<sub>mem</sub>/mV"; CSV of the plotted values. (2) Optional: a TikZ schematic of a water drop on iron:
the oxygen-rich rim as cathode, the center as anode, electrons through the metal, Fe²⁺ and OH⁻ meeting to
form a ring of rust; apparatus layout rule (§4: labels on one side, no leader crossing the drop), caption
ending "Schematic, not to scale"; every schematic gets a human editor's review, so cut it if it is not
clear. Each figure with caption (finding first), alt text and long description (through `\val` where
they hold numbers, literal Unicode, "potassium ion" in words).

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the voltage of a stated number of lead–acid cells in series and the
theoretical specific energy of the lead–acid reaction per kilogram of reactants (from −Δ<sub>r</sub>*G*°
and the molar masses), against the registry's practical value; the capacity of a stated phone or laptop
cell in coulombs and its energy in kJ from its label values; the number of fuel cells in a stack for a
stated voltage and the heat released per mole of hydrogen at a stated operating voltage; the driving
potential for corrosion of iron at pH 7 and in rain at a stated lower pH (Nernst, oxygen couple); why a
scratch in galvanized steel does not rust and one in tin plate does (from two potentials, a sentence and a
number); the potential of a stated concentration cell; the change in the potassium equilibrium potential
when the K⁺ outside a cell rises from the normal value to a stated value in hyperkalemia, and why that
matters for the heart (medicine). Problems 1–3, for example: the number of K⁺ ions that cross a square
centimeter of membrane to charge it to the resting potential (from the specific capacitance, registry), and
the fraction of the cell's K⁺ that this is, which shows why one impulse barely changes the concentrations;
the Gibbs energy the sodium–potassium pump needs per cycle (three Na⁺ out, two K⁺ in, against both the
concentration ratios and the membrane potential) compared with ATP's Δ<sub>r</sub>*G*′ at cellular
concentrations (Section 8.3, recomputed from the registry); the energy stored in an electric car's
lithium-ion pack of stated mass (registry specific energy), compared with the enthalpy of combustion of a
tank of gasoline (registry, Section 3.2) and with the share of each that reaches the wheels (stated
efficiencies, registry). Each with a full worked solution whose numbers come from the compute script.
Vary contexts (consumer electronics, cars and energy, ships and pipelines, medicine and physiology, the
laboratory). Avoid temperature coefficients and pH electrodes (9.2), the Daniell cell and electrolysis
(9.1), and the fuel-cell efficiency limit, reversible heat and Carnot comparison (5.1).
