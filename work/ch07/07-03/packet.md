# Section packet: 7.3 Colligative properties

Chapter 7 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–5 are merged (Chapter 5's chapter editor is still polishing it) and
Chapter 6 is with its section editors; you work only in your sandbox `sandboxes/s73/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 7.1, 7.2, 7.4 and 7.5 are written
at the same time in `sandboxes/s71/`, `s72/`, `s74/` and `s75/`; the orchestrator merges all five
into `book/` afterward. In SB, Chapters 1–5 are real; Chapter 6 may still be a heading-only
placeholder.

## 1. Assignment

- **Section:** 7.3 *Colligative properties*, Chapter 7 *Mixtures and solutions*, the third of five
  sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 500 words on the common picture (a solute lowers the solvent's chemical potential by
  *RT* ln *x*<sub>A</sub>, read on the *μ*–*T* plot of Section 6.2; only the number of solute
  particles enters), 1,000 on boiling-point elevation and freezing-point depression (the
  Derivation, the Math note, *K*<sub>b</sub> and *K*<sub>f</sub> from the solvent's properties, the
  Worked example, salts), 900 on osmotic pressure and the van 't Hoff equation (Derivation, numbers
  for blood and seawater, molar masses of proteins, a few sentences of history), 800 on reverse
  osmosis, dialysis and the misconception, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 7.3 | Colligative properties | 4 | Boiling-point elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and dialysis | Approximations for small *x*: ln(1 − *x*) ≈ −*x* |

- **Chapter idea** (the opener stub `SB/src/ch07_opener.tex`, written by the orchestrator; do not
  edit it): "Almost all chemistry happens in mixtures, from blood plasma to a distillation column;
  their thermodynamics rests on one idea, the chemical potential of each component." This section is
  the first payoff: one term, *RT* ln *x*<sub>A</sub> in the solvent's chemical potential, explains
  salted roads, the freezing point of the sea, the swelling of a red blood cell and the pressure a
  desalination plant must pay for.

## 2. Neighbors

**Who owns what in Chapter 7.** All five sections are written at the same time. In SB, Sections
7.1, 7.2, 7.4 and 7.5 are placeholders holding only their heading and label, so refer to them only
as `Section~\ref{sec-ch07-partial}`, `Section~\ref{sec-ch07-ideal}`,
`Section~\ref{sec-ch07-binary}` and `Section~\ref{sec-ch07-activities}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Partial molar volume; chemical potential in a mixture; Gibbs–Duhem equation | 7.1 |
| Mixing functions; Raoult's law *p*<sub>A</sub> = *x*<sub>A</sub>*p*<sub>A</sub>\*; *μ*<sub>A</sub>(l) = *μ*<sub>A</sub>\*(l) + *RT* ln *x*<sub>A</sub>; ideal solutions; Henry's law; ideal-dilute solutions; gas solubility | 7.2 |
| **Vapor-pressure lowering by a nonvolatile solute (applied, not re-derived); the lowered chemical potential of the solvent on the *μ*–*T* plot; boiling-point elevation and freezing-point depression, *K*<sub>b</sub> and *K*<sub>f</sub> from the solvent's properties; molality; why only the number of solute particles counts, salts counted by their ions; molar mass from a colligative measurement; osmosis, osmotic pressure and the van 't Hoff equation *Π* = *c*<sub>B</sub>*RT*; isotonic solutions; reverse osmosis and its least pressure and energy; dialysis** | **7.3** |
| Vapor and liquid curves; temperature–composition diagrams; lever rule; distillation; azeotropes; partially miscible liquids; eutectics (including the salt–water eutectic that limits road salt); phase rule | 7.4 |
| Activity and activity coefficient; why a salt's colligative effect falls short of the ideal count; ionic solutions; Debye–Hückel | 7.5 |

So in this section: start from the solvent's chemical potential in an ideal-dilute solution,
*μ*<sub>A</sub>(l) = *μ*<sub>A</sub>\*(l) + *RT* ln *x*<sub>A</sub> (Section 7.2; display it once,
unnumbered, citing the section) and from equal chemical potentials in coexisting phases (Section
6.2). Number the boiling-point elevation and freezing-point depression (suggested
`eq-ch07-col-bp`, `eq-ch07-col-fp`), the constants *K*<sub>b</sub> and *K*<sub>f</sub> in terms of the
solvent's properties (`eq-ch07-col-k`, one equation for both if it reads cleanly) and the van 't Hoff
equation (`eq-ch07-col-vanthoff`). Assume throughout, and say so once, that the solute is not
volatile and does not dissolve in the solid solvent; what happens when it does (eutectics, solid
solutions) is 7.4's, one pointer. The ideal count of particles for salts is yours; the reason the
measured effect of a salt falls short of it is 7.5's (one clause and a pointer, no activity
coefficient). Do not draw a phase diagram of the salt–water system and do not explain why road salt
stops working below a certain temperature (the eutectic, 7.4).

