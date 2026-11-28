# Section packet: 5.3 How Gibbs energy depends on temperature and pressure

Chapter 5 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited (Chapter 3 is merged; its chapter editor is
still polishing it) and Chapter 4 is being written; you work only in your sandbox `sandboxes/s53/`
(called SB below), a copy of `book/` prepared by the orchestrator. Sections 5.1, 5.2 and 5.4 are
written at the same time in `sandboxes/s51/`, `s52/` and `s54/`; the orchestrator merges all four
into `book/` afterward. In SB, Chapters 1–3 are real; Chapter 4 may still be heading-only
placeholders.

## 1. Assignment

- **Section:** 5.3 *How Gibbs energy depends on temperature and pressure*, Chapter 5 *Gibbs energy
  and the fundamental relations*, the third of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 700 words on (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and what it means, 800 on the
  Gibbs–Helmholtz equation (with the Math note) and its use for Δ<sub>r</sub>*G*° at other
  temperatures, 900 on the ideal gas, *G*<sub>m</sub> = *G*<sub>m</sub>° + *RT* ln(*p*/*p*°), and
  the meaning of *G*<sub>m</sub>°, 800 on liquids and solids, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 5.3 | How Gibbs energy depends on temperature and pressure | 4 | (∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz equation; *G* of an ideal gas, *G*° + *RT* ln(*p*/*p*°); liquids and solids | Derivative of a quotient |

  The outline writes *G*° + *RT* ln(*p*/*p*°); write the molar form *G*<sub>m</sub> =
  *G*<sub>m</sub>° + *RT* ln(*p*/*p*°), or *nRT* for *n* moles, so the units match.
- **Chapter idea** (the opener stub `SB/src/ch05_opener.tex`, written by the orchestrator; do not
  edit it): "One function, the Gibbs energy, tells whether a reaction can run at constant
  temperature and pressure and how much useful work it can deliver, from a fuel cell to a
  muscle." Section 5.1 gives the verdict at one temperature and pressure; this section tells how
  the verdict moves when the two conditions change, which is what a chemist adjusting a reactor or
  a geologist reading a rock needs.

## 2. Neighbors

**Who owns what in Chapter 5.** All four sections are written at the same time. In SB, Sections
5.1, 5.2 and 5.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch05-gibbs}`, `Section~\ref{sec-ch05-maxwell}` and
`Section~\ref{sec-ch05-fugacity}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| *A* and *G* defined; spontaneity criteria; maximum work; Δ*G* = Δ*H* − *T*Δ*S* with the crossover temperature estimated for constant Δ*H* and Δ*S*; Δ<sub>f</sub>*G*° and Δ<sub>r</sub>*G*° at 298.15 K | 5.1 |
| d*U*, d*H*, d*A*, d*G* in natural variables, including **d*G* = *V* d*p* − *S* d*T***; Maxwell relations; *π*<sub>*T*</sub>; Joule–Thomson | 5.2 |
| **(∂*G*/∂*T*)<sub>*p*</sub> = −*S* and (∂*G*/∂*p*)<sub>*T*</sub> = *V*, their meaning and their sizes; the Gibbs–Helmholtz equation, for *G* and for Δ<sub>r</sub>*G*°; Δ<sub>r</sub>*G*° at another temperature, with Kirchhoff's law where Δ<sub>r</sub>*C*<sub>*p*</sub>° matters; *G*<sub>m</sub> of an ideal gas against pressure and the meaning of *G*<sub>m</sub>°; *G*<sub>m</sub> of liquids and solids under pressure** | **5.3** |
| Chemical potential *μ*<sub>B</sub> = *G*<sub>m</sub> of a pure substance; fugacity, the real-gas form of your ideal-gas *G*<sub>m</sub> | 5.4 |

So in this section: start from d*G* = *V* d*p* − *S* d*T* for a closed system of fixed composition,
stated once as the result of Section 5.2 (cite the section, display it unnumbered), and read off
your two slopes, which you number (suggested `eq-ch05-gtp-dgdt`, `eq-ch05-gtp-dgdp`). Number the
Gibbs–Helmholtz equation (`eq-ch05-gtp-gh`) and the ideal-gas result (`eq-ch05-gtp-ideal`),
because Section 5.4 builds its chemical potential and its fugacity on the ideal-gas result and
will cite it by section number until the merge; say plainly that the result holds for an ideal
gas and that Section 5.4 treats real gases. Take *G* = *H* − *TS* and Δ*G* = Δ*H* − *T*Δ*S* from
Section 5.1 by citing it.

