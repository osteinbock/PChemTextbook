# Section packet: 1.4 The van der Waals equation and the critical point

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s14/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 1.1, 1.2 and 1.3 are written at the same time in
their own sandboxes; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 1.4 *The van der Waals equation and the critical point*, Chapter 1 *Gases*, the
  last section of the chapter. Chapter 0 (Foundations) does not exist yet.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor
  (`spec/style_guide.md` §13). The scope is full for 4 pages: keep to two figures and one table.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 1.4 | The van der Waals equation and the critical point | 4 | The two corrections; van der Waals isotherms and the critical point; critical constants; reduced variables and corresponding states | Solving a cubic numerically; maxima and inflection points from derivatives |

- **Chapter idea:** gas cylinders, reactors and the atmosphere run at conditions where we need
  to know when the ideal gas law holds and when it fails by a factor of two. The opener
  (`SB/src/ch01.tex`, orchestrator stub; do not rewrite it) ends "and then follows real gases to
  the critical point": this section is that end point.

## 2. Neighbors

All four Chapter 1 sections are written in parallel. In SB the three others are placeholders
holding only their `\section` heading and label, so section numbers and
`Section~\ref{sec-ch01-…}` work, but their equations, figures and exercises do not exist. Refer to
them by section only, never to their equations or figures.

- **1.1 The ideal gas** (`sec-ch01-ideal`, parallel): *pV* = *nRT*, molar volume, "equation of
  state", *V*<sub>m</sub><sup>id</sup>.
- **1.2 Molecular speeds and collisions** (`sec-ch01-speeds`, parallel): the kinetic model of
  point-like molecules without forces between collisions; a collision diameter. If you relate *b*
  to the size of a molecule, take the molecular size from the registry, not from 1.2's numbers.
- **1.3 Real gases and the compression factor** (`sec-ch01-real`, parallel): *Z* as the signature
  of intermolecular forces (attractions pull *Z* below 1, repulsions push it above), the virial
  expansion *Z* = 1 + *B*/*V*<sub>m</sub> + …, and the Boyle temperature *T*<sub>B</sub> at which
  *B* = 0, with measured values. Its Math note states the geometric series 1/(1 − *x*) = 1 + *x* +
  *x*² + … for |*x*| < 1; refer to "the geometric series of Section~\ref{sec-ch01-real}" in one
  clause, without restating it, when you expand the van der Waals equation. The link between the
  two sections is yours: *B* = *b* − *a*/*RT*, the van der Waals Boyle temperature *a*/(*Rb*), and
  its comparison with measured Boyle temperatures from the registry.
- **After:** Chapter 2 (the first law) does not use the van der Waals equation. Section 5.2 later
  computes the internal pressure of a van der Waals gas, and Section 6.1 owns phase diagrams,
  triple points and supercritical fluids: name a supercritical fluid if you need to, but do not
  develop it. The equal-area construction that replaces the "van der Waals loops" is not in the
  outline: at most one sentence, no derivation, and no more than one forward pointer in the
  section (`spec/voice_textbook.md` §6.4).
- **Key terms** this section owns: *van der Waals equation*, *critical point*, *critical
  temperature* (and the other critical constants), *reduced variables*, *principle of
  corresponding states*.

## 3. Prerequisites the reader brings