**Overlap with Chapters 3–6 to avoid.** Cite Chapter 5 by section label; the equation labels below
exist now in `book/src/ch05_0*.tex` but may change while its chapter editor polishes, so if one is
missing in SB, cite the section and say so in your note. Chapter 6 is cited by section label only.

- 3.1 (`sec-ch03-transitions`) owns the transition enthalpies and Δ<sub>sub</sub>*H* =
  Δ<sub>fus</sub>*H* + Δ<sub>vap</sub>*H* (`eq-ch03-trn-sub`), which turns the
  sublimation and vaporization curves into the freezing-point result (see the Derivation below).
- 5.3 (`sec-ch05-gtp`) owns *G*<sub>m</sub>(*p*) = *G*<sub>m</sub>(*p*°) + *V*<sub>m</sub>(*p* −
  *p*°) for a liquid (`eq-ch05-gtp-cond`), the step that turns the osmotic equilibrium into
  *Π*; and the Gibbs–Helmholtz equation (`eq-ch05-gtp-gh`), if you take the chemical-potential route
  to the freezing point instead.
- 6.2 (`sec-ch06-criterion`, "When two phases coexist") owns the *μ*<sub>B</sub>–*T* plot of solid,
  liquid and gas. Its packet promised a forward pointer to you: a solute lowers the liquid's line, so
  the liquid now meets the solid's line at a lower temperature and the gas's line at a higher one.
  Describe that in words, citing 6.2; draw your own version only if you need it, as a schematic.