**Overlap to avoid.** The Gibbs–Helmholtz equation with Δ<sub>r</sub>*H*° constant gives exactly
Section 5.1's estimate Δ<sub>r</sub>*G*°(*T*) ≈ Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*° (constant
Δ*H* implies constant Δ*S*); say so in one sentence, as a check, and show where the equation does
more: when Δ<sub>r</sub>*H*° changes with temperature through Kirchhoff's law (Section 3.3), or
when Δ*G* and Δ*H* are known but Δ*S* is not. Chapter 6 (Section 6.2, "When two phases coexist")
owns the slopes −*S*<sub>m</sub> and *V*<sub>m</sub> **used to compare phases**: no plot of
*G*<sub>m</sub> against *T* for solid, liquid and gas, and no explanation of melting or boiling
from crossing lines. One substance in one phase, or a comparison of how much a gas and a liquid
respond, is yours. The 1/*T* form of Gibbs–Helmholtz may be stated in one sentence; ln *K* against
1/*T* (van 't Hoff) is Section 8.2's.

- **5.1 Helmholtz and Gibbs energies** (`sec-ch05-gibbs`, parallel), outline row: "Criteria for
  spontaneity at constant *T*, *V* and at constant *T*, *p*; maximum work and maximum
  non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; standard Gibbs energies of formation", Math note
  "Legendre transform in words (changing the natural variables)".
- **5.2 The fundamental equations and Maxwell relations** (`sec-ch05-maxwell`, parallel), outline
  row: "d*U*, d*H*, d*A*, d*G* in their natural variables; Maxwell relations; the thermodynamic
  equation of state; internal pressure of a van der Waals gas", Math note "Equality of mixed
  second derivatives". It `\term`s natural variables; you use the phrase without `\term`.
- **5.4 Chemical potential and fugacity** (`sec-ch05-fugacity`, parallel), outline row: "Chemical
  potential of a pure substance; fugacity and fugacity coefficient of a real gas, linked to the
  virial coefficients of Section 1.3", Math note "Integrating *Z* − 1 over ln *p*".

**Chapter 4** (being written now; cite only by section label): 4.1 (`sec-ch04-spontaneous`)
Δ*S*<sub>tot</sub> ≥ 0; 4.2 (`sec-ch04-entropy`) entropy changes on heating and expansion; 4.3
(`sec-ch04-carnot`); **4.4 (`sec-ch04-thirdlaw`) the third law, *S*<sub>m</sub>° at 298.15 K, and
the fact that *S* is positive, which fixes the sign of your temperature slope**, and
Δ<sub>r</sub>*S*° = Σ*ν*<sub>B</sub>*S*<sub>m</sub>°(B).

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are;
  in a mixture, each gas contributes a partial pressure in proportion to its mole fraction."
  (`eq-ch01-ide-law`; *V*<sub>m</sub> = *RT*/*p*, `eq-ch01-ide-vm`.)
- 2.5 (`sec-ch02-dependence`): "In a real substance $U$ and $H$ depend on volume and pressure as
  well as on temperature, and a throttled real gas changes its temperature because its enthalpy
  depends on pressure." Its isothermal compressibility *κ*<sub>*T*</sub> (`eq-ch02-dep-kappa`,
  `tab-ch02-dep-liquids`) tells how far "the volume of a liquid is constant" holds.
- 3.1 (`sec-ch03-transitions`): standard states, *p*° = 1 bar, "a substance has a standard state
  at every temperature", the standard state of a gas as the hypothetical ideal gas at *p*°.
- 3.3 (`sec-ch03-calorimetry`): "A calorimeter turns a temperature rise into a reaction energy,
  $\Delta U$ at constant volume and $\Delta H$ at constant pressure, and Kirchhoff's law carries
  $\Delta_\mathrm{r}H^\circ$ to other temperatures through the reaction heat capacity."
  Equation labels as they stand now (the chapter editor may still rename them; check before you
  cite, otherwise cite the section): `eq-ch03-cal-kirchhoff`, `eq-ch03-cal-drcp`,
  `tab-ch03-cal-coeffs`. Its *T*<sub>1</sub>, *T*<sub>2</sub> are the model for your two
  temperatures.

