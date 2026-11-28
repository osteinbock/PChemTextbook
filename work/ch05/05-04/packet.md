# Section packet: 5.4 Chemical potential and fugacity

Chapter 5 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited (Chapter 3 is merged; its chapter editor is
still polishing it) and Chapter 4 is being written; you work only in your sandbox `sandboxes/s54/`
(called SB below), a copy of `book/` prepared by the orchestrator. Sections 5.1, 5.2 and 5.3 are
written at the same time in `sandboxes/s51/`, `s52/` and `s53/`; the orchestrator merges all four
into `book/` afterward. In SB, Chapters 1–3 are real; Chapter 4 may still be heading-only
placeholders.

## 1. Assignment

- **Section:** 5.4 *Chemical potential and fugacity*, Chapter 5 *Gibbs energy and the fundamental
  relations*, the last section of the chapter.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 800 words on the chemical potential of a pure substance (definition, *μ*<sub>B</sub>
  = *G*<sub>m</sub>, its meaning as the quantity that decides where matter goes, the ideal-gas
  form); 800 on fugacity and the fugacity coefficient (definition, the limit *p* → 0, what the
  standard state of a gas now means); 1,000 on ln *φ* from the compression factor (Derivation, Math
  note, the virial result, its sign from attractions and repulsions); 600 on what fugacity changes
  in practice (the In practice box), boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 5.4 | Chemical potential and fugacity | 4 | Chemical potential of a pure substance; fugacity and fugacity coefficient of a real gas, linked to the virial coefficients of Section 1.3 | Integrating *Z* − 1 over ln *p* |

- **Chapter idea** (the opener stub `SB/src/ch05_opener.tex`, written by the orchestrator; do not
  edit it): "One function, the Gibbs energy, tells whether a reaction can run at constant
  temperature and pressure and how much useful work it can deliver, from a fuel cell to a
  muscle." This section turns *G* per mole into the chemical potential, the quantity Chapters 6–8
  will equate across phases, mixtures and reactions, and gives real gases their own correct
  version of it. It closes the chapter and is the bridge to the rest of Part I.

## 2. Neighbors

