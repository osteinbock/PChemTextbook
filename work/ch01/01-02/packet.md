# Section packet: 1.2 Molecular speeds and collisions

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s12/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 1.1, 1.3 and 1.4 are written at the same time in
their own sandboxes; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 1.2 *Molecular speeds and collisions*, Chapter 1 *Gases*. Chapter 0 (Foundations)
  does not exist yet, so nothing can be sent there.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions. Not a floor
  (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 1.2 | Molecular speeds and collisions | 5 | Pressure from molecular collisions; mean speed and its dependence on *T* and *M*; the Maxwell–Boltzmann distribution of speeds; collision frequency and mean free path (needed again in Chapters 11 and 12) | Probability distributions; the exponential function; reading an integral as an area |

- **Chapter idea:** gas cylinders, reactors and the atmosphere run at conditions where we need
  to know when the ideal gas law holds and when it fails by a factor of two. The opener is in
  `SB/src/ch01.tex` (orchestrator stub; do not rewrite it): "This chapter builds the ideal gas
  from measured quantities and from moving molecules, and then follows real gases to the
  critical point."
- **Title note:** the outline renamed this section from "The kinetic model of gases" because
  that title is Atkins's. Do not use it as a heading. Section 2.3 refers to "the kinetic model
  of Section 1.2", so the plain phrase "kinetic model" in the text is fine and helps that
  reference land.

## 2. Neighbors

All four Chapter 1 sections are written in parallel. In SB the three others are placeholders
holding only their `\section` heading and label, so section numbers and
`Section~\ref{sec-ch01-…}` work, but their equations, figures and exercises do not exist. Refer to
them by section only, never to their equations or figures.

- **1.1 The ideal gas** (`sec-ch01-ideal`, parallel): pressure and temperature as measured
  quantities and their units, *pV* = *nRT*, the molar volume, Dalton's law. Take *pV* = *nRT* as
  established there; do not re-teach units of pressure or the gas laws.
- **1.3 Real gases and the compression factor** (`sec-ch01-real`, parallel): *Z*, virial
  expansion, Boyle temperature. Molecules here are hard spheres without attractions; leave
  intermolecular forces to 1.3.
- **1.4 The van der Waals equation and the critical point** (`sec-ch01-vdw`, parallel).
- **After: Chapter 2 exists and cites this section by number in four places**, so these must be
  here:
  1. Section 2.1: the translational kinetic energy of a monatomic ideal gas "is 3*RT*/2 per mole
     (Section 1.2)"; Section 2.3: "the slope follows from the kinetic model of Section 1.2 …
     the kinetic energy of their motion, 3/2 *RT* per mole". Derive the mean translational
     kinetic energy, 3/2 *k*<sub>B</sub>*T* per molecule and 3/2 *RT* per mole, by comparing the
     pressure from collisions with *pV* = *nRT*.
  2. Section 2.2: "the internal energy of an ideal gas depends only on its temperature, because
     with no forces between the molecules its energy is the energy of molecular motion
     (Section 1.2)". Say plainly that in this model the molecules exert no forces on one another
     between collisions, so their energy of motion is fixed by *T*.
  3. Section 2.2's Math note opens "Section 1.2 discussed an integral as the area under a
     curve", and the Chapter 2 opener lists "reading an integral as an area (Section 1.2)".
     Your Math note on reading an integral as an area is therefore required, not optional.
  Do not go on to heat capacities or to rotation and vibration; Section 2.3 owns them.
- **Later chapters:** collision frequency and mean free path return in Chapters 11 and 12. Give
  them in a self-contained general form with the assumptions stated (hard spheres, one gas,
  the mean relative speed), but do not point the reader to Chapters 11 or 12
  (`spec/voice_textbook.md` §2 and §6.4).
- **Key terms** this section owns: *mean speed*, *root-mean-square speed*, *most probable
  speed*, *Maxwell–Boltzmann distribution*, *collision cross-section*, *collision frequency*,
  *mean free path* (and *kinetic model* if you term it).

## 3. Prerequisites the reader brings

General chemistry (moles, molar mass, Avogadro constant, the ideal gas law, Graham's law perhaps
by name); introductory physics (momentum, Newton's second law, kinetic energy ½*mv*²);
calculus taken but possibly forgotten. Section 1.1 as above. There is no Chapter 0, so every
Math note stands on its own. Quantum ideas stay out (`spec/style_guide.md` §1): the
Maxwell–Boltzmann distribution is classical here, with no energy levels.

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *k*<sub>B</sub> (always with the subscript), *N*<sub>A</sub>; speed *v*
(Part I meaning; the rate *v* belongs to Part II); mass *m*.

**Not in notation.md; propose each in your note if you use it** (the part editor decides them in
one batch for the chapter): molar mass *M*; number of molecules *N*; velocity component
*v*<sub>*x*</sub>; averages written with angle brackets ⟨*v*²⟩; the mean, root-mean-square and
most probable speeds (for example *v*<sub>mean</sub>, *v*<sub>rms</sub>, *v*<sub>mp</sub>); the
speed distribution *f*(*v*) (*f* is fugacity in Chapter 5, a different chapter, so allowed, but
list it); collision diameter *d* (italic, distinct from the upright differential d); collision
cross-section *σ*; mean relative speed *v*<sub>rel</sub>; collision frequency *z*; mean free
path *λ*; kinetic energy *E*<sub>k</sub> (or write ½*mv*²).

**Collisions to watch:** *σ* is listed in Part I as the Lennard-Jones size parameter, which
Section 1.3 may use in the same chapter; *z* is the charge number in Chapter 9; *λ* is the
wavelength in Part III. Say so in the proposal so the part editor can decide. *a* and *b* are
the van der Waals constants: never use them for anything else in Chapter 1, including the limits
of an integral in a Math note (write *v*<sub>1</sub> and *v*<sub>2</sub>). *k* without subscript
is the rate constant, *c* the speed of light, *e* the elementary charge (Euler's number is
upright e). Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 1 by the registry agent; the keys for this section are listed in
`work/ch01/registry_values.md` (being written now; read it when you start). Likely needs:
molar masses of a few gases (for example He, N2, O2, CO2), collision cross-sections or
diameters, perhaps a speed of sound or a pressure in a vacuum system or the upper atmosphere. *R*
comes from `gas_constant()` in `SB/compute/registry.py`; *k*<sub>B</sub> and *N*<sub>A</sub>
through `const()`. A needed value that is missing is added by you to `SB/registry/data.json`
with its exact source and reported in your note; never typed into the text. Every number,
including alt text and solutions, reaches the text through `\val{s12-…}` from
`compute/ch01/ch01_02.py`.

## 6. Math to explain at first use

1. Probability distributions: *f*(*v*)d*v* as the fraction of molecules with speeds between *v*
   and *v* + d*v*; the total area is 1; a mean as a weighted average.
2. The exponential function: exp(−*x*) falls from 1 toward 0; the exponent must be a pure number
   (check *Mv*²/2*RT*); exp of a sum is a product.
3. Reading an integral as an area: the fraction of molecules in a speed range is the area under
   *f*(*v*) between two speeds. Required (Chapter 2 cites it, §2).

Math notes are one to four sentences. The Gaussian integrals behind the mean speeds do not fit a
Math note: state the results, show that they come out right by integrating numerically in the
compute script (a figure or a Quick example can carry that check), and say so in your note.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch01_02.tex` | starts `\section{Molecular speeds and collisions}\label{sec-ch01-speeds}` (numbers as 1.2) |
| `SB/src/ch01_02_exercises.tex` | starts `\exgroup{sec-ch01-speeds}`, then exercises and problems |
| `SB/src/ch01_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch01/ch01_02.py` | every number; writes `SB/compute/out/ch01_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch01_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch01/01-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `spd-`: `eq-ch01-spd-…`, `fig-ch01-spd-…`,
`tab-ch01-spd-…`, `ex-ch01-spd-…`, `der-ch01-spd-…`, `exr-ch01-spd-…`. `\val` keys start with
`s12-`. Do not edit the chapter file `SB/src/ch01.tex`, the placeholders, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`)
or the build scripts; if you need a new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s12/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch01_02.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a Derivation: pressure from molecular impacts on a wall, ending in the mean kinetic energy
  3/2 *RT* per mole (assumptions before the first line, dimensions checked at the end);
- a computed figure: the Maxwell–Boltzmann distribution for one gas at two temperatures, or for
  several gases at one temperature, with the area for a speed range shaded so it carries the
  integral-as-area Math note; a TikZ schematic of the collision cylinder for *σ*, *z* and *λ*
  (voice §6.3: draw a mechanism instead of narrating it);
- a Worked example: the mean speed, collision frequency and mean free path of nitrogen (or air)
  at room temperature and 1 bar;
- a Common misconception, worded as the wrong idea: "Many students picture the temperature of a
  gas as the speed of its molecules", whereas temperature belongs to the whole distribution and
  a single molecule has a speed but no temperature; or that heavier molecules carry more kinetic
  energy at the same temperature;
- an In practice box: the mean free path in a vacuum chamber or the upper atmosphere, or the
  mean speed set beside the speed of sound.

No A look back here (the chapter's one look back is suggested for Section 1.4). Exercises 4–8,
including a math-skill item (an area under *f*(*v*) found numerically, or manipulating an
exponential), and problems 1–3 (for example a mixture with two molar masses, or a mean free path
compared with the size of a container), each with a full worked solution whose numbers come
from the compute script.