- 6.3 (`sec-ch06-boundaries`) owns the Clapeyron and Clausius–Clapeyron equations and the integrated
  form ln[*p*\*(*T*<sub>2</sub>)/*p*\*(*T*<sub>1</sub>)] = −(Δ<sub>vap</sub>*H*/*R*)(1/*T*<sub>2</sub>
  − 1/*T*<sub>1</sub>). Display it unnumbered, citing Section 6.3, at the start of the Derivation.
- 6.1 (`sec-ch06-diagrams`) `\term`s vapor pressure, boiling point (normal and standard) and melting
  point; do not `\term` them.

- **7.1 Partial molar quantities** (`sec-ch07-partial`, parallel), outline row: "Partial molar
  volume; chemical potential in a mixture; Gibbs–Duhem equation", Math note "Partial derivatives
  at constant composition".
- **7.2 Ideal mixtures and ideal solutions** (`sec-ch07-ideal`, parallel), outline row: "Gibbs
  energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law", Math note
  "*x* ln *x* and why it is negative for 0 < *x* < 1". It `\term`s Raoult's law, ideal solution and
  ideal-dilute solution.
- **7.4 Phase diagrams of binary mixtures** (`sec-ch07-binary`, parallel), outline row:
  "Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes;
  partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2", Math note "Lever
  rule as a mass balance". Its eutectic diagram continues your freezing-point line to higher
  concentrations.
- **7.5 Real solutions and activities** (`sec-ch07-activities`, parallel), outline row: "Activity
  and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient;
  Debye–Hückel limiting law", Math note "Square roots and log of a power". It may use a measured
  freezing-point depression to obtain the solvent's activity.

**Chapters 1–5** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction." The
  van 't Hoff equation has the form of the ideal gas law (`eq-ch01-ide-law`): one sentence on the
  analogy, and one on why it is only an analogy (the solvent, not a vacuum, fills the space between
  the solute particles; the pressure is the solvent's, not the solute's collisions).
- 1.3 (`sec-ch01-real`): its Math note on series expansions (the geometric series, keeping the
  first term for small *x*) is the model for yours; cite it.
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard states;
  because enthalpy is a state function, they change sign when a process is reversed and add as their
  equations add."
- 5.3 (`sec-ch05-gtp`): "Gibbs energy falls with rising temperature at a rate equal to the entropy
  and rises with pressure at a rate equal to the volume, which is large only for gases."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure." It also shows that matter flows toward lower chemical potential, which
  is osmosis in one sentence.

**After this section (forward links).** Pointers to 7.2 (the starting equation), 7.4 (eutectics) and
7.5 (salts short of their ideal count) are fine, one or two each. Outside Chapter 7 none is needed
(`spec/voice_textbook.md` §6.4).

## 3. Prerequisites the reader brings

General chemistry: ΔT = *K*<sub>f</sub>*b* and ΔT = *K*<sub>b</sub>*b* as formulas, the van 't Hoff
factor, osmosis as water moving through a membrane, molality; road salt and antifreeze in words.
Chapter 1: the ideal gas law; series expansions (1.3). Chapter 3: Δ<sub>fus</sub>*H*,
Δ<sub>vap</sub>*H*, Δ<sub>sub</sub>*H* and their sum rule. Chapter 5: the pressure dependence of
the Gibbs energy of a liquid; the Gibbs–Helmholtz equation; matter flows toward lower chemical
potential. Chapter 6: equal chemical potentials, the *μ*–*T* plot, the Clausius–Clapeyron equation.
Section 7.2: Raoult's law and *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub>.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *R*, *n*; *μ*<sub>A</sub> **always with a
species label** and the phase in parentheses (§3, §8), *μ*<sub>A</sub>(l), *μ*<sub>A</sub>(s),
*μ*<sub>A</sub>(g); *x*<sub>A</sub>, *x*<sub>B</sub> (§3); ***b*<sub>B</sub>** for molality in
mol kg⁻¹ (§3, "not *m*, which is mass"); ***c*<sub>B</sub>** or [B] for amount concentration (§3),
printed in mol L⁻¹ and converted to mol m⁻³ inside *Π* = *c*<sub>B</sub>*RT* (say so once, because
the units are where students slip); ***Π*** for the osmotic pressure (§3); Δ<sub>fus</sub>*H*,
Δ<sub>vap</sub>*H*, Δ<sub>sub</sub>*H* for the solvent's transitions, molar by Chapter 3's
convention; *V*<sub>m</sub> (`\Vm`).

**Not in notation.md; use these forms and mention them in your note** (the five Chapter 7 writers
use the same forms; the chapter reader collects one batch):

- **Species labels A and B**, upright: A the solvent, B the solute (IUPAC's convention, *b*<sub>B</sub>
  = *n*<sub>B</sub>/*m*<sub>A</sub>, with *m*<sub>A</sub> the mass of the solvent and
  *M*<sub>A</sub> its molar mass; *M* is proposed in the Chapter 1 batch). For water as the solvent
  you may write the formula as the label, *μ*<sub>H<sub>2</sub>O</sub>. The upright subscript A is a
  label and never the Helmholtz energy.
- **Superscript \* for a pure substance**, continuing Chapter 6's *p*\*: *μ*<sub>A</sub>\*(l),
  *p*<sub>A</sub>\* (vapor pressure of pure A), *V*<sub>m,A</sub>\* (molar volume of pure A,
  `V_{\mathrm{m,A}}^*`), and ***T*<sub>A</sub>\*** for the boiling point or the freezing point of the
  pure solvent at the pressure in question (`T_\mathrm{A}^*`), the transition named in words at each
  use. The solution's boiling or freezing point is plain *T*. Where a vapor pressure meets two
  temperatures, use Chapter 6's functional form, *p*<sub>A</sub>\*(*T*) and
  *p*<sub>A</sub>\*(*T*<sub>A</sub>\*); if the Derivation needs the vapor pressure of the pure solid as
  well, write the phase first, *p*<sub>A</sub>\*(s, *T*) and *p*<sub>A</sub>\*(l, *T*), and say so in
  your note.
- **Δ*T*** for the elevation or depression, defined positive in both cases (Δ*T* = *T* −
  *T*<sub>A</sub>\* for boiling, *T*<sub>A</sub>\* − *T* for freezing) and named in words at each use.
  **Never** *T*<sub>b</sub>, *T*<sub>f</sub> or Δ*T*<sub>f</sub> (f is "final", Δ<sub>f</sub>
  "formation"; *T*<sub>B</sub> is the Boyle temperature).
- ***K*<sub>b</sub>** and ***K*<sub>f</sub>** for the ebullioscopic and cryoscopic constants, in
  K kg mol⁻¹ (`K_\mathrm{b}`, `K_\mathrm{f}`, upright descriptive subscripts, the forms of general
  chemistry). Their subscripts are names, not the "final" f; say in your note that *K*<sub>b</sub>
  also names a base ionization constant in general chemistry, which Chapter 8 may use, and that the
  two never meet in one section.
- For a salt, write the molality of all dissolved particles in words ("the total molality of ions,
  twice the molality of NaCl if each formula unit gave two independent particles"); name the
  van 't Hoff factor once in words, as the reader knows it from general chemistry, but give it **no
  symbol** (*i* is the imaginary unit and the subscript "initial"). 7.5 writes *ν*<sub>+</sub>,
  *ν*<sub>−</sub> for ions per formula unit; you do not need them.

**Collisions:** *Π* is the osmotic pressure; *π*<sub>*T*</sub> (Chapter 2, 5) is the internal
pressure and π the number; never a lowercase *π* for the osmotic pressure. *K* (bare) is Chapter 8's
equilibrium constant, never used here. *f* is the fugacity (5.4). *θ* is the Celsius temperature:
write "−2 °C (271 K)" in words with kelvin alongside, without the symbol. *ρ* for mass density (the
Chapter 6 batch's proposal) if you need a density in an equation. *γ* is not yours (7.5's
*γ*<sub>B</sub>; a bare *γ* is Chapter 2's heat-capacity ratio and Section 6.4's surface tension).
*A* is the Helmholtz energy only.

**Terms** (`\term` once each): colligative property, boiling-point elevation, freezing-point
depression, ebullioscopic constant and cryoscopic constant (one sentence), molality (7.5 uses the
word without `\term`), osmosis, semipermeable membrane, osmotic pressure, van 't Hoff equation,
isotonic (if used), reverse osmosis, dialysis. Do not `\term` vapor pressure, boiling point, melting
point (6.1), Raoult's law, ideal-dilute solution (7.2), chemical potential (5.4).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 7 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch07/registry_values.md`, and the
registry agent's numbers check is `work/ch07/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry: water's enthalpies of the coexisting phases at the triple point and the
normal boiling point (`H2O.saturation_enthalpies`; Δ<sub>vap</sub>*H* follows), the enthalpy of ice
at the triple point (`H2O.ice_enthalpy_triple_point`, per kilogram; Δ<sub>fus</sub>*H* follows),
water's melting curve and liquid densities, `H2O.molar_mass`; benzene's and ethanol's enthalpies of
vaporization and fusion and molar masses; molar masses of glucose (`C6H12O6`) and sucrose
(`C12H22O11`); a `lysozyme` species key (check what it holds); `standards.atm`. Likely needs, from the
Chapter 7 fill: measured freezing-point depressions (or freezing points) of aqueous glucose, sucrose
and NaCl solutions at a few molalities (one compilation), for the misconception and for testing the
ideal count; the reference composition and salinity of seawater, its measured freezing point and its
osmotic pressure at a stated salinity (an oceanographic standard such as TEOS-10, or a cited
property review); the osmolality of human blood plasma and the composition of isotonic saline
(clinical sources); the operating pressure and specific energy of seawater reverse-osmosis plants and
their thermodynamic minimum (a cited review); for exercises, the cryoscopic properties of one organic
solvent with a large *K*<sub>f</sub> (camphor or cyclohexane) and the molar mass of a protein;
history entries for Pfeffer's measurements and van 't Hoff's law, if you tell that history (below).
*R* comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s73-…}` from `compute/ch07/ch07_03.py`. Compute *K*<sub>b</sub> and *K*<sub>f</sub> of water
from the registry's enthalpies and temperatures in your script, and compare them with tabulated
values only if the registry holds a source for those. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Write 298.15 K only where the exact standard temperature is meant;
a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values earlier
chapters printed are recomputed from the registry in your own script, never read from their `\val`
keys. In matplotlib labels write ° as the Unicode character.

## 6. Math to explain at first use

1. **Approximations for small *x*: ln(1 − *x*) ≈ −*x*** (the outline's Math note), at the step
   ln *x*<sub>A</sub> = ln(1 − *x*<sub>B</sub>) ≈ −*x*<sub>B</sub>: for *x* near zero the curve
   ln(1 − *x*) is close to its tangent at *x* = 0, whose slope is −1, so ln(1 − *x*) ≈ −*x*; the next
   term of the series is −*x*²/2, so the error is about half of *x* in relative terms (Section 1.3's
   Math note on series; cite it). One number: at *x*<sub>B</sub> = 0.01 the approximation is off by
   about half a percent (from the script). One to four sentences.
2. **Two more small-quantity steps** in the same Derivation, explained in the text in one clause
   each, not in a second Math note: 1/*T*<sub>A</sub>\* − 1/*T* ≈ Δ*T*/(*T*<sub>A</sub>\*)² when the
   two temperatures are close (bring to a common denominator and set *T T*<sub>A</sub>\* ≈
   (*T*<sub>A</sub>\*)²); and *x*<sub>B</sub> ≈ *n*<sub>B</sub>/*n*<sub>A</sub> =
   *b*<sub>B</sub>*M*<sub>A</sub> in a dilute solution.
3. **The integrated Clausius–Clapeyron equation** is taken from Section 6.3 as a result: no new
   Math note on ∫d*p*/*p* (6.3 explained it in this part of the book).

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_03.tex` (the liquid under pressure, Gibbs–Helmholtz, a Derivation and a Worked
example), `book/src/ch04_02.tex` (a Worked example with two temperatures, a Math note), `book/src/ch01_01.tex`
(a historical image as a numbered figure with `\figphoto`, `fig-ch01-ide-hemispheres`, and a
history paragraph), their `_exercises.tex` and `_solutions.tex`, and `book/compute/ch05/ch05_03.py`
and `book/compute/ch04/ch04_02.py`. For a data plot with CSV and a long description:
`fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 1–5. The voice file's §5 sample includes a
cooking story; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch07_03.tex` | replace the placeholder; starts `\section{Colligative properties}\label{sec-ch07-colligative}` (numbers as 7.3) |
| `SB/src/ch07_03_exercises.tex` | starts `\exgroup{sec-ch07-colligative}`, then exercises and problems |
| `SB/src/ch07_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch07/ch07_03.py` | every number; writes `SB/compute/out/ch07_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch07_03_*`; TikZ sources in `SB/figures/src/`; a historical image in `SB/figures/thirdparty/` |
| `work/ch07/07-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `col-`: `eq-ch07-col-…`, `fig-ch07-col-…`,
`tab-ch07-col-…`, `ex-ch07-col-…`, `der-ch07-col-…`, `exr-ch07-col-…`. `\val` keys start with
`s73-`. Cross-reference an exercise with `\ref{exr-ch07-col-…}` (prints as E7.n; it now works in
both editions). Do not edit the chapter file `SB/src/ch07.tex`, the placeholders for 7.1, 7.2, 7.4
and 7.5, the opener, Chapters 1–6, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s73/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch7\.S3|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s73/src/ch07_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The integrated Clausius–Clapeyron equation, the difference of two of them for the freezing point and
the osmotic equilibrium are wide: set them as `align` lines and check the 320 px reflow. Wait for
every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: boiling-point elevation and freezing-point depression, in one box if it reads
  well. Assumptions first (dilute solution whose solvent obeys Raoult's law; nonvolatile solute that
  stays out of the solid; ideal vapor; transition enthalpies constant over the small Δ*T*). The
  picture before the box: on the *μ*–*T* plot of Section 6.2 the solution's liquid line lies
  *RT* ln *x*<sub>A</sub> below the pure liquid's, so it meets the gas line later and the solid line
  earlier. In the box, one route for both, chosen by you and stated: (a) **the vapor-pressure route**,
  which uses Section 6.3 directly. The solution boils when *x*<sub>A</sub>*p*<sub>A</sub>\*(*T*)
  reaches the external pressure, which the pure solvent reaches at *T*<sub>A</sub>\*; the integrated
  Clausius–Clapeyron equation turns the ratio into ln *x*<sub>A</sub> =
  (Δ<sub>vap</sub>*H*/*R*)(1/*T* − 1/*T*<sub>A</sub>\*). The solution freezes where the sublimation
  pressure of the pure solid equals the solvent's vapor pressure over the solution; subtracting the
  two integrated equations and using Δ<sub>sub</sub>*H* − Δ<sub>vap</sub>*H* = Δ<sub>fus</sub>*H*
  (`eq-ch03-trn-sub`) gives the same form with Δ<sub>fus</sub>*H*. Or (b) **the chemical-potential
  route**, *μ*<sub>A</sub>\*(s) = *μ*<sub>A</sub>\*(l) + *RT* ln *x*<sub>A</sub> with the
  Gibbs–Helmholtz equation of Section 5.3. Either way, finish with the Math note's approximations and
  Δ*T* = *K* *b*<sub>B</sub> with *K* = *R*(*T*<sub>A</sub>\*)²*M*<sub>A</sub>/Δ<sub>trs</sub>*H*.
  Units at the end (K kg mol⁻¹). Then in the text: *K*<sub>f</sub> and *K*<sub>b</sub> of water in
  numbers, why the freezing-point constant is the larger (Δ<sub>fus</sub>*H* is much smaller than
  Δ<sub>vap</sub>*H*, which outweighs the lower temperature), and why the solvent's properties, not
  the solute's, set the constants;
- a **Worked example**: the freezing point of seawater. The open ocean's salinity and ion composition
  (registry) give the total molality of dissolved particles; Δ*T* = *K*<sub>f</sub>*b*, compared with
  the measured freezing point of seawater (registry). The ideal count overshoots by a few percent,
  which is 7.5's subject (one clause). State the question by what changes (the salt), §6.9. Your
  turn: the boiling point of the same seawater at 1 atm, or of salted cooking water with a stated,
  typical amount of salt (put the amount in the script as a stated assumption and say in the text
  that it is a typical value), which shows that salt does not make the water boil noticeably hotter;
- a **Common misconception**, worded as the wrong idea: "Many students expect a solute with larger or
  more strongly interacting molecules to lower the freezing point of water more than a small,
  inert one." The reply is a number: dilute aqueous glucose and sucrose at the same molality freeze
  at nearly the same temperature (registry; pick a molality where the measured values agree within a
  few percent, since sucrose departs first as the molality rises), although a sucrose molecule has
  nearly twice the mass; per gram, sucrose depresses the freezing point only about half as much. The solute
  enters only through the number of its particles (the solvent's *x*<sub>A</sub>); a salt counts
  each ion, and the measured effect of NaCl falls a little short of twice that of glucose (one
  number), for reasons 7.5 gives. The solvent's identity does matter, through *K*<sub>f</sub>;
- an **In practice** box (`\begin{practice}{…}`): reverse-osmosis desalination. The osmotic pressure
  of seawater (from the van 't Hoff equation with the Worked example's particle molality, against the
  measured value), the operating pressure of real plants (registry), and the least energy per cubic
  meter of fresh water at zero recovery, which is *Π* times the volume (one line: a pressure times a
  volume is an energy, 1 bar m³ = 10⁵ J), against the specific energy of a modern plant. The one
  consequence that matters: the pressure must exceed *Π*, and it must rise as the remaining brine
  concentrates, so no plant can recover all of the water.

Osmosis itself is text with its own Derivation-like steps (assumptions, equal *μ*<sub>A</sub> on the
two sides, *μ*<sub>A</sub>\*(*p* + *Π*) = *μ*<sub>A</sub>\*(*p*) + *V*<sub>m,A</sub>\**Π* from
Section 5.3, ln *x*<sub>A</sub> ≈ −*x*<sub>B</sub>, *x*<sub>B</sub>/*V*<sub>m,A</sub>\* ≈
*c*<sub>B</sub>); if you prefer it in a second Derivation box, merge the boiling and freezing results
into the text instead, so that the two Derivations are not back to back and the box count stays at
four. Give numbers for blood plasma (its osmotic pressure at body temperature, and why a red blood
cell swells and bursts in pure water), and for dialysis say in a few sentences what the membrane
passes (water, ions, urea) and holds back (proteins, cells), so that a dialysis fluid matched to the
blood's small ions removes urea by diffusion without drawing water out of the blood. Measuring the
molar mass of a protein by osmometry belongs in an exercise.

**History and the one possible historical image.** The van 't Hoff equation has a history worth two
or three sentences: van 't Hoff found the gas-law form in osmotic pressures that the botanist
Wilhelm Pfeffer had measured with a membrane deposited in a porous clay cup. Tell it only with
checked registry sources (names, years, what Pfeffer measured), in the text, without a Look back box
unless the box count allows it. If a public-domain or CC BY drawing of Pfeffer's osmometer from his
own publication can be verified on its file page (`spec/figures_and_accessibility.md` §1a: license,
watermarks, `registry/images.json`), add it as a numbered figure with `\figphoto`, as Section 1.1
did; otherwise propose it in your note. Never a portrait.

Figures (one or two besides the optional historical image): (1) measured freezing points (or
freezing-point depressions) of aqueous glucose, sucrose and NaCl solutions against molality, with the
computed line Δ*T* = *K*<sub>f</sub>*b* for one particle per formula unit and for two; message: at low
molality the two sugars fall on one line and the salt on nearly twice its slope, and all bend away from the lines as
the solution grows concentrated. Three data series and two lines need care: use the four-series
palette with dash patterns (`spec/figures_and_accessibility.md` §3) or two panels if one is crowded;
one message per panel. (2) Optional: a schematic (TikZ) of an osmosis cell, pure water and a
solution separated by a membrane, with the extra pressure *Π* on the solution side, if the text needs
it; apparatus layout rule of `spec/figures_and_accessibility.md` §4. Each figure with caption
(finding first, "measured" for data, "computed" for lines), alt text and long description through
`\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: *K*<sub>f</sub> and *K*<sub>b</sub> of benzene or ethanol from
registry enthalpies and transition temperatures, against water's; the freezing point of a road-salt
brine of stated concentration (counted as ions, with one sentence on why the measured value is a
little higher); the molar mass of an unknown from the freezing-point depression of a solvent with a
large *K*<sub>f</sub>; the molar mass of a protein (lysozyme or another with a registry value) from
the osmotic pressure of a solution of stated mass concentration, and why osmometry rather than the
freezing point is used for large molecules (the depression would be a few millikelvin); the osmotic
pressure of isotonic saline at body temperature, against blood's; how far the approximation
ln(1 − *x*) ≈ −*x* is off at the composition of seawater (Math skill, if it helps). Problems 1–3,
for example: the boiling-point elevation of a sucrose solution computed with the exact ln
*x*<sub>A</sub> and with the dilute-solution approximation, at increasing molality, and where the
two part by more than one percent; the least energy of reverse osmosis at a stated recovery, when
the brine concentrates as fresh water leaves (*Π* rises in inverse proportion to the brine's volume,
so the work is an integral of d*V*/*V*, the integral of Section 2.2), against the zero-recovery
value; the freezing-point depression derived by the route you did not use in the
Derivation, showing that the two agree. Each with a full worked solution whose numbers come from the
compute script. Vary contexts (winter roads, oceanography, medicine and dialysis, biochemistry, water
supply, the laboratory). Avoid eutectics and phase diagrams (7.4), activity coefficients (7.5), and
gas solubility (7.2).