**Who owns what in Chapter 5.** All four sections are written at the same time. In SB, Sections
5.1, 5.2 and 5.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch05-gibbs}`, `Section~\ref{sec-ch05-maxwell}` and
`Section~\ref{sec-ch05-gtp}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| *A*, *G*; spontaneity at constant *T*, *p*; Δ*G* = Δ*H* − *T*Δ*S*; Δ<sub>f</sub>*G*° | 5.1 |
| d*G* = *V* d*p* − *S* d*T* (closed system, fixed composition); natural variables; Maxwell relations; *π*<sub>*T*</sub>; Joule–Thomson | 5.2 |
| (∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz; **the ideal-gas *G*<sub>m</sub> = *G*<sub>m</sub>° + *RT* ln(*p*/*p*°)**; liquids and solids | 5.3 |
| **Chemical potential of a pure substance, *μ*<sub>B</sub> = (∂*G*/∂*n*<sub>B</sub>)<sub>*T*,*p*</sub> = *G*<sub>m</sub>; the term *μ*<sub>B</sub> d*n*<sub>B</sub> for a pure substance whose amount changes; matter moves toward lower *μ*<sub>B</sub> (one example with one gas); *μ*<sub>B</sub> = *μ*<sub>B</sub>° + *RT* ln(*p*/*p*°) for an ideal gas; fugacity *f* and fugacity coefficient *φ* = *f*/*p*; *RT* ln *φ* as the real-gas share of *μ*<sub>B</sub>; ln *φ* = ∫(*Z* − 1) d ln *p*; ln *φ* ≈ *B*′*p* = *Bp*/*RT* and its van der Waals form; *φ* from measured *Z*** | **5.4** |

So in this section: take the ideal-gas *G*<sub>m</sub> from Section 5.3 and d*G* = *V* d*p* − *S*
d*T* from Section 5.2, citing them by section number (display them unnumbered where you need them;
do not re-derive them). Your new equations, numbered: the definition of *μ*<sub>B</sub> (suggested
`eq-ch05-fug-mu`), the ideal-gas *μ*<sub>B</sub> (`eq-ch05-fug-muid`), the definition of fugacity
(`eq-ch05-fug-f`), *φ* = *f*/*p* (`eq-ch05-fug-phi`), the integral for ln *φ*
(`eq-ch05-fug-lnphi`) and its virial form (`eq-ch05-fug-virial`); Chapters 6–8 will cite them.

**What not to do here.** Pure substances only: no mixtures, partial molar quantities,
Gibbs–Duhem or mole-fraction terms in *μ* (Chapter 7, Section 7.1). No phase equilibrium: do not
equate the *μ*<sub>B</sub> of a liquid and its vapor, plot *μ*<sub>B</sub> against *T* for
several phases, or use vapor pressure (Chapter 6, Sections 6.2–6.3; the outline gives 6.2 "Equal
chemical potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope
*V*<sub>m</sub>)", so state those slopes for *μ*<sub>B</sub> in one sentence at most, as a
consequence of Section 5.3, and leave their use to Chapter 6). No reaction quotients or *K*: that
fugacities replace pressures in the equilibrium constant of a gas reaction is one sentence at
most, as the forward pointer (Chapter 8). Activity is Chapter 7's word; do not introduce it.

- **5.1 Helmholtz and Gibbs energies** (`sec-ch05-gibbs`, parallel), outline row: "Criteria for
  spontaneity at constant *T*, *V* and at constant *T*, *p*; maximum work and maximum
  non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; standard Gibbs energies of formation", Math note
  "Legendre transform in words (changing the natural variables)".
- **5.2 The fundamental equations and Maxwell relations** (`sec-ch05-maxwell`, parallel), outline
  row: "d*U*, d*H*, d*A*, d*G* in their natural variables; Maxwell relations; the thermodynamic
  equation of state; internal pressure of a van der Waals gas", Math note "Equality of mixed
  second derivatives". It also uses *B* = *b* − *a*/*RT*, for the Joule–Thomson coefficient; your
  ln *φ* and its *μ*<sub>JT</sub> are independent uses of the same Chapter 1 result, and neither
  needs the other.
- **5.3 How Gibbs energy depends on temperature and pressure** (`sec-ch05-gtp`, parallel), outline
  row: "(∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz
  equation; *G* of an ideal gas, *G*° + *RT* ln(*p*/*p*°); liquids and solids", Math note
  "Derivative of a quotient". It is told to leave the real-gas difference ∫(*V*<sub>m</sub> −
  *RT*/*p*) d*p* to you.

**Chapter 4** (being written now; cite only by section label, if at all): 4.1
(`sec-ch04-spontaneous`) Δ*S*<sub>tot</sub> ≥ 0, the reason matter flows toward lower
*μ*<sub>B</sub> at constant *T* and *p*; 4.4 (`sec-ch04-thirdlaw`) numerical integration of data by
trapezoids (its Math note), which your integral of measured *Z* reuses.

**Chapters 1 and 3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.3 Real gases and the compression factor (`sec-ch01-real`): "The compression factor
  $Z=p\Vm/RT$ measures how far a real gas departs from the ideal gas law; attractions between
  molecules push $Z$ below 1, and repulsions push it above 1." **The outline's backward link**:
  *Z* (`eq-ch01-rea-z`), the virial expansion in 1/*V*<sub>m</sub> (`eq-ch01-rea-virial`) and in
  *p* (`eq-ch01-rea-virialp`), *B*′ = *B*/*RT* and *C*′ = (*C* − *B*<sup>2</sup>)/(*RT*)<sup>2</sup>
  (`eq-ch01-rea-bprime`, Derivation `der-ch01-rea-bprime`), `tab-ch01-rea-b` (*B* at 300 K for six
  gases), `fig-ch01-rea-z` (*Z* against *p*), the Boyle temperature, and the Worked example
  `ex-ch01-rea-methane` (methane in a steel cylinder), which you may revisit with its fugacity.
- 1.4 The van der Waals equation and the critical point (`sec-ch01-vdw`): *B* = *b* − *a*/*RT*
  (`eq-ch01-vdw-B`) and *T*<sub>B</sub> = *a*/(*Rb*).
- 3.1 Transition and reaction enthalpies (`sec-ch03-transitions`): the standard state of a gas is
  "the pure gas at $p^\circ$ behaving as an ideal gas. This state is hypothetical, because no real
  gas behaves ideally at $p^\circ$." You can now say exactly what that state is and why it is
  chosen: *μ*<sub>B</sub>° is the chemical potential the gas would have at *p*° if it stayed
  ideal, which is fixed by the gas's behavior at low pressure, where every gas is ideal; the real
  gas reaches *μ*<sub>B</sub>° where *f* = *p*°, but that real state differs from the standard
  state in its other properties (say this in one sentence; it is the subtle point). Cite 3.1; do
  not repeat its plimsoll remark.

**After this section (forward links).** Chapter 6 equates chemical potentials across phases;
Chapter 7 defines *μ*<sub>B</sub> in mixtures, then activity; Chapter 8 writes Δ<sub>r</sub>*G* =
Σ*ν*<sub>B</sub>*μ*<sub>B</sub> and uses fugacities for gas equilibria at high pressure (ammonia
synthesis, 8.4). At most one forward pointer outside Chapter 5 (`spec/voice_textbook.md` §6.4):
the natural one is "Chapters 6 to 8 build on *μ*<sub>B</sub>" in a sentence, or the ammonia
pointer, not both. Pointers to Sections 5.1–5.3 are fine, one or two.

## 3. Prerequisites the reader brings

General chemistry: "chemical potential" probably not at all; "fugacity" not at all. Chapter 1:
*Z*, the virial expansions, *B* and its sign, the Boyle temperature; the series expansion Math note
of 1.3 (which gives *φ* ≈ 1 + *B*′*p* if you want it); 1.2's picture of an integral as an area.
Chapter 2: ∫d*x*/*x* = ln *x* (2.2). Section 5.2: d*G* = *V* d*p* − *S* d*T*. Section 5.3:
(∂*G*/∂*p*)<sub>*T*</sub> = *V* and the ideal-gas *G*<sub>m</sub>.

