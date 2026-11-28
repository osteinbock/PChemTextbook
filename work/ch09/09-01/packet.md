# Section packet: 9.1 Electrochemical cells

Chapter 9 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–7 are merged (Chapter 7's chapter editor is still polishing it) and
Chapter 8 is with its checkers and editors; you work only in your sandbox `sandboxes/s91/` (called
SB below), a copy of `book/` prepared by the orchestrator. Sections 9.2 and 9.3 are written at the
same time in `sandboxes/s92/` and `s93/`; the orchestrator merges all three into `book/` afterward.
In SB, Chapters 1–7 are real; Chapter 8 may still be a heading-only placeholder. Your prompt carries
the common block `work/prompts/writer_common_v3.md`; where this packet and the rule files differ,
the rule files win.

## 1. Assignment

- **Section:** 9.1 *Electrochemical cells*, Chapter 9 *Electrochemistry*, the first of three. Chapter 9
  is the last chapter of Part I.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 300 words on the lead (a concrete cell, and the history if you tell it); 650 on half-reactions,
  the cell, its diagram and the sign conventions (with the figure); 450 on the four electrode types;
  700 on Δ<sub>r</sub>*G* = −*zFE* and the standard cell potential; 450 on the Worked example; 300 on
  the misconception; 350 on electrolytic cells and the In practice box.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 9.1 | Electrochemical cells | 4 | Half-reactions and cell notation; galvanic and electrolytic cells; electrode types; Δ<sub>r</sub>*G* = −*zFE* | — |

  The title is kept as a standard name (OS, 2026-11-12, `spec/CHANGELOG.md`). Subsection headings
  are checked too (CLAUDE.md rule 4): do not use "Galvanic and electrolytic cells" (it joins two
  Levine headings, `work/title_check_ch03-09.md`), "Half-reactions and electrodes", "Varieties of
  cells" or "The cell potential" (Atkins wording). Headings made of standard names alone ("Cell
  diagrams", "The Faraday constant") are fine.
- **Chapter idea** (the opener stub `SB/src/ch09_opener.tex`, written by the orchestrator; do not
  edit it): "Batteries, fuel cells, corrosion and every nerve impulse turn Gibbs energy into
  electrical work, or the reverse." Its "Before you start" reads "Chemical equilibrium (Chapter 8);
  activities (Section 7.5)." This section lays the principle under all four: a cell separates the
  oxidation from the reduction, so the electrons of a reaction must travel through a wire, and the
  voltage measured with no current flowing is the reaction Gibbs energy per unit of charge.

## 2. Neighbors

**Who owns what in Chapter 9.** All three sections are written at the same time. In SB, Sections
9.2 and 9.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch09-nernst}` and `Section~\ref{sec-ch09-applications}`, never to their equations,
tables, figures or boxes.

| Topic | Owner |
| --- | --- |
| **Half-reactions, balanced with electrons (a brief general-chemistry review); the electrochemical cell, its electrodes and electrolyte; anode and cathode; galvanic and electrolytic cells; the salt bridge and the liquid junction (one sentence); cell diagrams in IUPAC notation; the cell potential *E* as the potential of the right-hand electrode measured against the left-hand one, with the cell reaction written for oxidation at the left; the four electrode types; the potential measured at zero current; the Faraday constant *F* = *eN*<sub>A</sub>; the charge number *z*; Δ<sub>r</sub>*G* = −*zFE* from Section 5.1's non-expansion work; the standard cell potential *E*° and Δ<sub>r</sub>*G*° = −*zFE*° for a whole cell; why *E* does not change when the equation is doubled (one sentence); electrolysis: the minimum voltage and the amount converted per unit charge; the Daniell cell; the misconception that a battery stores charge; an industrial electrolysis (In practice)** | **9.1** |
| Standard electrode potentials; the standard hydrogen electrode and its convention; *E*° = *E*°<sub>right</sub> − *E*°<sub>left</sub>; the table and the electrochemical series; combining half-reactions (its misconception); the Nernst equation and the Math note on the factor 2.303; *K* from *E*°; reference electrodes in use; pH and ion-selective electrodes; Δ<sub>r</sub>*S* and Δ<sub>r</sub>*H* from d*E*/d*T*; mean activity coefficients from cell potentials | 9.2 |
| Batteries (lead–acid, lithium-ion, consumer cells; capacity and energy); fuel cells (voltage, voltage under load, stacks); corrosion and its prevention; concentration cells; membrane potentials of nerve cells | 9.3 |

So in this section: number Δ<sub>r</sub>*G* = −*zFE* (suggested `eq-ch09-cel-drg`) and, if you
display it, Δ<sub>r</sub>*G*° = −*zFE*° (`eq-ch09-cel-drgstd`); the other two sections will cite them
after the merge. You define *E*° for a whole cell in one or two sentences, because your Worked example
needs it; you do not introduce potentials of single electrodes, the hydrogen electrode as the zero of
a scale, a table of potentials or the electrochemical series (9.2). Where your Worked example compares
a computed *E*° with experiment, the script forms the measured standard cell potential as the
difference of the registry's two tabulated electrode potentials, and the text calls it "the measured
standard cell potential" without naming the electrode values. The Nernst equation, *K* from *E*°, and
how *E* changes with composition or temperature are 9.2's: at most one clause that *E* depends on the
composition of the cell, with no equation. No batteries beyond the Daniell cell as a historical
device, no fuel cells, no corrosion (9.3; fuel cells also 5.1).

**Chapter 9's shared examples, so that no calculation is done twice.** The Daniell cell
(Zn | Zn²⁺ ‖ Cu²⁺ | Cu) is yours: your Worked example and figure. The copper–silver cell
(Cu + 2 Ag⁺ → Cu²⁺ + 2 Ag) is yours (Your turn). Your In practice electrolysis (aluminum smelting or
chlor-alkali, §10) is yours. 9.2 takes K⁺/K from formation values, the iron couples, copper(I), silver
bromide and the silver–silver chloride cell's temperature coefficient; 9.3 takes the hydrogen–oxygen
cell and the 1.23 V of water, lead–acid and lithium cells, iron corrosion and nerve membranes. Others
may name the Daniell cell in words, without its numbers. **One rule for the whole chapter:**
Δ<sub>r</sub>*G*° at 298.15 K comes from the registry's Δ<sub>f</sub>*H*° and *S*° of every species in
the balanced reaction, Δ<sub>r</sub>*G*° = Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*° (as Sections 5.1
and 8.1 did), printed to 0.1 kJ mol⁻¹; *E*° computed from the printed Δ<sub>r</sub>*G*° is printed
to 0.001 V; measured potentials are printed as the registry's table gives them; a difference between
computed and measured is printed in mV. *F* is computed as *eN*<sub>A</sub> from the registry's
`constants.e` and `constants.N_A` (unless `work/ch09/registry_values.md` names an *F* key, which then
all three sections use) and printed to five significant figures; check that the printed number carries
a thousands comma (96,485), as the style checkers require for numbers of 10,000 or more.

**Overlap with Chapters 1–7 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 2.1 (`sec-ch02-systems`) treats a battery as a system that does work on its surroundings, gives
  electrical work as voltage times current times time (Example `ex-ch02-sys-boundary`, a battery
  driving a heater coil) and fixes the sign convention: *w* is work done on the system. Cite it in one
  clause where you turn voltage times charge into −*zFE* per mole of reaction; do not repeat the heater.
- 5.1 (`sec-ch05-gibbs`) owns the subsection "Work other than expansion": the non-expansion work
  *w*<sub>nonexp</sub> ≥ Δ*G* (`eq-ch05-gib-wnonexp`), with the equal sign for a reversible change,
  "such as the electrical work of a battery or a fuel cell". Your derivation starts from that equation:
  cite it, do not re-derive the inequality. Its ozone generator (an electric discharge must supply at
  least Δ<sub>r</sub>*G*°) is the electrolytic idea in another form; one clause at most. Its In practice
  box "Fuel cells and the Carnot limit" and its methanol paragraph belong to 5.1 and 9.3; do not
  discuss fuel cells.
- 3.3 (`sec-ch03-calorimetry`) calibrates a calorimeter electrically (voltage × current × time): not
  needed.
- 7.4 (`sec-ch07-binary`) writes the phase rule *F* = *C* − *P* + 2: never mention it (collision with
  the Faraday constant, §4).

**Chapter 7** (Section 7.5 is final in substance but its chapter editor is still polishing; cite it by
section label; the equation labels seen in `book/src/ch07_05.tex` today, `eq-ch07-act-mean`,
`eq-ch07-act-ionic` and `eq-ch07-act-dh`, may change, so prefer the section label):

- **7.5 Real solutions and activities** (`sec-ch07-activities`) argues that a solution stays
  electrically neutral, so no experiment measures the activity of one kind of ion alone. The same fact
  is why a cell needs two electrodes and why a voltmeter reads only a difference between them: one
  sentence, citing the section. It also says that *γ*<sub>±</sub> is measured from "the voltages of
  electrochemical cells"; 9.2 delivers that, not you. It writes ion charge numbers *z*<sub>J</sub>,
  *z*<sub>+</sub>, *z*<sub>−</sub>, always with a label (see §4 on *z*).

**Chapter 8** (in its checkers and editors; cite only by section label, never its equations, figures or
numbers). From the outline and the Chapter 8 packets:

- **8.1** (`sec-ch08-constant`) owns Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*, *K* =
  exp(−Δ<sub>r</sub>*G*°/*RT*) and the rule that multiplying an equation by *n* multiplies
  Δ<sub>r</sub>*G*° by *n*. Its draft spends its one forward pointer on you: "An electrochemical cell
  offers a second route, because it measures the reaction Gibbs energy directly as a voltage,
  Δ<sub>r</sub>*G* = −*zFE* (Chapter 9)." You deliver it: say plainly that a cell at zero current
  measures Δ<sub>r</sub>*G* at the composition it actually holds. Do not write ln *Q* here.
- **8.3** (`sec-ch08-solution`) states the convention that H⁺(aq) has zero Δ<sub>f</sub>*H*°,
  Δ<sub>f</sub>*G*° and *S*°, and writes the proton as `\mathrm{H^+(aq)}`. Your Worked example uses
  formation values of aqueous ions: one clause citing 8.3 for the convention; do not restate the
  argument for it. 8.2 and 8.4 (`sec-ch08-shifting`, `sec-ch08-compositions`) are not needed.

**Key ideas you build on, verbatim:**

- 2.1 (`sec-ch02-systems`): "Energy crosses the boundary of a closed system only as heat or as work;
  the change in internal energy is their sum, $\Delta U=q+w$, although $q$ and $w$ themselves depend
  on the path."
- 3.2 (`sec-ch03-formation`): "The standard enthalpy of any reaction follows from the standard
  enthalpies of formation of its reactants and products; mean bond enthalpies give rougher estimates
  where no tabulated value exists."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 7.5 (`sec-ch07-activities`, wording may still change): "Activities replace mole fractions and
  molalities in the chemical potentials of real solutions; ions have a measurable mean activity
  coefficient, which the Debye--Hückel law predicts at high dilution."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, and only to Section 9.2 (for example, that each electrode can be given its own
potential on a common scale), delivered there; prefer none. Nothing beyond Chapter 9: Part I ends
here, and Part II does not treat electrochemistry.

## 3. Prerequisites the reader brings

General chemistry: oxidation numbers; balancing redox equations by half-reactions in acidic and basic
solution; galvanic (voltaic) cells with a salt bridge, anode and cathode; *E*°<sub>cell</sub> =
*E*°<sub>cathode</sub> − *E*°<sub>anode</sub> and Δ*G*° = −*nFE*° as recipes; electrolysis and
Faraday's laws (mass deposited from current and time). Introductory physics: charge, current, potential
difference, 1 V = 1 J C⁻¹, a current as charge per time. Chapter 2: electrical work and its sign (2.1).
Chapter 3: formation values (3.2). Chapter 4: standard entropies (4.4). Chapter 5: Δ<sub>r</sub>*G*°
from formation values and −Δ*G* as the most non-expansion work (5.1). Chapter 7: ions and electrical
neutrality (7.5). Chapter 8: Δ<sub>r</sub>*G* at the actual composition (8.1); the H⁺ convention (8.3).

## 4. Notation (`spec/notation.md`)

**Listed:** ***E*, *E*°** cell potential and standard cell potential (§3); ***z*** the charge number of
the cell reaction, the number of electrons transferred per mole of reaction as the equation is written
(§3); ***F*** Faraday constant (§2); ***e*** elementary charge (italic) and *N*<sub>A</sub> (§2);
Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*°, Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*S*° (§1); ***ξ*** extent of
reaction (§3), so that the charge passed when the reaction advances by Δ*ξ* is *zF*Δ*ξ*; *R*, *T*.

**Not in notation.md; use these forms and mention them in your note** (the three Chapter 9 writers use
the same forms; the chapter reader collects one batch):

- **Cell diagrams** in IUPAC notation: a single bar for a phase boundary, a double bar for a salt
  bridge, a comma between species in the same phase, the anode (oxidation) on the left. Write them in
  math mode as `$\mathrm{Zn(s)}\,|\,\mathrm{Zn^{2+}(aq)}\,\|\,\mathrm{Cu^{2+}(aq)}\,|\,\mathrm{Cu(s)}$`;
  all three sections use this form. Describe the first diagram in words as well, because a screen
  reader announces the bars as "vertical bar".
- ***E*** is defined in words as the potential of the right-hand electrode of the diagram measured
  against the left-hand one, and the cell reaction is written with oxidation at the left electrode, so
  a positive *E* means the reaction runs as written. The formula *E*° = *E*°<sub>right</sub> −
  *E*°<sub>left</sub> with electrode potentials is 9.2's. **Do not write *E*<sub>cell</sub>:**
  notation.md lists *E* for the cell potential; 9.2 marks electrode potentials with the couple,
  *E*°(Cu²⁺/Cu).
- **The electron** in half-reactions is `\mathrm{e^-}`, upright, a species, not the elementary charge
  *e* (italic).
- **Ions** as formulas with their state, `\mathrm{Zn^{2+}(aq)}`; H⁺(aq) as Section 8.3 writes it.
- **Charge and current have no symbols here.** *Q* is the reaction quotient (8.1) and *q* is heat
  (Chapter 2), so write the charge in words or as *zF*Δ*ξ*. *I* is the ionic strength (7.5), so write
  "a current of 2.0 A" in words, as Section 2.1 did. If you find you need a symbol for current,
  propose it in your note instead of using one.
- **Units:** V and mV; C mol⁻¹ for *F*; 1 C = 1 A s and 1 J = 1 C V, which give *zFE* in J mol⁻¹
  (one clause in the text: the unit check of Δ<sub>r</sub>*G* = −*zFE*). Industrial energy figures are
  often quoted in kilowatt hours: name the unit once, converted (1 kW h = 3.6 MJ), and compute in MJ
  (formatting §7 allows non-SI units only to explain a conversion).

**Collisions:**

- ***z*** bare is the charge number of the cell reaction, a positive pure number. The charge number of
  an ion always carries a label (*z*<sub>J</sub>, *z*<sub>+</sub>, *z*<sub>−</sub>, 7.5's forms). General
  chemistry writes *n* for the number of electrons; say once that this book writes *z*, because *n* is
  the amount of substance.
- ***F*** is the Faraday constant only. In Section 7.4 *F* counts degrees of freedom in the phase rule;
  never mention the phase rule here. Some other books write *F* for the Helmholtz energy; this book
  writes *A* (5.1), and no sentence needs to say so.
- ***E*** is a potential, never an energy: energies are Δ<sub>r</sub>*G*, *w* or "energy" in words.
- ***e*** italic is the elementary charge, upright e is Euler's number, e⁻ is the electron.
- ***η*** is the efficiency of Section 4.3. IUPAC's symbol for the overpotential is also *η*: write the
  extra voltage of a real electrolysis cell in words ("the voltage beyond the minimum").
- **Anode and cathode** are defined by oxidation and reduction in both kinds of cell; their signs differ
  (in a galvanic cell the anode is the negative terminal, in an electrolytic cell the positive one). Say
  this explicitly, because students learn the signs and then misapply them.
- ***θ*** is the Celsius temperature; write "25 °C (298 K)" in words with kelvin alongside, without the
  symbol.

**Terms** (`\term` once each): electrochemical cell, electrode, half-reaction, anode, cathode,
galvanic cell ("voltaic cell" named once), electrolytic cell, electrolysis, salt bridge, cell diagram,
cell potential (with its older name, electromotive force or emf, named once), Faraday constant,
standard cell potential. Do not `\term` non-expansion work, standard reaction Gibbs energy (5.1),
activity (7.5), reaction Gibbs energy, reaction quotient, equilibrium constant (8.1). Leave to 9.2:
standard electrode potential, standard hydrogen electrode, reference electrode, electrochemical series,
Nernst equation, glass electrode, ion-selective electrode. Leave to 9.3: battery, fuel cell, corrosion,
concentration cell, membrane potential.

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 9 now; it is copied into SB before
you start. The keys for each section are listed in `work/ch09/registry_values.md`, and the registry
agent's numbers check is `work/ch09/flags_registry.json`. Read **both in full**: a finding there may
concern every section. If either file is missing when you start, say so in your note and add the values
you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of H⁺(aq),
OH⁻(aq), K⁺(aq), Cl⁻(aq) and Ag⁺(aq), of H<sub>2</sub>O(l), AgCl(s), Al<sub>2</sub>O<sub>3</sub>(s),
Fe<sub>2</sub>O<sub>3</sub>(s) and CO<sub>2</sub>(g); *S*° of Cu, Fe, Al, Na, K, C, H<sub>2</sub>,
O<sub>2</sub> and Cl<sub>2</sub>; the molar mass of Cu; `constants.e` and `constants.N_A` (exact since
2019; the entry's note derives *F* = *eN*<sub>A</sub> and −*w*<sub>e,max</sub> = −Δ<sub>r</sub>*G* =
*zFE*). Ion keys with charge 2 or more use a caret (`Zn^2+`, `Cu^2+`), the Chapter 8 convention.
Likely needs, from the Chapter 9 fill: Δ<sub>f</sub>*H*° and *S*° of Zn²⁺(aq) and Cu²⁺(aq), *S*° and
molar mass of Zn(s), *S*° of Ag(s) (not yet in the registry); the chapter's table of standard electrode
potentials (one source, shared by all three sections), from which the script forms the measured
standard cell potentials of the Daniell and copper–silver cells as differences; for the In practice box
either (a) aluminum smelting: Gibbs energies of formation of Al<sub>2</sub>O<sub>3</sub> and CO<sub>2</sub>
at the cell temperature (JANAF tables, as Chapter 8 used above 298.15 K), the operating cell voltage,
the current efficiency and the electrical energy per kilogram of aluminum from one industry or review
source, or (b) chlor-alkali electrolysis: the registry's Cl⁻, OH⁻, H<sub>2</sub>O, Cl<sub>2</sub> and
H<sub>2</sub> values with an operating cell voltage and energy per metric ton of chlorine from one
source; if you tell the history, `history` entries for Volta's pile (1800) and Daniell's cell (1836)
with checked sources, and any image in `registry/images.json`.

**Formation values of ions.** Never form Δ<sub>f</sub>*G*° of a single ion by subtracting element
entropies from its *S*° by hand: the ionic entropies rest on the H⁺ convention, and the formation
reaction of an ion carries an electron term that is easy to drop. Always write the balanced cell
reaction, in which the charges cancel, and form Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° from every
species in it. For the Daniell cell, Δ<sub>r</sub>*S*° = *S*°(Zn²⁺) + *S*°(Cu) − *S*°(Zn) − *S*°(Cu²⁺).
A trial with common table values gives *E*° ≈ 1.10 V for the Daniell cell and ≈ 0.46 V for the
copper–silver cell, within a few mV of the measured values; these are orders of magnitude for your
planning, not numbers to type.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s91-…}` from `compute/ch09/ch09_01.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (the chapter rule above). Small or
large numbers go into scientific notation in math mode: write the mantissa and the exponent as two
keys, because `sig()` returns plain decimals. Write 298.15 K only where the exact standard temperature
is meant; a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values
earlier chapters printed are recomputed from the registry in your own script, never read from their
`\val` keys. In matplotlib labels write ° as the Unicode character and an asterisk as a plain *.

## 6. Math to explain at first use

The outline lists no Math note for this section, and none is needed: the section uses products,
ratios and proportionality only. Two steps deserve a clause each in the text, not a Math note:

1. **The unit check** of Δ<sub>r</sub>*G* = −*zFE*: C mol⁻¹ × V = J mol⁻¹, because a volt is a joule
   per coulomb; with one number from the script, a potential of 1 V with *z* = 1 is about 96 kJ mol⁻¹,
   and *RT*/*F* at 298.15 K is about 26 mV (from the script), the potential that corresponds to *RT*
   per mole of reaction. That second number ties the voltages of cells to the size of *K* in Section
   8.1 without writing *K*; use it only if it reads well.
2. **Proportionality in electrolysis:** the amount converted is the charge divided by *zF* per mole of
   reaction, so twice the charge gives twice the product (Section 1.1's Math note on proportionality,
   cite it in a clause if you like).

Do not write a logarithm in this section. If you find you need one, the 2.303 Math note is 9.2's.

## 7. References to imitate for form, not content

`book/src/ch05_01.tex` (the subsection "Work other than expansion", a Worked example from formation
values, an In practice box with a number attached), `book/src/ch03_03.tex` (`fig-ch03-cal-bomb`, a TikZ
apparatus schematic made under the apparatus layout rule), `book/src/ch02_01.tex` (the electrical-work
Example and `fig-ch02-sys-joule`, a historical image placed with `\figphoto` where the text tells the
history) and `book/src/ch01_01.tex` (`fig-ch01-ide-hemispheres`, the same), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch05/ch05_01.py` (how Δ<sub>r</sub>*G*° is formed from
Δ<sub>f</sub>*H*° and *S*°). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 1–7. The voice file's §5 sample includes a cooking story; do not borrow it or
its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch09_01.tex` | replace the placeholder; starts `\section{Electrochemical cells}\label{sec-ch09-cells}` (numbers as 9.1) |
| `SB/src/ch09_01_exercises.tex` | starts `\exgroup{sec-ch09-cells}`, then exercises and problems |
| `SB/src/ch09_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch09/ch09_01.py` | every number; writes `SB/compute/out/ch09_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch09_01_*`; TikZ sources in `SB/figures/src/`; a historical raster image in `SB/figures/thirdparty/` |
| `work/ch09/09-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `cel-`: `eq-ch09-cel-…`, `fig-ch09-cel-…`,
`tab-ch09-cel-…`, `ex-ch09-cel-…`, `der-ch09-cel-…`, `exr-ch09-cel-…`. `\val` keys start with `s91-`.
Cross-reference an exercise with `\ref{exr-ch09-cel-…}` (prints as E9.n; it works in both editions).
Do not edit the chapter file `SB/src/ch09.tex`, the placeholders for 9.2 and 9.3, the opener,
Chapters 1–8, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your note.
The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s91/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch9\.S1|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s91/src/ch09_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Cell diagrams, the Daniell Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° sums and an aluminum reaction with
*z* = 12 are wide: split a cell diagram at a bar into two math pieces, set the sums as `align` lines,
and check the 320 px reflow. Check also how MathML reads the bars of a cell diagram, e⁻, the ion
charges (Zn²⁺, Cu²⁺, Ag⁺) and *E*° in the HTML; if the bars read badly, say so in your note (do not
invent a command). Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **The cell, as text with the figure.** Start from what happens when a zinc strip stands in copper
  sulfate solution: copper plates out, the zinc dissolves, and the solution warms, because the electrons
  pass directly from zinc atoms to copper ions and the Gibbs energy leaves as heat. Separate the two
  half-reactions into two compartments joined by a salt bridge and a wire, and the electrons must travel
  through the wire, where they can do work. Then half-reactions with e⁻, anode and cathode, the cell
  diagram (in words as well), the salt bridge (it closes the circuit with ions while keeping the
  solutions apart; the small liquid-junction potential it leaves, in one sentence), the convention for
  *E* (right against left, positive when the reaction runs as written), and the galvanic and electrolytic
  modes of the same cell. Why a voltmeter needs two electrodes (7.5's neutrality, one sentence).
- **Electrode types, as text** (no table needed; four short descriptions with one example each): a
  metal in a solution of its ions (Zn | Zn²⁺); a gas electrode, a gas bubbled over platinum in a
  solution of its ions (H<sub>2</sub> | H⁺, Cl<sub>2</sub> | Cl⁻); a metal coated with one of its
  sparingly soluble salts in a solution of the anion (Ag | AgCl | Cl⁻, the electrode inside most pH
  probes, named as such in a clause; how it serves as a reference is 9.2's); and a redox electrode, an
  inert metal in a solution of two oxidation states (Pt | Fe³⁺, Fe²⁺). Give each its half-reaction.
- **Δ<sub>r</sub>*G* = −*zFE*, as text or as a short Derivation** (a Derivation box only if you drop
  another box, to stay at four). The picture first: oppose the cell with an adjustable external voltage
  until no current flows; a slight change either way runs the reaction slowly forward or backward, so
  the cell at zero current works reversibly, and Section 5.1's equality *w*<sub>nonexp</sub> =
  Δ<sub>r</sub>*G* applies. Steps: per mole of reaction, *z* moles of electrons, a charge *zF*, cross
  from the left electrode to the right one; the electrical work done on the system is −*zFE* per mole of
  reaction (2.1's sign convention, stated); with the equality, Δ<sub>r</sub>*G* = −*zFE*. Assumptions
  first (constant *T* and *p*, zero current, a cell reaction with a definite *z*); the unit check last.
  Name *F* = *eN*<sub>A</sub> as the charge of a mole of electrons (the number from the script). Then the
  meaning: a cell measures Δ<sub>r</sub>*G* at the composition it holds, so a voltmeter replaces a
  table (delivering 8.1's pointer); a positive *E* is a negative Δ<sub>r</sub>*G*; doubling the
  equation doubles both Δ<sub>r</sub>*G* and *z*, so *E* is unchanged (one sentence; 9.2's misconception
  takes up the harder case of combining half-reactions, so do not expand this into a box). Then
  *E*° for a cell with every species in its standard state, and Δ<sub>r</sub>*G*° = −*zFE*°. Under load
  a real cell delivers less than *E*, and the difference leaves as heat (one sentence; the numbers for
  real batteries are 9.3's).
- a **Worked example**: the Daniell cell from a table. Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° of
  Zn(s) + Cu²⁺(aq) → Zn²⁺(aq) + Cu(s) from the registry (the ion convention of Section 8.3 in one
  clause), Δ<sub>r</sub>*G*°, *E*° = −Δ<sub>r</sub>*G*°/*zF* with *z* = 2, compared with the measured
  standard cell potential (difference in mV); then the most electrical work per gram of zinc consumed,
  −Δ<sub>r</sub>*G*°/*M*(Zn), and the charge that passes per gram, 2*F*/*M*(Zn) (both from the script).
  What changes between the beaker and the cell is only where the electrons travel (`spec/voice_textbook.md`
  §6 item 9: state the case by what the student would ask, "how much work can a gram of zinc deliver?").
  Your turn: the copper–silver cell, Cu(s) + 2 Ag⁺(aq) → Cu²⁺(aq) + 2 Ag(s), its *E*° and *z*, with
  the answer in brackets; one clause in the answer that the equation written for one silver ion has half
  the *z* and half the Δ<sub>r</sub>*G*° and the same *E*°.
- a **Common misconception**, worded as the wrong idea: "Many people picture a battery as a tank of
  electric charge that empties as the battery runs." The reply, with numbers: the cell stays electrically
  neutral, because each electron that leaves the zinc through the wire is matched by one that enters the
  copper, and ions in the salt bridge keep each compartment neutral; the charge that passes, 2*F* per
  mole of zinc (the per-gram number of the Worked example), is set by how much zinc reacts; what is used
  up is the Gibbs energy of the reactants (the work per gram). A "flat" cell has lost no charge, only its
  reactants. Place it after the Worked example, whose numbers it reuses.
- **Electrolytic cells, as text before the box.** A voltage larger than *E*, applied against the cell,
  drives the reaction backward; the minimum is set by Δ<sub>r</sub>*G*, and anything above it leaves as
  heat (Section 5.1's inequality, read for *w*<sub>nonexp</sub> > Δ<sub>r</sub>*G*). The amount converted
  is the charge divided by *zF* (Faraday's law of electrolysis, as general chemistry knows it, now one
  line from *zF* per mole of reaction).
- an **In practice** box (`\begin{practice}{…}`): one industrial electrolysis with numbers. Preferred:
  aluminum from alumina, 2 Al<sub>2</sub>O<sub>3</sub> + 3 C → 4 Al + 3 CO<sub>2</sub> (*z* = 12) in
  molten cryolite near 1,230 K: the minimum voltage from Δ<sub>r</sub>*G*° at the cell temperature
  (JANAF values from the registry; Δ<sub>r</sub>*G*° at 298.15 K would overstate it, so do not use it
  for the smelter), against the operating voltage (registry); the electrical energy per kilogram of
  aluminum at the operating voltage and current efficiency, against the industry figure (registry); the
  share that leaves as heat, which keeps the bath molten. One clause on why recycled aluminum needs only
  a small part of that energy, if the registry supports a number. Alternative, if the registry does not
  support the smelter: chlor-alkali electrolysis of brine, 2 Cl⁻ + 2 H<sub>2</sub>O → Cl<sub>2</sub> +
  H<sub>2</sub> + 2 OH⁻ (*z* = 2), its minimum voltage at 298.15 K from the registry's existing values
  against the operating voltage. Say in the note which one you chose; the other becomes an exercise.

Box count: Worked example, Common misconception, In practice, and either the Derivation or nothing
else; at most four, no two of a type adjacent.

**History.** Optional, and only if you tell it in the text: Volta's pile of 1800 (stacked pairs of
metal discs with brine-soaked cloth, the first source of a steady current) and Daniell's cell of 1836
(which kept its voltage steady, so telegraphs could rely on it), in two or three sentences in the lead
or beside the Daniell cell, each fact with a checked source in the registry's `history` section. With it,
at most one historical image (`spec/figures_and_accessibility.md` §1, §1a): the plate of Volta's pile
from his 1800 letter in the *Philosophical Transactions*, or Daniell's 1836 figure of his cell, through
`\figphoto`, its license read on the file page, the image looked at for watermarks, recorded in
`registry/images.json`; never a portrait. If you cannot verify the license, propose the image in your
note instead. No "A look back" box is needed; a historical figure is not a box.

Figures (one, or two with the historical image): (1) a TikZ schematic of the Daniell cell (two
compartments with a salt bridge, or one with a porous barrier, as Daniell built it): zinc electrode in
zinc sulfate solution on the left, copper in copper sulfate solution on the right, a high-resistance
voltmeter across them, the direction of electron flow in the external wire, and the directions in which
anions and cations move through the bridge; the left electrode labeled anode (oxidation, negative
terminal) and the right one cathode (reduction, positive terminal), each with its half-reaction.
Message: oxidation and reduction happen at different places, so the electrons must pass through the
wire. Apparatus layout rule (`spec/figures_and_accessibility.md` §4): the voltmeter and wire on top, all
part labels on one side or below, no leader line crossing an electrode or the bridge; caption ends with
"Schematic, not to scale" and gives the cell diagram; alt text and long description in literal Unicode
(for example "Zn²⁺"), spelling out the bars of the diagram. Every schematic gets a human editor's
review; render it and fix overlaps before handing on. Brand colors only for fills and lines that carry
no meaning by color alone.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the half-reactions, cell reaction and *z* for a stated cell diagram
made of a zinc electrode and a chlorine gas electrode (which electrode is the anode when *E* > 0; no
potentials needed; the hydrogen–silver chloride cell is 9.2's); Δ<sub>r</sub>*G* from a stated measured cell potential, for the
reaction written two ways, showing that Δ<sub>r</sub>*G* and *z* double and *E* does not; the mass of
silver plated onto a piece of jewelry or of copper refined at a cathode by a stated current for a stated
time, and the least electrical work for it at a stated cell voltage; the minimum voltage for the
electrolysis you did not choose for the In practice box; which electrode is positive in a rechargeable
cell while it discharges and while it is charged (anode and cathode swap places, the terminals do not);
the potential that corresponds to *RT* per mole of reaction at body temperature, 37 °C (310 K), and at
298.15 K, as a sense of scale. Problems 1–3, for example: the Daniell reaction run in a beaker and in a
reversible cell, comparing the heat released in each (−Δ<sub>r</sub>*H*° against *T*Δ<sub>r</sub>*S*°,
from the registry) and explaining where the difference goes; the energy balance of an electrolysis at
its operating voltage, splitting the electrical work into the part stored as Gibbs energy and the part
released as heat, and the heat per kilogram of product; a cell built from two of the four electrode
types (stated), its cell diagram, cell reaction, *z* and *E*° from formation values, and what the sign of
*E*° says about the direction of the reaction. Each with a full worked solution whose numbers come from
the compute script. Vary contexts (industry and metals, jewelry and plating, the laboratory, history,
energy storage in general terms). Avoid the Nernst equation, *K* from *E*°, temperature coefficients and
pH electrodes (9.2), batteries, fuel cells, corrosion and membranes (9.3), and logarithms.
