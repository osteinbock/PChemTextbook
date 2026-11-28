# Section packet: 5.2 The fundamental equations and Maxwell relations

Chapter 5 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited (Chapter 3 is merged; its chapter editor is
still polishing it) and Chapter 4 is being written; you work only in your sandbox `sandboxes/s52/`
(called SB below), a copy of `book/` prepared by the orchestrator. Sections 5.1, 5.3 and 5.4 are
written at the same time in `sandboxes/s51/`, `s53/` and `s54/`; the orchestrator merges all four
into `book/` afterward. In SB, Chapters 1–3 are real; Chapter 4 may still be heading-only
placeholders.

## 1. Assignment

- **Section:** 5.2 *The fundamental equations and Maxwell relations*, Chapter 5 *Gibbs energy and
  the fundamental relations*, the second of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 800 words on d*U* = *T* d*S* − *p* d*V* and why it holds for any change of a closed
  system, with the natural variables; 400 on d*H*, d*A* and d*G*; 600 on the Maxwell relations
  (with the Math note); 700 on the thermodynamic equation of state and the internal pressure of a
  van der Waals gas and of a liquid; 700 on completing the Joule–Thomson argument of Section 2.5,
  boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 5.2 | The fundamental equations and Maxwell relations | 4 | d*U*, d*H*, d*A*, d*G* in their natural variables; Maxwell relations; the thermodynamic equation of state; internal pressure of a van der Waals gas | Equality of mixed second derivatives |

  The outline's decisions list adds (decision 3, accepted): "Section 2.5 treats [Joule–Thomson]
  with partial derivatives before the Maxwell relations exist; Section 5.2 then completes the
  argument." That completion is part of your scope.
- **Chapter idea** (the opener stub `SB/src/ch05_opener.tex`, written by the orchestrator; do not
  edit it): "One function, the Gibbs energy, tells whether a reaction can run at constant
  temperature and pressure and how much useful work it can deliver, from a fuel cell to a
  muscle." This section is the "fundamental relations" of the chapter title. Its payoff for the
  reader: quantities nobody can measure directly, such as how the entropy or the internal energy
  of a gas changes with its volume, follow from pressure, volume and temperature measurements.
  Section 2.5 measured *π*<sub>*T*</sub> and *μ*<sub>JT</sub> as responses; you explain them.

## 2. Neighbors

**Who owns what in Chapter 5.** All four sections are written at the same time. In SB, Sections
5.1, 5.3 and 5.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch05-gibbs}`, `Section~\ref{sec-ch05-gtp}` and
`Section~\ref{sec-ch05-fugacity}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| *A* = *U* − *TS*, *G* = *H* − *TS*; spontaneity criteria; maximum work and non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; Δ<sub>f</sub>*G*°; the Legendre transform in words | 5.1 |
| **d*U* = *T* d*S* − *p* d*V* and its partners d*H*, d*A*, d*G* for a closed system of fixed composition with expansion work only; natural variables (`\term`); the four Maxwell relations; the thermodynamic equation of state *π*<sub>*T*</sub> = *T*(∂*p*/∂*T*)<sub>*V*</sub> − *p* and its partner for (∂*H*/∂*p*)<sub>*T*</sub>; *π*<sub>*T*</sub> = *a*/*V*<sub>m</sub><sup>2</sup> for a van der Waals gas; *π*<sub>*T*</sub> of a liquid from *α* and *κ*<sub>*T*</sub>; *μ*<sub>JT</sub> from *p*–*V*–*T* data, its van der Waals estimate and the inversion temperature** | **5.2** |
| (∂*G*/∂*T*)<sub>*p*</sub> = −*S* and (∂*G*/∂*p*)<sub>*T*</sub> = *V* as results to use; Gibbs–Helmholtz; *G*<sub>m</sub> of an ideal gas and of liquids and solids | 5.3 |
| Chemical potential of a pure substance (the open-system term *μ* d*n*); fugacity | 5.4 |

