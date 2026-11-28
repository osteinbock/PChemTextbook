# Section packet: 7.1 Partial molar quantities

Chapter 7 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–5 are merged (Chapter 5's chapter editor is still polishing it) and
Chapter 6 is with its section editors; you work only in your sandbox `sandboxes/s71/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 7.2–7.5 are written at the same
time in `sandboxes/s72/` … `s75/`; the orchestrator merges all five into `book/` afterward. In SB,
Chapters 1–5 are real; Chapter 6 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 7.1 *Partial molar quantities*, Chapter 7 *Mixtures and solutions*, the first of
  five sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 1,000 words on the partial molar volume (the ethanol–water contraction, the definition as a
  slope, *V* = *n*<sub>A</sub>*V*<sub>A</sub> + *n*<sub>B</sub>*V*<sub>B</sub>, how it is measured,
  the figure), 900 on the chemical potential in a mixture (definition, the fundamental equation with
  composition terms, *G* = *n*<sub>A</sub>*μ*<sub>A</sub> + *n*<sub>B</sub>*μ*<sub>B</sub>, matter
  flowing toward lower *μ*<sub>B</sub>), 800 on the Gibbs–Duhem equation (Derivation, meaning,
  the two partial molar volumes in numbers), 500 on the misconception and the In practice box.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 7.1 | Partial molar quantities | 4 | Partial molar volume; chemical potential in a mixture; Gibbs–Duhem equation | Partial derivatives at constant composition |

- **Chapter idea** (the opener stub `SB/src/ch07_opener.tex`, written by the orchestrator; do not
  edit it): "Almost all chemistry happens in mixtures, from blood plasma to a distillation column;
  their thermodynamics rests on one idea, the chemical potential of each component." This section
  builds that idea: it gives each component of a mixture its own share of the volume, of the Gibbs
  energy and of every other extensive property, and shows that the shares of the components are
  not independent. Sections 7.2–7.5 then write the chemical potential of each component for one
  kind of mixture after another.

## 2. Neighbors

**Who owns what in Chapter 7.** All five sections are written at the same time. In SB, Sections
7.2–7.5 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch07-ideal}`, `Section~\ref{sec-ch07-colligative}`,
`Section~\ref{sec-ch07-binary}` and `Section~\ref{sec-ch07-activities}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| **Partial molar volume as the slope (∂*V*/∂*n*<sub>B</sub>) at constant *T*, *p* and other amounts; the ethanol–water contraction; *V* = *n*<sub>A</sub>*V*<sub>A</sub> + *n*<sub>B</sub>*V*<sub>B</sub>; measuring *V*<sub>B</sub> from densities; partial molar quantities in general; negative partial molar volumes of ions; the chemical potential in a mixture as the partial molar Gibbs energy; d*G* = *V* d*p* − *S* d*T* + Σ*μ*<sub>J</sub> d*n*<sub>J</sub>; *G* = Σ*n*<sub>J</sub>*μ*<sub>J</sub>; matter flows toward lower *μ*<sub>B</sub> in a mixture; the Gibbs–Duhem equation for *μ* and for *V*; (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*</sub> = *V*<sub>B</sub> (optional)** | **7.1** |
| Chemical potential of a gas in an ideal gas mixture; Δ<sub>mix</sub>*G*, Δ<sub>mix</sub>*S*, Δ<sub>mix</sub>*H* = 0, Δ<sub>mix</sub>*V* = 0; Raoult's law and *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub>; ideal solutions; Henry's law; ideal-dilute solutions | 7.2 |
| Boiling-point elevation, freezing-point depression, osmotic pressure (van 't Hoff); reverse osmosis, dialysis | 7.3 |
| Pressure–composition and temperature–composition diagrams; lever rule; distillation; azeotropes; partially miscible liquids; eutectics; phase rule | 7.4 |
| Activity and activity coefficient of solvent and solute; ionic solutions; mean activity coefficient; ionic strength; Debye–Hückel limiting law | 7.5 |

So in this section the mixture is **general**: no model of it. You do not write the chemical
potential as a function of composition (no *RT* ln *x*<sub>B</sub>, which is 7.2's), you do not
mention Raoult's or Henry's law, and you do not use the word "ideal" for a liquid mixture except in
one clause where the reader needs it ("volumes of an ideal mixture add, Section~\ref{sec-ch07-ideal}").
Number the definition of a partial molar quantity (suggested `eq-ch07-pmq-vb`), the volume as a sum
(`eq-ch07-pmq-vsum`), the chemical potential in a mixture (`eq-ch07-pmq-mu`), the fundamental
equation with composition terms (`eq-ch07-pmq-dg`), *G* as a sum (`eq-ch07-pmq-gsum`) and the
Gibbs–Duhem equation (`eq-ch07-pmq-gd`); the merged chapter will cite them, although the parallel
writers can cite only your section now.

**Overlap with Chapter 5 to avoid** (cite Chapter 5 by section label; the equation labels below
exist now in `book/src/ch05_0*.tex` but may change while the chapter editor polishes, so if one is
missing in SB, cite the section and say so in your note). Section 5.4 (`sec-ch05-fugacity`)
already `\term`s the chemical potential with `\mu_\mathrm{B}=(\partial G/\partial n_\mathrm{B})_{T,p}`
(`eq-ch05-fug-mu`), shows *μ*<sub>B</sub> = *G*<sub>m</sub> for a pure substance, writes
d*G* = *V* d*p* − *S* d*T* + *μ*<sub>B</sub> d*n*<sub>B</sub> for a pure substance (unnumbered), says
in one sentence that in a mixture each component has a chemical potential of its own that is no
longer a molar Gibbs energy, and shows with two regions joined by a valve that matter flows from
high to low chemical potential (the "escaping tendency"). Your job is the mixture: the derivative
now holds the amounts of all **other** components fixed, which is the new idea and the reason for
the Math note. Do not `\term` chemical potential again and do not repeat the two-region argument;
cite it and carry it over to one component of a mixture in two or three sentences. Section 5.2
(`sec-ch05-maxwell`) gives d*G* = *V* d*p* − *S* d*T* (`eq-ch05-max-dg`) and the equality of mixed
second derivatives (its Math note); if you show (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*,*n*</sub> =
*V*<sub>B</sub>, cite that Math note in one clause. Section 5.3 (`sec-ch05-gtp`) gives
(∂*G*/∂*p*)<sub>*T*</sub> = *V* (`eq-ch05-gtp-dgdp`) and uses the product rule in its derivations.

- **7.2 Ideal mixtures and ideal solutions** (`sec-ch07-ideal`, parallel), outline row: "Gibbs
  energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law", Math note
  "*x* ln *x* and why it is negative for 0 < *x* < 1". It uses your *G* = Σ*n*<sub>J</sub>*μ*<sub>J</sub>
  to build Δ<sub>mix</sub>*G*, citing your section.
- **7.3 Colligative properties** (`sec-ch07-colligative`, parallel), outline row: "Boiling-point
  elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and
  dialysis", Math note "Approximations for small *x*: ln(1 − *x*) ≈ −*x*".
- **7.4 Phase diagrams of binary mixtures** (`sec-ch07-binary`, parallel), outline row:
  "Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes;
  partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2", Math note "Lever
  rule as a mass balance".
- **7.5 Real solutions and activities** (`sec-ch07-activities`, parallel), outline row: "Activity
  and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient;
  Debye–Hückel limiting law", Math note "Square roots and log of a power". It may use your
  Gibbs–Duhem equation to obtain the solvent's activity from the solute's, citing your section.

**Chapter 6** (with its editors; cite only by section label, never its equations, figures or
numbers): 6.2 (`sec-ch06-criterion`, "When two phases coexist") states that coexisting phases have
equal chemical potentials. One clause carrying that to each component of a mixture ("in every phase
where it is present, each component has the same chemical potential") is a useful link, because
7.3 and 7.4 need it.

**Chapters 1–5** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction." The
  mole fraction *y*<sub>B</sub> = *n*<sub>B</sub>/*n* is `eq-ch01-ide-molefrac` (gas mixtures);
  in a liquid mixture the same ratio is *x*<sub>B</sub> (§4 below).
- 2.5 (`sec-ch02-dependence`): "In a real substance $U$ and $H$ depend on volume and pressure as
  well as on temperature, and a throttled real gas changes its temperature because its enthalpy
  depends on pressure." Its Math notes define the partial derivative, the total differential and
  the exact differential; yours extends them to a function of the amounts.
- 5.2 (`sec-ch05-maxwell`): "The fundamental equation $\mathrm{d}U=T\,\mathrm{d}S-p\,\mathrm{d}V$ and
  its partners for $H$, $A$, and $G$ yield the Maxwell relations, which turn slopes of entropy and
  energy into slopes of measurable pressure, volume, and temperature."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."

**After this section (forward links).** Inside Chapter 7, one pointer each to 7.2 (where
*μ*<sub>B</sub> gets its dependence on composition) and 7.5 (where Gibbs–Duhem links the solvent's
activity to the solute's) is natural. Outside Chapter 7 none is needed (`spec/voice_textbook.md`
§6.4).

## 3. Prerequisites the reader brings

General chemistry: mole fraction, molarity and molality; mixing 50 mL of ethanol with 50 mL of water
gives less than 100 mL (often seen as a demonstration, rarely explained). Chapter 1: mole fraction
of a gas. Chapter 2: partial derivatives, total and exact differentials (2.5). Chapter 5: the
fundamental equation for *G*, the chemical potential of a pure substance, matter flowing toward lower
*μ*<sub>B</sub>, the product rule (5.3), mixed second derivatives (5.2). Chapter 6: equal chemical
potentials in coexisting phases.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *V*, *n*, *G*, *S*; **partial molar
quantities carry the species label alone**, *V*<sub>A</sub>, *V*<sub>B</sub>, *μ*<sub>B</sub>
(§1, "Partial molar quantities: subscript species label"), never a bar over the symbol and never a
subscript m; *V*<sub>m</sub> (`\Vm`) for the molar volume of the mixture, *V*/*n* with *n* =
*n*<sub>A</sub> + *n*<sub>B</sub>. *μ*<sub>B</sub> **always with a species label** (§3, §8);
*x*<sub>B</sub> for the mole fraction in a liquid mixture (§3); *y*<sub>B</sub> only for a gas
(Section 1.1's form). *A* is the Helmholtz energy (§3).

**Not in notation.md; use these forms and mention them in your note** (the five Chapter 7 writers
use the same forms; the chapter reader collects one batch):

- **Species labels A and B**, upright: A the solvent or first component, B the solute or second
  (IUPAC's convention, used for molality *b*<sub>B</sub> = *n*<sub>B</sub>/*m*<sub>A</sub>). For a
  named mixture use the formula as the label (*V*<sub>H<sub>2</sub>O</sub>,
  *V*<sub>C<sub>2</sub>H<sub>5</sub>OH</sub>, `V_\mathrm{H_2O}`) where it reads better. The upright
  subscript A is a label and never the Helmholtz energy; say nothing about it unless a reader could
  stumble. Do not use 1 and 2 as component labels (Section 5.4 uses (1), (2) for regions).
- **J as a running label** in sums over all components, *G* = Σ<sub>J</sub>*n*<sub>J</sub>*μ*<sub>J</sub>
  (`\sum_\mathrm{J} n_\mathrm{J}\mu_\mathrm{J}`); write binary results with A and B spelled out.
  Not *i* (upright i is "initial", §3) and not B (which then could not be a particular component).
- **Superscript \* for a pure substance**, continuing Chapter 6's *p*\*: *V*<sub>m,A</sub>\* for
  the molar volume of pure A (`V_{\mathrm{m,A}}^*`), *μ*<sub>A</sub>\* for the chemical potential of
  pure A. Write the volume of the separate pure liquids as *n*<sub>A</sub>*V*<sub>m,A</sub>\* +
  *n*<sub>B</sub>*V*<sub>m,B</sub>\*.
- **Holding amounts fixed:** the subscript lists what is held, (∂*V*/∂*n*<sub>B</sub>)<sub>*T*,*p*,*n*<sub>A</sub></sub>
  (`_{T,p,n_\mathrm{A}}`) for a binary; for many components write *n*<sub>J≠B</sub> once and then
  say in words "and the amounts of all other components". *ρ* for mass density (proposed by the
  Chapter 6 batch) if you write a density in an equation; otherwise in words with `\val`.

**Collisions:** *A* is the Helmholtz energy; the label A is upright and never stands alone. *C*
is the third virial coefficient (§3) and, in 7.4, the number of components; do not use *C* for a
third component (name it). *B* is the second virial coefficient (§3), which does not appear here.
*V*<sub>B</sub> is a partial molar volume, never "the volume of B" in the sense of a pure sample:
say "the volume of pure B" for *n*<sub>B</sub>*V*<sub>m,B</sub>\*. *G*<sub>B</sub> is not used;
the partial molar Gibbs energy is *μ*<sub>B</sub>. *γ* is not yours (7.5 writes the activity
coefficient *γ*<sub>B</sub>; a bare *γ* is Chapter 2's heat-capacity ratio and Section 6.4's
surface tension).

**Terms** (`\term` once each): partial molar volume, partial molar quantity, Gibbs–Duhem equation.
Do not `\term` chemical potential (5.4) or mole fraction (1.1); "partial molar Gibbs energy" may be
set in italics as a synonym, not as a new term.

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 7 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch07/registry_values.md`, and the
registry agent's numbers check is `work/ch07/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry: molar masses of water and ethanol (`H2O.molar_mass`,
`C2H5OH.molar_mass`), liquid water's densities (`H2O.liquid_density_isotherm_298K`,
`H2O.liquid_density_isobar_1bar`). NaCl is a species key with formation data only (no molar mass);
MgSO₄ is not in the registry; ethanol has no liquid density yet. Likely needs, from the Chapter 7 fill: densities (or excess molar volumes) of
ethanol–water mixtures over the whole composition range at 298.15 K, from one measured source, and
the density of pure ethanol at the same temperature; partial molar volumes at infinite dilution in
water of one salt with a positive value (NaCl) and one with a negative value (MgSO₄), from a cited
compilation; for the In practice box, the source that defines alcohol content by volume and the
reference temperature it uses. Fit or interpolate measured densities in the compute script (state
the fit in the caption, "computed from a fit to measured densities") and differentiate the fit,
not raw data, for *V*<sub>B</sub>.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s71-…}` from `compute/ch07/ch07_01.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Write 298.15 K only where the exact standard temperature is meant;
a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values earlier
chapters printed are recomputed from the registry in your own script, never read from their `\val`
keys. *R* comes from `gas_constant()` in `SB/compute/registry.py`. In matplotlib labels write ° as
the Unicode character.

