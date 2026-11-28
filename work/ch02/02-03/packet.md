# Section packet: 2.3 Heat capacity and enthalpy

Dress rehearsal `rehearsal-2.1-2.3`, built 2026-11-11 by the orchestrator, following
`agents/context_packet.md`. Paths are relative to `open_pchem_textbook/`. Your build sandbox is
`design_samples/book_test_s23/` (called SB below); Section 2.1 is written in parallel in another
sandbox, and the orchestrator merges both into the test book afterward.

## 1. Assignment

- **Section:** 2.3 *Heat capacity and enthalpy*, Chapter 2 *The first law*.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor: stop when
  the scope is covered (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 2.3 | Heat capacity and enthalpy | 4 | Δ*U* = *q*<sub>*V*</sub>; enthalpy and Δ*H* = *q*<sub>*p*</sub>; *C*<sub>*V*</sub>, *C*<sub>*p*</sub> and *C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR*; temperature-dependent heat capacities | Derivative as a slope; integrating a polynomial |

- **Chapter idea:** every engine, battery and metabolism is bookkeeping of energy; the first law
  is that bookkeeping. The opener is in the stub `SB/src/ch02.tex`; do not rewrite it.

## 2. Neighbors

- **2.1 Systems, work and heat (being written in parallel):** system and surroundings; work and
  heat as energy in transit; sign convention (work done on the system); internal energy;
  Δ*U* = *q* + *w*; state functions versus path-dependent quantities. Refer to it by number.
- **2.2 Expansion work and reversibility (exists, reviewed by the editor-in-chief):**
  `design_samples/book_test/src/ch02_02.tex`. Key idea: "The work a gas does while expanding
  depends on the path; of all isothermal expansions between two states, the reversible one,
  during which the external pressure matches the gas pressure at every stage, yields the most
  work." It gives *w* = −*p*<sub>ex</sub>Δ*V* at constant external pressure (Eq. 2.2 in that
  section; refer to it as "Section 2.2", not by equation number, since numbers will change when
  2.1 is added) and states that the internal energy of an ideal gas depends only on *T*.
- **2.4 Adiabatic changes (after):** uses *C*<sub>*V*</sub> and γ; do not anticipate beyond a pointer.

## 3. Prerequisites the reader brings

General chemistry (specific heat, calorimetry with *q* = *mc*Δ*T*, exothermic and endothermic);
Chapter 1 (ideal gas law); Sections 2.1 and 2.2 as above. Calculus taken but possibly
forgotten (`spec/style_guide.md` §1, §5a).

## 4. Notation (`spec/notation.md`)

*U*, *H*, *q*, *w*, *C*<sub>*p*</sub>, *C*<sub>*V*</sub>, molar *C*<sub>*p*,m</sub>, *C*<sub>*V*,m</sub>;
*q*<sub>*V*</sub>, *q*<sub>*p*</sub> are not listed: propose them in your note. **Collision to
avoid:** the usual empirical form *C*<sub>*p*,m</sub> = *a* + *bT* + *c*/*T*² reuses *a* and *b*,
which are the van der Waals constants (§3). Choose a form that does not collide (for example
coefficients with a different letter, or the NIST Shomate form with its own letters) and propose
the symbols in your note. Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Available: constants k_B, N_A, h (*R* through `gas_constant()` in `SB/compute/registry.py`), N2
molar mass. This section needs heat-capacity data (for example *C*<sub>*p*,m</sub> of N2, CO2 or
H2O(g) at 298 K and temperature-dependent coefficients). Add each value to
`SB/registry/data.json` with its source (NIST Chemistry WebBook or CRC Handbook, with the exact
page or table and the valid temperature range) and record it in your note; the numbers checker
verifies every source. Every number reaches the text through `\val{key}` from
`compute/ch02/ch02_03.py`.

## 6. Math to explain at first use

1. The derivative as a slope (*C* = d*q*/d*T* read as the slope of heat against temperature;
   *C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub> can be stated as the slope of *U* against *T* at constant
   volume; partial derivatives proper come in Section 2.5, so keep the notation light).
2. Integrating a polynomial (the heat to warm a gas when *C*<sub>*p*,m</sub> depends on *T*).
Math notes are short; a technique that needs more than four sentences belongs in Chapter 0.

## 7. References to imitate for form, not content

`design_samples/book_test/src/ch02_02.tex` (the reviewed pilot section), its compute script
`design_samples/book_test/compute/ch02/ch02_02.py`, exercises and solutions files. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch02_03.tex` | starts `\section{Heat capacity and enthalpy}\label{sec-ch02-heatcap}` (numbers as 2.3) |
| `SB/src/ch02_03_exercises.tex` | `\exgroup{sec-ch02-heatcap}`, exercises and problems |
| `SB/src/ch02_03_solutions.tex` | `\solution{...}{...}` entries |
| `SB/compute/ch02/ch02_03.py` | every number; writes `SB/compute/out/ch02_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch02_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch02/02-03/draft/writer_note.md` | your note |

Labels, hyphens only, and unique across Chapter 2: start the free part with `cap-`
(`eq-ch02-cap-enthalpy`, `fig-ch02-cap-…`, `ex-ch02-cap-…`, `exr-ch02-cap-…`). `\val` keys start
with `s23-`. Do not edit the stub `SB/src/ch02.tex`, the style files (`opchem-print.sty`,
`book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`) or anything outside SB except your note;
if you need a new command, say so in the note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`; axe audit
as in `tools/axe/HOW_TO_AUDIT.md` with the browser pane: a server on port 8765 serves
`TEST DELETE ME/`, so your pages are at
`http://localhost:8765/open_pchem_textbook/design_samples/book_test_s23/html/` (if nothing
answers, start the `static` preview server; never stop a server you did not start). Run
`python -X utf8 -I tools/prose_stats.py SB/src/ch02_03.tex` and meet `spec/voice_textbook.md` §6.

## 10. Boxes

At most about four; never two of the same type back to back. Likely: a computed figure (for
example *C*<sub>*p*,m</sub> against *T* for two gases, or *U* and *H* against *T*), a worked example
(heat to warm a gas at constant pressure with a temperature-dependent *C*<sub>*p*,m</sub>), a short
derivation of *C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR* for an ideal gas, a misconception (enthalpy
is not "heat content"; Δ*H* = *q* only at constant pressure with expansion work alone).
Exercises 4–8 with a math-skill item, problems 1–3, full worked solutions.