So in this section: take *A* = *U* − *TS* and *G* = *H* − *TS* from Section 5.1 by citing the
section (write them inline, unnumbered). Write d*G* = *V* d*p* − *S* d*T* as a numbered equation
with a clear label (suggested `eq-ch05-max-dg`; and `eq-ch05-max-du`, `eq-ch05-max-dh`,
`eq-ch05-max-da` for the others, `eq-ch05-max-eos` for the thermodynamic equation of state),
because Section 5.3 starts from it and will cite it only by section number until the merge. You
may read off from d*G* that its coefficients are (∂*G*/∂*p*)<sub>*T*</sub> and
(∂*G*/∂*T*)<sub>*p*</sub>, in one sentence, as part of explaining natural variables; what those
slopes mean, the Gibbs–Helmholtz equation and *G* of a gas against pressure are 5.3's. Keep the
composition fixed: no *μ* d*n* term (5.4 adds it for a pure substance, Chapter 7 for mixtures),
and no spontaneity criteria (5.1).

- **5.1 Helmholtz and Gibbs energies** (`sec-ch05-gibbs`, parallel), outline row: "Criteria for
  spontaneity at constant *T*, *V* and at constant *T*, *p*; maximum work and maximum
  non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; standard Gibbs energies of formation", Math note
  "Legendre transform in words (changing the natural variables)". It uses the phrase "natural
  variables" in words and leaves the `\term` and the definition to you.
- **5.3 How Gibbs energy depends on temperature and pressure** (`sec-ch05-gtp`, parallel), outline
  row: "(∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz
  equation; *G* of an ideal gas, *G*° + *RT* ln(*p*/*p*°); liquids and solids", Math note
  "Derivative of a quotient".
- **5.4 Chemical potential and fugacity** (`sec-ch05-fugacity`, parallel), outline row: "Chemical
  potential of a pure substance; fugacity and fugacity coefficient of a real gas, linked to the
  virial coefficients of Section 1.3", Math note "Integrating *Z* − 1 over ln *p*". It too uses
  the virial coefficients of Section 1.3; your low-pressure *μ*<sub>JT</sub> uses *B*, its ln *φ*
  uses *B*, and neither section depends on the other.

**Chapter 4** (being written now; cite only by section label): 4.1
(`sec-ch04-spontaneous`) Δ*S*<sub>tot</sub> ≥ 0; **4.2 (`sec-ch04-entropy`) d*S* =
đ*q*<sub>rev</sub>/*T*, the first half of your fundamental equation**, and Δ*S* = *nR*
ln(*V*<sub>f</sub>/*V*<sub>i</sub>) for an ideal gas, which your (∂*S*/∂*V*)<sub>*T*</sub> = *nR*/*V*
reproduces (one sentence); 4.3 (`sec-ch04-carnot`) the Clausius inequality, which you need only to
say that *T* d*S* equals đ*q* on a reversible path alone; 4.4 (`sec-ch04-thirdlaw`) absolute
entropies.

**Chapters 1–2** (real in SB; cite with `\ref`), what you complete:

- 2.5 How internal energy and enthalpy depend on conditions (`sec-ch02-dependence`), Key idea: "In
  a real substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a
  throttled real gas changes its temperature because its enthalpy depends on pressure." It
  `\term`s internal pressure *π*<sub>*T*</sub> = (∂*U*/∂*V*)<sub>*T*</sub> (`eq-ch02-dep-du`),
  total differential, exact and inexact differential, expansion coefficient *α*
  (`eq-ch02-dep-alpha`), isothermal compressibility *κ*<sub>*T*</sub> (`eq-ch02-dep-kappa`),
  cyclic rule ((∂*p*/∂*T*)<sub>*V*</sub> = *α*/*κ*<sub>*T*</sub>, `eq-ch02-dep-dpdt`;
  `tab-ch02-dep-liquids` with water and benzene), *C*<sub>*p*</sub> − *C*<sub>*V*</sub> =
  *αV*(*p* + *π*<sub>*T*</sub>) (`eq-ch02-dep-cpcv`), d*H* in *T* and *p* (`eq-ch02-dep-dh`),
  throttling, Joule–Thomson coefficient (`eq-ch02-dep-mujt`), (∂*H*/∂*p*)<sub>*T*</sub> =
  −*C*<sub>*p*</sub>*μ*<sub>JT</sub> (`eq-ch02-dep-dhdp`), inversion temperature
  (`tab-ch02-dep-jt`). Its Math notes already explain partial derivatives, the total differential,
  exact differentials, the cyclic rule, the chain rule along a path and the inverse rule: cite
  them, do not repeat them. It said that *π*<sub>*T*</sub> > 0 where attractions win and left
  *μ*<sub>JT</sub> as a measured number; you derive both from an equation of state.
