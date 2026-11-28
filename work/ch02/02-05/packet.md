# Section packet: 2.5 How internal energy and enthalpy depend on conditions

Sprint wave 1, built 2026-11-11 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`; you work only in your sandbox `sandboxes/s25/` (called SB below), a copy of
`book/` prepared by the orchestrator. Section 2.4 is written at the same time in its own
sandbox; the orchestrator merges both into `book/` afterward.

## 1. Assignment

- **Section:** 2.5 *How internal energy and enthalpy depend on conditions*, Chapter 2 *The first
  law*, the last section of the chapter.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions. Not a floor
  (`spec/style_guide.md` §13). The scope is wide for 4 pages: each Math note short, one
  derivation, at most two figures.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 2.5 | How internal energy and enthalpy depend on conditions | 4 | Total differentials of *U* and *H*; internal pressure; expansion coefficient and isothermal compressibility; the Joule–Thomson effect and gas liquefaction | Partial derivatives; exact differentials; chain, inverse and cyclic rules |

- **Chapter idea:** every engine, battery and metabolism is bookkeeping of energy; the first law
  is that bookkeeping. The opener is in `SB/src/ch02.tex`; do not rewrite it.

## 2. Neighbors

Sections 2.1–2.3 exist in SB (written and reviewed in the dress rehearsal), so their equations,
figures and derivations can be cited with `\ref`. Section 2.4 is written in parallel: in SB it is
a placeholder holding only its heading and label, so refer to it as
`Section~\ref{sec-ch02-adiabatic}` and never to its equations or figures.

- **2.1 Systems, work and heat** (`sec-ch02-systems`). Key idea, verbatim: "Energy crosses the
  boundary of a closed system only as heat or as work; the change in internal energy is their
  sum, $\Delta U=q+w$, although $q$ and $w$ themselves depend on the path." It defines
  *adiabatic* and *diathermic* walls, *state function* (with a Math note: Δ*U* depends only on
  the end states, ∮d*U* = 0, no Δ*q* or Δ*w*), *internal energy*, the first law
  (`eq-ch02-sys-firstlaw`), and states that the internal energy of an ideal gas depends only on
  its temperature, while in a real gas it also changes with volume because of the attractions
  between molecules. Build on that sentence; do not repeat it.
- **2.2 Expansion work and reversibility** (`sec-ch02-work`). Key idea, verbatim: "The work a gas
  does while expanding depends on the path; of all isothermal expansions between two states, the
  reversible one, during which the external pressure matches the gas pressure at every stage,
  yields the most work." Available: `eq-ch02-work`, `eq-ch02-wconst` (*w* = −*p*<sub>ex</sub>Δ*V*,
  which you need for the work at the two pistons of a throttling experiment), `eq-ch02-wrev`.
  Its exercises already treat expansion into a vacuum (*p*<sub>ex</sub> = 0, *w* = 0).
- **2.3 Heat capacity and enthalpy** (`sec-ch02-heatcap`). Key idea, verbatim: "Heat supplied at
  constant volume equals the change in internal energy and at constant pressure the change in
  enthalpy $H=U+pV$; the heat capacities are the slopes of $U$ and $H$ against temperature."
  Available: `eq-ch02-cap-cv` (*C*<sub>*V*</sub> = (∂*U*/∂*T*)<sub>*V*</sub>), `eq-ch02-cap-h`,
  `eq-ch02-cap-cp` (*C*<sub>*p*</sub> = (∂*H*/∂*T*)<sub>*p*</sub>), `eq-ch02-cap-cpcv`
  (*C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR*), `der-ch02-cap-cpcv`. Section 2.3 introduced the
  curly ∂ in one sentence ("mark a derivative taken while the volume stays fixed") and left
  partial derivatives proper to this section. Its Math note explains the derivative as a slope.
- **2.4 Adiabatic changes** (`sec-ch02-adiabatic`, parallel): reversible adiabatic expansion of
  an ideal gas, *γ*, *pV*<sup>*γ*</sup> = constant. Do not teach it. The throttling experiment is
  insulated, so *q* = 0 there, which you can state with the adiabatic wall of Section 2.1; you do
  not need *γ*.
- **Chapter 1** is being written in parallel and may exist only as a stub in SB: refer to it as
  plain text ("Section 1.3"), as Sections 2.1–2.3 do, not with `\ref`. Useful there: the
  compression factor and the forces between molecules (1.3), the van der Waals equation (1.4).
- **After:** Chapter 3 (thermochemistry). **Section 5.2 completes the Joule–Thomson argument**
  with the Maxwell relations, the thermodynamic equation of state and the internal pressure of a
  van der Waals gas, and its Math note is the equality of mixed second derivatives. So here: no
  Maxwell relations, no (∂*H*/∂*p*)<sub>*T*</sub> = *V* − *T*(∂*V*/∂*T*)<sub>*p*</sub>, no
  derivation of the internal pressure of a van der Waals gas, and no cross-derivative test for
  exactness (say in your note if you find you need it). Values of the Joule–Thomson coefficient
  and the inversion temperature come from measurement (registry). At most one forward pointer,
  and a pointer to Chapter 5 means little at this point (`spec/voice_textbook.md` §6.4); prefer
  none.

## 3. Prerequisites the reader brings

General chemistry; Chapter 1 (ideal and real gases); Sections 2.1–2.3 as above. Calculus taken,
multivariable calculus possibly never seen: this section is where partial derivatives are taught
(`spec/style_guide.md` §1, §5a).

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *U*, *H*, *q*, *w*, *V*<sub>m</sub>, *C*<sub>*V*</sub>,
*C*<sub>*p*</sub>, *C*<sub>*V*,m</sub>, *C*<sub>*p*,m</sub>, subscripts i and f; expansion
coefficient *α* and isothermal compressibility *κ*<sub>*T*</sub>; Joule–Thomson coefficient
*μ*<sub>JT</sub> (always with the subscript, because *μ*<sub>B</sub> is the chemical potential);
đ*q*, đ*w* for inexact differentials (provisional, `spec/notation.md` §3).

**Not in notation.md; propose in your note:** the internal pressure *π*<sub>*T*</sub> =
(∂*U*/∂*V*)<sub>*T*</sub> (IUPAC usage; distinct from the osmotic pressure *Π* of Chapter 7, and
the constant π also appears in the book); the inversion temperature (write it in words, or
propose a symbol). Avoid naming the isothermal Joule–Thomson coefficient; write
(∂*H*/∂*p*)<sub>*T*</sub>.

**Collisions to avoid:** *κ* without subscript is the thermal conductivity (Part II); *α* is the
expansion coefficient throughout this section, so no generic *α* elsewhere in it. *a* and *b* are
the van der Waals constants: do not use them as generic constants in a Math note. Generic
variables *x*, *y*, *z* are fine in Math notes on partial derivatives. The polynomial symbols *τ*
and *c*<sub>0</sub> … *c*<sub>−2</sub> of Section 2.3 are still pending (§9): do not use them.
Do not invent a symbol silently and do not edit `spec/`.

## 5. Registry values (`SB/registry/data.json`)

Filled for Chapter 2 by the registry agent; the keys for this section are listed in
`work/ch02/registry_values_2.4-2.5.md` (being written now; read it when you start). Likely needs:
Joule–Thomson coefficients of N2 (or air), CO2, He and H2 near room temperature and low
pressure; their inversion temperatures; *α* and *κ*<sub>*T*</sub> of liquid water (and perhaps
another liquid or a solid) near 298 K; *C*<sub>*p*,m</sub> of N2. A needed value that is missing
is added by you to `SB/registry/data.json` with its exact source (NIST Chemistry WebBook fluid
data or CRC Handbook table, with conditions) and reported in your note; never typed. *R* comes
from `gas_constant()` in `SB/compute/registry.py`. Every number, including alt text and
solutions, reaches the text through `\val{s25-…}` from `compute/ch02/ch02_05.py`.

## 6. Math to explain at first use

1. Partial derivatives: the slope with respect to one variable while the others are held fixed;
   the subscript matters ((∂*U*/∂*T*)<sub>*V*</sub> and (∂*U*/∂*T*)<sub>*p*</sub> differ for a
   real gas).
2. Total differential: d*U* = (∂*U*/∂*T*)<sub>*V*</sub>d*T* + (∂*U*/∂*V*)<sub>*T*</sub>d*V*, small
   changes in each variable add.
3. Exact differentials: the total differential of a state function, whose integral depends only
   on the end points (ties to 2.1's state-function Math note; do not restate it); đ*q* and đ*w*
   are not exact.
4. Chain, inverse and cyclic rules, each at the place it is used. The cyclic rule carries a
   minus sign, (∂*x*/∂*y*)<sub>*z*</sub>(∂*y*/∂*z*)<sub>*x*</sub>(∂*z*/∂*x*)<sub>*y*</sub> = −1,
   which students drop; it gives (∂*p*/∂*T*)<sub>*V*</sub> = *α*/*κ*<sub>*T*</sub> and
   (∂*H*/∂*p*)<sub>*T*</sub> = −*C*<sub>*p*</sub>*μ*<sub>JT</sub>.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (the reviewed pilot section), `book/src/ch02_02_exercises.tex`,
`book/src/ch02_02_solutions.tex`, `book/compute/ch02/ch02_02.py`; for figures whose alt text and
long description carry numbers, `book/src/ch02_03.tex` (`\figimage{…}{\val{…-alt}}{\val{…-long}}`).
Read the parts of `ch02_01.tex` to `ch02_03.tex` you build on, so nothing is taught twice. The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from 2.2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch02_05.tex` | starts `\section{How internal energy and enthalpy depend on conditions}\label{sec-ch02-dependence}` (numbers as 2.5) |
| `SB/src/ch02_05_exercises.tex` | starts `\exgroup{sec-ch02-dependence}`, then exercises and problems |
| `SB/src/ch02_05_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch02/ch02_05.py` | every number; writes `SB/compute/out/ch02_05.tex`, figures, CSV |
| `SB/figures/` | figures named `ch02_05_*`; TikZ sources in `SB/figures/src/` |
| `work/ch02/02-05/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `dep-`: `eq-ch02-dep-…`, `fig-ch02-dep-…`,
`tab-ch02-dep-…`, `ex-ch02-dep-…`, `der-ch02-dep-…`, `exr-ch02-dep-…`. `\val` keys start with
`s25-`. Do not edit the chapter file `SB/src/ch02.tex`, the placeholder for 2.4, Sections 2.1–2.3,
the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS); `.\build_html.ps1`. Then the
axe audit of `tools/axe/HOW_TO_AUDIT.md` in the browser pane: the `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT, so your pages are at
`http://localhost:8770/sandboxes/s25/html/index.html`. If nothing answers, start the `static`
preview server; never stop a server you did not start. Audit only the pages of your own section
and the chapter page. Run `python -X utf8 -I tools/prose_stats.py SB/src/ch02_05.tex` and meet
`spec/voice_textbook.md` §6. Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wait for every build to finish before reporting. Render every figure and look
at it.

