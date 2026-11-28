# Section packet: 2.1 Systems, work and heat

Dress rehearsal `rehearsal-2.1-2.3`, built 2026-11-11 by the orchestrator, following
`agents/context_packet.md`. Paths are relative to `open_pchem_textbook/`. Your build sandbox is
`design_samples/book_test_s21/` (called SB below); Section 2.3 is written in parallel in another
sandbox, and the orchestrator merges both into the test book afterward.

## 1. Assignment

- **Section:** 2.1 *Systems, work and heat*, the first section of Chapter 2 *The first law*.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor: stop when
  the scope is covered (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 2.1 | Systems, work and heat | 4 | System and surroundings; work and heat as energy in transit (not content); sign convention (work done on the system); internal energy; Δ*U* = *q* + *w* | State functions versus path-dependent quantities |

- **Chapter idea ("Why it matters"):** every engine, battery and metabolism is bookkeeping of
  energy; the first law is that bookkeeping. The opener is in the stub `SB/src/ch02.tex`; do not
  rewrite it.

## 2. Neighbors

- **2.2 Expansion work and reversibility (exists, reviewed by the editor-in-chief):**
  `design_samples/book_test/src/ch02_02.tex`. Its Key idea: "The work a gas does while
  expanding depends on the path; of all isothermal expansions between two states, the
  reversible one, during which the external pressure matches the gas pressure at every stage,
  yields the most work." 2.2 assumes from 2.1: *w* as work done **on** the system, Δ*U* = *q* + *w*,
  and that *q* and *w* depend on the path while *U* does not. 2.2 also states, with a one-line
  reason, that the internal energy of an ideal gas depends only on temperature; 2.1 may
  introduce that fact (it fits the molecular picture of internal energy) so 2.2 can refer back.
  Do not derive expansion work (−*p*<sub>ex</sub>d*V*): that is 2.2's job; name it and point to
  Section 2.2.
- **2.3 Heat capacity and enthalpy (being written in parallel):** Δ*U* = *q*<sub>*V*</sub>; enthalpy
  and Δ*H* = *q*<sub>*p*</sub>; heat capacities. Do not anticipate it beyond a pointer.

## 3. Prerequisites the reader brings

General chemistry (energy, the joule, exothermic and endothermic in words); Chapter 1 (the ideal
gas law, Section 1.1; the molecular picture of a gas and kinetic energy of molecules, Section
1.2). Calculus taken but possibly forgotten (`spec/style_guide.md` §1, §5a).

## 4. Notation (`spec/notation.md`)

*U*, Δ*U*, *q*, *w* (transferred **to** the system, §1), *T*, *p*, *V*, *n*; process subscripts on
the Δ; *p*<sub>ex</sub>, *q*<sub>rev</sub>, *w*<sub>rev</sub>, subscripts i and f are now listed. A
symbol you need that is not listed: propose it in your note; do not invent it in the text and
do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Constants k_B, N_A, h (so *R* through `gas_constant()` in `SB/compute/registry.py`), N2 molar
mass. If you need a physical value that is not there (for example a heat of reaction for an
everyday example), add it to `SB/registry/data.json` with its source and record it in your note.
Every number reaches the text through `\val{key}` from `compute/ch02/ch02_01.py`.

## 6. Math to explain at first use

State functions versus path-dependent quantities: a change in a state function depends only on
the end states; the integral of an exact differential around a closed path is zero; *q* and *w*
are not functions of state, so there is no "Δ*q*" (the book writes đ*q*, or simply *q* for a
finite transfer; check `spec/notation.md` and propose if missing). Keep the Math note short; it
is the book's first use.

## 7. References to imitate for form, not content

`design_samples/book_test/src/ch02_02.tex` (the reviewed pilot section: anatomy, boxes, Math
notes, `\val`, figures), `design_samples/book_test/compute/ch02/ch02_02.py` (compute script),
`design_samples/book_test/src/ch02_02_exercises.tex` and `ch02_02_solutions.tex`. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch02_01.tex` | starts `\section{Systems, work and heat}\label{sec-ch02-systems}` (numbers as 2.1) |
| `SB/src/ch02_01_exercises.tex` | `\exgroup{sec-ch02-systems}`, exercises and problems |
| `SB/src/ch02_01_solutions.tex` | `\solution{...}{...}` entries |
| `SB/compute/ch02/ch02_01.py` | every number; writes `SB/compute/out/ch02_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch02_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch02/02-01/draft/writer_note.md` | your note |

Labels, hyphens only, and unique across Chapter 2: start the free part with `sys-`
(`eq-ch02-sys-firstlaw`, `fig-ch02-sys-…`, `ex-ch02-sys-…`, `exr-ch02-sys-…`). `\val` keys start
with `s21-`. Do not edit the stub `SB/src/ch02.tex`, the style files (`opchem-print.sty`,
`book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`) or anything outside SB except your note;
if you need a new command, say so in the note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`; axe audit
as in `tools/axe/HOW_TO_AUDIT.md` with the browser pane: a server on port 8765 serves
`TEST DELETE ME/`, so your pages are at
`http://localhost:8765/open_pchem_textbook/design_samples/book_test_s21/html/` (if nothing
answers, start the `static` preview server; never stop a server you did not start). Run
`python -X utf8 -I tools/prose_stats.py SB/src/ch02_01.tex` and meet `spec/voice_textbook.md` §6.

## 10. Boxes

At most about four; never two of the same type back to back. Likely: a figure of system and
surroundings with the sign convention (a schematic), a Math note on state functions, a worked
example on Δ*U* = *q* + *w*, a quick example, a misconception (heat and work are not stored in a
body: "heat content" is the real one). Exercises 4–8 with a math-skill item, problems 1–3, full
worked solutions.
