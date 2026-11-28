# Section packet: 9.2 Standard potentials and the Nernst equation

Chapter 9 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–7 are merged (Chapter 7's chapter editor is still polishing it) and
Chapter 8 is with its checkers and editors; you work only in your sandbox `sandboxes/s92/` (called
SB below), a copy of `book/` prepared by the orchestrator. Sections 9.1 and 9.3 are written at the
same time in `sandboxes/s91/` and `s93/`; the orchestrator merges all three into `book/` afterward.
In SB, Chapters 1–7 are real; Chapter 8 may still be a heading-only placeholder. Your prompt carries
the common block `work/prompts/writer_common_v3.md`; where this packet and the rule files differ,
the rule files win.

## 1. Assignment

- **Section:** 9.2 *Standard potentials and the Nernst equation*, Chapter 9 *Electrochemistry*, the
  second of three.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 650 words on standard electrode potentials (the hydrogen electrode and its convention, one
  potential from formation values, the table, reading the series); 300 on the misconception; 700 on the
  Nernst equation (with the Math note and one number for activities); 450 on the Worked example; 500 on
  pH and ion-selective electrodes with the In practice box; 600 on the temperature coefficient (the
  Derivation and its number).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 9.2 | Standard potentials and the Nernst equation | 4 | Standard potentials and the electrochemical series; Nernst equation; *K* from *E*°; pH and ion-selective electrodes; Δ<sub>r</sub>*S* and Δ<sub>r</sub>*H* from the temperature coefficient of *E* | ln versus log<sub>10</sub>: the factor 2.303 |

  The title is kept as a combination of standard names (OS, 2026-11-12, `spec/CHANGELOG.md`), although
  the title check found it joins two Atkins headings (`work/title_check_ch03-09.md`). Keep the
  subsection headings clear of commercial wording: standard names alone ("The Nernst equation", "The
  electrochemical series", "The glass electrode") are fine; avoid "Standard potentials" as a subsection
  heading, "Cells at equilibrium", "Applications of standard potentials", "The determination of
  thermodynamic functions", "The measurement of pH and pKa" and "Species-selective electrodes".
- **Chapter idea** (the opener stub `SB/src/ch09_opener.tex`, written by the orchestrator; do not
  edit it): "Batteries, fuel cells, corrosion and every nerve impulse turn Gibbs energy into
  electrical work, or the reverse." Its "Before you start" reads "Chemical equilibrium (Chapter 8);
  activities (Section 7.5)." This section supplies the two tools the rest of the chapter uses: one
  table of electrode potentials gives the standard Gibbs energy of every redox reaction that can be
  built from its rows, and the Nernst equation carries it to any composition, which is how a voltmeter
  reads pH.

## 2. Neighbors

**Who owns what in Chapter 9.** All three sections are written at the same time. In SB, Sections
9.1 and 9.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch09-cells}` and `Section~\ref{sec-ch09-applications}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Half-reactions; cells, electrodes, anode and cathode; galvanic and electrolytic cells; cell diagrams; *E* as the potential of the right electrode against the left, positive when the reaction runs as written; the four electrode types (including Ag \| AgCl \| Cl⁻ and gas electrodes); zero current; *F* = *eN*<sub>A</sub>; *z*; Δ<sub>r</sub>*G* = −*zFE* and Δ<sub>r</sub>*G*° = −*zFE*° for a whole cell; *E* unchanged when the equation is doubled (one sentence); electrolysis; the Daniell cell | 9.1 |
| **Standard electrode potentials *E*°(Ox/Red) as reduction potentials; the standard hydrogen electrode and the convention *E*° = 0, tied to Section 8.3's Δ<sub>f</sub>*G*°(H⁺) = 0; one potential computed from formation values; *E*° = *E*°<sub>right</sub> − *E*°<sub>left</sub>; the table and the electrochemical series; combining half-reactions through Δ<sub>r</sub>*G*° (the misconception); the Nernst equation for a cell and for one electrode; the Math note on the factor 2.303; *E* = 0 and *Q* = *K* at equilibrium, *K* from *E*°; activities in the Nernst equation (one number with *γ*<sub>±</sub>); reference electrodes in use; the hydrogen electrode and the glass electrode for pH; the operational definition of pH by standard buffers; ion-selective electrodes; the pH meter (In practice); Δ<sub>r</sub>*S* = *zF*(∂*E*/∂*T*)<sub>*p*</sub> and Δ<sub>r</sub>*H* from the temperature coefficient; mean activity coefficients from a cell potential (one sentence, numbers in a problem)** | **9.2** |
| Batteries, fuel cells, corrosion and its prevention, concentration cells, membrane potentials of nerve cells | 9.3 |

So in this section: display Δ<sub>r</sub>*G* = −*zFE* once, unnumbered, citing Section 9.1, and do
not re-teach cell diagrams, the sign convention, *F* or *z*. Number *E*° = *E*°<sub>right</sub> −
*E*°<sub>left</sub> (suggested `eq-ch09-nrn-diff`), the Nernst equation (`eq-ch09-nrn-nernst`),
*K* from *E*° (`eq-ch09-nrn-k`), the response of a pH electrode (`eq-ch09-nrn-ph`, if you write it),
Δ<sub>r</sub>*S* (`eq-ch09-nrn-ds`) and Δ<sub>r</sub>*H* (`eq-ch09-nrn-dh`); the table is
`tab-ch09-nrn-series`. The other two sections will cite them after the merge. Do not treat
concentration cells or membranes that pass one ion (9.3): describe the glass membrane only by its
response, a potential that follows the Nernst slope for H⁺. No batteries, fuel cells or corrosion.

**Chapter 9's shared examples, so that no calculation is done twice.** The Daniell cell and the
copper–silver cell are 9.1's (you may name the Daniell cell in words, without numbers). Yours: K⁺/K
from formation values (the convention check); the iron couples Fe³⁺/Fe²⁺, Fe²⁺/Fe and Fe³⁺/Fe (the
misconception); the disproportionation of copper(I) (Worked example); the solubility product of silver
bromide or silver iodide from two potentials (Your turn; silver chloride's *K*<sub>sp</sub> is Section
8.3's Worked example, so do not use AgCl for this); the cell Pt | H<sub>2</sub>(g) | HCl(aq) | AgCl(s) |
Ag(s) (the temperature coefficient and, in a problem, *γ*<sub>±</sub>); the glass electrode. 9.3 uses
the Fe²⁺/Fe and O<sub>2</sub>/H<sub>2</sub>O couples for corrosion, the lead and lithium couples for
batteries and the 1.23 V of the hydrogen–oxygen cell. **All three sections print standard electrode
potentials from the same registry keys** (the chapter's one table source), so the same couple prints the
same value everywhere. **One rule for the whole chapter:** Δ<sub>r</sub>*G*° at 298.15 K comes from the
registry's Δ<sub>f</sub>*H*° and *S*° of every species in the balanced reaction, Δ<sub>r</sub>*G*° =
Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°, printed to 0.1 kJ mol⁻¹; *E*° computed from a printed
Δ<sub>r</sub>*G*° is printed to 0.001 V; measured potentials are printed as the table gives them; a
difference between computed and measured is printed in mV; *K* is computed from the printed *E*° and
printed to two significant figures (1 mV in *E*° moves *K* by about 4 percent per unit of *z* at
298.15 K, from the script, which is why two figures are honest); the Nernst slope is printed to 0.01 mV.
*F* is computed as *eN*<sub>A</sub> from `constants.e` and `constants.N_A` (unless
`work/ch09/registry_values.md` names an *F* key, which then all three sections use).

**Overlap with Chapters 1–7 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 5.3 (`sec-ch05-gtp`) gives (∂*G*/∂*T*)<sub>*p*</sub> = −*S* (`eq-ch05-gtp-dgdt`), shows in its
  Gibbs–Helmholtz Derivation (`der-ch05-gtp-gh`) how such a relation passes from species to a reaction
  by multiplying by *ν*<sub>B</sub> and adding, and gives the reaction form
  d(Δ<sub>r</sub>*G*°/*T*)/d*T* = −Δ<sub>r</sub>*H*°/*T*² (`eq-ch05-gtp-ghr`). Its text says that this
  turns "Gibbs energies known at several temperatures, for example from the voltage of an
  electrochemical cell, into a reaction enthalpy without a calorimeter." Your temperature-coefficient
  Derivation starts from `eq-ch05-gtp-dgdt` for the reaction (cite the species-to-reaction step, do not
  repeat it) and makes 5.3's remark concrete with a measured cell; one clause that the same Δ<sub>r</sub>*H*
  follows from `eq-ch05-gtp-ghr`.
- 4.4 (`sec-ch04-thirdlaw`) gives Δ<sub>r</sub>*S*° from tabulated entropies (`eq-ch04-thl-rxn`), and
  3.2 (`sec-ch03-formation`) Δ<sub>r</sub>*H*° from formation enthalpies (`eq-ch03-frm-sum`): these are
  the table route your electrical values are compared with.
- 2.5 (`sec-ch02-dependence`) has the Math note on partial derivatives. For standard values write the
  ordinary derivative d*E*°/d*T* (the pressure is fixed at *p*°, as 5.3 does for Δ<sub>r</sub>*G*°);
  where (∂*E*/∂*T*)<sub>*p*</sub> appears, one clause "the slope at constant pressure (Section 2.5)" is
  enough; do not add a second Math note.
- 4.1 (`sec-ch04-spontaneous`) writes log₁₀ in the text; 2.2 has the rules for logarithms.
- 7.4 (`sec-ch07-binary`) writes the phase rule with *F*: never mention it.

**Chapter 7** (Section 7.5 is final in substance but its chapter editor is still polishing; cite it by
section label; the equation labels seen in `book/src/ch07_05.tex` today, `eq-ch07-act-solute`,
`eq-ch07-act-mean`, `eq-ch07-act-ionic` and `eq-ch07-act-dh`, may change, so prefer the section label):

- **7.5 Real solutions and activities** (`sec-ch07-activities`) owns *a*<sub>B</sub> =
  *γ*<sub>B</sub>*b*<sub>B</sub>/*b*°, *γ*<sub>±</sub> with *ν*<sub>+</sub>, *ν*<sub>−</sub>, the ionic
  strength *I* and the Debye–Hückel limiting law with a dimensionless *A*<sub>DH</sub>, and its limits
  (a good guide below about 0.01 mol kg⁻¹ for a 1:1 salt). It argues that neutrality forbids measuring
  the activity of one ion, and it says *γ*<sub>±</sub> is measured from "the voltages of electrochemical
  cells". You deliver that remark: one sentence in the text on the hydrogen–silver chloride cell, whose
  potential contains (*γ*<sub>±</sub>*b*/*b*°)² of HCl, with the numbers in a problem. The same
  neutrality argument is why the hydrogen electrode's zero is a convention (one clause). State the law,
  when you use it, as "the Debye–Hückel limiting law of Section 7.5", unnumbered.

**Chapter 8** (in its checkers and editors; cite only by section label, never its equations, figures or
numbers). From the outline and the Chapter 8 packets:

- **8.1** (`sec-ch08-constant`) owns Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q* with *Q* in
  activities, *K* = exp(−Δ<sub>r</sub>*G*°/*RT*), the Math note on the exponential and logarithm as
  inverses, and the rule that multiplying an equation by *n* multiplies Δ<sub>r</sub>*G*° by *n* and
  raises *K* to the power *n*. The Nernst equation is its first equation divided by −*zF*: display that
  equation once, unnumbered, citing 8.1. Your misconception's reply rests on its multiplication rule
  (cite it in a clause).
- **8.2** (`sec-ch08-shifting`) owns the van 't Hoff equation. One clause that *K* from *E*° at two
  temperatures agrees with it, at most.
- **8.3** (`sec-ch08-solution`) defines pH = −log₁₀ *a*<sub>H⁺</sub> through the activity (do not
  `\term` pH or redefine it), states the convention that H⁺(aq) has zero Δ<sub>f</sub>*H*°,
  Δ<sub>f</sub>*G*° and *S*°, writes `\mathrm{H^+(aq)}`, owns *K*<sub>a</sub>, buffers, the blood
  buffer at 37 °C and *K*<sub>sp</sub> with *γ*<sub>±</sub> (its Worked example uses silver chloride or
  a salt the registry supports), and has the full Math note on base-10 and natural logarithms. Its packet
  told it that "Chapter 9's Math note on the factor 2.303 will repeat it briefly there": your Math note
  is that brief repeat (§6). The hydrogen electrode's zero is 8.3's convention in electrical form: say so
  in one or two sentences. Its draft has no forward pointer to Chapter 9 (checked 2026-11-12); if it
  gains one ("pH measured as a voltage"), your glass electrode delivers it.

**What Section 9.1 will establish** (written in parallel; cite only `Section~\ref{sec-ch09-cells}`):
cells, half-reactions, cell diagrams in the form `$\mathrm{Zn(s)}\,|\,\mathrm{Zn^{2+}(aq)}\,\|\,…$`,
*E* as the potential of the right electrode against the left, positive when the reaction written with
oxidation at the left runs as written; zero current as the reversible condition; *F* and *z*;
Δ<sub>r</sub>*G* = −*zFE*; the standard cell potential *E*° of a whole cell; the one-sentence point that
doubling an equation doubles Δ<sub>r</sub>*G* and *z* and leaves *E* unchanged; the four electrode types,
including the silver–silver chloride electrode "inside most pH probes", whose role as a reference is
yours.

**Key ideas you build on, verbatim:**

- 4.4 (`sec-ch04-thirdlaw`): "A perfect crystal has zero entropy at absolute zero, so heat capacities
  measured from a few kelvin upward give absolute entropies, and a table of these gives every reaction's
  standard entropy change."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if it
  lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work the
  change can deliver."
- 5.3 (`sec-ch05-gtp`): "Gibbs energy falls with rising temperature at a rate equal to the entropy and
  rises with pressure at a rate equal to the volume, which is large only for gases."
- 7.5 (`sec-ch07-activities`, wording may still change): "Activities replace mole fractions and
  molalities in the chemical potentials of real solutions; ions have a measurable mean activity
  coefficient, which the Debye--Hückel law predicts at high dilution."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4). At most one, and only to Section 9.3 (for example, that a membrane passing one kind of ion
carries a Nernst potential, the physics behind the glass electrode and the nerve cell), delivered there;
prefer none. Nothing beyond Chapter 9.

## 3. Prerequisites the reader brings

General chemistry: a table of standard reduction potentials and how to pick the stronger oxidizing
agent; *E*°<sub>cell</sub> = *E*°<sub>cathode</sub> − *E*°<sub>anode</sub>; the Nernst equation as
*E* = *E*° − (0.0592 V/*n*) log *Q*; *K* from *E*°; the pH meter as a black box. Chapter 2: partial
derivatives (2.5), rules for logarithms (2.2). Chapters 3–4: Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° from
tables. Chapter 5: (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and the Gibbs–Helmholtz equation (5.3). Chapter 7:
*γ*<sub>±</sub>, ionic strength, the limiting law (7.5). Chapter 8: Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° +
*RT* ln *Q* and *K* (8.1), van 't Hoff (8.2), pH through the activity and the base-change Math note
(8.3). Section 9.1 (parallel): cells, diagrams, conventions, Δ<sub>r</sub>*G* = −*zFE*.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***E*, *E*°** (§3), ***z*** (§3), ***F*** (§2),
***K***, ***Q*** (§3), Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*°, Δ<sub>r</sub>*H*, Δ<sub>r</sub>*S* (§1);
***a*<sub>B</sub>, *γ*<sub>B</sub>*** always with a species label, ions with the formula as the label
(*a*<sub>H⁺</sub>, `a_{\mathrm{H^+}}`); *b*<sub>B</sub>, *c*<sub>B</sub> or [B]; *p*<sub>B</sub> partial
pressure (the hydrogen pressure *p*<sub>H<sub>2</sub></sub>), *p*° = 1 bar; *R*, *T*.

**Not in notation.md; use these forms and mention them in your note** (the three Chapter 9 writers use
the same forms; the chapter reader collects one batch):

- ***E*°(Ox/Red)**, the standard electrode potential of a couple, oxidized form first, with a slash:
  `E^\circ(\mathrm{Cu^{2+}/Cu})`; *E*(Ox/Red) away from standard conditions. Say once that by
  convention it is a reduction potential ("standard reduction potential" named once). **Do not write
  *E*<sub>cell</sub>:** notation.md lists *E* for the cell potential, and the couple label marks an
  electrode.
- ***E*°<sub>right</sub>, *E*°<sub>left</sub>**, upright descriptive subscripts
  (`E^\circ_\mathrm{right}`), for the electrodes of a cell diagram; not R and L, which would sit next to
  the gas constant *R*.
- **Cell diagrams** in 9.1's form (single bar, double bar for a salt bridge, comma within a phase).
- ***b*°** = 1 mol kg⁻¹ (`b^\circ`), ***γ*<sub>±</sub>, *I*, *A*<sub>DH</sub>** exactly as Section 7.5
  writes them (Chapter 7 batch).
- **pH** with an upright p (`\mathrm{pH}`), as 8.3 writes it; **log₁₀** written `\log_{10}`; ln for
  natural logarithms.
- **The temperature coefficient** d*E*°/d*T* (`\mathrm{d}E^\circ/\mathrm{d}T`), in mV K⁻¹ or V K⁻¹;
  (∂*E*/∂*T*)<sub>*p*</sub> where the composition is not standard.
- **The charge number of an ion** in the slope of an ion-selective electrode, *z*<sub>J</sub> with a
  label (7.5's form): the slope is (*RT* ln 10)/(*z*<sub>J</sub>*F*), so a Ca²⁺ electrode has half the
  slope of a K⁺ electrode, and an anion electrode such as F⁻ has a negative one.
- **The Nernst slope** (*RT*/*F*) ln 10 has no symbol; write it out, or "the Nernst slope" in words.

**Collisions:**

- ***z*** bare is the charge number of the cell reaction (9.1); an ion's charge number always carries a
  label. In a single electrode's Nernst equation, *z* is the number of electrons in the half-reaction.
- ***F*** is the Faraday constant only (never the phase rule of 7.4, never a Helmholtz energy).
- ***K* the constant against K the kelvin:** the temperature coefficient sits in mV K⁻¹ near *K*. The
  constant is italic *K* in math mode; the unit is `\kelvin` inside `\SI`. In alt text and long
  descriptions write "equilibrium constant" in words and spell "kelvin" in any sentence that also holds
  the constant. K⁺ always carries its charge; in plain text write "potassium ion".
- **p as operator against *p* as pressure:** upright p in pH; italic *p* for the hydrogen pressure.
- ***I*** is the ionic strength (7.5). If a current appears, write it in words.
- ***E*** is a potential, never an energy. ***e*** italic is the elementary charge, e⁻ the electron.
- **° only for standard states:** *E*° is standard; "°C" appears only in "25 °C (298 K)" and
  "37 °C (310 K)", written in words with kelvin alongside, without the symbol *θ*.
- ***γ*** always with a label (*γ*<sub>±</sub>, *γ*<sub>B</sub>); bare *γ* is Chapter 2's heat-capacity
  ratio.

**Terms** (`\term` once each): standard electrode potential (with "standard reduction potential" named
once), standard hydrogen electrode, reference electrode, electrochemical series, Nernst equation, glass
electrode, ion-selective electrode, temperature coefficient (if it reads well as a term). Do not
`\term` cell potential, standard cell potential, Faraday constant, cell diagram, anode, cathode (9.1),
pH (8.3), activity, mean activity coefficient, ionic strength, Debye–Hückel limiting law (7.5),
equilibrium constant, reaction quotient (8.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 9 now; it is copied into SB before
you start. The keys for each section are listed in `work/ch09/registry_values.md`, and the registry
agent's numbers check is `work/ch09/flags_registry.json`. Read **both in full**: a finding there may
concern every section. If either file is missing when you start, say so in your note and add the values
you need yourself, with sources.

Already in the registry (checked 2026-11-12): Δ<sub>f</sub>*H*° and *S*° at 298.15 K of H⁺(aq),
OH⁻(aq), K⁺(aq), Cl⁻(aq) and Ag⁺(aq), of H<sub>2</sub>O(l) and AgCl(s); *S*° of K, Fe, Cu, H<sub>2</sub>,
O<sub>2</sub> and Cl<sub>2</sub>; `constants.e` and `constants.N_A`; from the Chapter 7 fill
`H2O.debye_huckel_A_hamer_wu` (the Debye–Hückel constant of water) and
`NaCl.activity_osmotic_hamer_wu`; from Chapter 8, `H2O.pKw_iapws_table`. Ion keys with charge 2 or more
use a caret (`Fe^3+`), the Chapter 8 convention. Likely needs, from the Chapter 9 fill: the chapter's
table of standard electrode potentials at 298.15 K from one source (shared by all three sections),
including at least Li⁺/Li, K⁺/K, Mg²⁺/Mg, Al³⁺/Al, Zn²⁺/Zn, Fe²⁺/Fe, PbSO<sub>4</sub>/Pb, H⁺/H<sub>2</sub>,
AgBr/Ag (or AgI/Ag), Cu²⁺/Cu⁺, AgCl/Ag, Cu²⁺/Cu, Cu⁺/Cu, O<sub>2</sub>/H<sub>2</sub>O, Fe³⁺/Fe²⁺,
Ag⁺/Ag, Cl<sub>2</sub>/Cl⁻, PbO<sub>2</sub>/PbSO<sub>4</sub> and Fe³⁺/Fe if the source lists it; *S*° of
Ag(s) (not yet in the registry); the measured *K*<sub>sp</sub> of AgBr (or AgI) at 298.15 K; for the
hydrogen–silver chloride cell, *E*° and its temperature coefficient near 298.15 K, or *E*° at several
temperatures (for the figure), and, for a problem, measured *E* at stated HCl molalities; the IUPAC
standard buffers' pH values at 25 °C and 37 °C (two or three buffers); if you use one, a regulatory
fluoride level in drinking water for an ion-selective-electrode exercise.

**Formation values of ions.** Never form Δ<sub>f</sub>*G*° of a single ion by subtracting element
entropies from its *S*° by hand. Write the balanced reaction against the hydrogen electrode, in which
the charges cancel, and form Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° from every species: for K⁺/K,
K⁺(aq) + ½ H<sub>2</sub>(g) → K(s) + H⁺(aq), with the proton's values zero by 8.3's convention. A trial
with common table values gives about −2.93 V, within a few mV of the tabulated value; that is an order
of magnitude for your planning, not a number to type.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s92-…}` from `compute/ch09/ch09_02.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (the chapter rule in §2). Large
and small *K* go into scientific notation in math mode: write the mantissa and the exponent as two keys,
because `sig()` returns plain decimals. Write 298.15 K only where the exact standard temperature is
meant; a converted temperature keeps the decimals of its input (`spec/formatting.md` §7): 37 °C is
310 K. Values earlier chapters printed are recomputed from the registry in your own script, never read
from their `\val` keys. In matplotlib labels write ° as the Unicode character and an asterisk as a
plain *.

## 6. Math to explain at first use

1. **ln versus log₁₀: the factor 2.303** (the outline's Math note), where the Nernst equation is first
   written with base-10 logarithms. Brief, because Section 8.3 has the full base change (cite it): a
   logarithm in base e and one in base 10 differ by a constant factor, ln *x* = (ln 10) log₁₀ *x* with
   ln 10 ≈ 2.303 (from the script), so (*RT*/*zF*) ln *Q* = (*RT* ln 10/*zF*) log₁₀ *Q*; at 298.15 K
   the Nernst slope (*RT* ln 10)/*F* is 59.16 mV (from the script), so each tenfold change of *Q* moves
   *E* by 59.16/*z* mV. One to four sentences. Do not explain it again in the text.
2. **The exponential as the inverse of the logarithm** in *K* = exp(*zFE*°/*RT*): Section 8.1's Math
   note; cite it in a clause, with the one number from the script that makes it concrete (how much 0.1 V
   of *E*° multiplies *K* by for *z* = 1).
3. **Weighted sums in combining half-reactions:** *E*° of a combined half-reaction is the average of the
   two *E*° values weighted by their *z*, because the Δ<sub>r</sub>*G*° add and the *z* add (the
   misconception's reply). One sentence in the box, with the algebra shown; not a Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_03.tex` (the Gibbs–Helmholtz Derivation: assumptions first, the species-to-reaction
step, units at the end), `book/src/ch07_05.tex` (Math notes on logarithms and square roots; the
Debye–Hückel figure `fig-ch07-act-dh` with its CSV and long description), `book/src/ch04_04.tex` (a table
of tabulated values, `tab-ch04-thl-entropies`), `book/src/ch05_04.tex` (a Common misconception answered
with a number, an In practice box), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch05/ch05_01.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapters 1–7. The voice file's §5 sample includes a cooking story; do not
borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch09_02.tex` | replace the placeholder; starts `\section{Standard potentials and the Nernst equation}\label{sec-ch09-nernst}` (numbers as 9.2) |
| `SB/src/ch09_02_exercises.tex` | starts `\exgroup{sec-ch09-nernst}`, then exercises and problems |
| `SB/src/ch09_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch09/ch09_02.py` | every number; writes `SB/compute/out/ch09_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch09_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch09/09-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `nrn-`: `eq-ch09-nrn-…`, `fig-ch09-nrn-…`,
`tab-ch09-nrn-…`, `ex-ch09-nrn-…`, `der-ch09-nrn-…`, `exr-ch09-nrn-…`. `\val` keys start with `s92-`.
Cross-reference an exercise with `\ref{exr-ch09-nrn-…}` (prints as E9.n; it works in both editions).
Do not edit the chapter file `SB/src/ch09.tex`, the placeholders for 9.1 and 9.3, the opener,
Chapters 1–8, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your note.
The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s92/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch9\.S2|Ch9|Ch9\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s92/src/ch09_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Nernst equation with *Q* written out for a cell, Δ<sub>r</sub>*H* = −*zF*[*E* − *T*(∂*E*/∂*T*)<sub>*p*</sub>],
*K* = exp(*zFE*°/*RT*) with numbers, and the K⁺/K sums are wide: set them as `align` lines and check the
320 px reflow. The table has three columns at most (couple or half-reaction, *E*°/V, perhaps a note) and
needs a marked header row; check that its numeric cells right-align in HTML. Check also that MathML reads
*E*°(Cu²⁺/Cu) (the slash and the charge), the upright p of pH, the partial derivative and the ion
charges sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **Standard electrode potentials, as text with the table.** A voltmeter measures only the difference
  between two electrodes (Section 9.1; 7.5's neutrality), so a scale needs a zero. The standard hydrogen
  electrode, Pt | H<sub>2</sub>(g, *p*°) | H⁺(aq, *a* = 1), is given *E*° = 0 at every temperature;
  every other couple's *E*° is the standard potential of the cell with the hydrogen electrode on the
  left. This is Section 8.3's Δ<sub>f</sub>*G*°(H⁺) = 0 in electrical form (one or two sentences). One
  number: *E*°(K⁺/K) from formation values against the table (difference in mV). Then *E*° =
  *E*°<sub>right</sub> − *E*°<sub>left</sub> for any cell; the table (`tab-ch09-nrn-series`, 10–16 rows
  from the registry, ordered by *E*°, each with its half-reaction; caption states the point, for example
  that the oxidized forms at the top are the strongest oxidizing agents); how to read the series (any
  oxidized form reacts under standard conditions with the reduced form of any couple below it; metals
  below the hydrogen couple dissolve in acid of unit activity, copper and silver do not). In practice the
  zero is carried by a sturdier reference electrode, silver–silver chloride or calomel, whose own
  potential on the hydrogen scale is tabulated (one or two sentences; `\term` reference electrode here).
- a **Common misconception**, worded as the wrong idea: "Many students double a standard potential when
  they double a half-reaction, or add the standard potentials of two half-reactions to obtain the
  potential of a third." The reply: *E*° is Δ<sub>r</sub>*G*° per unit of charge, so it does not scale
  with the coefficients (Section 9.1's point, one clause); what adds is Δ<sub>r</sub>*G*° = −*zFE*°
  (Section 8.1's rule for combined equations). Combining Fe³⁺ + e⁻ → Fe²⁺ and Fe²⁺ + 2 e⁻ → Fe gives
  *E*°(Fe³⁺/Fe) as the *z*-weighted average, not the sum (numbers from the script: the right value, the
  wrong sum, and the table's value if it lists one). Place it right after the table.
- **The Nernst equation, as text with the Math note.** From Section 8.1's Δ<sub>r</sub>*G* =
  Δ<sub>r</sub>*G*° + *RT* ln *Q* (unnumbered, cited) and Δ<sub>r</sub>*G* = −*zFE* (unnumbered, cited
  9.1), dividing by −*zF* gives *E* = *E*° − (*RT*/*zF*) ln *Q*; the same for one electrode against the
  hydrogen electrode, with the half-reaction's quotient. The Math note on the factor 2.303 where the
  base-10 form is first written. Meaning: *E* falls as products accumulate; at equilibrium *E* = 0 and
  *Q* = *K*, which gives ln *K* = *zFE*°/*RT*; a cell whose potential has fallen to zero has reached
  equilibrium (one clause; batteries are 9.3's). Activities: *Q* holds activities (Section 8.1), and
  for ions in a cell the mean activity coefficient of Section 7.5 serves; one number from the script, for
  example the shift in *E* that *γ*<sub>±</sub> from the limiting law makes at a stated low molality,
  against setting *γ* = 1. One sentence that a cell potential contains (*γ*<sub>±</sub>*b*/*b*°)² of HCl
  in the hydrogen–silver chloride cell, which is how Section 7.5's coefficients are measured (the numbers
  in a problem).
