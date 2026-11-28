# Section packet: 2.4 Adiabatic changes

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s24/` (called SB below), a copy of
`book/` prepared by the orchestrator. Section 2.5 is written at the same time in its own
sandbox; the orchestrator merges both into `book/` afterward.

## 1. Assignment

- **Section:** 2.4 *Adiabatic changes*, Chapter 2 *The first law*.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor
  (`spec/style_guide.md` §13).
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 2.4 | Adiabatic changes | 4 | Reversible adiabatic expansion of an ideal gas; *pV*<sup>*γ*</sup> = constant; temperature change; adiabats versus isotherms (diesel engine, clouds) | Separating variables; integrating d*T*/*T* |

- **Chapter idea:** every engine, battery and metabolism is bookkeeping of energy; the first law
  is that bookkeeping. The opener is in `SB/src/ch02.tex`; do not rewrite it.

## 2. Neighbors

Sections 2.1–2.3 exist in SB (written and reviewed in the dress rehearsal), so their equations,
figures and derivations can be cited with `\ref`. Section 2.5 is written in parallel: in SB it is
a placeholder holding only its heading and label, so refer to it as
`Section~\ref{sec-ch02-dependence}` and never to its equations or figures.

- **2.1 Systems, work and heat** (`sec-ch02-systems`). Key idea, verbatim: "Energy crosses the
  boundary of a closed system only as heat or as work; the change in internal energy is their
  sum, $\Delta U=q+w$, although $q$ and $w$ themselves depend on the path." It defines (with
  `\term`) *adiabatic* (a wall that blocks heat; a system inside adiabatic walls can still
  exchange work), *diathermic*, *state function*, *internal energy*, the first law
  (`eq-ch02-sys-firstlaw`), and states that the internal energy of an ideal gas depends only on
  its temperature. Do not `\term` "adiabatic" again; term *adiabatic process* or *adiabat* if
  you need a new entry.
- **2.2 Expansion work and reversibility** (`sec-ch02-work`). Key idea, verbatim: "The work a gas
  does while expanding depends on the path; of all isothermal expansions between two states, the
  reversible one, during which the external pressure matches the gas pressure at every stage,
  yields the most work." Available: `eq-ch02-work` (*w* = −∫*p*<sub>ex</sub>d*V*),
  `eq-ch02-wconst` (*w* = −*p*<sub>ex</sub>Δ*V*), `eq-ch02-wrev` and `eq-ch02-wrev-p` (isothermal
  reversible work), `der-ch02-wrev`, `fig-ch02-work-area` (work as the area under *p*(*V*)); terms
  *reversible change*, *irreversible change*, *external pressure*. Its Math notes already explain
  ∫d*x*/*x* = ln *x*, the ratio rule ln *b* − ln *a* = ln(*b*/*a*), ln 1 = 0 and ln(1/*x*) = −ln *x*.
- **2.3 Heat capacity and enthalpy** (`sec-ch02-heatcap`). Key idea, verbatim: "Heat supplied at
  constant volume equals the change in internal energy and at constant pressure the change in
  enthalpy $H=U+pV$; the heat capacities are the slopes of $U$ and $H$ against temperature."
  Available: `eq-ch02-cap-qv`, `eq-ch02-cap-cv` (*C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub>,
  with the curly ∂ explained in one sentence), `eq-ch02-cap-h`, `eq-ch02-cap-qp`,
  `eq-ch02-cap-cp`, `eq-ch02-cap-cpcv` (*C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR*),
  `der-ch02-cap-cpcv`, `fig-ch02-cap-uh`, `fig-ch02-cap-gases`. It establishes
  *C*<sub>*V*,m</sub> = 3/2 *R* and *C*<sub>*p*,m</sub> = 5/2 *R* for a monatomic ideal gas,
  *C*<sub>*p*,m</sub> of N2 close to 7/2 *R* at room temperature (rotation adds *R*), and heat
  capacities that rise with temperature as vibrations take up energy. It does **not** define *γ*:
  you introduce it.
- **2.5 How internal energy and enthalpy depend on conditions** (`sec-ch02-dependence`,
  parallel): total differentials, partial-derivative rules, internal pressure, expansion
  coefficient and compressibility, the Joule–Thomson effect. Do not use partial-derivative rules
  beyond the notation 2.3 introduced, and do not discuss throttling or the Joule–Thomson effect.
- **Chapter 1** is being written in parallel and may exist only as a stub in SB: refer to it as
  plain text ("Section 1.1"), as Sections 2.1–2.3 do, not with `\ref`.
- **After:** Chapter 3 (thermochemistry). The Carnot cycle (Section 4.3) is chapters away; do
  not point to it (`spec/voice_textbook.md` §6.4).

## 3. Prerequisites the reader brings

General chemistry; Chapter 1 (ideal gas law, Section 1.1; the kinetic model, Section 1.2);
Sections 2.1–2.3 as above. Calculus taken but possibly forgotten (`spec/style_guide.md` §1,
§5a). Molecular rotation and vibration stay qualitative, as in 2.3 (no energy levels).

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *U*, *H*, *q*, *w*, *p*<sub>ex</sub>, *C*<sub>*V*</sub>,
*C*<sub>*p*</sub>, *C*<sub>*V*,m</sub>, *C*<sub>*p*,m</sub>, subscripts i and f (upright);
*γ* = *C*<sub>*p*,m</sub>/*C*<sub>*V*,m</sub>, the heat-capacity ratio (Chapter 2 only; the
activity coefficient *γ*<sub>B</sub> always carries a label); *q*<sub>rev</sub>,
*w*<sub>rev</sub>; đ*q*, đ*w* (provisional) if you need infinitesimal heat and work.

**Collisions to avoid:** do not write *c* for *C*<sub>*V*,m</sub>/*R* (the speed of light);
write the ratio out or use *γ* − 1 = *R*/*C*<sub>*V*,m</sub>. *k* is the rate constant and *a*,
*b* are the van der Waals constants: not for generic constants in a Math note. Altitude, the
acceleration of gravity and density are not in notation.md (*z* is the charge number, *h* the
Planck constant, *g* a later degeneracy): treat the cloud case through pressure ratios, with
altitudes in words and values through `\val`, or propose symbols in your note. Write a
compression ratio as *V*<sub>i</sub>/*V*<sub>f</sub>, not with a new letter. The polynomial
symbols *τ* and *c*<sub>0</sub> … *c*<sub>−2</sub> of Section 2.3 are still pending
(`spec/notation.md` §9): do not use them; assume constant heat capacities and check in the
compute script how much the result changes with the temperature dependence. Do not invent a
symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 2 by the registry agent; the keys for this section are listed in
`work/ch02/registry_values_2.4-2.5.md` (being written now; read it when you start). Likely needs:
heat capacities (or measured *γ*) of a monatomic gas, N2 or air and CO2; a typical diesel
compression ratio and the autoignition temperature of diesel fuel; pressures at altitude from a
standard atmosphere. A needed value that is missing is added by you to `SB/registry/data.json`
with its exact source and reported in your note; never typed. *R* comes from `gas_constant()` in
`SB/compute/registry.py`. Compute your own values with `s24-` keys; do not reuse the `s23-` keys
of Section 2.3.

## 6. Math to explain at first use

1. Separating variables: from *C*<sub>*V*</sub>d*T* = −*p*d*V* with *p* = *nRT*/*V*, gather every
   *T* on one side and every *V* on the other, then integrate each side between its own limits.
2. Integrating d*T*/*T*: already explained for d*x*/*x* in Section 2.2; do not explain it again
   (`spec/voice_textbook.md` §6.5), cite it in a clause. New and needed to reach
   *pV*<sup>*γ*</sup> = constant: the power rule, a number times ln *x* equals the logarithm of
   *x* raised to that number (state it with the actual exponent, *R*/*C*<sub>*V*,m</sub> or *γ*;
   a generic letter such as *α* would collide with the expansion coefficient of Section 2.5),
   and undoing a logarithm by exponentiating both sides.

Math notes are one to four sentences; never restate a step the derivation just took.

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
Read the parts of `ch02_01.tex` to `ch02_03.tex` you build on, so nothing is taught twice. The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch02_04.tex` | starts `\section{Adiabatic changes}\label{sec-ch02-adiabatic}` (numbers as 2.4) |
| `SB/src/ch02_04_exercises.tex` | starts `\exgroup{sec-ch02-adiabatic}`, then exercises and problems |
| `SB/src/ch02_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch02/ch02_04.py` | every number; writes `SB/compute/out/ch02_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch02_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch02/02-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `adi-`: `eq-ch02-adi-…`, `fig-ch02-adi-…`,
`tab-ch02-adi-…`, `ex-ch02-adi-…`, `der-ch02-adi-…`, `exr-ch02-adi-…`. `\val` keys start with
`s24-`. Do not edit the chapter file `SB/src/ch02.tex`, the placeholder for 2.5, Sections 2.1–2.3,
the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s24/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch02_04.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a Derivation: the reversible adiabatic change of an ideal gas, with the assumptions first
  (closed, ideal, reversible, *C*<sub>*V*,m</sub> constant), from Δ*U* = *w* through separation
  of variables to *T*<sub>f</sub>/*T*<sub>i</sub> = (*V*<sub>i</sub>/*V*<sub>f</sub>)<sup>*R*/*C*<sub>*V*,m</sub></sup>
  and, with Eq. `eq-ch02-cap-cpcv`, to *pV*<sup>*γ*</sup> = constant; dimensions checked;
- a computed figure: an adiabat and an isotherm through the same initial state on a *p*–*V*
  diagram, the adiabat steeper by the factor *γ* (one message: why it is steeper);
- a Worked example: the temperature of air at the end of a diesel compression stroke, set against
  the autoignition temperature of the fuel;
- a Common misconception, worded as the wrong idea: "Many students expect the temperature to
  stay constant in an adiabatic process, because no heat flows", whereas with *q* = 0 the work
  changes *U*, and so *T*;
- an In practice box on rising air: a parcel cools as the pressure falls, through
  *T*<sub>f</sub>/*T*<sub>i</sub> = (*p*<sub>f</sub>/*p*<sub>i</sub>)<sup>*R*/*C*<sub>*p*,m</sub></sup>,
  until water vapor condenses into cloud; or a Quick example with *γ* of a monatomic and a
  diatomic gas against measured values.

Note that Δ*U* = *C*<sub>*V*</sub>Δ*T* = *w* holds for any adiabatic change of an ideal gas,
reversible or not; an irreversible adiabatic expansion against a constant external pressure makes
a good problem that contrasts with the reversible one. Exercises 4–8, including a math-skill item
(separating variables, or the power rule for logarithms), and problems 1–3, each with a full
worked solution whose numbers come from the compute script.
