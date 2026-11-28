# Section packet: 7.5 Real solutions and activities

Chapter 7 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–5 are merged (Chapter 5's chapter editor is still polishing it) and
Chapter 6 is with its section editors; you work only in your sandbox `sandboxes/s75/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 7.1–7.4 are written at the same
time in `sandboxes/s71/` … `s74/`; the orchestrator merges all five into `book/` afterward. In SB,
Chapters 1–5 are real; Chapter 6 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 7.5 *Real solutions and activities*, Chapter 7 *Mixtures and solutions*, the last
  of five sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 800 words on the solvent's activity and activity coefficient (from vapor pressures, a real
  binary in numbers, the In practice box), 700 on the solute's activity and its standard state, 900
  on ionic solutions (why only a mean activity coefficient can be measured, the Math note, ionic
  strength, the ionic atmosphere), 800 on the Debye–Hückel limiting law, its test against measured
  values, the Worked example and the misconception.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 7.5 | Real solutions and activities | 4 | Activity and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient; Debye–Hückel limiting law | Square roots and log of a power |

- **Chapter idea** (the opener stub `SB/src/ch07_opener.tex`, written by the orchestrator; do not
  edit it): "Almost all chemistry happens in mixtures, from blood plasma to a distillation column;
  their thermodynamics rests on one idea, the chemical potential of each component." This section
  keeps the form *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(…) of Section 7.2 for every real
  solution by putting the activity inside the logarithm; blood plasma, an ionic solution, is where
  the ideal forms fail first. The outline placed Debye–Hückel here (its "Decisions" item 5) so that
  Chapters 8 and 9 can use activity coefficients.

## 2. Neighbors

**Who owns what in Chapter 7.** All five sections are written at the same time. In SB, Sections
7.1–7.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch07-partial}`, `Section~\ref{sec-ch07-ideal}`,
`Section~\ref{sec-ch07-colligative}` and `Section~\ref{sec-ch07-binary}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Partial molar volume; chemical potential in a mixture; *G* = Σ*n*<sub>J</sub>*μ*<sub>J</sub>; Gibbs–Duhem equation | 7.1 |
| *μ*<sub>B</sub> of a gas in a mixture; mixing functions; Raoult's law and *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub>; ideal solutions; Henry's law *p*<sub>B</sub> = *K*<sub>H</sub>*x*<sub>B</sub>; ideal-dilute solutions; positive and negative deviations shown and named, not quantified; the solute's chemical potential written as a constant plus *RT* ln *x*<sub>B</sub>, its standard state left to you | 7.2 |
| Colligative properties; molality (`\term`ed there); salts counted by their ions, with the measured effect short of the ideal count left to you | 7.3 |
| Binary phase diagrams; azeotropes as maxima and minima of the total vapor pressure; phase rule | 7.4 |
| **Activity *a*<sub>A</sub> and activity coefficient *γ*<sub>A</sub> of the solvent (Raoult-based, *a*<sub>A</sub> = *p*<sub>A</sub>/*p*<sub>A</sub>\* for an ideal vapor); activity *a*<sub>B</sub> and activity coefficient *γ*<sub>B</sub> of the solute on the molality scale; the solute's standard state; deviations in numbers; ionic solutions; why single-ion activities cannot be measured; the mean activity coefficient *γ*<sub>±</sub>; ionic strength; the ionic atmosphere; the Debye–Hückel limiting law and where it holds; water activity** | **7.5** |

So in this section: start from the ideal forms of Section 7.2 (display *μ*<sub>A</sub> =
*μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub> once, unnumbered, citing the section) and replace the
mole fraction or molality inside the logarithm by the activity. Number the solvent's activity
(suggested `eq-ch07-act-solvent`, *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *a*<sub>A</sub>), the
solute's (`eq-ch07-act-solute`, *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln *a*<sub>B</sub> with
*a*<sub>B</sub> = *γ*<sub>B</sub>*b*<sub>B</sub>/*b*°), the mean activity coefficient
(`eq-ch07-act-mean`), the ionic strength (`eq-ch07-act-ionic`) and the limiting law
(`eq-ch07-act-dh`): Chapters 8 and 9 will cite them. Do not re-derive Raoult's or Henry's law (7.2)
or the colligative formulas (7.3); a measured freezing-point depression may give a solvent activity
in one exercise, citing 7.3. Do not explain azeotropes (7.4); one clause may say that the positive
deviation behind the ethanol–water azeotrope is a *γ* above 1.

**Chapters 8 and 9 to stay out of.** Section 8.1 writes *K* in terms of activities, and Section 8.3
treats solubility products with activity coefficients; Section 9.2 writes the Nernst equation with
activities. Do not write an equilibrium constant, a solubility product, a p*K*<sub>a</sub> or a cell
potential. One forward pointer outside Chapter 7 is allowed (`spec/voice_textbook.md` §6.4): spend
it on Chapter 8 (activities, not concentrations, enter equilibrium constants), in one sentence at the
end of the section.

**Chapters 1–6.** Cite Chapters 1–4 with `\ref`; Chapter 5 by section label (its equation labels may
change while its chapter editor polishes; if one you use is missing in SB, cite the section and say
so in your note); Chapter 6 by section label only. Section 5.4 (`sec-ch05-fugacity`) is your model:
for a real gas the fugacity replaced the pressure in *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT*
ln(*f*/*p*°) (`eq-ch05-fug-f`), and the fugacity coefficient *φ* = *f*/*p* (`eq-ch05-fug-phi`) went to
1 as the pressure fell. The activity coefficient plays the same part for a solution, and says so in
one sentence ("in analogy to the fugacity coefficient of Section 5.4"); do not re-teach fugacity.
Section 1.2 (`sec-ch01-speeds`) ties the thermal energy to *k*<sub>B</sub>*T* (mean translational
kinetic energy ³⁄₂*k*<sub>B</sub>*T*), which you may set beside the electrostatic energy of two ions in one sentence on why
the ionic atmosphere is only a slight excess of counter-ions. Section 4.1's Math note gives
ln(*x*<sup>*N*</sup>) = *N* ln *x*; Section 2.2's the rules for logarithms; 4.1 also wrote
log₁₀ in the text. Section 6.2 (`sec-ch06-criterion`) gives equal chemical potentials in coexisting
phases, from which *a*<sub>A</sub> = *p*<sub>A</sub>/*p*<sub>A</sub>\* follows.

- **7.1 Partial molar quantities** (`sec-ch07-partial`, parallel), outline row: "Partial molar
  volume; chemical potential in a mixture; Gibbs–Duhem equation", Math note "Partial derivatives
  at constant composition". Its Gibbs–Duhem equation links the solvent's activity to the solute's:
  a problem, citing the section.
- **7.2 Ideal mixtures and ideal solutions** (`sec-ch07-ideal`, parallel), outline row: "Gibbs
  energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law", Math note
  "*x* ln *x* and why it is negative for 0 < *x* < 1". Its second figure shows measured partial
  pressures of a nonideal binary (likely ethanol–water at 298.15 K); you turn the same registry data
  into activity coefficients.
- **7.3 Colligative properties** (`sec-ch07-colligative`, parallel), outline row: "Boiling-point
  elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and
  dialysis", Math note "Approximations for small *x*: ln(1 − *x*) ≈ −*x*". Its seawater example
  overshoots the measured freezing point by a few percent and points to you.
- **7.4 Phase diagrams of binary mixtures** (`sec-ch07-binary`, parallel), outline row:
  "Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes;
  partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2", Math note "Lever
  rule as a mass balance".

**Chapters 1–5** key ideas you build on, verbatim:

- 4.1 (`sec-ch04-spontaneous`): "A change runs by itself when it raises the total entropy of system
  and surroundings; entropy, $S=k_\mathrm{B}\ln W$, counts the microstates over which matter and
  energy can spread."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."

## 3. Prerequisites the reader brings

General chemistry: strong electrolytes dissociate completely; Coulomb's law; molality; perhaps
"effective concentration" as a phrase. Chapter 2: rules for logarithms (2.2). Chapter 4: ln of a
power (4.1), log₁₀ in the text (4.1). Chapter 5: the chemical potential, the fugacity and the
fugacity coefficient of a real gas. Chapter 6: equal chemical potentials in coexisting phases.
Sections 7.1–7.3: the chemical potential in a mixture, Gibbs–Duhem, Raoult's and Henry's laws,
ideal-dilute solutions, molality, colligative effects of salts.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***a*<sub>B</sub>, *γ*<sub>B</sub>** activity and
activity coefficient, **always with a species label** (§3, §8); *μ*<sub>B</sub> always with a label,
*μ*<sub>B</sub>° the standard chemical potential (5.4's form); *x*<sub>B</sub>, *y*<sub>B</sub>,
***b*<sub>B</sub>** molality in mol kg⁻¹ (§3), *c*<sub>B</sub> concentration (§3) only if you mention
the concentration scale; *p*<sub>A</sub> partial pressure; *f*, *φ* (5.4) in one sentence of analogy;
*k*<sub>B</sub> always with its subscript; *e* the elementary charge, *ε*<sub>0</sub> the vacuum
permittivity, *N*<sub>A</sub> (§2), if you write the Debye–Hückel constant in terms of them.

**The *γ* collision, as notation.md resolves it.** §3 lists *γ* as the heat-capacity ratio
"(Chapter 2 only; see collisions)" and *γ*<sub>B</sub> as the activity coefficient; §8's row reads
"*γ*: heat-capacity ratio; activity coefficient — Activity coefficient always with a species label
(*γ*<sub>B</sub>)". Section 6.4 has meanwhile proposed a bare *γ* for surface tension (Chapter 6
batch, not yet decided), relying on the same rule. So in this section: **never a bare *γ***. Every
activity coefficient carries a label: *γ*<sub>A</sub>, *γ*<sub>B</sub>, *γ*<sub>H<sub>2</sub>O</sub>,
*γ*<sub>+</sub>, *γ*<sub>−</sub>, *γ*<sub>±</sub>. Do not mention surface tension or the
heat-capacity ratio.

**Not in notation.md; use these forms and mention them in your note** (the five Chapter 7 writers
use the same forms; the chapter reader collects one batch):

- **Species labels A and B**, upright: A the solvent, B the solute (IUPAC's convention); for named
  species the formula as the label. The upright subscript A is a label and never the Helmholtz energy.
- **Superscript \* for a pure substance**, continuing Chapter 6's *p*\*: *p*<sub>A</sub>\*,
  *μ*<sub>A</sub>\*.
- ***b*°** = 1 mol kg⁻¹, the standard molality (`b^\circ`), so that *a*<sub>B</sub> =
  *γ*<sub>B</sub>*b*<sub>B</sub>/*b*° is a pure number; *c*° = 1 mol L⁻¹ in the same form, in one
  clause, if you mention the concentration scale (Chapter 8 will need one or the other). The degree
  sign marks a standard state, as §1 requires.
- **Ions:** *γ*<sub>+</sub>, *γ*<sub>−</sub> for the (unmeasurable) single-ion activity coefficients,
  *γ*<sub>±</sub> for the mean (`\gamma_\pm`); ***ν*<sub>+</sub>, *ν*<sub>−</sub>** the numbers of
  cations and anions per formula unit, *ν* = *ν*<sub>+</sub> + *ν*<sub>−</sub>; ***z*<sub>+</sub>,
  *z*<sub>−</sub>** the charge numbers of the ions (IUPAC's *z*<sub>B</sub>), *z*<sub>J</sub> in a sum
  over all ions, with **J** as the running label (not *i*, which is "initial"). Collisions to report:
  §3's *ν*<sub>B</sub> is the signed stoichiometric number (Chapter 8) and *ν* bare is a frequency in
  Parts III and IV; §3's bare *z* is the number of electrons in a cell reaction (Chapter 9); Section
  7.4 writes *z*<sub>A</sub> for an overall mole fraction. None meets yours in one section; never
  write a bare *z* or a bare *ν*.
- ***I*** for the ionic strength, *I* = ½Σ<sub>J</sub>*b*<sub>J</sub>*z*<sub>J</sub>² in mol kg⁻¹
  (IUPAC writes *I*<sub>*b*</sub> on the molality scale; the plain *I* is enough in this book if you
  say once that it is on the molality scale). Collisions to report: moment of inertia (Part IV),
  electric current (Chapter 9, if used); none in Part I outside this section.
- ***A*<sub>DH</sub>** for the Debye–Hückel constant (`A_\mathrm{DH}`), in kg<sup>1/2</sup>
  mol<sup>−1/2</sup> if the law is written with *I* in mol kg⁻¹, or dimensionless if written with
  *I*/*b*°; choose the second, log₁₀ *γ*<sub>±</sub> = −*A*<sub>DH</sub>|*z*<sub>+</sub>*z*<sub>−</sub>|(*I*/*b*°)<sup>1/2</sup>,
  so that the logarithm and the square root act on pure numbers. A bare *A* is the Helmholtz energy
  (§3, §8, Chapter 5); §8 resolves *A* across parts, but here the clash would be inside Part I, so
  the subscript stays. If you write the constant's dependence on the solvent, *ε*<sub>r</sub> for the
  relative permittivity (proposed; *ε*<sub>0</sub> is listed, and bare *ε* is the Lennard-Jones well
  depth of Chapter 1), or say it in words.
- log₁₀ written `\log_{10}`, as Section 4.1 does; the relation ln *x* = (ln 10) log₁₀ *x* in one
  clause where you switch (the full Math note on base-10 and natural logarithms is Section 8.3's).

**Collisions (other):** *K* (bare) is Chapter 8's; *K*<sub>H</sub> keeps its subscript if you use
it. *A* is the Helmholtz energy only. *I* has no other meaning in Part I. *S* is entropy only.
*θ* is the Celsius temperature: write "25 °C (298 K)" without the symbol.

**Terms** (`\term` once each): activity, activity coefficient, standard state of a solute (or
"hypothetical ideal solution", whichever you define), mean activity coefficient, ionic strength,
ionic atmosphere, Debye–Hückel limiting law, water activity (In practice; if it reads better as an
italic name, no term). Do not `\term` chemical potential (5.4), fugacity (5.4), molality (7.3),
Raoult's law, Henry's law, ideal-dilute solution, positive and negative deviation (7.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 7 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch07/registry_values.md`, and the
registry agent's numbers check is `work/ch07/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry: `constants.k_B`, `constants.N_A`, `constants.e` (no vacuum permittivity yet);
water's liquid densities and vapor-pressure curve; ethanol's Antoine parameters; NaCl, KCl and the
ions K⁺, Cl⁻ with formation data only; `H2O.molar_mass`. Likely needs, from the Chapter 7 fill:
measured partial pressures of a nonideal binary at one temperature (shared with Section 7.2, likely
ethanol–water at 298.15 K; use the same key); measured mean activity coefficients against molality at
298.15 K for one 1:1 salt (NaCl) and one salt with doubly charged ions (CaCl₂, MgSO₄ or ZnSO₄), from
one evaluated compilation, down to about 0.001 mol kg⁻¹; the vacuum permittivity (CODATA) and the
relative permittivity of water at 298.15 K (an IAPWS release), so the script can compute
*A*<sub>DH</sub> and check it against a tabulated value; the water activity of a saturated NaCl
solution at 25 °C (a humidity fixed-point standard) and NaCl's solubility; minimum water activities
for the growth of bacteria, yeasts and molds and typical values for a few foods (a government food
safety source). *R* comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s75-…}` from `compute/ch07/ch07_05.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Activity coefficients usually carry three significant figures; do
not print more than the compilation gives. Write 298.15 K only where the exact standard temperature
is meant; a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values
earlier chapters printed are recomputed from the registry in your own script, never read from their
`\val` keys. In matplotlib labels write ° as the Unicode character.