General chemistry (intermolecular forces; condensation; the idea of a phase change);
Sections 1.1–1.3 as above; calculus taken but possibly forgotten (derivatives, finding a
maximum). There is no Chapter 0, so every Math note stands on its own.

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *V*<sub>m</sub>; van der Waals constants *a*, *b*; critical constants
*p*<sub>c</sub>, *V*<sub>c</sub> (a molar volume), *T*<sub>c</sub>, *Z*<sub>c</sub>; reduced
variables *p*<sub>r</sub>, *V*<sub>r</sub> (= *V*<sub>m</sub>/*V*<sub>c</sub>), *T*<sub>r</sub>;
compression factor *Z*; second virial coefficient *B*; Boyle temperature *T*<sub>B</sub>.

**Rules that apply:** *a* and *b* are the van der Waals constants and nothing else, in the text,
Math notes, exercises and fits; the Math note on a cubic must not write *ax*³ + *bx*² + …
(write the cubic in *V*<sub>m</sub> with its actual coefficients, or use other letters and
propose them). *c* is the speed of light, *k* the rate constant: not for coefficients. For the
slope of an isotherm, either write it as the derivative of *p* with respect to *V*<sub>m</sub> at
constant *T* in words and d*p*/d*V*<sub>m</sub>, or use (∂*p*/∂*V*<sub>m</sub>)<sub>*T*</sub> with
one sentence saying the curly ∂ and the subscript mark the variable held fixed (Section 2.3
introduces the same notation for *C*<sub>*V*</sub>; partial derivatives proper come in
Section 2.5). Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 1 by the registry agent; the keys for this section are listed in
`work/ch01/registry_values.md` (being written now; read it when you start). Likely needs: van der
Waals constants and measured critical constants for several gases (for example CO2, N2, CH4,
H2O, He), measured Boyle temperatures, and measured *Z* (or densities) of several gases at the
same reduced temperature for the corresponding-states figure; a history source if you write a
look back. A needed value that is missing is added by you to `SB/registry/data.json` with its
exact source and reported in your note; never typed. *R* comes from `gas_constant()` in
`SB/compute/registry.py`. Every number, including alt text and solutions, reaches the text
through `\val{s14-…}` from `compute/ch01/ch01_04.py`.

## 6. Math to explain at first use

1. Solving a cubic numerically: the van der Waals equation is cubic in *V*<sub>m</sub>; it has one
   real root or three; a numerical root finder (bisection, Newton's method or `numpy.roots` in
   the script) finds them, and the physical root is chosen by its meaning (gas-like or
   liquid-like).
2. Maxima and inflection points from derivatives: a zero first derivative marks a maximum or a
   minimum, a zero second derivative an inflection point; on the critical isotherm both vanish at
   one point, which gives the critical constants.

Math notes are one to four sentences. The full elimination that gives *V*<sub>c</sub> = 3*b*,
*T*<sub>c</sub> = 8*a*/(27*Rb*), *p*<sub>c</sub> = *a*/(27*b*²) belongs in a Derivation, not in a
Math note.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2;
its §4 example is about this chapter's physics, but do not lift its sentences.
Content reference only: `reference/real_gases_chapter/real_gases.tex` and `make_figs.py`
(isotherms in reduced variables, critical constants, corresponding states), written before the
rules. Port, never copy: it uses British spelling, Atkins-style box names, "eqn", a red–green
palette, "perfect gas" and ° for the ideal-gas molar volume.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch01_04.tex` | starts `\section{The van der Waals equation and the critical point}\label{sec-ch01-vdw}` (numbers as 1.4) |
| `SB/src/ch01_04_exercises.tex` | starts `\exgroup{sec-ch01-vdw}`, then exercises and problems |
| `SB/src/ch01_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch01/ch01_04.py` | every number; writes `SB/compute/out/ch01_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch01_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch01/01-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `vdw-`: `eq-ch01-vdw-…`, `fig-ch01-vdw-…`,
`tab-ch01-vdw-…`, `ex-ch01-vdw-…`, `der-ch01-vdw-…`, `exr-ch01-vdw-…`. `\val` keys start with
`s14-`. Do not edit the chapter file `SB/src/ch01.tex`, the placeholders, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`)
or the build scripts; if you need a new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s14/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch01_04.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a computed figure: van der Waals isotherms of one gas (CO2 is the classic) above, at and below
  *T*<sub>c</sub>, with the loops visible; a table of measured critical constants beside the van
  der Waals predictions, with *Z*<sub>c</sub> set against the van der Waals value 3/8;
- a corresponding-states figure **from measured data** (registry), *Z* against *p*<sub>r</sub> for
  several gases at one or two *T*<sub>r</sub>. Notice the trap: *Z* computed from the reduced van
  der Waals equation is the same for every gas by construction, so such a figure would prove
  nothing; the caption must say how the figure was made;
- a Derivation: the critical constants from the two conditions on the critical isotherm, and the
  reduced equation;
- a Worked example with a question a student would ask: the molar volume (or density) of CO2 in a
  cylinder at stated *p* and *T*, found by solving the cubic numerically and set against the ideal
  value;
- a Common misconception, worded as the wrong idea: "Many students expect that any gas will
  liquefy if it is compressed hard enough", whereas above *T*<sub>c</sub> no pressure produces a
  separate liquid;
- A look back (the chapter's one; the other Chapter 1 sections do not use this box): Andrews's
  carbon dioxide isotherms or van der Waals's equation, with names and dates only from a source
  recorded in the registry; a historical image only under PD, CC0 or CC BY, recorded in
  `registry/images.json` (`spec/figures_and_accessibility.md` §1a).

Choose four of these. Exercises 4–8, including a math-skill item (locating a maximum or an
inflection point, or solving a cubic numerically), and problems 1–3 (for example the van der
Waals Boyle temperature set against a measured one, or a corresponding-states estimate), each
with a full worked solution whose numbers come from the compute script.
