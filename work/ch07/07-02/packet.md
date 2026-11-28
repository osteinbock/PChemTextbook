# Section packet: 7.2 Ideal mixtures and ideal solutions

Chapter 7 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–5 are merged (Chapter 5's chapter editor is still polishing it) and
Chapter 6 is with its section editors; you work only in your sandbox `sandboxes/s72/` (called SB
below), a copy of `book/` prepared by the orchestrator. Sections 7.1 and 7.3–7.5 are written at the
same time in `sandboxes/s71/`, `s73/`, `s74/` and `s75/`; the orchestrator merges all five into
`book/` afterward. In SB, Chapters 1–5 are real; Chapter 6 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 7.2 *Ideal mixtures and ideal solutions*, Chapter 7 *Mixtures and solutions*, the
  second of five sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 1,100 words on mixing ideal gases (the chemical potential of a gas in a mixture, the
  Derivation of Δ<sub>mix</sub>*G*, Δ<sub>mix</sub>*S*, Δ<sub>mix</sub>*H* = 0 and
  Δ<sub>mix</sub>*V* = 0, the Math note, air in numbers), 500 on the In practice box, 1,100 on
  Raoult's law, the chemical potential of a component of an ideal solution and the misconception,
  900 on Henry's law and ideal-dilute solutions with the Worked example, 400 on how real mixtures
  depart from both laws (the second figure).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 7.2 | Ideal mixtures and ideal solutions | 5 | Gibbs energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law | *x* ln *x* and why it is negative for 0 < *x* < 1 |

- **Chapter idea** (the opener stub `SB/src/ch07_opener.tex`, written by the orchestrator; do not
  edit it): "Almost all chemistry happens in mixtures, from blood plasma to a distillation column;
  their thermodynamics rests on one idea, the chemical potential of each component." This section
  gives that chemical potential its form, *μ*<sub>B</sub> = (a constant) + *RT* ln(composition),
  first for gases and then for liquids, and every later section of the chapter starts from it.

## 2. Neighbors

**Who owns what in Chapter 7.** All five sections are written at the same time. In SB, Sections
7.1 and 7.3–7.5 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch07-partial}`, `Section~\ref{sec-ch07-colligative}`,
`Section~\ref{sec-ch07-binary}` and `Section~\ref{sec-ch07-activities}`, never to their equations,
figures or boxes.

| Topic | Owner |
| --- | --- |
| Partial molar volume; chemical potential in a mixture, (∂*G*/∂*n*<sub>B</sub>) at constant *T*, *p* and other amounts; *G* = Σ*n*<sub>J</sub>*μ*<sub>J</sub>; Gibbs–Duhem equation | 7.1 |
| **Chemical potential of a gas in an ideal gas mixture, *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*p*<sub>B</sub>/*p*°); Δ<sub>mix</sub>*G*, Δ<sub>mix</sub>*S*, Δ<sub>mix</sub>*H* = 0, Δ<sub>mix</sub>*V* = 0 for ideal gases and ideal solutions; the minimum work of separating a mixture; Raoult's law *p*<sub>A</sub> = *x*<sub>A</sub>*p*<sub>A</sub>\*; *μ*<sub>A</sub>(l) = *μ*<sub>A</sub>\*(l) + *RT* ln *x*<sub>A</sub>; the ideal solution and what "ideal" requires of the interactions; partial and total vapor pressures of an ideal solution against its composition; Henry's law *p*<sub>B</sub> = *K*<sub>H</sub>*x*<sub>B</sub>; ideal-dilute solutions; gas solubility; positive and negative deviations from Raoult's law, shown and named** | **7.2** |
| Boiling-point elevation, freezing-point depression, osmotic pressure; vapor-pressure lowering as their starting point; reverse osmosis, dialysis | 7.3 |
| Vapor composition *y*<sub>A</sub> against liquid composition; pressure–composition and temperature–composition diagrams; lever rule; distillation; azeotropes; partially miscible liquids; eutectics; phase rule | 7.4 |
| Activity and activity coefficient (measuring the deviations you show); the solute's standard state; ionic solutions; Debye–Hückel | 7.5 |

So in this section: number the chemical potential of a gas in a mixture (suggested
`eq-ch07-idl-mugas`), the Gibbs energy and entropy of mixing (`eq-ch07-idl-gmix`,
`eq-ch07-idl-smix`), Raoult's law (`eq-ch07-idl-raoult`), the chemical potential of a component of
an ideal solution (`eq-ch07-idl-mu`) and Henry's law (`eq-ch07-idl-henry`); the merged chapter will
cite them, although the parallel writers can cite only your section now. Do not compute the
composition of the vapor over a liquid, *y*<sub>A</sub> = *x*<sub>A</sub>*p*<sub>A</sub>\*/*p*, or
draw a diagram with a vapor curve: that is 7.4's heart. You may say in one sentence, with one
number, that the vapor is richer in the more volatile component, and point to 7.4. Do not
introduce activities or activity coefficients (7.5); the deviations in your second figure are shown,
named and explained qualitatively (stronger or weaker A–B attractions than the average of A–A and
B–B), not quantified. Do not write the solute's chemical potential with a standard state of its own:
write it as a constant plus *RT* ln *x*<sub>B</sub>, say the constant contains *K*<sub>H</sub>, and
leave the choice of standard state to 7.5 (one pointer). Vapor-pressure lowering by a nonvolatile
solute is 7.3's starting point: you state Raoult's law generally; 7.3 applies it to a solvent with a
nonvolatile solute.

**Overlap with Chapters 1, 4 and 5 to avoid.** Section 1.1 (`sec-ch01-ideal`) owns mole fractions
and partial pressures of gas mixtures, *y*<sub>B</sub> = *n*<sub>B</sub>/*n*
(`eq-ch01-ide-molefrac`), *p*<sub>B</sub> = *y*<sub>B</sub>*p* (`eq-ch01-ide-partial`) and Dalton's
law (`eq-ch01-ide-dalton`); cite them. Section 4.2 (`sec-ch04-entropy`) owns Δ*S* = *nR*
ln(*V*<sub>f</sub>/*V*<sub>i</sub>) for isothermal expansion (`eq-ch04-ent-iso`): the entropy of
mixing of ideal gases is each gas expanding into the whole volume, a one-sentence check of your
result, not a second derivation. Section 4.1 (`sec-ch04-spontaneous`) has ink spreading through
water as an example of spontaneous change; one clause may recall it. Cite Chapter 5 by section label;
the equation labels below exist now in `book/src/ch05_0*.tex` but may change while its chapter editor
polishes, so if one is missing in SB, cite the section and say so in your note. Section 5.4
(`sec-ch05-fugacity`) `\term`s the chemical potential and gives *μ*<sub>B</sub> =
*μ*<sub>B</sub>° + *RT* ln(*p*/*p*°) for a pure ideal gas (`eq-ch05-fug-muid`) and the fugacity
(`eq-ch05-fug-f`); you extend the first to a gas in a mixture (replace *p* by *p*<sub>B</sub>, with
the reason) and use the second only in one clause, if at all (the vapor is treated as ideal
throughout; say so once). Section 5.1 (`sec-ch05-gibbs`) gives the most non-expansion work,
−Δ*G* (`eq-ch05-gib-wnonexp`), which turns into the least work needed to separate a mixture in your
In practice box. Section 5.3 (`sec-ch05-gtp`) gives (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and
(∂*G*/∂*p*)<sub>*T*</sub> = *V* (`eq-ch05-gtp-dgdt`, `eq-ch05-gtp-dgdp`), from which
Δ<sub>mix</sub>*S* and Δ<sub>mix</sub>*V* follow by differentiating Δ<sub>mix</sub>*G*.

- **7.1 Partial molar quantities** (`sec-ch07-partial`, parallel), outline row: "Partial molar
  volume; chemical potential in a mixture; Gibbs–Duhem equation", Math note "Partial derivatives
  at constant composition". It defines *μ*<sub>B</sub> in a mixture and proves *G* =
  Σ*n*<sub>J</sub>*μ*<sub>J</sub>; you use the sum to build Δ<sub>mix</sub>*G*, citing the section.
  If you want the remark that Raoult's law for the solvent and Henry's law for the solute go
  together, it comes from the Gibbs–Duhem equation of 7.1: one sentence, cite the section, or leave
  it to a problem.
- **7.3 Colligative properties** (`sec-ch07-colligative`, parallel), outline row: "Boiling-point
  elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and
  dialysis", Math note "Approximations for small *x*: ln(1 − *x*) ≈ −*x*". It starts from your
  *μ*<sub>A</sub> = *μ*<sub>A</sub>\* + *RT* ln *x*<sub>A</sub>, citing your section.
- **7.4 Phase diagrams of binary mixtures** (`sec-ch07-binary`, parallel), outline row:
  "Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes;
  partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2", Math note "Lever
  rule as a mass balance". It builds the vapor-pressure diagram from your Raoult's law and explains
  azeotropes by your positive and negative deviations.
- **7.5 Real solutions and activities** (`sec-ch07-activities`, parallel), outline row: "Activity
  and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient;
  Debye–Hückel limiting law", Math note "Square roots and log of a power".

**Chapter 6** (with its editors; cite only by section label): 6.1 (`sec-ch06-diagrams`) `\term`s
vapor pressure; 6.2 (`sec-ch06-criterion`) states that coexisting phases have equal chemical
potentials, the step from which you get *μ*<sub>A</sub>(l) out of the vapor's chemical potential;
6.3 (`sec-ch06-boundaries`) gives the vapor pressure's dependence on temperature, which you need
only through registry data.

**Chapters 1–5** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction." Its
  table of the composition of air (`tab-ch01-ide-air`) is the mixture of your first numbers.
- 4.2 (`sec-ch04-entropy`): "A system's entropy change is the sum of the heat it takes up along a
  reversible path, each portion divided by the system's temperature, and every such path between two
  states gives the same sum."
- 5.1 (`sec-ch05-gibbs`): "At constant temperature and pressure a change can run by itself only if
  it lowers the Gibbs energy $G=H-TS$, and the decrease $-\Delta G$ is the most non-expansion work
  the change can deliver."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."

**After this section (forward links).** Pointers to 7.3, 7.4 and 7.5 are fine, one or two each.
Outside Chapter 7 none is needed (`spec/voice_textbook.md` §6.4); if you use one, spend it on
Chapter 8, where the same *RT* ln of a composition becomes the reaction quotient.

## 3. Prerequisites the reader brings

General chemistry: Raoult's law as a formula, perhaps Henry's law; gases dissolve less in warm
water; "like dissolves like". Chapter 1: mole fraction and partial pressure of a gas. Chapter 2:
logarithms and ln *x* < 0 for *x* < 1 (2.2's Math note). Chapter 4: entropy of isothermal expansion.
Chapter 5: *G* = *H* − *TS*, −Δ*G* as the most non-expansion work, the slopes of *G*, the chemical
potential of an ideal gas. Chapter 6: vapor pressure, equal chemical potentials in coexisting
phases. Section 7.1: the chemical potential of a component of a mixture, *G* =
Σ*n*<sub>J</sub>*μ*<sub>J</sub>.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *n*, *G*, *S*, *H*, *V*, *R*;
*p*° = 1 bar; *μ*<sub>B</sub> **always with a species label** (§3, §8), the phase in parentheses,
*μ*<sub>A</sub>(l), *μ*<sub>A</sub>(g); *μ*<sub>B</sub>° for the standard chemical potential (5.4's
form); *x*<sub>B</sub>, *y*<sub>B</sub> for the mole fraction in a liquid and in a gas or vapor (§3;
Section 1.1 writes *y*<sub>B</sub> for gas mixtures, so your gas-mixing subsection uses
*y*<sub>B</sub> and your liquid subsections *x*<sub>B</sub>; say once that the mixing functions of an
ideal solution have the same form with *x*<sub>B</sub>); *p*<sub>B</sub> for the partial pressure of
B (1.1); Δ<sub>mix</sub>*G*, Δ<sub>mix</sub>*S*, Δ<sub>mix</sub>*H*, Δ<sub>mix</sub>*V* (process
subscript on the Δ, §1); ***K*<sub>H</sub>** for Henry's law constant (§3). *b*<sub>B</sub> and
*c*<sub>B</sub> (§3) only if you convert a solubility to molality or concentration.

**Not in notation.md; use these forms and mention them in your note** (the five Chapter 7 writers
use the same forms; the chapter reader collects one batch):

- **Species labels A and B**, upright: A the solvent or first component, B the solute or second
  (IUPAC's convention). For a named mixture use the formula as the label (*x*<sub>C<sub>6</sub>H<sub>6</sub></sub>,
  *p*<sub>O<sub>2</sub></sub>, `p_\mathrm{O_2}`). The upright subscript A is a label and never the
  Helmholtz energy. **J** as a running label in sums, Σ<sub>J</sub>*x*<sub>J</sub> ln *x*<sub>J</sub>
  (not *i*, which is "initial").
- **Superscript \* for a pure substance**, continuing Chapter 6's *p*\*: *p*<sub>A</sub>\* the vapor
  pressure of pure A (`p_\mathrm{A}^*`), *μ*<sub>A</sub>\*(l) the chemical potential of pure liquid A
  at the same *T* and *p* (`\mu_\mathrm{A}^*(\mathrm{l})`). Never *p*<sub>A</sub>° for a vapor
  pressure: ° is the standard state only.
- **Henry's law in the form *p*<sub>B</sub> = *K*<sub>H</sub>*x*<sub>B</sub>**, *K*<sub>H</sub> in
  bar, the solute and solvent named in words ("*K*<sub>H</sub> for oxygen in water"). Tables use
  several forms, among them the inverse, a solubility per pressure in mol L⁻¹ bar⁻¹ or mol m⁻³ Pa⁻¹:
  say so in one sentence, convert in the compute script, and never print a second symbol for the
  inverse form.
- **Antoine coefficients** (the registry's `antoine_webbook`, log₁₀(*p*/bar) = *A* − *B*/(*T* +
  *C*)) stay inside the compute script: their letters collide with the Helmholtz energy, the second
  virial coefficient and the third virial coefficient. The text gives vapor pressures as numbers.

**Collisions:** *A* is the Helmholtz energy only; the label A is upright. *K* (bare) is Chapter 8's
equilibrium constant; *K*<sub>H</sub> always carries its subscript; the unit kelvin is upright K.
*f* is the fugacity (5.4); do not use *f* for a fraction. Subscript f is "final" and Δ<sub>f</sub>
"formation". *γ* is not yours (7.5's *γ*<sub>B</sub>). *B* is the second virial coefficient (§3),
which does not appear here; with gases, write the species by formula where a reader might read B as
the virial coefficient (Section 5.4's practice). *θ* is the Celsius temperature: write everyday
temperatures as "25 °C (298 K)" without the symbol.

**Terms** (`\term` once each): Gibbs energy of mixing, entropy of mixing (enthalpy and volume of
mixing in plain words or as terms, your choice), Raoult's law, ideal solution, Henry's law,
ideal-dilute solution, positive deviation and negative deviation (7.4 and 7.5 use the words without
`\term`). Do not `\term` chemical potential (5.4), mole fraction, partial pressure (1.1), vapor
pressure (6.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 7 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch07/registry_values.md`, and the
registry agent's numbers check is `work/ch07/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry: the composition of dry air and its CO₂ mole fraction in 2025
(`materials.dry_air.composition`, `materials.dry_air.co2_mole_fraction_2025`); benzene's and
ethanol's vapor pressures as WebBook Antoine parameters (`C6H6.antoine_webbook`,
`C2H5OH.antoine_webbook`) and enthalpies of vaporization; toluene's enthalpy of vaporization
(`C7H8.dHvap`, no vapor pressure yet); water's vapor-pressure curve (`H2O.vapor_pressure_curve`);
molar masses of water, O₂, N₂, CO₂; `standards.atm`, `standards.p_standard`. Likely needs, from the
Chapter 7 fill: toluene's vapor pressure (same source type as benzene's); measured vapor–liquid data
for benzene–toluene at one temperature, if a citable set exists; measured partial pressures of a
nonideal binary across the whole composition range at one temperature (the chapter's choice is
likely ethanol–water at 298.15 K, so that 7.1, 7.4 and 7.5 use one mixture; check
`registry_values.md`); Henry's law data for O₂, N₂ and CO₂ in water at 298.15 K and their
temperature dependence (one compilation); measured dissolved-oxygen solubility in water at two
temperatures, to test your Henry's-law estimate; the CO₂ mole fraction of a power plant's flue gas
(a cited source). *R* comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s72-…}` from `compute/ch07/ch07_02.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). Write 298.15 K only where the exact standard temperature is meant;
a converted temperature keeps the decimals of its input (`spec/formatting.md` §7). Values earlier
chapters printed (the composition of air in 1.1, for example) are recomputed from the registry in
your own script, never read from their `\val` keys. In matplotlib labels write ° as the Unicode
character.

