# Section packet: 1.3 Real gases and the compression factor

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s13/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 1.1, 1.2 and 1.4 are written at the same time in
their own sandboxes; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 1.3 *Real gases and the compression factor*, Chapter 1 *Gases*. Chapter 0
  (Foundations) does not exist yet.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor
  (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 1.3 | Real gases and the compression factor | 4 | *Z* as the signature of intermolecular forces; the virial expansion; the Boyle temperature | Series expansions (geometric series) |

- **Chapter idea:** gas cylinders, reactors and the atmosphere run at conditions where we need
  to know when the ideal gas law holds and when it fails by a factor of two. This section is
  where that factor of two is measured. The opener is in `SB/src/ch01.tex` (orchestrator stub;
  do not rewrite it).

## 2. Neighbors

All four Chapter 1 sections are written in parallel. In SB the three others are placeholders
holding only their `\section` heading and label, so section numbers and
`Section~\ref{sec-ch01-…}` work, but their equations, figures and exercises do not exist. Refer to
them by section only, never to their equations or figures.

- **1.1 The ideal gas** (`sec-ch01-ideal`, parallel): *pV* = *nRT*, the molar volume
  *V*<sub>m</sub> and *V*<sub>m</sub><sup>id</sup> = *RT*/*p*, "equation of state", and the ideal
  gas law as the limit every gas approaches as *p* → 0. Use these terms without defining them
  again.
- **1.2 Molecular speeds and collisions** (`sec-ch01-speeds`, parallel): the kinetic model, in
  which molecules exert no forces on one another between collisions; collision diameter. Your
  section is where forces between molecules enter the chapter.
- **1.4 The van der Waals equation and the critical point** (`sec-ch01-vdw`, parallel). It owns
  the van der Waals equation and its constants *a* and *b*, the critical point, reduced
  variables and corresponding states, and also the link back to you: *B* = *b* − *a*/*RT* and the
  van der Waals Boyle temperature *a*/(*Rb*), compared with measured Boyle temperatures. Do not use
  the van der Waals equation, *a*, *b*, critical constants or reduced variables here, and do not
  compute *Z* curves from the van der Waals equation (the real-gases pilot did; here *Z* comes
  from measured data or measured virial coefficients).
- **Shared Math note:** Section 1.4 will use the geometric series to expand the van der Waals
  equation and will refer to "the geometric series of Section 1.3" without restating it. Your
  Math note must therefore state it in the form 1/(1 − *x*) = 1 + *x* + *x*² + … for |*x*| < 1,
  with the remark that keeping the first two terms is accurate when *x* ≪ 1.
- **Later chapters:** the virial coefficients return in Section 5.4 (fugacity, by integrating
  (*Z* − 1) over ln *p*). Define both forms cleanly: *Z* = 1 + *B*/*V*<sub>m</sub> +
  *C*/*V*<sub>m</sub>² + … and *Z* = 1 + *B*′*p* + *C*′*p*² + …, with *B*′ = *B*/*RT*. Do not point
  the reader to Chapter 5 (`spec/voice_textbook.md` §6.4).
- **Key terms** this section owns: *real gas* (if termed), *compression factor*, *virial
  expansion*, *virial coefficient*, *Boyle temperature*; *intermolecular forces* or *potential
  energy curve* if you term them.

## 3. Prerequisites the reader brings

General chemistry (intermolecular forces: dispersion, dipole–dipole, hydrogen bonding,
qualitatively; the ideal gas law); Sections 1.1 and 1.2 as above; calculus taken but possibly
forgotten. There is no Chapter 0, so the Math note stands on its own. Quantum ideas stay at the
general-chemistry level (`spec/style_guide.md` §1): dispersion forces are named, not derived.

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *V*<sub>m</sub>, *V*<sub>m</sub><sup>id</sup> (never *V*<sub>m</sub>°);
compression factor *Z*; second and third virial coefficients *B*, *C* (volume expansion) and
*B*′, *C*′ (pressure expansion); Boyle temperature *T*<sub>B</sub>. Lennard-Jones *ε*, *σ* exist
in notation.md, but the outline's scope does not include the Lennard-Jones potential: a
qualitative potential-energy curve (a schematic without parameters) is enough. If you do use
*σ*, say so in your note, because Section 1.2 may propose *σ* for the collision cross-section in
the same chapter.

**Collisions to avoid:** *a* and *b* are the van der Waals constants; do not use them for
anything else, including generic coefficients in the Math note or a fit (use *x* in the series).
*C* is the third virial coefficient here; heat capacities do not appear in Chapter 1. *c* is the
speed of light and *k* the rate constant: not for generic constants. *B* without a tilde is
always the virial coefficient. Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 1 by the registry agent; the keys for this section are listed in
`work/ch01/registry_values.md` (being written now; read it when you start). Likely needs:
compression factors or densities of a few gases (for example He or H2, N2, CH4, CO2) along an
isotherm, second virial coefficients against temperature for at least one gas across its Boyle
temperature, and measured Boyle temperatures. A needed value that is missing is added by you to
`SB/registry/data.json` with its exact source (NIST Chemistry WebBook fluid data or a standard
compilation of virial coefficients, with conditions) and reported in your note; never typed.
*R* comes from `gas_constant()` in `SB/compute/registry.py`. Every number, including alt text and
solutions, reaches the text through `\val{s13-…}` from `compute/ch01/ch01_03.py`.

## 6. Math to explain at first use

Series expansions, with the geometric series as the worked case (§2 for the exact form 1.4
needs): a function written as a sum of powers of a small quantity, truncated after the terms
that matter; here, *Z* as a power series in 1/*V*<sub>m</sub>, and how many terms are needed at
a given density. One to four sentences; if more is needed, say so in your note.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.
Content reference only: `reference/real_gases_chapter/real_gases.tex`, written before the rules.
Port, never copy: it uses British spelling, Atkins-style box names, "eqn", a red–green palette,
"perfect gas" and ° for the ideal-gas molar volume, and it computes *Z* from the van der Waals
equation, which belongs to Section 1.4.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch01_03.tex` | starts `\section{Real gases and the compression factor}\label{sec-ch01-real}` (numbers as 1.3) |
| `SB/src/ch01_03_exercises.tex` | starts `\exgroup{sec-ch01-real}`, then exercises and problems |
| `SB/src/ch01_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch01/ch01_03.py` | every number; writes `SB/compute/out/ch01_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch01_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch01/01-03/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `rea-`: `eq-ch01-rea-…`, `fig-ch01-rea-…`,
`tab-ch01-rea-…`, `ex-ch01-rea-…`, `der-ch01-rea-…`, `exr-ch01-rea-…`. `\val` keys start with
`s13-`. Do not edit the chapter file `SB/src/ch01.tex`, the placeholders, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`)
or the build scripts; if you need a new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s13/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch01_03.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a computed figure from measured data: *Z* against *p* at one temperature for gases whose curves
  dip below 1 and one (helium or hydrogen) that stays above 1; and either a second figure or a
  table of *B* against *T* crossing zero at the Boyle temperature; a TikZ schematic of the
  potential energy of two molecules against their separation, qualitative;
- a Worked example with a question a student would ask: the amount of methane (or CO2) in a
  cylinder at high pressure from the virial expansion truncated after *B*, compared with the
  ideal-gas answer;
- a Common misconception, worded as the wrong idea: "Many students read *Z* < 1 as a gas behaving
  more ideally" (or "better"), whereas any departure from 1 in either direction is non-ideal and
  its sign says which force wins; or that a gas with *Z* = 1 at one pressure is ideal there, when
  only at the Boyle temperature does *Z* stay close to 1 over a range of pressures;
- an In practice box: how much gas a high-pressure cylinder (natural gas, hydrogen for fuel
  cells, or a laboratory cylinder) really holds compared with the ideal-gas estimate.

No A look back here (the chapter's one look back is suggested for Section 1.4). Exercises 4–8,
including a math-skill item (a geometric series summed or truncated, or converting *B* to *B*′),
and problems 1–3, each with a full worked solution whose numbers come from the compute script.
