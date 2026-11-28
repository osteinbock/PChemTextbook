# Section packet: 1.1 The ideal gas

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s11/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 1.2, 1.3 and 1.4 are written at the same time in
their own sandboxes; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 1.1 *The ideal gas*, Chapter 1 *Gases*. This is the first section of the book:
  Chapter 0 (Foundations) does not exist yet, so nothing can be sent there.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor: stop when
  the scope is covered (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 1.1 | The ideal gas | 4 | Pressure and temperature as measured quantities; the gas laws combined into *pV* = *nRT*; mixtures, partial pressures and mole fractions (Dalton's law) | Rearranging an equation for one variable; proportionality |

- **Chapter idea:** gas cylinders, reactors and the atmosphere run at conditions where we need
  to know when the ideal gas law holds and when it fails by a factor of two. The opener is in
  `SB/src/ch01.tex` (orchestrator stub; do not rewrite it). Its text: "This chapter builds the
  ideal gas from measured quantities and from moving molecules, and then follows real gases to
  the critical point." Before you start: "The mole, the gas laws and partial pressures (general
  chemistry)."

## 2. Neighbors

All four Chapter 1 sections are written in parallel. In SB the three others are placeholders
holding only their `\section` heading and label, so section numbers and
`Section~\ref{sec-ch01-…}` work, but their equations, figures and exercises do not exist. Refer to
them by section only, never to their equations or figures.

- **1.2 Molecular speeds and collisions** (`sec-ch01-speeds`, parallel): pressure from molecular
  collisions, the kinetic meaning of temperature (mean kinetic energy 3*RT*/2 per mole), mean
  speeds, the Maxwell–Boltzmann distribution, collision frequency and mean free path. It owns
  the molecular picture. Here pressure and temperature are *measured* quantities; at most one
  sentence says that Section 1.2 explains them molecularly.
- **1.3 Real gases and the compression factor** (`sec-ch01-real`, parallel): *Z*, the virial
  expansion, the Boyle temperature. You may state that the ideal gas law is a limiting law,
  approached by every gas as *p* → 0 (one number), but do not define *Z* or discuss deviations.
- **1.4 The van der Waals equation and the critical point** (`sec-ch01-vdw`, parallel): owns the
  van der Waals equation, critical constants and corresponding states. Do not anticipate it.
- **After: Chapter 2 exists and leans on this section.** Its opener lists "The ideal gas law
  (Section 1.1)" under Before you start; Section 2.2 uses *p* = *nRT*/*V* and Boyle's law in the
  form *p*<sub>i</sub>*V*<sub>i</sub> = *p*<sub>f</sub>*V*<sub>f</sub> at constant *n* and *T*;
  Sections 2.1–2.3 write "Section 1.1" as plain text. Make sure *pV* = *nRT*, the units of *R*,
  the molar volume and Boyle's law as one of its special cases are stated clearly here.
- **Key terms** (`\term`, which also makes the index entry): to avoid duplicates across the four
  parallel sections, this section owns *pressure*, *thermal equilibrium* (if used),
  *temperature* scale terms, *equation of state*, *ideal gas*, *gas constant*, *molar volume*,
  *partial pressure*, *mole fraction* and *Dalton's law*. 1.3 and 1.4 use "equation of state"
  and "molar volume" without defining them again.

## 3. Prerequisites the reader brings

General chemistry: the mole, molar mass, the Avogadro constant, the individual gas laws (Boyle,
Charles, Avogadro), *pV* = *nRT* used as a formula, partial pressures. Introductory physics:
force, pressure as force per area, kinetic energy. Calculus taken but possibly forgotten
(`spec/style_guide.md` §1, §5a). There is no Chapter 0 yet, so every Math note must stand on
its own and never says "see Chapter 0".

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *k*<sub>B</sub>, *N*<sub>A</sub>; molar volume *V*<sub>m</sub>; the
ideal-gas molar volume *V*<sub>m</sub><sup>id</sup> = *RT*/*p* (superscript "id", never
*V*<sub>m</sub>°: ° is reserved for standard states, which are introduced in Chapter 3, so no °
and no *p*° in this section); initial and final subscripts i, f, upright; Celsius temperature
*θ* (provisional, §1) if you need a symbol for it; mass *m*.

**Not in notation.md; propose in your note if you use them:** molar mass *M*; partial pressure
*p*<sub>B</sub>; density *ρ*; number of molecules *N*. **Mole fraction:** notation.md lists
*x*<sub>B</sub> "in a liquid" and *y*<sub>B</sub> "in a vapor"; for a gas mixture use
*y*<sub>B</sub> (IUPAC uses *y* for gaseous mixtures, and Chapter 7 will write Dalton's law with
*y*<sub>B</sub>) and note in your writer note that the notation row should read "in a gas or
vapor".

**Collisions to avoid:** *a* and *b* are the van der Waals constants; do not use them as generic
constants anywhere in Chapter 1, including Math notes ("*y* = *ax* + *b*"). *k* is the rate
constant and *c* the speed of light, so do not use them for a generic proportionality constant
either; write proportionality with gas quantities (*V* = constant × *T* at fixed *p* and *n*).
Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 1 by the registry agent before you start; the keys available to this section
are listed in `work/ch01/registry_values.md` (being written now; read it when you start, do not
expect it in this packet). Likely needs: constants, molar masses, the composition of dry air,
perhaps the pressure at an altitude or depth for an application. *R* comes from `gas_constant()`
in `SB/compute/registry.py` (with `const()` and `species()`). A needed value that is missing is
added by you to `SB/registry/data.json` with its exact source (NIST Chemistry WebBook or CRC
Handbook page or table, with conditions) and reported in your note; never typed into the text.
Every number, including those in alt text and solutions, reaches the text through `\val{s11-…}`
from `compute/ch01/ch01_01.py`. Pure numbers inside formulas (3/2, 1/3) are part of the
mathematics; the offset 273.15 of the Celsius conversion is a defined value and still comes
from the registry or the script, not typed.

## 6. Math to explain at first use

1. Rearranging an equation for one variable (*pV* = *nRT* solved for *V*, *T* or *n*: the same
   operation on both sides, and the units travel with the symbols).
2. Proportionality (*V* ∝ *T* at fixed *p* and *n* means the ratio *V*/*T* stays constant, so
   *V*<sub>i</sub>/*T*<sub>i</sub> = *V*<sub>f</sub>/*T*<sub>f</sub>; a straight line through the
   origin; inverse proportionality *p* ∝ 1/*V*). A Celsius temperature is not proportional to
   anything here, which is the root of a real misconception (§10).

Math notes are one to four sentences (`spec/formatting.md` §5a). If a technique needs more,
say so in your note; there is no Chapter 0 to send it to yet.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch01_01.tex` | starts `\section{The ideal gas}\label{sec-ch01-ideal}` (numbers as 1.1) |
| `SB/src/ch01_01_exercises.tex` | starts `\exgroup{sec-ch01-ideal}`, then exercises and problems |
| `SB/src/ch01_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch01/ch01_01.py` | every number; writes `SB/compute/out/ch01_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch01_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch01/01-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `ide-`: `eq-ch01-ide-…`, `fig-ch01-ide-…`,
`tab-ch01-ide-…`, `ex-ch01-ide-…` (worked examples), `der-ch01-ide-…`, `exr-ch01-ide-…`
(exercises and problems). `\val` keys start with `s11-`. Do not edit the chapter file
`SB/src/ch01.tex`, the placeholders, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s11/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch01_01.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools (Bash heredocs and `python -c` lose backslashes). Wait for every build to finish
before reporting. Render every figure and look at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example,
because the section introduces a quantitative relation. Likely:

- a computed figure: volume against temperature at several fixed pressures, every line running
  back to zero volume at *T* = 0, or Boyle isotherms; one message per panel;
- a Quick example: the molar volume of an ideal gas at a stated temperature and 1 bar;
- a Worked example with a question a student would ask: the amount or mass of gas in a cylinder
  of known volume and pressure, or a molar mass from a measured gas density;
- a Common misconception, worded as the wrong idea ("Many students expect that …"): that doubling
  a Celsius temperature doubles the volume of a gas, or that a heavier gas in a mixture
  contributes more pressure per mole than a lighter one;
- an In practice box on partial pressures: oxygen at altitude or in a breathing gas at depth,
  with numbers from the registry.

Units: pressure in bar; this is the one place where atm and Torr appear, to explain conversions
(`spec/formatting.md` §7). Temperatures in K, with °C only for everyday conditions and K
alongside. No A look back here: the chapter's one look back is suggested for Section 1.4.

Exercises 4–8, including a math-skill item (rearranging *pV* = *nRT*, or a proportionality
argument), and problems 1–3, varied across the atmosphere, biology, materials, energy and the
laboratory, each with a full worked solution whose numbers come from the compute script.