## 10. Boxes and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a Derivation: a gas pushed through a porous plug in an insulated pipe has constant enthalpy
  (*q* = 0; work *p*<sub>i</sub>*V*<sub>i</sub> on one side and −*p*<sub>f</sub>*V*<sub>f</sub> on
  the other; so *H*<sub>f</sub> = *H*<sub>i</sub>), with a TikZ schematic of the apparatus
  (`spec/voice_textbook.md` §6.3: draw the mechanism);
- a Worked example: the pressure that builds up when a liquid that fills a sealed rigid container
  is warmed by a few kelvin, from (∂*p*/∂*T*)<sub>*V*</sub> = *α*/*κ*<sub>*T*</sub> and registry
  data for water; or the temperature drop of nitrogen throttled through a stated pressure drop,
  from *μ*<sub>JT</sub> (state that *μ*<sub>JT</sub> is taken as constant);
- a Common misconception, worded as the wrong idea: "Many students take the cooling of a gas in
  the Joule–Thomson experiment to be the same effect as the cooling in a free expansion", whereas
  an ideal gas shows no temperature change in either, and the Joule–Thomson effect measures the
  enthalpy's dependence on pressure in a steady flow, not an expansion into a vacuum; a second
  candidate is that every gas cools when it expands, while hydrogen and helium warm on throttling
  at room temperature, above their inversion temperatures;
- an In practice box: gas liquefaction by repeated throttling with counterflow cooling (the Linde
  process), with one number from the registry; names and dates of the inventors only with a
  registry source.

Possible but optional, if the length allows: *α* = 1/*T* and *κ*<sub>*T*</sub> = 1/*p* for an
ideal gas (a good Quick example or math-skill exercise), and the general
*C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *αV*(*p* + *π*<sub>*T*</sub>), which needs only the chain
rule and reduces to `eq-ch02-cap-cpcv` for an ideal gas. Exercises 4–8, including a math-skill
item (verifying the cyclic rule for *p* = *nRT*/*V*, or forming a total differential), and
problems 1–3, each with a full worked solution whose numbers come from the compute script.
