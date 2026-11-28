# Section packet: 2.2 Expansion work and reversibility

Pilot run `pilot-2.2`, built 2026-11-11 by the orchestrator (step 0), following
`agents/context_packet.md`. Paths are relative to `open_pchem_textbook/`; the test book is
`design_samples/book_test/` (called `BT/` below).

## 1. Assignment

- **Section:** 2.2 *Expansion work and reversibility*, Chapter 2 *The first law*.
- **Page budget:** 5 printed pages (± 1), about 2,500–3,500 words including boxes
  (`spec/style_guide.md` §13). Exercises and solutions are extra (they print at the chapter end
  and in the back matter).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`, draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 2.2 | Expansion work and reversibility | 5 | Work against constant pressure; reversible change; isothermal reversible expansion of an ideal gas, *w* = −*nRT* ln(*V*<sub>f</sub>/*V*<sub>i</sub>); why the reversible path gives the most work | ∫d*x*/*x* = ln *x*; rules for logarithms; integral as area under *p*(*V*) |

- **Chapter idea ("Why it matters"):** every engine, battery and metabolism is bookkeeping of
  energy; the first law is that bookkeeping. (The chapter opener already exists in the stub
  `BT/src/ch02.tex`; do not rewrite it.)

## 2. Neighbors

None of these sections exists yet. Refer to them by number; do not re-teach what 2.1 covers,
and do not anticipate what 2.3–2.5 cover beyond a pointer.

| No. | Section | Will cover |
| --- | --- | --- |
| 2.1 (before) | Systems, work and heat | System and surroundings; work and heat as energy in transit (not content); the sign convention (work done **on** the system); internal energy; Δ*U* = *q* + *w*. Math note: state functions versus path-dependent quantities |
| 2.3 (after) | Heat capacity and enthalpy | Δ*U* = *q*<sub>*V*</sub>; enthalpy and Δ*H* = *q*<sub>*p*</sub>; *C*<sub>*V*</sub>, *C*<sub>*p*</sub>, *C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR*; temperature-dependent heat capacities |
| 2.4 | Adiabatic changes | Reversible adiabatic expansion of an ideal gas; *pV*<sup>*γ*</sup> = constant; adiabats versus isotherms |
| 2.5 | How internal energy and enthalpy depend on conditions | Total differentials of *U* and *H*; internal pressure; Joule–Thomson effect |

So 2.2 may use, without deriving: *w* as work done on the system, Δ*U* = *q* + *w*, the idea
that *q* and *w* depend on the path while *U* does not. That the internal energy of an ideal
gas depends only on temperature (so Δ*U* = 0 for an isothermal ideal-gas change, hence
*q* = −*w*) is not in the 2.1 outline row: if you use it, state it as a fact about ideal gases
with a one-sentence reason (no intermolecular forces; Section 1.2's molecular picture), and
note in `writer_note.md` that 2.1 or 2.5 must carry it.

## 3. Prerequisites the reader brings

- General chemistry: the ideal gas law, pressure as force per area, energy units (J, kJ).
- Chapter 1: *pV* = *nRT* and its rearrangements (Section 1.1); reading an integral as an area
  under a curve (Section 1.2 Math note, first use in the book); the molecular picture of a gas.
- Section 2.1 as above.
- Calculus taken but possibly forgotten (`spec/style_guide.md` §1, §5a). Chapter 0 is the
  refresher; refer to it as "Section 0.x" only if you name what it covers in the same sentence.

## 4. Notation for this section (`spec/notation.md`)

- *p*, *V*, *T*, *n*; *R* (gas constant); *w*, *q* (work and heat transferred **to** the
  system, §1); *U*, Δ*U*; molar quantities subscript m.
- Ideal-gas values carry superscript "id" if you need to mark them (§1).
- Not yet in `spec/notation.md`, but needed: the external (opposing) pressure, the initial and
  final states (the outline itself writes *V*<sub>f</sub>/*V*<sub>i</sub>, so i and f
  subscripts are approved). For the external pressure use *p*<sub>ex</sub> (IUPAC Green Book
  practice, upright subscript) and **propose it** in `writer_note.md`; do not edit
  `spec/notation.md` during the run (rule files are hashed for the run).
- Collisions (§8) that could bite here: none expected; *A* is Helmholtz energy elsewhere, so do
  not use *A* for the piston area (spell it out, or use *A* only if it never meets the Helmholtz
  energy in this section and say so in the note; prefer words).
- Logarithms: ln for natural logarithm, upright; e upright (§1 typography).

## 5. Registry values (`BT/registry/data.json`)

Available now: `constants` k_B, N_A, h (CODATA, with sources); *R* = *k*<sub>B</sub>*N*<sub>A</sub>
through `gas_constant()` in `BT/compute/registry.py`; `species` N2 molar mass. Nothing else.

The section's examples should not need substance data (an ideal gas needs only *n*, *T*, *p*,
*V*). Every number in the text, captions, alt text, long descriptions, exercises and
solutions comes from `compute/ch02/ch02_02.py` through `\val{key}`. Input conditions you
choose (an amount, a temperature, a pressure) are set once in the script and reach the text
through `\val` too. A physical value you need that is not in the registry is added to
`registry/data.json` with its source and recorded in `writer_note.md`; never typed.

## 6. Math to explain at first use (Math notes)

From the outline's math column; this is the book's first use of each:

1. ∫d*x*/*x* = ln *x* (the integral of 1/*x*). Show it as the area under 1/*x*, and why the
   constant cancels in a definite integral. Explain it in the flow, step by step, no "key equations" list.
2. Rules for logarithms: ln *a* − ln *b* = ln(*a*/*b*), ln(1/*x*) = −ln *x*, the sign of ln *x*
   for *x* > 1 and *x* < 1 (which fixes the sign of *w*).
3. The integral as the area under *p*(*V*): Section 1.2 introduced reading an integral as an
   area; here it becomes the work. Name 1.2 and build on it; do not re-teach it from zero.

Math notes are short (`spec/formatting.md`); a technique that needs more than four sentences
belongs in Chapter 0, with a pointer.

## 7. Reference sources to imitate for form, not content

- `BT/src/ch01.tex`: section heading and label, `\keyidea`, `\term`, figure with `\figimage`
  and `\val` alt text, Math note, derivation, worked example with `\step`, quick example,
  misconception box, exercises. Note: `ch01.tex` predates the "never type a number" rule in
  places (it has typed numbers in the text and solutions); do not imitate that.
- `BT/compute/ch01/ch01_02.py`: the compute script pattern (registry access, `Values`, figure
  style, palette, CSV, alt text and long description written as values).
- `BT/figures/src/carnot.tex` if you draw a *p*–*V* diagram in TikZ; a matplotlib plot from the
  compute script is preferred for a computed curve with shaded areas (work as area).
- Formatting of exercises and solutions: `BT/src/ch01.tex` (end) and `BT/src/solutions.tex`;
  rules in `spec/formatting.md` §10.

## 8. Files and labels

Write these (the stub and the wiring already exist):

| File | Contents |
| --- | --- |
| `BT/src/ch02_02.tex` | the section, starting with `\section{Expansion work and reversibility}\label{sec-ch02-work}` (it numbers as 2.2) |
| `BT/src/ch02_02_exercises.tex` | `\exgroup{sec-ch02-work}` and the exercises and problems |
| `BT/src/ch02_02_solutions.tex` | the `\solution{...}{...}` entries (input by `BT/src/solutions.tex` under Chapter 2) |
| `BT/compute/ch02/ch02_02.py` | every number; writes `BT/compute/out/ch02_02.tex` (`\opchemsetval` lines), figures and CSV |
| `BT/figures/` | figure PDF and SVG (and CSV for data plots); TikZ sources in `BT/figures/src/` |
| `work/ch02/02-02/draft/writer_note.md` | the writer's note |

- `BT/src/ch02.tex` (stub, do not edit except to add an `\input{compute/out/ch02_02}` line at
  its top, as `ch01.tex` does).
- Labels, hyphens only: `sec-ch02-…`, `eq-ch02-…`, `fig-ch02-…`, `tab-ch02-…`, `der-ch02-…`,
  `ex-ch02-…` (worked examples), `exr-ch02-…` (exercises and problems).
- `\val` keys start with `w22-` (for example `w22-wrev`, `w22-fig-alt`).
- Figure file names start with `ch02_02_`.
- If a needed semantic command does not exist, add it to both `BT/opchem-print.sty` and
  `BT/opchemhtml.sty.ltxml`, say so in the note, and keep it minimal.

## 9. Build and check (PowerShell, from `BT/`)

1. `python -I compute/ch02/ch02_02.py` (or `.\build_figures.ps1`, which runs every compute
   script and builds every TikZ figure in `figures/src/`).
2. `.\build_print.ps1`: tagged LuaLaTeX PDF `book_print.pdf`, then veraPDF; must end in
   PDF/UA-2 PASS (`isCompliant="true"` / PASS line).
3. `.\build_html.ps1`: LaTeXML HTML edition in `html/` (one page per section).
4. Accessibility audit: `tools/axe/HOW_TO_AUDIT.md` (axe-core in the browser pane, served by the
   `static` preview server on port 8765; zero violations at 320 px and desktop, details open
   and closed; no horizontal scrolling at 320 px). If you have no browser tools, say so in
   your report; the orchestrator runs the audit.
5. Look at the rendered figure (PDF page and SVG) before handing on.

## 10. Length and boxes

- 5 pages, about 2,500–3,500 words with boxes; do not pad.
- At most about four boxes; never two of the same type back to back. The outline asks for:
  a derivation (*w* = −*nRT* ln(*V*<sub>f</sub>/*V*<sub>i</sub>)), the Math notes of §6, a
  computed figure (work as area under *p*(*V*): constant external pressure versus reversible,
  for the same expansion), a worked example, a quick example, a misconception, exercises
  (4–8) with a math-skill item and problems (1–3), full worked solutions.
- Misconception to consider (choose a real one): "work is something a system contains", or
  "a gas expanding into a vacuum does work", or "the reversible path is the fast one".