- 1.3 Real gases and the compression factor (`sec-ch01-real`): *Z* (`eq-ch01-rea-z`), the virial
  expansions (`eq-ch01-rea-virial`, `eq-ch01-rea-virialp`), *B*′ = *B*/*RT*
  (`eq-ch01-rea-bprime`), `tab-ch01-rea-b`, the Boyle temperature *T*<sub>B</sub>.
- 1.4 The van der Waals equation and the critical point (`sec-ch01-vdw`): the molar form
  (`eq-ch01-vdw`), *B* = *b* − *a*/*RT* (`eq-ch01-vdw-B`), *T*<sub>B</sub> = *a*/(*Rb*) in the
  text, `tab-ch01-vdw-critical`. The low-pressure van der Waals inversion temperature 2*a*/(*Rb*)
  is twice that Boyle temperature, a neat link worth one sentence.

**After this section (forward links).** Section 5.3 uses d*G*; Chapter 6 uses (∂*S*/∂*p*) and the
slopes of *G* for phase boundaries; Chapter 23 computes *U* and *S* from molecular properties. At
most one forward pointer outside Chapter 5 (`spec/voice_textbook.md` §6.4), and none is needed.
Pointers to Sections 5.1, 5.3 and 5.4 are fine, one or two.

## 3. Prerequisites the reader brings

Section 2.5 in full (above), which most readers will have half forgotten: a brief reminder of
*π*<sub>*T*</sub> and *μ*<sub>JT</sub> in words is fine, re-teaching is not. Section 2.2: reversible
expansion work đ*w*<sub>rev</sub> = −*p* d*V* (`eq-ch02-work` with *p*<sub>ex</sub> = *p*). Section
2.1: the state-function Math note (a change between two states is the same along any path), which
is why d*U* = *T* d*S* − *p* d*V*, derived on a reversible path, holds for any infinitesimal change
between the same two states. Section 4.2: d*S* = đ*q*<sub>rev</sub>/*T*. Section 5.1: *A* and *G*.
The van der Waals constants and *B* = *b* − *a*/*RT* (1.4).

## 4. Notation (`spec/notation.md`)

**Listed:** *U*, *H*, *S*, *A*, *G* (§3); *p*, *V*, *T*, *n*, *R*, *V*<sub>m</sub> (the macro
`\Vm`, as Chapter 1 writes it); *q*, *w*, đ*q*, đ*w* (`$\dbar q$`), *q*<sub>rev</sub>,
*w*<sub>rev</sub>; *C*<sub>*p*</sub>, *C*<sub>*V*</sub>, *C*<sub>*p*,m</sub>; *α*,
*κ*<sub>*T*</sub> (`\kappa_T`); *μ*<sub>JT</sub> (`\mu_\mathrm{JT}`); *a*, *b* (van der Waals);
*B*, *B*′ (virial); *T*<sub>B</sub> (Boyle temperature); partial derivatives with the held variable
as subscript, `\left(\frac{\partial U}{\partial V}\right)_T`, as Section 2.5 sets them.

**Used by Section 2.5 but missing from notation.md; use the same form and propose it in your
note:** *π*<sub>*T*</sub> (`\pi_T`), the internal pressure. No symbol for the inversion
temperature exists; write it in words with `\val`, as 2.5 does, or propose one (never
*T*<sub>i</sub>, which is "initial").