**After this section (forward links).** Section 5.4 uses your ideal-gas *G*<sub>m</sub>; Chapter 6
compares the slopes of phases; Chapter 7 uses *G*<sub>m</sub>(*p*) for mixing; Chapter 8 turns
*RT* ln(*p*/*p*°) into *RT* ln *Q*. At most one forward pointer outside Chapter 5
(`spec/voice_textbook.md` §6.4): spend it on Chapter 6 or Chapter 8, not both. Pointers to
Sections 5.1, 5.2 and 5.4 are fine, one or two.

## 3. Prerequisites the reader brings

General chemistry: Δ*G* = Δ*H* − *T*Δ*S* and the habit of treating Δ*H* and Δ*S* as fixed numbers.
Chapter 1: the ideal gas law. Chapter 2: partial derivatives and the total differential (2.5's Math
notes), *α* and *κ*<sub>*T*</sub>, the reversible isothermal work of an ideal gas
(`eq-ch02-wrev-p`, the same integral of d*p*/*p* you need). Chapter 3: standard states and
Kirchhoff's law. Section 4.4: *S*<sub>m</sub>° > 0. Sections 5.1 and 5.2: *G* = *H* − *TS*, d*G* =
*V* d*p* − *S* d*T*.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *G*, *H*, *S*, *V*; *G*<sub>m</sub>,
*S*<sub>m</sub>, *V*<sub>m</sub> (molar subscript m; `G_\mathrm{m}`, `\Vm`); the standard-state
mark ° only for standard states, *G*<sub>m</sub>° (`G_\mathrm{m}^\circ`), *p*° (`p^\circ`),
*S*<sub>m</sub>°; Δ<sub>r</sub>*G*°, Δ<sub>r</sub>*H*°, Δ<sub>r</sub>*S*°,
Δ<sub>r</sub>*C*<sub>*p*</sub>° as Chapter 3 writes them; *T*<sub>1</sub>, *T*<sub>2</sub> for two
temperatures (Section 3.3's form) and *p*<sub>i</sub>, *p*<sub>f</sub> for initial and final
pressures; *α*, *κ*<sub>*T*</sub>; *R*. Write a temperature as an argument where it matters,
Δ<sub>r</sub>*G*°(*T*), as Section 3.1 writes Δ*H*°(298.15 K).

**Not in notation.md; propose in your note if you use them:** nothing new should be needed. If you
want a symbol for "pressure at which two forms of carbon have equal *G*<sub>m</sub>", write it in
words with `\val`.

**Collisions:** the ° is never a "reference" or "initial" mark: *G*<sub>m</sub>° means the
standard state at *p*° and the temperature of interest, and changes with temperature (say so). The
argument of the logarithm is the pure number *p*/*p*°, never ln *p*; say once why the ratio is
needed. Subscript f is "final", Δ<sub>f</sub> "formation", and Section 5.4 uses *f* for fugacity:
in the ideal-gas equation write *p*<sub>i</sub>, *p*<sub>f</sub> only where the meaning is clear,
or use *p*<sub>1</sub>, *p*<sub>2</sub>. Never a bare *μ* (Section 5.4's *μ*<sub>B</sub> and
2.5's *μ*<sub>JT</sub>). *A* is the Helmholtz energy only. *γ* is Chapter 2 only.

**Terms** (`\term` once each): Gibbs–Helmholtz equation, standard molar Gibbs energy (if you name
*G*<sub>m</sub>°). Do not `\term` Gibbs energy (5.1), natural variables (5.2), standard state (3.1),
Kirchhoff's law (3.3), isothermal compressibility (2.5), chemical potential (5.4).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 5 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch05/registry_values.md`, and the
registry agent's numbers check is `work/ch05/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: *S*<sub>m</sub>° at 298.15 K of a gas,
a liquid and a solid (in the registry from Chapter 4: water liquid and gas, copper, and others);
the density of liquid water (`liquid_density_isotherm_298K`, from which *V*<sub>m</sub> and
*κ*<sub>*T*</sub> follow) and of a solid (copper or iron, molar mass and density, CRC); for the
diamond calculation, Δ<sub>f</sub>*G*° (or Δ<sub>f</sub>*H*° and *S*<sub>m</sub>°) of diamond and
the densities of diamond and graphite at 298.15 K; for Δ<sub>r</sub>*G*° at a high temperature,
Δ<sub>f</sub>*H*°, *S*<sub>m</sub>° and heat-capacity data (`cp_shomate` entries, or
`tab-ch03-cal-coeffs`'s registry source) for the species of one reaction, for example the
decomposition of calcium carbonate or the synthesis of ammonia. If you state the industrial
conditions of diamond synthesis, they need a source in the registry (`materials`), or leave them
out. *R* comes from `gas_constant()` in `SB/compute/registry.py`. A needed value that is missing is
added by you to `SB/registry/data.json` with its exact source and reported in your note; never
typed.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s53-…}` from `compute/ch05/ch05_03.py`. Write 298.15 K where the exact standard temperature
is meant; a converted temperature keeps the decimals of its input (`spec/formatting.md` §7).
Values Section 5.1 also uses (Δ<sub>f</sub>*G*°, Δ<sub>r</sub>*H*°) are recomputed in your own
script from the registry, never read from 5.1's `\val` keys.

## 6. Math to explain at first use

1. **Derivative of a quotient** (the outline's Math note), at the Gibbs–Helmholtz equation: the
   derivative of *G*/*T* with respect to *T* is (1/*T*)(∂*G*/∂*T*) − *G*/*T*<sup>2</sup>, from the
   product rule with 1/*T* and d(1/*T*)/d*T* = −1/*T*<sup>2</sup> (the power rule of Section 2.3's
   Math note); or the quotient rule stated once for generic functions of *x*. One to three
   sentences.
2. **∫d*p*/*p* = ln(*p*<sub>f</sub>/*p*<sub>i</sub>)**, at the ideal gas: the integral of 1/*x* is
   ln *x*, and the difference of two logarithms is the logarithm of the ratio (Section 2.2
   explained both). It is due again at its first use in Chapter 5; Sections 5.1 and 5.4 may also
   give it, because all are written in parallel, so give it in one or two sentences and mention it
   in your note so the chapter reader can remove a duplicate.
3. If you integrate the Gibbs–Helmholtz equation with a temperature-dependent
   Δ<sub>r</sub>*H*°, the integrals are of powers of *T* (Section 2.3's power rule); one sentence,
   citing it.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch03_03.tex` (Kirchhoff's law: carrying a reaction quantity to another temperature, a
Worked example with Your turn, `align` for two-line equations), `book/src/ch02_02.tex` (integrating
d*p*/*p* with its Math notes), `book/src/ch02_05.tex` (the latest edited wave-1 section, partial
derivatives in display), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch03/ch03_03.py` (heat-capacity coefficients from the registry). For a data plot with
CSV and a long description: `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 2–3.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch05_03.tex` | replace the placeholder; starts `\section{How Gibbs energy depends on temperature and pressure}\label{sec-ch05-gtp}` (numbers as 5.3) |
| `SB/src/ch05_03_exercises.tex` | starts `\exgroup{sec-ch05-gtp}`, then exercises and problems |
| `SB/src/ch05_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch05/ch05_03.py` | every number; writes `SB/compute/out/ch05_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch05_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch05/05-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `gtp-`: `eq-ch05-gtp-…`, `fig-ch05-gtp-…`,
`tab-ch05-gtp-…`, `ex-ch05-gtp-…`, `der-ch05-gtp-…`, `exr-ch05-gtp-…`. `\val` keys start with
`s53-`. Do not edit the chapter file `SB/src/ch05.tex`, the placeholders for 5.1, 5.2 and 5.4, the
opener, Chapters 1–4, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s53/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch5\.S3|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s53/src/ch05_03.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Gibbs–Helmholtz equation and its integrated form are wide: set them as `align` lines and check
the 320 px reflow. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: the Gibbs–Helmholtz equation, (∂(*G*/*T*)/∂*T*)<sub>*p*</sub> =
  −*H*/*T*<sup>2</sup>, from (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and *G* = *H* − *TS* with the
  quotient Math note; then the same for a change, (∂(Δ*G*/*T*)/∂*T*)<sub>*p*</sub> =
  −Δ*H*/*T*<sup>2</sup>, because each species obeys it at the same *T* and *p*. Assumptions first
  (fixed composition, constant pressure); units checked at the end (J K<sup>−2</sup> on both
  sides, per mole where molar). The integrated form with Δ*H* constant, and the remark that it
  reproduces Section 5.1's estimate, follow in the text;
- a **Worked example** that strings steps together: Δ<sub>r</sub>*G*° of one reaction at a
  reactor or kiln temperature from its value at 298.15 K, first with Δ<sub>r</sub>*H*° constant,
  then with Δ<sub>r</sub>*H*°(*T*) from Kirchhoff's law (Section 3.3, constant
  Δ<sub>r</sub>*C*<sub>*p*</sub>° is enough), and how much the correction matters; state the
  process by the quantities that change (`spec/voice_textbook.md` §6.9). Section 5.1 is steered
  to the calcium carbonate decomposition for its own Worked example, so choose another reaction
  here (the ammonia synthesis at a converter temperature, or a combustion), and keep calcium
  carbonate for the problem that extends 5.1's estimate. Your turn on a second temperature or
  reaction. No *K*;
- a **Quick example**: Δ*G*<sub>m</sub> for compressing a gas isothermally from 1 bar to the
  pressure of a scuba tank or gas cylinder (registry or a chosen condition through `\val`), with
  the ideal-gas result, against the same pressure rise applied to liquid water,
  *V*<sub>m</sub>Δ*p*; the ratio is the point of the liquids-and-solids subsection;
- a **Common misconception**, worded as the wrong idea: "Many students expect the Gibbs energy of
  a substance to rise with temperature, as its internal energy and enthalpy do." The reply is a
  number: (∂*G*<sub>m</sub>/∂*T*)<sub>*p*</sub> = −*S*<sub>m</sub>, and *S*<sub>m</sub> > 0 by the
  third law (Section 4.4), so *G*<sub>m</sub> of water vapor falls by about
  *S*<sub>m</sub>° joules per mole for every kelvin near 298.15 K, while *H*<sub>m</sub> rises by
  *C*<sub>*p*,m</sub>. Keep it to one substance in one phase (comparing phases is Section 6.2's).

An **In practice** box is optional and must replace a box above, not add a fifth. The natural
candidate is diamond: at 298.15 K, *G*<sub>m</sub> of diamond exceeds that of graphite by
Δ<sub>f</sub>*G*°(diamond), and because diamond's molar volume is smaller, pressure lowers its
*G*<sub>m</sub> relative to graphite's; the pressure at which they become equal follows from
Δ*V*<sub>m</sub>Δ*p* (solids taken as incompressible, an assumption the text tests with
*κ*<sub>*T*</sub> in a clause). Industrial synthesis runs hotter and at higher pressure because of
rates, not thermodynamics (one sentence, and only with a registry source for the conditions). No
phase diagram and no Clapeyron equation (Chapter 6); at most the one forward pointer to Chapter 6.
If you prefer, make diamond a problem instead. No historical image (5.1 holds the chapter's one
candidate).

Figures (one): the change of *G*<sub>m</sub> with pressure at 298.15 K, from 1 bar to a few
hundred bar, for an ideal gas (*RT* ln(*p*/*p*°)) and for liquid water (*V*<sub>m</sub>(*p* −
*p*°)), both relative to their values at *p*°, on the same axes; one message: pressure changes the
Gibbs energy of a gas by kilojoules per mole and that of a liquid by joules per mole. Label the two
curves directly; say in the caption that both are computed (ideal gas; water with its measured
molar volume taken as constant). If the liquid's line is indistinguishable from zero at that scale,
that is the point, but the long description and the CSV must give its values. Each figure with
caption (finding first), alt text and long description through `\val`, and CSV for data plots.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: Δ*G* when the oxygen a diver breathes is compressed to
the pressure at a given depth; Δ*G*<sub>m</sub> of liquid water at the bottom of an ocean trench
(with and without the *κ*<sub>*T*</sub> correction, to show it is small); the change in
*G*<sub>m</sub> of copper raised by a thousand bar against that of nitrogen; by how much
*G*<sub>m</sub> of a gas falls when it is warmed by 10 K at constant pressure, from
*S*<sub>m</sub>°; Δ<sub>r</sub>*G*° at 500 K from its value at 298.15 K with constant
Δ<sub>r</sub>*H*°, and the check against Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°; Δ<sub>r</sub>*H*°
from two values of Δ<sub>r</sub>*G*° at neighboring temperatures (the slope of Δ*G*/*T*, without
*K*). Problems 1–3, for example: the diamond–graphite pressure at 298.15 K (if not in a box) and
how far the incompressible-solid assumption moves it; Δ<sub>r</sub>*G*° of the decomposition of
calcium carbonate at kiln temperatures with Kirchhoff's law, and the temperature at which it
changes sign compared with Section 5.1's constant-Δ*H* estimate. Leave the difference between a
real and an ideal gas (∫*V*<sub>m</sub> d*p* with *Z* ≠ 1) to Section 5.4: it is the fugacity
coefficient. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(industry, the ocean, geology, diving, materials). Avoid *K* and van 't Hoff (Chapter 8), phase
comparisons and Clapeyron (Chapter 6), and the chemical potential (5.4).