- a **Worked example**: why copper(I) salts disproportionate in water. 2 Cu⁺(aq) → Cu²⁺(aq) + Cu(s),
  *E*° from *E*°(Cu⁺/Cu) and *E*°(Cu²⁺/Cu⁺) (two table rows, registry), *z* = 1, *K* from *E*° (Eq. for
  *K*, two significant figures), and what *K* means in a beaker: in a solution that holds a stated
  concentration of Cu²⁺ at equilibrium, the Cu⁺ left is tiny (from the script, activity coefficients
  set to 1, said so). What the student would ask: will a solution of a copper(I) salt keep? Your turn:
  the solubility product of silver bromide (or iodide) from *E*°(AgBr/Ag) and *E*°(Ag⁺/Ag), compared
  with the measured *K*<sub>sp</sub> (registry), with one clause citing Section 8.3 for
  *K*<sub>sp</sub>; answer in brackets.
- **pH and ion-selective electrodes, as text before the box.** The hydrogen electrode in principle: at
  *p*<sub>H<sub>2</sub></sub> = *p*°, *E*(H⁺/H<sub>2</sub>) = −(*RT* ln 10/*F*) pH, so the potential
  against any reference falls by the Nernst slope per pH unit. In practice, gas and platinum are
  awkward, and the glass electrode replaces them: a thin glass membrane whose two surfaces exchange H⁺
  with the solutions on either side, so the potential across it follows the same slope (described by
  its response only; why a membrane that passes one ion carries such a potential is 9.3's physics, and a
  pointer there is the one you may spend). It is paired with a silver–silver chloride reference electrode
  in one probe. Because single-ion activities cannot be measured (7.5), pH is defined in practice through
  standard buffers whose pH values are assigned by convention (IUPAC; one sentence, values from the
  registry). Ion-selective electrodes: membranes that respond to one ion, with slope
  (*RT* ln 10)/(*z*<sub>J</sub>*F*) (fluoride in drinking water, K⁺ and Ca²⁺ in blood analyzers, named).
- an **In practice** box (`\begin{practice}{…}`): the pH meter at the bench and in the clinic.
  Two-point calibration with two standard buffers (registry pH values): the meter fits a straight line of
  potential against pH, whose slope near the Nernst value it checks; a reading in mV becomes a pH (one
  stated reading, from the script). The slope at 25 °C (298 K) against 37 °C (310 K), and why a blood-gas
  analyzer measures at body temperature (one clause; the blood buffer itself is 8.3's, cite it, do not
  redo it). Numbers from the script.
- **The temperature coefficient, as a Derivation, then text with the number.** Derivation (`der-ch09-nrn-…`):
  assumptions first (constant pressure, a fixed cell reaction with fixed *z*, zero current);
  (∂Δ<sub>r</sub>*G*/∂*T*)<sub>*p*</sub> = −Δ<sub>r</sub>*S* (5.3's species relation summed over the
  reaction, cited); with Δ<sub>r</sub>*G* = −*zFE*, Δ<sub>r</sub>*S* = *zF*(∂*E*/∂*T*)<sub>*p*</sub>;
  then Δ<sub>r</sub>*H* = Δ<sub>r</sub>*G* + *T*Δ<sub>r</sub>*S* = −*zF*[*E* − *T*(∂*E*/∂*T*)<sub>*p*</sub>];
  units at the end (V K⁻¹ × C mol⁻¹ = J K⁻¹ mol⁻¹). Then the number: for the hydrogen–silver chloride
  cell, *E*° and d*E*°/d*T* from the registry give Δ<sub>r</sub>*S*° and Δ<sub>r</sub>*H*°, compared with
  the values from tabulated *S*° and Δ<sub>f</sub>*H*° (Sections 4.4 and 3.2): a voltmeter and a
  thermometer reach a calorimeter's accuracy (one sentence, with the difference from the script). The sign
  of d*E*/d*T* is the sign of Δ<sub>r</sub>*S*; one sentence on what that means for a cell warmed in use.
  Optionally one clause that *K* from *E*° at two temperatures reproduces Section 8.2's van 't Hoff
  result.