## 4. Notation (`spec/notation.md`)

**Listed:** *μ*<sub>B</sub>, the chemical potential of species B, **always with a species label**
(notation.md §3 and §8: a bare *μ* is the reduced mass of Part III; *μ*<sub>JT</sub> is Section
2.5's Joule–Thomson coefficient, which Section 5.2 uses in this chapter). For a pure substance
write *μ*<sub>B</sub> for a generic substance B (`\mu_\mathrm{B}`), and the formula as the label
for a named one (`\mu_\mathrm{N_2}`), as Section 3.1 writes *ν*<sub>CH<sub>4</sub></sub>; the
standard chemical potential is *μ*<sub>B</sub>° (`\mu_\mathrm{B}^\circ`). *f*, *φ*: fugacity and
fugacity coefficient (§3), plain, because each example concerns one pure gas; write *φ* as
`\varphi` (the curly φ that notation.md prints; with unicode-math `\phi` gives the straight ϕ), and
check that both editions show the same glyph. *Z*, *B*, *C*, *B*′, *C*′ (§3, as Section 1.3 writes
them); *a*, *b*; *T*<sub>B</sub>; *G*, *G*<sub>m</sub>, *G*<sub>m</sub>°; *n*<sub>B</sub> for the
amount of B; *p*° = 1 bar; *V*<sub>m</sub> (`\Vm`).

**Not settled in notation.md; follow these and mention them in your note:** do not use the
superscript \* for "pure substance" (it is not in notation.md, and Chapter 7, where pure and mixed
states first meet, will decide it). If you need the ideal-gas value of a quantity, use the
superscript id of notation.md §1 (*V*<sub>m</sub><sup>id</sup> = *RT*/*p*,
*μ*<sub>B</sub><sup>id</sup>), never °. Section 6.2's outline row writes a bare *μ*; that is the
outline's shorthand, not a precedent: follow notation.md.

**Collisions:** *f* is the fugacity here; Section 1.2 used *f*(*v*) for the speed distribution
(different chapter, no conflict), but in this section the subscript f means "final" and
Δ<sub>f</sub> "formation": never write *f*<sub>f</sub> or *f*<sub>i</sub>; for two states use
*p*<sub>1</sub>, *p*<sub>2</sub> and *f*(*p*<sub>1</sub>), or words. *φ* has no other meaning in
Part I. *B* is the second virial coefficient **and** the generic species label in
*μ*<sub>B</sub>: in any equation that contains both, name the gas instead of writing B as a label
(write *μ*<sub>N<sub>2</sub></sub> next to *B*, or "the chemical potential of the gas" in words),
because a reader cannot tell the subscript species B from the coefficient B. This is the collision
most likely to slip through; check every display. *C* is the third virial coefficient (never a heat
capacity without subscript). *A* is the Helmholtz energy only. *γ* is Chapter 2 only (and
*γ*<sub>B</sub>, the activity coefficient, is Chapter 7's).

**Terms** (`\term` once each): chemical potential, fugacity, fugacity coefficient. Do not
`\term` compression factor, virial coefficient, Boyle temperature (1.3), standard state (3.1),
Gibbs energy (5.1). "Escaping tendency" may appear once in quotation marks as a description, not
as a term (`spec/voice_textbook.md` §1 rule 11).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 5 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch05/registry_values.md`, and the
registry agent's numbers check is `work/ch05/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Already in the registry: NIST isotherms at 300 K from 1 to
600 bar for nitrogen, methane, hydrogen, helium and carbon dioxide (`species.<gas>.isotherm_300K`,
amount density against pressure; *Z* = *p*/(*ρRT*) as the entry's `derive` note says), low-pressure
isotherms of nitrogen and argon for *B*(*T*), and the critical constants from which *a* and *b*
follow. Read the entries' notes: `eos_R_note` (reduce NIST data with that entry's *R*, not
CODATA's) and `phase_note` (NIST's phase labels above *T*<sub>c</sub>). Carbon dioxide at 300 K is
below its critical temperature and liquefies in the table's range: integrate only gases that stay
in one phase (nitrogen, methane, hydrogen, helium at 300 K), or stop below the vapor pressure and
say why in one clause, without treating the transition. For the In practice box, *Z* of hydrogen at
the pressure and temperature of a vehicle tank (NIST, with the rated pressure from a cited standard
or manufacturer document), if the registry supplies them; otherwise the 300 K isotherm up to
600 bar and words for the application. *R* comes from `gas_constant()` in `SB/compute/registry.py`.
A needed value that is missing is added by you to `SB/registry/data.json` with its exact source
(NIST Chemistry WebBook fluid tables with URL and conditions) and reported in your note; never
typed.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s54-…}` from `compute/ch05/ch05_04.py`. The script integrates the measured
(*Z* − 1)/*p* by trapezoids from the lowest measured pressure, with the stretch from 0 to that
pressure taken from the limiting slope *B*′ (state this in the text and caption). Values Section
1.3 also printed (*B* of methane) are recomputed in your own script from the registry, never read
from Chapter 1's `\val` keys; check that they agree.

## 6. Math to explain at first use

1. **Integrating *Z* − 1 over ln *p*** (the outline's Math note): d ln *p* = d*p*/*p*, because the
   derivative of ln *p* is 1/*p* (the integral of Section 2.2 read backward), so ∫(*Z* − 1) d ln
   *p* = ∫(*Z* − 1)/*p* d*p*; the integral is the area under (*Z* − 1)/*p* plotted against *p*, as
   in Section 1.2, and it stays finite down to *p* = 0 because (*Z* − 1)/*p* tends to *B*′ there.
   Place it in the Derivation, where the integral first appears. When the integrand is known only
   at measured points, the area is a sum of trapezoids, as Section 4.4 explains (cite the section;
   one clause, since 4.4 is written in parallel).
2. **∫d*p*/*p* = ln(*p*<sub>2</sub>/*p*<sub>1</sub>)**, if you integrate (∂*μ*<sub>B</sub>/∂*p*) =
   *RT*/*p* yourself rather than citing Section 5.3's result: better cite 5.3. If you do need it,
   one sentence, mentioned in your note so the chapter reader can remove a duplicate.
3. **Exponential and logarithm as inverses**, at *φ* = exp(*B*′*p*) and *f* = *φp*: one clause
   (Section 1.2's Math note introduced the exponential); with the series of Section 1.3, *φ* ≈ 1 +
   *B*′*p* when |*B*′*p*| ≪ 1, if you use it.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_03.tex` (the virial expansions, the Derivation of *B*′, the methane Worked example,
the misconception on *Z* = 1, a data figure from NIST isotherms), `book/src/ch02_05.tex` (the
latest edited wave-1 section), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch01/ch01_03.py` (reading NIST isotherms from the registry, *Z* and *B* from them,
CSV). For a data plot with CSV and a long description: `fig-ch01-rea-z` in `book/src/ch01_03.tex`.
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from
Chapters 1–2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch05_04.tex` | replace the placeholder; starts `\section{Chemical potential and fugacity}\label{sec-ch05-fugacity}` (numbers as 5.4) |
| `SB/src/ch05_04_exercises.tex` | starts `\exgroup{sec-ch05-fugacity}`, then exercises and problems |
| `SB/src/ch05_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch05/ch05_04.py` | every number; writes `SB/compute/out/ch05_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch05_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch05/05-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `fug-`: `eq-ch05-fug-…`, `fig-ch05-fug-…`,
`tab-ch05-fug-…`, `ex-ch05-fug-…`, `der-ch05-fug-…`, `exr-ch05-fug-…`. `\val` keys start with
`s54-`. Do not edit the chapter file `SB/src/ch05.tex`, the placeholders for 5.1–5.3, the opener,
Chapters 1–4, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s54/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch5\.S4|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s54/src/ch05_04.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The integral for ln *φ* is wide: set it as `align` lines and check the 320 px reflow; check how the
HTML reads `\varphi` aloud. Wait for every build to finish before reporting. Render every figure
and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: ln *φ* = ∫<sub>0</sub><sup>*p*</sup>(*Z* − 1)/*p* d*p*. Assumptions first
  (pure gas, constant temperature). For a step at constant *T*, d*μ*<sub>B</sub> =
  *V*<sub>m</sub> d*p* (Section 5.3, per mole); for the ideal gas the same step is (*RT*/*p*) d*p*;
  subtracting and integrating from a pressure low enough that the gas is ideal gives *RT* ln *φ* =
  ∫(*V*<sub>m</sub> − *RT*/*p*) d*p*, and *V*<sub>m</sub> = *ZRT*/*p* turns it into the result.
  Then, in the text or the same box, the virial form: with *Z* = 1 + *B*′*p* + *C*′*p*<sup>2</sup>,
  ln *φ* = *B*′*p* + *C*′*p*<sup>2</sup>/2 + ⋯, and to first order ln *φ* ≈ *Bp*/*RT*. Check that
  ln *φ* is a pure number at the end. With *B* = *b* − *a*/*RT* (1.4), *φ* < 1 below the Boyle
  temperature, where attractions win, and *φ* > 1 above it: the sign of *Z* − 1 in Section 1.3
  becomes the sign of ln *φ*, which is the link the outline asks for;
- a **Worked example**: the fugacity of methane (or nitrogen) at 300 K at a cylinder pressure, in
  two ways: from *B* alone (`tab-ch01-rea-b`), and from the trapezoid integral of the measured
  isotherm; compare the two, and say what the difference in *μ*<sub>B</sub>, *RT* ln *φ* in kJ
  mol⁻¹, means next to *RT* ln(*p*/*p*°). Revisiting the cylinder of `ex-ch01-rea-methane` ties
  the chapter back to Chapter 1. Your turn: hydrogen or helium at the same pressure, where *φ* > 1;
- a **Common misconception**, worded as the wrong idea: "Many students take fugacity to be a
  correction factor that makes a real gas obey the ideal gas law, with no meaning of its own."
  The reply: *f* is defined through the chemical potential, not through the equation of state;
  *pV* = *nRT* with *f* in place of *p* is false (show it with one number, *f* against *p*/*Z*
  from the Worked example's gas); *f* is the pressure an ideal gas would need to have the same
  *μ*<sub>B</sub>, so it is what decides where the gas goes and, later, the position of a
  high-pressure equilibrium (one clause, the forward pointer if not spent elsewhere);
- an **In practice** box (`\begin{practice}{…}`): hydrogen stored at high pressure for a fuel-cell
  vehicle (the fuel cell of Section 5.1, cited by section): its *Z* > 1 means the tank holds less
  hydrogen than the ideal gas law predicts, and its *φ* > 1 means its chemical potential is higher
  than an ideal gas's at the same pressure, by *RT* ln *φ*. Numbers from the registry; if no
  sourced tank condition is available, use the 300 K isotherm at its highest pressure and describe
  the application in words. Alternatively, a natural-gas pipeline or the ammonia synthesis loop,
  without equilibrium constants.

No historical image (5.1 holds the chapter's one candidate). Fugacity was introduced by G. N.
Lewis; a name or date needs a checked registry source, or leave it out.

Figures (one): the fugacity coefficient against pressure at 300 K for three gases from the
registry isotherms, one with attractions dominant (methane or nitrogen) and one with repulsions
dominant (hydrogen or helium), from the trapezoid integral, with the first-order virial line exp(*B*′*p*)
for each drawn dashed; one message: attractions make *φ* < 1, repulsions *φ* > 1, and at low
pressure *B* alone predicts *φ*. Label the curves directly (no legend if avoidable; three series
need the dash patterns of `spec/figures_and_accessibility.md` §3). If three curves crowd the
panel, use two. Each figure with caption (finding first, "computed from measured isotherms"), alt
text and long description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: Δ*μ*<sub>B</sub> for an ideal gas compressed from 1 bar
to a cylinder pressure, and which way the gas flows when two vessels at different pressures are
joined; *φ* and *f* of nitrogen, helium and carbon dioxide at 300 K and a modest pressure from
`tab-ch01-rea-b`, with the sign explained by the Boyle temperature; how much the real-gas term
*RT* ln *φ* is for nitrogen at *p*° (small, which is why the hypothetical standard state costs
little; Section 3.1); *φ* of a van der Waals gas to first order from its *a* and *b*, and the
temperature at which *φ* = 1 at low pressure; the pressure at which *f* of methane differs from
*p* by a chosen percentage; *φ* from *B*′ and *C*′ against *B*′ alone at a higher pressure.
Problems 1–3, for example: *φ* of a gas from the measured isotherm by trapezoids, with the
contribution of each stretch, and how it changes when every second point is dropped; the
fugacity of hydrogen in a vehicle tank and the chemical potential difference from an ideal gas;
show that for a gas obeying *p*(*V*<sub>m</sub> − *b*) = *RT*, ln *φ* = *bp*/*RT* exactly. Each
with a full worked solution whose numbers come from the compute script. Vary contexts (energy
storage, industry, the laboratory, geology). Avoid mixtures and activities (Chapter 7), vapor
pressure and phase equilibrium (Chapter 6), and *K* (Chapter 8).