## 6. Math to explain at first use

1. **Log of a power** (the outline's Math note), at the definition *γ*<sub>±</sub> =
   (*γ*<sub>+</sub><sup>*ν*<sub>+</sub></sup>*γ*<sub>−</sub><sup>*ν*<sub>−</sub></sup>)<sup>1/*ν*</sup>:
   the logarithm turns the product into a sum and each power into a factor, so ln *γ*<sub>±</sub> =
   (*ν*<sub>+</sub> ln *γ*<sub>+</sub> + *ν*<sub>−</sub> ln *γ*<sub>−</sub>)/*ν*, the average of the
   two logarithms weighted by the numbers of ions (Section 4.1's Math note; cite it). This is why
   *γ*<sub>±</sub> is called a geometric mean. One to four sentences.
2. **Square roots** (the outline's Math note), at the limiting law: (*I*/*b*°)<sup>1/2</sup> is the
   square root, which rises steeply at first and then ever more slowly (a hundredfold dilution
   shrinks it only tenfold), so the activity coefficient departs from 1 fastest at the lowest
   concentrations; and a plot of log₁₀ *γ*<sub>±</sub> against (*I*/*b*°)<sup>1/2</sup> is a straight
   line through the origin. If both notes fit in four sentences, make them one; otherwise two short
   notes at their two places. Never restate the step in the text afterward.
3. **Base-10 against natural logarithms**: one clause, ln *x* = (ln 10) log₁₀ *x*, where the limiting
   law switches to log₁₀ (Section 8.3 owns the full note).

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_04.tex` (the fugacity as a corrected pressure, a coefficient that goes to 1 in a
limit, a figure of the coefficient against pressure, a Common misconception and an In practice box:
the closest model for this section), `book/src/ch01_03.tex` (a quantity that measures departure from
ideal behavior, with a limiting slope), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch05/ch05_04.py`. For a data plot with CSV and a long description:
`fig-ch05-fug-phi` in `book/src/ch05_04.tex` or `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–5.
Do not derive the Debye–Hückel law (it needs the Poisson–Boltzmann equation); state it, give the
physical picture, and test it.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch07_05.tex` | replace the placeholder; starts `\section{Real solutions and activities}\label{sec-ch07-activities}` (numbers as 7.5) |
| `SB/src/ch07_05_exercises.tex` | starts `\exgroup{sec-ch07-activities}`, then exercises and problems |
| `SB/src/ch07_05_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch07/ch07_05.py` | every number; writes `SB/compute/out/ch07_05.tex`, figures, CSV |
| `SB/figures/` | figures named `ch07_05_*`; TikZ sources in `SB/figures/src/` |
| `work/ch07/07-05/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `act-`: `eq-ch07-act-…`, `fig-ch07-act-…`,
`tab-ch07-act-…`, `ex-ch07-act-…`, `der-ch07-act-…`, `exr-ch07-act-…`. `\val` keys start with
`s75-`. Cross-reference an exercise with `\ref{exr-ch07-act-…}` (prints as E7.n; it now works in
both editions). Do not edit the chapter file `SB/src/ch07.tex`, the placeholders for 7.1–7.4, the
opener, Chapters 1–6, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s75/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch7\.S5|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s75/src/ch07_05.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The mean activity coefficient with its powers, the limiting law with its absolute value and square
root, and the chemical potential of a salt are wide: set them as `align` lines and check the 320 px
reflow; check also that MathML reads `\gamma_\pm` and the absolute-value bars sensibly in the HTML.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- an **In practice** box (`\begin{practice}{…}`), early, with the solvent's activity: water activity
  in food. Microbes cannot grow below certain water activities (registry: bacteria, yeasts, molds),
  and salting, sugaring and drying preserve food by lowering *a*<sub>H<sub>2</sub>O</sub>, which equals the
  relative humidity of air in equilibrium with the food, written as a fraction. The number that teaches the
  section: a saturated NaCl solution has a measured water activity (a humidity standard, registry)
  well below the value Raoult's law gives from its mole fraction of water with the ions counted
  separately, so *γ*<sub>H<sub>2</sub>O</sub> < 1 there (computed from the two). The consequence:
  activity, not mole fraction, decides whether a food is safe;
- a **Quick example**: the ionic strength of a stated mixed solution (for example a physiological
  buffer or a medium with a doubly charged ion), to show how the *z*<sup>2</sup> weighting lets a
  little MgSO₄ or CaCl₂ count as much as a lot of NaCl;
- a **Worked example**: the mean activity coefficient of a dilute salt with doubly charged ions
  (CaCl₂ or ZnSO₄, whichever the registry holds) from the limiting law, against the measured value,
  at a molality where they agree and at one ten times higher where they do not. What changes is the
  molality (§6.9 of the voice file). Method: ionic strength, square root, the law, then 10 to the
  power. Your turn: NaCl at the same molality, which departs from 1 far less;
- a **Common misconception**, worded as the wrong idea: "Many students assume that a solution dilute
  enough to be called dilute behaves ideally, so that every activity coefficient can be set to 1."
  The reply is a number: at 0.01 mol kg⁻¹, a concentration most chemists would call dilute, the
  measured *γ*<sub>±</sub> of NaCl is already about one tenth below 1 and that of MgSO₄ (or the
  registry's 2:2 salt) well below that (registry values), while a neutral solute such as sucrose at the
  same molality is ideal within a fraction of a percent (if the registry holds it, otherwise in
  words). Ions feel each other at distances where neutral molecules do not, because the Coulomb
  energy falls off only as the inverse distance.

Place the Quick example and the Worked example apart (the misconception may stand between them).
The picture behind the limiting law goes in the text before the Worked example: around each ion the
others arrange themselves on average with a slight excess of opposite charge, the **ionic
atmosphere**, which lowers the ion's energy and with it its chemical potential below the ideal value,
so *γ*<sub>±</sub> < 1; the effect grows with the charges and with the ionic strength and is weaker
in a solvent of high permittivity such as water. Say in one sentence that a single ion's activity
cannot be measured because a solution must stay electrically neutral (one cannot add cations alone),
so experiments give only the combination *γ*<sub>±</sub>; and say in one clause what "limiting"
means (exact as *I* → 0, a good guide below about 0.01 mol kg⁻¹ for a 1:1 salt and lower for doubly
charged ions). The extended law with a denominator is not in the outline: one clause at most, no
equation. The 7.3 seawater result (the ideal count overshoots the measured freezing-point
depression) may be explained here in one sentence through *a*<sub>H<sub>2</sub>O</sub> < 1 if you
take it up; do not redo 7.3's calculation.

No historical image. Debye and Hückel may be named as the namesakes of the law without history; any
date or biographical statement needs a checked registry source.

Figures (one or two): (1) measured log₁₀ *γ*<sub>±</sub> against (*I*/*b*°)<sup>1/2</sup> for NaCl
and a salt with doubly charged ions at 298.15 K, with the limiting-law line for each (computed);
message: at low ionic strength each salt approaches its limiting-law line, whose slope grows with
|*z*<sub>+</sub>*z*<sub>−</sub>|, and at higher ionic strength the measured values bend away above
the lines. Two salts, two data styles and two line styles: use the four-series palette with dash
patterns (`spec/figures_and_accessibility.md` §3), labels on the plot. (2) Optional: the activity
coefficients of both components of the chapter's nonideal binary (likely ethanol–water at 298.15 K)
against composition, computed from the measured partial pressures; message: each coefficient goes
to 1 as its component becomes pure, and the positive deviation of 7.2's figure is a coefficient above
1. One message per panel. Each figure with caption (finding first, "measured" for data, "computed"
for lines), alt text and long description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the activity and activity coefficient of water and of ethanol in
a mixture of stated composition from measured partial pressures (registry); the ionic strength of
solutions of NaCl, CaCl₂, Na₂SO₄ and MgSO₄ at one molality, and the factor by which each exceeds the
molality; *γ*<sub>±</sub> from stated (illustrative) single-ion coefficients, and why the illustrative
values could never be measured (Math skill, if it helps: the log of a power); the limiting-law
*γ*<sub>±</sub> of a salt in seawater's ionic strength, and why the limiting law cannot be trusted
there; the water activity of honey or a jam from its composition, treated as ideal, against the
measured range (registry), and whether it would support mold growth. Problems 1–3, for example: the
molality at which the limiting law misses the measured *γ*<sub>±</sub> of NaCl by 5 percent, from the
registry data; the water activity of an aqueous solution from its measured freezing-point depression
(Section 7.3), and its activity coefficient; the solvent's activity coefficient in a binary from the
solute's, through the Gibbs–Duhem equation (Section 7.1), checked against the measured partial
pressures. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(food science, physiology, oceanography, battery electrolytes without cell potentials, the
laboratory).
Avoid equilibrium constants, solubility products and cell potentials (Chapters 8 and 9), the
colligative formulas themselves (7.3), and phase diagrams (7.4).