Box count: Common misconception, Worked example, In practice, Derivation; four, no two of a type
adjacent.

**History.** None needed, and no historical image: the section tells no history.

Figures (one, or two at most): (1) the measured standard potential of the hydrogen–silver chloride cell
against temperature over the range the registry holds, with the straight line or smooth fit through
298.15 K and its slope at 298.15 K marked. Message: *E*° falls nearly linearly with temperature, and the
slope, times *F*, is the reaction entropy. Measured points as markers, the fit as a line ("measured"
and "fit" in the caption), brand colors with distinct markers or dash patterns
(`spec/figures_and_accessibility.md` §3), labels on the plot, axis "Temperature, *T*/K" and "Standard
potential, *E*°/V" (or mV). If the registry holds only *E*° and d*E*°/d*T* at one temperature, drop
this figure. (2) Optional: the calibration line of a glass electrode, potential against pH, with the two
buffer points marked and the slopes at 298 K and 310 K. Message: two buffers fix a straight line whose
slope is the Nernst slope. Each figure with caption (finding first), alt text and long description
through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: *E*° of a stated cell from the table and the direction it runs;
which of several metals dissolve in acid of unit activity, from the series; the potential of a stated
cell after one ion is diluted tenfold and a hundredfold (Math skill, if it helps: ln and log₁₀, the
59.16 mV per decade); *K* of a redox titration reaction from two potentials, and whether the titration
goes to completion; a pH from a glass-electrode reading at 37 °C (310 K) after a stated calibration;
the change in potential of a fluoride electrode for a tenfold rise in fluoride (sign and size, with
*z*<sub>J</sub> = −1); Δ<sub>r</sub>*S*° of a stated cell from its temperature coefficient (registry).
Problems 1–3, for example: *γ*<sub>±</sub> of HCl from the measured potential of the hydrogen–silver
chloride cell at a stated low molality, against the Debye–Hückel limiting law of Section 7.5;
Δ<sub>r</sub>*H*° from *E*° at two temperatures by the Gibbs–Helmholtz route (5.3) and by
Δ<sub>r</sub>*H* = −*zF*[*E* − *T* d*E*/d*T*], showing they agree; the potential of a cell built on a
reaction with *K* near 1 (for example Fe³⁺(aq) + Ag(s) ⇌ Fe²⁺(aq) + Ag⁺(aq)), computed as the reaction
advances from stated starting concentrations, the composition at which *E* reaches zero, and the check
that it satisfies *K* (activity coefficients set to 1, said so; one variable, so no numerical method from
Section 8.4 is needed). Leave the pH dependence of the oxygen couple to 9.3's corrosion. Each with
a full worked solution whose numbers come from the compute script. Vary contexts (the laboratory and
titrations, water quality, medicine and the clinic, metals and materials). Avoid concentration cells and
membranes (9.3), batteries, fuel cells and corrosion (9.3), the Daniell and copper–silver cells (9.1),
silver chloride's *K*<sub>sp</sub> (8.3) and the blood buffer (8.3).