**Collisions:** *μ*<sub>JT</sub> always carries its subscript, because Section 5.4 introduces the
chemical potential *μ*<sub>B</sub> in the same chapter; never write a bare *μ*. *π* in
*π*<sub>*T*</sub> is not the number π (which this section does not need) and not the osmotic
pressure *Π* of Chapter 7. *A* is the Helmholtz energy only (no area, no species
A). *γ* is Chapter 2 only. *T*<sub>c</sub> is the critical temperature. Subscripts i and f are
initial and final. The generic letters of a Math note are *x*, *y*, *z* and *f* as Section 2.5 uses
them; prefer *x*, *y* and a function name other than *f* if you can, because Section 5.4 uses *f*
for fugacity in the same chapter.

**Terms** (`\term` once each): fundamental equation (the name for d*U* = *T* d*S* − *p* d*V*; the
same name for the other three if you like), natural variables, Maxwell relations, thermodynamic
equation of state. Do not `\term` internal pressure, Joule–Thomson coefficient, inversion
temperature, exact differential, cyclic rule (2.5), Helmholtz or Gibbs energy (5.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 5 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch05/registry_values.md`, and the
registry agent's numbers check is `work/ch05/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: the critical constants from which
Section 1.4 computes *a* and *b* (*T*<sub>c</sub>, *p*<sub>c</sub> are in the registry; compute
*a* = 27*R*<sup>2</sup>*T*<sub>c</sub><sup>2</sup>/(64*p*<sub>c</sub>) and *b* =
*RT*<sub>c</sub>/(8*p*<sub>c</sub>) in your own script as `book/compute/ch01/ch01_04.py` does,
never from Chapter 1's `\val` keys); *μ*<sub>JT</sub> of nitrogen at 1 bar against temperature
(`species.N2.jt_isobar_1bar` exists but covers only 560–660 K, around the inversion; a wider range
for a figure needs more NIST points, added with source), and at 298 K and 1 bar
(`jt_coefficient_298K_1bar`); *C*<sub>*p*,m</sub> of nitrogen (`cp_298K_1bar`, `cp_shomate`); the
densities of water and benzene against temperature and pressure (`liquid_density_isobar_1bar`,
`liquid_density_isotherm_298K`), from which Section 2.5 computed *α* and *κ*<sub>*T*</sub>; the
NIST equation-of-state entries (`eos`) if you compute (∂*p*/∂*T*)<sub>*V*</sub> of a real gas.
Several entries carry notes (for example `eos_R_note`: reduce NIST data with the *R* of that
entry, not CODATA's); read them. *R* comes from `gas_constant()` in `SB/compute/registry.py`. A
needed value that is missing is added by you to `SB/registry/data.json` with its exact source (NIST
Chemistry WebBook fluid tables with the URL and conditions, CRC table) and reported in your note;
never typed.

**History.** Maxwell's name is the name of the relations; a date or a statement about where he
published them needs a checked source in the registry's `history` section, or leave it out. No
historical image in this section (5.1 holds the chapter's one candidate).

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s52-…}` from `compute/ch05/ch05_02.py`. A converted temperature keeps the decimals of its
input (`spec/formatting.md` §7); write 298.15 K only for the exact standard temperature.

## 6. Math to explain at first use

1. **Equality of mixed second derivatives** (the outline's Math note): for a function of two
   variables, differentiating first by *x* and then by *y* gives the same result as the reverse
   order, and a two-line example shows it (Section 2.5 used *f* = *x*<sup>2</sup>*y*; choose
   another, so the note is not a repeat). Then the consequence that matters here: if d*z* =
   *M* d*x* + *N* d*y* is exact, (∂*M*/∂*y*)<sub>*x*</sub> = (∂*N*/∂*x*)<sub>*y*</sub>, which is
   both the test for exactness that Section 2.5's Math note stated in words and the source of
   every Maxwell relation. Place it at the first Maxwell relation.
2. **Reading coefficients off a total differential**: when d*U* = *T* d*S* − *p* d*V* is compared
   with the total differential of *U*(*S*, *V*) (Section 2.5's Math note), *T* =
   (∂*U*/∂*S*)<sub>*V*</sub> and −*p* = (∂*U*/∂*V*)<sub>*S*</sub>. One sentence in the text,
   citing 2.5, not a new note.
3. If you integrate *π*<sub>*T*</sub> = *a*/*V*<sub>m</sub><sup>2</sup> over volume (Δ*U* of a van
   der Waals gas expanding at constant *T*), the power rule ∫*x*<sup>−2</sup> d*x* = −1/*x* was
   Section 2.3's Math note; one sentence citing it, and mention it in your note so the chapter
   reader can remove a duplicate if Section 5.3 or 5.4 gives a similar one.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_05.tex` (the section you complete, and the model for partial derivatives in
displayed equations, `align` for long lines so they reflow at 320 px, Math notes inside the flow,
the throttling Derivation), `book/src/ch01_04.tex` (van der Waals algebra, *B* from the equation of
state), their `_exercises.tex` and `_solutions.tex`, and `book/compute/ch02/ch02_05.py` (*α* and
*κ*<sub>*T*</sub> from density data, *μ*<sub>JT</sub> from the registry). For a data plot with CSV
and a long description: `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch05_02.tex` | replace the placeholder; starts `\section{The fundamental equations and Maxwell relations}\label{sec-ch05-maxwell}` (numbers as 5.2) |
| `SB/src/ch05_02_exercises.tex` | starts `\exgroup{sec-ch05-maxwell}`, then exercises and problems |
| `SB/src/ch05_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch05/ch05_02.py` | every number; writes `SB/compute/out/ch05_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch05_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch05/05-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `max-`: `eq-ch05-max-…`, `fig-ch05-max-…`,
`tab-ch05-max-…`, `ex-ch05-max-…`, `der-ch05-max-…`, `exr-ch05-max-…`. `\val` keys start with
`s52-`. Do not edit the chapter file `SB/src/ch05.tex`, the placeholders for 5.1, 5.3 and 5.4, the
opener, Chapters 1–4, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s52/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch5\.S2|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s52/src/ch05_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Partial derivatives in display make wide equations: set any that would exceed about 300 px as
`align` lines, as Section 2.5 does, and check the 320 px reflow. Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example,
because the section introduces quantitative relations. This section is the most mathematical of
the chapter, so every derivation needs a physical sentence before and after it (what is being
found, and what it means). Likely:

- a **Derivation**: the thermodynamic equation of state. Assumptions first (closed system, fixed
  composition, expansion work only). Divide d*U* = *T* d*S* − *p* d*V* by d*V* at constant *T*,
  replace (∂*S*/∂*V*)<sub>*T*</sub> with (∂*p*/∂*T*)<sub>*V*</sub> by the Maxwell relation from
  d*A*, and arrive at *π*<sub>*T*</sub> = *T*(∂*p*/∂*T*)<sub>*V*</sub> − *p*; check that every
  term is a pressure. Then the two limiting cases in the text: an ideal gas gives
  *π*<sub>*T*</sub> = 0, which Section 2.5 asserted and you now prove; a van der Waals gas gives
  *a*/*V*<sub>m</sub><sup>2</sup>, so the internal pressure is the attraction term of the
  equation of state, and the excluded volume *b* drops out (say why in words). The partner,
  (∂*H*/∂*p*)<sub>*T*</sub> = *V* − *T*(∂*V*/∂*T*)<sub>*p*</sub> = *V*(1 − *Tα*), follows the same
  way from d*H* and d*G*; give it in the text or in the same box;
- a **Worked example** that completes Section 2.5: with `eq-ch02-dep-dhdp`, *μ*<sub>JT</sub> =
  (*V*/*C*<sub>*p*</sub>)(*Tα* − 1), zero for an ideal gas. At low pressure, *V*<sub>m</sub> =
  *RT*/*p* + *B* (from `eq-ch01-rea-virialp` and `eq-ch01-rea-bprime`) gives *μ*<sub>JT</sub> =
  (*T* d*B*/d*T* − *B*)/*C*<sub>*p*,m</sub>, and with *B* = *b* − *a*/*RT*, *μ*<sub>JT</sub> =
  (2*a*/*RT* − *b*)/*C*<sub>*p*,m</sub>: attractions cool, repulsions warm, the sign changes at
  2*a*/(*Rb*). Compute nitrogen at 298 K and its inversion temperature, and compare both with the
  measured values of `tab-ch02-dep-jt`; the van der Waals estimate gets the sign and the order of
  magnitude, not the number, and the text says so flatly. State the low-pressure approximation
  before the first step. Your turn: carbon dioxide or methane;
- a **Quick example**: the internal pressure of liquid water at 298 K from *Tα*/*κ*<sub>*T*</sub> −
  *p*, with *α*/*κ*<sub>*T*</sub> recomputed from the registry densities, against that of nitrogen
  gas at 1 bar from *a*/*V*<sub>m</sub><sup>2</sup>: the liquid's is thousands of bar, the gas's a
  small fraction of a bar, and the ratio says how strongly the molecules of a liquid hold one
  another;
- optionally a **Common misconception**, only if you can word it as an idea students really
  hold; the likeliest is "Many students take the internal pressure of a liquid to be the pressure
  that the liquid exerts on its container." Water at 1 bar has *π*<sub>*T*</sub> of thousands of
  bar; *π*<sub>*T*</sub> measures how *U* changes with volume, not a force on a wall. Do not
  repeat 2.5's misconception on throttling.

No In practice box is expected; if one fits naturally (for example why a liquefier's
precooling stage is chosen by the inversion temperature, already told in 2.5), it must replace a
box above. No historical image (5.1 holds the chapter's one candidate).

Figures (one): the Joule–Thomson coefficient of nitrogen at 1 bar against temperature, measured
(markers, from the registry) and the low-pressure van der Waals estimate (a line), with both
inversion temperatures marked directly; one message: the van der Waals constants predict the sign
and the inversion of the Joule–Thomson effect, within a factor the caption states. If the
registry's range stays at 560–660 K, extend it with NIST points (source added) or choose a
different single figure, for example *π*<sub>*T*</sub> of nitrogen at 300 K against molar volume,
computed from the NIST equation of state by finite differences of *p*(*T*) at fixed density and
compared with *a*/*V*<sub>m</sub><sup>2</sup>. A table collecting the four fundamental equations,
their natural variables and their Maxwell relations is acceptable only if the text derives every
row; it must not read as a list to memorize (`spec/formatting.md` §3). Each figure with caption
(finding first), alt text and long description through `\val`, and CSV for data plots.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: derive one Maxwell relation from d*H* or d*A* and say
which measurable quantity it replaces; (∂*S*/∂*V*)<sub>*T*</sub> of a van der Waals gas,
*R*/(*V*<sub>m</sub> − *b*), and Δ*S* for its isothermal expansion against the ideal-gas value of
Section 4.2; Δ*U* when a van der Waals gas (carbon dioxide in a cylinder) expands isothermally,
from ∫*π*<sub>*T*</sub> d*V*; the entropy lost by seawater compressed at the bottom of an ocean
trench, from (∂*S*/∂*p*)<sub>*T*</sub> = −*αV*; *C*<sub>*p*,m</sub> − *C*<sub>*V*,m</sub> =
*TV*<sub>m</sub>*α*<sup>2</sup>/*κ*<sub>*T*</sub> for liquid water or copper, from
`eq-ch02-dep-cpcv` and the thermodynamic equation of state, and why it is small for a solid;
*μ*<sub>JT</sub> of an ideal gas and of a gas that obeys *p*(*V*<sub>m</sub> − *b*) = *RT*.
Problems 1–3, for example: show that (∂*C*<sub>*V*</sub>/∂*V*)<sub>*T*</sub> =
*T*(∂<sup>2</sup>*p*/∂*T*<sup>2</sup>)<sub>*V*</sub> and that it vanishes for a van der Waals gas;
the van der Waals inversion temperatures of hydrogen and helium against the measured values of
`tab-ch02-dep-jt`, and what that says about precooling; *π*<sub>*T*</sub> of a real gas from two
NIST isochores. Each with a full worked solution whose numbers come from the compute script. Vary
contexts (gas liquefaction, the ocean, materials, the laboratory). Avoid spontaneity criteria
(5.1), *G* against *T* or *p* (5.3) and chemical potential (5.4).