## 6. Math to explain at first use

1. ***x* ln *x* and why it is negative for 0 < *x* < 1** (the outline's Math note), right after
   Δ<sub>mix</sub>*G* = *nRT*(*y*<sub>A</sub> ln *y*<sub>A</sub> + *y*<sub>B</sub> ln *y*<sub>B</sub>):
   a mole fraction lies between 0 and 1, the logarithm of such a number is negative (Section 2.2's
   Math note; cite it), and a positive number times a negative one is negative, so every term, and
   with it Δ<sub>mix</sub>*G*, is negative; at the ends, *x* ln *x* goes to zero because *x* falls
   faster than ln *x* grows. One to four sentences. Two consequences belong in the text, not the
   Math note: mixing of ideal gases (and of an ideal solution) is spontaneous at every composition,
   and the curve is steepest at its ends (the slope ln *x* + 1 grows without limit as *x* → 0), so the
   first trace of a second substance lowers the Gibbs energy most, which is why the last traces of
   an impurity are the hardest to remove.
2. **Differentiating Δ<sub>mix</sub>*G* at constant composition** with respect to *T* and *p* to get
   Δ<sub>mix</sub>*S* and Δ<sub>mix</sub>*V*: one clause each, citing the slopes of Section 5.3; no
   Math note.
3. **Subtracting two logarithms** to get *μ*<sub>A</sub>(l) = *μ*<sub>A</sub>\*(l) + *RT* ln
   (*p*<sub>A</sub>/*p*<sub>A</sub>\*): name the rule ln *a* − ln *b* = ln(*a*/*b*) in the step,
   citing Section 2.2; no Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch05_04.tex` (chemical potential, Derivation, Common misconception, In practice),
`book/src/ch04_02.tex` (entropy of expansion, Math notes, a Worked example), `book/src/ch01_01.tex`
(mixtures and partial pressures, the table of air), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch05/ch05_04.py` and `book/compute/ch04/ch04_02.py`. For a data plot with CSV and a
long description: `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–5. The classic
textbook figures of this topic (three straight Raoult lines; a measured binary with Raoult and Henry
tangents) are standard science, but draw your own design from your own data and do not imitate a
commercial figure's layout or labeling.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch07_02.tex` | replace the placeholder; starts `\section{Ideal mixtures and ideal solutions}\label{sec-ch07-ideal}` (numbers as 7.2) |
| `SB/src/ch07_02_exercises.tex` | starts `\exgroup{sec-ch07-ideal}`, then exercises and problems |
| `SB/src/ch07_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch07/ch07_02.py` | every number; writes `SB/compute/out/ch07_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch07_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch07/07-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `idl-`: `eq-ch07-idl-…`, `fig-ch07-idl-…`,
`tab-ch07-idl-…`, `ex-ch07-idl-…`, `der-ch07-idl-…`, `exr-ch07-idl-…`. `\val` keys start with
`s72-`. Cross-reference an exercise with `\ref{exr-ch07-idl-…}` (prints as E7.n; it now works in
both editions). Do not edit the chapter file `SB/src/ch07.tex`, the placeholders for 7.1 and
7.3–7.5, the opener, Chapters 1–6, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements during the sprint:
no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s72/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch7\.S2|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s72/src/ch07_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Δ<sub>mix</sub>*G* with its two logarithms, the subtraction of the two chemical potentials and the
mixing of a gas from separate containers are wide: set them as `align` lines and check the 320 px
reflow. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: the Gibbs energy of mixing two ideal gases. Assumptions first (ideal gases, the
  same *T* and *p* before and after, separate containers joined and the gases allowed to mix). The
  chemical potential of a gas in an ideal mixture is that of the pure gas at its partial pressure,
  because the molecules of an ideal gas do not interact and each gas behaves as if it filled the
  container alone (1.1); write *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*p*<sub>B</sub>/*p*°)
  in the text before the box, with that reason. In the box: *G* before and after from
  Σ*n*<sub>J</sub>*μ*<sub>J</sub> (Section 7.1), the *μ*° terms cancel, *p*<sub>B</sub>/*p* =
  *y*<sub>B</sub>, and Δ<sub>mix</sub>*G* = *nRT* Σ*y*<sub>J</sub> ln *y*<sub>J</sub>. Then
  Δ<sub>mix</sub>*S* = −(∂Δ<sub>mix</sub>*G*/∂*T*)<sub>*p*</sub>, Δ<sub>mix</sub>*H* =
  Δ<sub>mix</sub>*G* + *T*Δ<sub>mix</sub>*S* = 0 and Δ<sub>mix</sub>*V* = 0. Units at the end. The
  check against Section 4.2 (each gas expanding isothermally into the whole volume) follows in one
  sentence after the box;
- a **Common misconception**, worded as the wrong idea: "Many students take an ideal solution to be
  one whose molecules do not interact, like the molecules of an ideal gas." The reply is a number:
  benzene and toluene, the standard near-ideal pair, are liquids held together by attractions worth
  their enthalpies of vaporization (registry, kJ mol⁻¹), and without those attractions there would
  be no liquid. What "ideal" requires is that an A–B neighbor pair be on average as strongly attracted
  as A–A and B–B pairs, and the molecules similar in size and shape, so that exchanging one for the
  other costs neither enthalpy nor volume (Δ<sub>mix</sub>*H* = 0, Δ<sub>mix</sub>*V* = 0); the
  driving force is then the entropy alone. Contrast in one sentence with the ideal gas, where
  interactions are absent;
- a **Worked example**: oxygen dissolved in water in equilibrium with air at 25 °C, from Henry's
  law with the partial pressure of oxygen from the registry's air composition; the mole fraction,
  then the concentration in mg L⁻¹ (the unit used for natural waters), compared with the measured
  solubility. State the question by what changes (the water's temperature, or the altitude of a
  lake), `spec/voice_textbook.md` §6.9. Your turn: the same at a colder temperature (warm water
  holds less oxygen, which is why fish kills follow heat waves; a number, not a claim), or at the
  pressure of a mountain lake (`materials.us_standard_atmosphere`);
- an **In practice** box (`\begin{practice}{…}`): the least work needed to capture carbon dioxide.
  Removing a small amount of a component from a large mixture into a pure stream costs at least the
  difference of its chemical potentials, −*RT* ln *y*<sub>CO<sub>2</sub></sub> per mole (the
  reverse of mixing; −Δ*G* as the most work, Section 5.1, read backward), so capture from the
  atmosphere at its present CO₂ mole fraction costs several times more per mole than capture from a
  power plant's flue gas. Two numbers from the registry, one consequence: real plants need a
  multiple of this minimum, but no technology can go below it.

A Quick example may replace one of these if the section runs short of numbers (the total vapor
pressure over a benzene–toluene mixture of stated composition, from Raoult's law). No historical
image; Raoult and Henry may be named as the namesakes of the laws without history; any date or
biographical statement needs a checked registry source.

Figures (two; a third only if the word budget allows): (1) the partial vapor pressures of benzene
and toluene and the total vapor pressure above their solution against *x*<sub>C<sub>6</sub>H<sub>6</sub></sub>
at one temperature, computed from Raoult's law with the pure-liquid vapor pressures from the
registry, with measured points if the registry holds them; message: each partial pressure is a
straight line from zero to the pure liquid's vapor pressure, and their sum is straight too. (2) The
measured partial vapor pressures of both components of a nonideal binary (likely ethanol–water at
298.15 K, the chapter's mixture; check `registry_values.md`) across the whole composition range,
with the Raoult line near each pure liquid and the Henry line near infinite dilution drawn as thin
dashed lines; message: every component obeys Raoult's law when it is nearly pure and Henry's law
when it is dilute, and the curve between departs from both. Two components, two line styles; keep
the four reference lines lighter than the data and label them on the plot rather than in a legend.
(3) Optional: Δ<sub>mix</sub>*G*/*nRT* and −Δ<sub>mix</sub>*S*/*nR* against composition, one panel,
if the Math note reads better beside a curve. Each figure with caption (finding first, "measured"
for data, "computed" for lines), alt text and long description through `\val`, and CSV of the
plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: Δ<sub>mix</sub>*G* and Δ<sub>mix</sub>*S* for one mole of dry
air made from its pure components at 298.15 K (registry composition), and why the argon term
matters little (Math skill, if it helps: *x* ln *x* for small *x*); the entropy of mixing the same
gases by the expansion route of Section 4.2, as a check; the total vapor pressure over a
benzene–toluene solution of stated composition at a stated temperature; the mole fraction and
concentration of carbon dioxide in a soft drink under a stated bottling pressure (cited), and how much
of it the drink must lose to reach equilibrium with air once opened; nitrogen dissolved in a diver's
blood plasma, treated as water, at a stated depth against the surface (Henry's law; the pressure at
depth from *ρgh* in one clause, or given); the least work, per mole of oxygen, of an oxygen
concentrator that takes oxygen from air. Problems 1–3, for example: Henry's law for the solute
follows from Raoult's law for the solvent through the Gibbs–Duhem equation (Section 7.1), shown for
a dilute ideal solution; the composition at which Δ<sub>mix</sub>*G* of a binary is lowest, by
setting its derivative to zero, and the Gibbs energy released by the last part per million of an
impurity entering a pure crystal or liquid, compared with the first mole fraction of 0.5; the
temperature dependence of oxygen solubility in water, from Henry's law constants at two temperatures,
compared with measured values. Each with a full worked solution whose numbers come from the compute
script. Vary contexts (the atmosphere, physiology and diving, beverages, climate technology,
fisheries, the laboratory). Avoid vapor composition and diagrams (7.4), boiling and freezing points
and osmosis (7.3), and activity coefficients (7.5).