## 6. Math to explain at first use

1. **Partial derivatives at constant composition** (the outline's Math note), at the definition of
   *V*<sub>B</sub>: the volume of a mixture is a function of *T*, *p* and every amount,
   *V*(*T*, *p*, *n*<sub>A</sub>, *n*<sub>B</sub>); the partial derivative with respect to
   *n*<sub>B</sub> is the slope when only *n*<sub>B</sub> changes, so the subscript lists *T*, *p*
   **and** *n*<sub>A</sub>; adding B changes the composition, and the slope belongs to the
   composition at which it is taken. Section 2.5's Math note defined the partial derivative for two
   variables; cite it. One to four sentences.
2. **The total differential with composition terms**, d*V* = *V*<sub>A</sub> d*n*<sub>A</sub> +
   *V*<sub>B</sub> d*n*<sub>B</sub> at constant *T* and *p*: one sentence citing 2.5's total
   differential, in the text, not a second Math note.
3. **Adding up at constant composition** (why *V* = *n*<sub>A</sub>*V*<sub>A</sub> +
   *n*<sub>B</sub>*V*<sub>B</sub>): build the mixture by pouring in A and B together in the final
   proportion; the composition, and with it every partial molar quantity, stays the same throughout,
   so the integral of d*V* is the sum of constants times amounts. Explain it in the text in two or
   three sentences; this is the step students most often take on faith. Do not call it "Euler's
   theorem" without that explanation.
4. **The product rule** in the Gibbs–Duhem derivation, d(*n*<sub>A</sub>*μ*<sub>A</sub>) =
   *n*<sub>A</sub> d*μ*<sub>A</sub> + *μ*<sub>A</sub> d*n*<sub>A</sub>: name the rule in the step,
   citing Section 5.3, which used it; no Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_04.tex` (the chemical potential, a Derivation, a Common misconception and an In
practice box in this chapter's sequence), `book/src/ch02_05.tex` (Math notes on partial derivatives
and total differentials), `book/src/ch05_02.tex` (Math note on mixed second derivatives), their
`_exercises.tex` and `_solutions.tex`, and `book/compute/ch05/ch05_04.py` and
`book/compute/ch02/ch02_05.py`. For a data plot with CSV and a long description:
`fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 2–5. Commercial texts open this topic with an
ethanol–water worked example of "what volumes must be mixed"; choose your own setting and numbers
(CLAUDE.md rule 4).

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch07_01.tex` | replace the placeholder; starts `\section{Partial molar quantities}\label{sec-ch07-partial}` (numbers as 7.1) |
| `SB/src/ch07_01_exercises.tex` | starts `\exgroup{sec-ch07-partial}`, then exercises and problems |
| `SB/src/ch07_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch07/ch07_01.py` | every number; writes `SB/compute/out/ch07_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch07_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch07/07-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `pmq-`: `eq-ch07-pmq-…`, `fig-ch07-pmq-…`,
`tab-ch07-pmq-…`, `ex-ch07-pmq-…`, `der-ch07-pmq-…`, `exr-ch07-pmq-…`. `\val` keys start with
`s71-`. Cross-reference an exercise with `\ref{exr-ch07-pmq-…}` (prints as E7.n; it now works in
both editions). Do not edit the chapter file `SB/src/ch07.tex`, the placeholders for 7.2–7.5, the
opener, Chapters 1–6, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s71/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch7\.S1|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s71/src/ch07_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Gibbs–Duhem derivation and the fundamental equation with two composition terms are wide: set
them as `align` lines and check the 320 px reflow. Wait for every build to finish before
reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Worked example**: the volume of a mixture from partial molar volumes, against the sum of the
  pure-liquid volumes, in a setting a student would meet (for example a hand sanitizer or a
  laboratory cleaning solution of stated ethanol content, from a cited formulation, or a distiller's
  blend). State the question by what changes (the amounts mixed), `spec/voice_textbook.md` §6.9.
  Method: amounts from masses, *V* = *n*<sub>A</sub>*V*<sub>A</sub> + *n*<sub>B</sub>*V*<sub>B</sub>
  with the partial molar volumes at that composition (from the figure's fit), and the contraction
  as a number and a percentage. Your turn: another composition, or the reverse question (how much
  water to add to reach a stated volume);
- a **Derivation**: the Gibbs–Duhem equation. Assumptions first (constant *T* and *p*; a mixture
  of any number of components, written for two). Start from *G* = *n*<sub>A</sub>*μ*<sub>A</sub> +
  *n*<sub>B</sub>*μ*<sub>B</sub> (shown in the text before the box), differentiate with the product
  rule, compare with the fundamental equation at constant *T* and *p*, d*G* =
  *μ*<sub>A</sub> d*n*<sub>A</sub> + *μ*<sub>B</sub> d*n*<sub>B</sub>, and conclude
  *n*<sub>A</sub> d*μ*<sub>A</sub> + *n*<sub>B</sub> d*μ*<sub>B</sub> = 0, then divide by *n* for
  the mole-fraction form. The same steps for *V* give *n*<sub>A</sub> d*V*<sub>A</sub> +
  *n*<sub>B</sub> d*V*<sub>B</sub> = 0 (one line). Units at the end. The meaning goes in the text
  after the box: in a binary mixture the chemical potentials cannot change independently, so a
  measurement on one component fixes the other (7.5 uses this for activities, one pointer);
- a **Common misconception**, worded as the wrong idea: "Many students picture the partial molar
  volume of a substance as the room its molecules take up in the mixture, which could never be
  negative." The reply is a number: the partial molar volume of MgSO₄ in water at infinite dilution
  is negative (registry, cited compilation), because the ions draw the surrounding water molecules
  closer than they sit in pure water; NaCl's is positive but smaller than the molar volume of solid
  NaCl (if the registry holds its density). The partial molar volume is the change of the whole
  volume, the solute's share and its effect on the solvent together. Keep the electrostriction
  picture to one plain sentence, stated as the accepted explanation without attribution phrases;
- an **In practice** box (`\begin{practice}{…}`): alcohol content by volume. Spirits and wines are
  labeled by the volume of ethanol per volume of the mixture, each measured at a stated reference
  temperature (cite the defining standard in the registry); because volumes do not add, a bottle at
  a stated percentage holds ethanol and water whose separate volumes add to more than the bottle's
  volume, by a number from your fit. The one consequence that matters: the content is measured by
  density with tables built from measured mixtures, not by adding volumes. If you cannot find a
  checkable source for the standard, use instead the density of seawater from the partial molar
  volumes of its salt, or drop the box and add the material to an exercise.

No historical image. Gibbs and Duhem may be named as the namesakes of the equation without history;
any date or biographical statement needs a checked registry source.

Figures (one or two): (1) the partial molar volumes of water and ethanol at 298.15 K across the
whole composition range, computed from a fit to measured densities; message: where one rises the
other falls, as the Gibbs–Duhem equation requires, and both differ from the pure-liquid molar
volumes (dashed horizontal lines at the ends, or labels). Two series, brand colors with their dash
patterns (`spec/figures_and_accessibility.md` §3); the minimum of ethanol's partial molar volume
at low ethanol content is the feature to point out. (2) Optional, if the word budget allows: the
molar volume of the mixture against *x*<sub>B</sub> with the tangent at one composition, whose two
intercepts at *x*<sub>B</sub> = 0 and 1 are the two partial molar volumes there (state in the text
why the intercepts are the partial molar volumes, in two sentences, or leave this to a problem). One
message per panel. Each figure with caption (finding first, "computed from a fit to measured
densities"), alt text and long description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the volume of a mixture of stated masses of water and ethanol
from partial molar volumes, against the sum of the pure volumes; a partial molar volume from the
densities of two neighboring compositions, as a finite-difference slope (Math skill, if it helps:
the partial derivative at constant composition); the volume change when a stated mass of MgSO₄ or
NaCl dissolves in a liter of water at infinite dilution, with its sign; the change in ethanol's
partial molar volume that the Gibbs–Duhem equation requires when water's changes by a stated amount
at a stated composition; why *V*<sub>B</sub> of a solute must have zero slope against composition
where the solvent's has zero slope; the Gibbs energy of a binary mixture from given chemical
potentials, *G* = *n*<sub>A</sub>*μ*<sub>A</sub> + *n*<sub>B</sub>*μ*<sub>B</sub>, and which way a
small amount of B moves between two mixtures in which its chemical potential differs by a stated
amount (direction only, citing 5.4). Problems 1–3, for example: the tangent (intercept)
construction carried out on tabulated molar volumes, with both partial molar volumes and a
Gibbs–Duhem check of the result; a test of a set of measured partial molar volumes for
thermodynamic consistency with the Gibbs–Duhem equation (numerical integration of one from the
other); (∂*μ*<sub>B</sub>/∂*p*)<sub>*T*</sub> = *V*<sub>B</sub> from the equality of mixed second
derivatives (Section 5.2), and the change of ethanol's chemical potential in a mixture under a
stated pressure. Each with a full worked solution whose numbers come from the compute script. Vary
contexts (beverages and pharmacy, oceanography, the laboratory, chemical engineering). Avoid
mixing functions, Raoult's and Henry's laws (7.2), colligative properties (7.3), phase diagrams
(7.4) and activities (7.5).
