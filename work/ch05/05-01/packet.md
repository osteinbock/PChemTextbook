# Section packet: 5.1 Helmholtz and Gibbs energies

Chapter 5 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited (Chapter 3 is merged; its chapter editor is
still polishing it) and Chapter 4 is being written; you work only in your sandbox `sandboxes/s51/`
(called SB below), a copy of `book/` prepared by the orchestrator. Sections 5.2, 5.3 and 5.4 are
written at the same time in `sandboxes/s52/`, `s53/` and `s54/`; the orchestrator merges all four
into `book/` afterward. In SB, Chapters 1–3 are real; Chapter 4 may still be heading-only
placeholders.

## 1. Assignment

- **Section:** 5.1 *Helmholtz and Gibbs energies*, Chapter 5 *Gibbs energy and the fundamental
  relations*, the first of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 500 words on why a function of the system alone is needed (Δ*S*<sub>tot</sub> at
  constant *T* rewritten in system quantities), 700 on *A*, the criterion at constant *T* and *V*
  and maximum work, 900 on *G*, the criterion at constant *T* and *p*, Δ*G* = Δ*H* − *T*Δ*S* and
  its four sign cases (with the Math note), 700 on maximum non-expansion work (the In practice
  box), 900 on standard Gibbs energies of formation and Δ<sub>r</sub>*G*°, 300 on the
  misconception, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 5.1 | Helmholtz and Gibbs energies | 5 | Criteria for spontaneity at constant *T*, *V* and at constant *T*, *p*; maximum work and maximum non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; standard Gibbs energies of formation | Legendre transform in words (changing the natural variables) |

- **Chapter idea** (the opener stub `SB/src/ch05_opener.tex`, written by the orchestrator; do not
  edit it): "One function, the Gibbs energy, tells whether a reaction can run at constant
  temperature and pressure and how much useful work it can deliver, from a fuel cell to a
  muscle." This section delivers both halves of that promise: the criterion and the work. The
  fuel cell belongs here; the muscle can appear as glucose oxidation in an exercise.

## 2. Neighbors

**Who owns what in Chapter 5.** All four sections are written at the same time. In SB, Sections
5.2, 5.3 and 5.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch05-maxwell}`, `Section~\ref{sec-ch05-gtp}` and
`Section~\ref{sec-ch05-fugacity}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| **Definitions *A* = *U* − *TS* and *G* = *H* − *TS*; "free energy" mentioned once; spontaneity criteria d*A* ≤ 0 at constant *T*, *V* and d*G* ≤ 0 at constant *T*, *p* (from Δ*S*<sub>tot</sub> ≥ 0 and the Clausius inequality); Δ*G* = −*T*Δ*S*<sub>tot</sub>; maximum work −Δ*A*; maximum non-expansion work −Δ*G*; Δ*G* = Δ*H* − *T*Δ*S* and its four sign cases; the crossover temperature with Δ*H* and Δ*S* taken as constant; standard Gibbs energies of formation Δ<sub>f</sub>*G*° and Δ<sub>r</sub>*G*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*G*°(B); the Legendre transform in words** | **5.1** |
| d*U*, d*H*, d*A*, d*G* in their natural variables (`\term`s **natural variables**); Maxwell relations; thermodynamic equation of state; *π*<sub>*T*</sub> of a van der Waals gas; completing the Joule–Thomson argument of 2.5 | 5.2 |
| (∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz equation; *G*<sub>m</sub> of an ideal gas, *G*<sub>m</sub>° + *RT* ln(*p*/*p*°); liquids and solids under pressure | 5.3 |
| Chemical potential of a pure substance; fugacity and fugacity coefficient; ln *φ* from *Z* and the virial coefficients | 5.4 |

So in this section: derive the criteria without the fundamental equations. At constant *T* and
*p* with expansion work only, Δ*S*<sub>sur</sub> = −Δ*H*/*T* (Section 4.1) turns
Δ*S*<sub>tot</sub> = Δ*S* + Δ*S*<sub>sur</sub> ≥ 0 into Δ*G* ≤ 0, and at constant *T* and *V* the
same step with Δ*U* gives Δ*A* ≤ 0. The maximum-work statements come from the Clausius inequality
of Section 4.3 (đ*q* ≤ *T* d*S* at constant temperature). Do not write d*U* = *T* d*S* − *p* d*V*,
d*G* = *V* d*p* − *S* d*T* or any Maxwell relation (5.2), and do not differentiate *G* with
respect to *T* or *p* (5.3). You may estimate Δ<sub>r</sub>*G*° at another temperature with
Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° held constant, saying it is an approximation; Section 5.3
gives the exact temperature dependence (Gibbs–Helmholtz), so a pointer to it is enough. No
chemical potential (5.4), no *RT* ln *Q*, no *K* and no "goes to completion" arithmetic
(Chapter 8).

- **5.2 The fundamental equations and Maxwell relations** (`sec-ch05-maxwell`, parallel), outline
  row: "d*U*, d*H*, d*A*, d*G* in their natural variables; Maxwell relations; the thermodynamic
  equation of state; internal pressure of a van der Waals gas", Math note "Equality of mixed
  second derivatives". It needs your definitions as numbered equations with clear labels
  (suggested `eq-ch05-gib-a` for *A* = *U* − *TS*, `eq-ch05-gib-g` for *G* = *H* − *TS*); it will
  cite them only by section number until the merge.
- **5.3 How Gibbs energy depends on temperature and pressure** (`sec-ch05-gtp`, parallel), outline
  row: "(∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz
  equation; *G* of an ideal gas, *G*° + *RT* ln(*p*/*p*°); liquids and solids", Math note
  "Derivative of a quotient". Its Gibbs–Helmholtz equation with Δ*H* constant reproduces your
  Δ*H* − *T*Δ*S* estimate; label yours (suggested `eq-ch05-gib-dghs` for Δ*G* = Δ*H* − *T*Δ*S*,
  `eq-ch05-gib-rg` for the sum over Δ<sub>f</sub>*G*°) so the chapter reader can link them.
- **5.4 Chemical potential and fugacity** (`sec-ch05-fugacity`, parallel), outline row: "Chemical
  potential of a pure substance; fugacity and fugacity coefficient of a real gas, linked to the
  virial coefficients of Section 1.3", Math note "Integrating *Z* − 1 over ln *p*".

**Chapter 4** (being written now; cite only by section label, never its equations, figures or
boxes):

- 4.1 Spontaneous change and molecular arrangements (`sec-ch04-spontaneous`): "Direction of
  change; entropy as the number of accessible microstates, *S* = *k*<sub>B</sub> ln *W* (brief;
  developed in Chapter 23); not 'disorder'; entropy of the surroundings; Δ*S*<sub>tot</sub> ≥ 0".
  It `\term`s spontaneous change and the second law; it states Δ*S*<sub>sur</sub> = −*q*/*T* for
  surroundings that keep their temperature, hence −Δ*H*/*T* at constant pressure, and says in one
  sentence that spontaneous does not mean fast. **Its Δ*S*<sub>tot</sub> ≥ 0 is your starting
  point.**
- 4.2 Entropy changes in physical processes (`sec-ch04-entropy`): d*S* = đ*q*<sub>rev</sub>/*T*;
  Δ*S* for expansion, heating and transitions; Trouton's rule; owns the misconception that the
  system's entropy must rise in a spontaneous change (do not repeat it).
- 4.3 Heat engines and the Carnot cycle (`sec-ch04-carnot`): efficiency 1 −
  *T*<sub>cold</sub>/*T*<sub>hot</sub>; the Clausius inequality d*S* ≥ đ*q*/*T*<sub>sur</sub>. Its
  Carnot limit is the contrast for your fuel cell.
- 4.4 Entropy at absolute zero and above (`sec-ch04-thirdlaw`): third law, *S*<sub>m</sub>° at
  298.15 K, Δ<sub>r</sub>*S*° = Σ*ν*<sub>B</sub>*S*<sub>m</sub>°(B). A problem there may have
  found the temperature at which Δ*S*<sub>tot</sub> of a reaction changes sign without naming
  *G*; your treatment of the crossover may say in a clause that *G* does that bookkeeping in one
  function.

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 2.1 (`sec-ch02-systems`): "Energy crosses the boundary of a closed system only as heat or as
  work; the change in internal energy is their sum, $\Delta U=q+w$, although $q$ and $w$
  themselves depend on the path."
- 2.2 (`sec-ch02-work`): "The work a gas does while expanding depends on the path; of all
  isothermal expansions between two states, the reversible one, during which the external
  pressure matches the gas pressure at every stage, yields the most work."
- 2.3 (`sec-ch02-heatcap`): "Heat supplied at constant volume equals the change in internal energy
  and at constant pressure the change in enthalpy $H=U+pV$; the heat capacities are the slopes of
  $U$ and $H$ against temperature."
- 3.1 (`sec-ch03-transitions`): "Tabulated enthalpy changes refer to substances in standard
  states; because enthalpy is a state function, they change sign when a process is reversed and
  add as their equations add."
- 3.2 (`sec-ch03-formation`): "The standard enthalpy of any reaction follows from the standard
  enthalpies of formation of its reactants and products; mean bond enthalpies give rougher
  estimates where no tabulated value exists."

Chapter 3 equation labels as they stand now (the chapter editor may still rename them; check that
each exists in SB before you cite it, otherwise cite the section): `eq-ch03-trn-rh`
(Δ<sub>r</sub>*H* = Σ*ν*<sub>B</sub>*H*<sub>m</sub>(B)), `eq-ch03-trn-dnug` (Δ*ν*<sub>g</sub>),
`eq-ch03-trn-hu` (Δ<sub>r</sub>*H* = Δ<sub>r</sub>*U* + Δ*ν*<sub>g</sub>*RT*), `eq-ch03-frm-sum`
(Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), the model for your sum),
`tab-ch03-frm-table`.

**Earlier misconception boxes you must not repeat.** Section 3.1 has "a large negative reaction
enthalpy means a fast reaction" (methane and air at room temperature), and Section 4.1 says once
that spontaneous is not fast. See §10 for how yours differs.

**After this section (forward links).** Chapter 6 (phase equilibrium from equal chemical
potentials), Chapter 7 (*μ*<sub>B</sub> in mixtures), Chapter 8 (Δ<sub>r</sub>*G*° and *K*,
Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*, the biochemical standard state and ATP),
Chapter 9 (Δ<sub>r</sub>*G* = −*zFE*, written with *z*, notation.md §3; fuel cells in 9.3). At
most one forward pointer outside Chapter 5 (`spec/voice_textbook.md` §6.4): spend it on Chapter 8
(where Δ<sub>r</sub>*G*° meets composition) or Chapter 9 (the fuel cell's voltage), not both.
Pointers to Sections 5.2–5.4 are fine, one or two.

## 3. Prerequisites the reader brings

General chemistry: Δ*G* = Δ*H* − *T*Δ*S* as a formula, the four sign cases, "Δ*G* < 0 means
spontaneous", and probably Δ*G*° = −*RT* ln *K* as a recipe. Chapter 2: *w* is the work done
**on** the system (`eq-ch02-sys-firstlaw`); reversible isothermal work *w* = −*nRT*
ln(*V*<sub>f</sub>/*V*<sub>i</sub>) (`eq-ch02-wrev`), which equals your Δ*A* for an ideal gas, a
check worth one sentence; *H* = *U* + *pV* (`eq-ch02-cap-h`) and Δ*H* = *q*<sub>*p*</sub>
(`eq-ch02-cap-qp`). Chapter 3: standard states, *p*° = 1 bar and the one plimsoll mention (3.1;
never repeat it), *ν*<sub>B</sub> and Σ<sub>B</sub>, Δ<sub>f</sub>*H*° and reference states of the
elements (3.2), Δ<sub>c</sub>*H*° of fuels. Chapter 4 (by section): Δ*S*<sub>sur</sub>,
Δ*S*<sub>tot</sub> ≥ 0, the Clausius inequality, *S*<sub>m</sub>° and Δ<sub>r</sub>*S*°.

## 4. Notation (`spec/notation.md`)

**Listed:** *U*, *H*, *S*, *G*, *A* (§3: Gibbs energy, Helmholtz energy); *q*, *w* (to the
system), *q*<sub>rev</sub>, *w*<sub>rev</sub>, đ*q*, đ*w* (`$\dbar q$`); *p*, *V*, *T*, *n*, *R*;
subscripts i and f; process subscripts on the Δ (§1): Δ<sub>r</sub>*G*, Δ<sub>r</sub>*G*°,
Δ<sub>f</sub>*G*° (`\Delta_\mathrm{f}G^\circ`), as Chapter 3 writes Δ<sub>f</sub>*H*°; molar
subscript m (*G*<sub>m</sub>, if you need it); *ν*<sub>B</sub>, Σ<sub>B</sub>, Δ*ν*<sub>g</sub> as
Section 3.1 writes them; species in parentheses as Chapter 3 does, Δ<sub>f</sub>*G*°(CO<sub>2</sub>,
g). The standard-state mark is ° (`^\circ`) only; *p*° = 1 bar.

**From Chapter 4, not yet in notation.md** (the forms all Chapter 4 writers use):
Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub> (`\Delta S_\mathrm{sur}`, `\Delta S_\mathrm{tot}`; plain
Δ*S* is the system's), *T*<sub>sur</sub>, *T*<sub>hot</sub>, *T*<sub>cold</sub>.

**Not in notation.md; use this form and propose it in your note:** the **non-expansion work**
(electrical work, the work of a muscle) needs a symbol. Propose `w_\mathrm{nonexp}` (work done
**on** the system other than expansion work, so the most a process can deliver is
−*w*<sub>nonexp</sub> ≤ −Δ*G*), or argue for another in your note; do not use *w*<sub>e</sub>
(e reads as electrical or as Euler's number) or *w*<sub>add</sub>, and do not borrow a commercial
text's label. The same sign care applies to maximum work: *w* ≥ Δ*A* at constant temperature, so
the most work the system can deliver is −Δ*A*; say this once, plainly, as Section 4.3 did for the
efficiency. If you need the crossover temperature in an equation, write it in words beside the
symbol or propose a form (never *T*<sub>c</sub>, the critical temperature, and never a bare
*T*<sup>\*</sup>).

**Collisions:** *A* is also used for area in Section 1.2's derivation and becomes absorbance and
the pre-exponential factor later (notation.md §8); here *A* is the Helmholtz energy only, so do not
name an area or a species "A" in this section (use B for a generic species, or names). Δ<sub>f</sub>
is "formation", subscript f alone is "final"; never write a state "f" next to Δ<sub>f</sub>*G*° in
the same equation without words. *γ* is Chapter 2 only. *z* is the charge number if you mention
Chapter 9's relation; *n* is amount.

**Terms** (`\term` once each): Helmholtz energy, Gibbs energy (with "Helmholtz free energy" and
"Gibbs free energy" mentioned once at first use, `spec/style_guide.md` §7a), maximum work (if you
use it as a term), non-expansion work, standard Gibbs energy of formation, standard reaction Gibbs
energy (or "reaction Gibbs energy", choose one), and **Legendre transform** if you name it in the
Math note. Leave **natural variables** to Section 5.2, which defines them through the fundamental
equations: you may use the phrase in words ("the variables a function is suited to, which
Section 5.2 calls its natural variables"), without `\term`. Do not `\term` spontaneous change,
second law (4.1), Clausius inequality (4.3), standard state (3.1), enthalpy (2.3).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 5 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch05/registry_values.md`, and the
registry agent's numbers check is `work/ch05/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: Δ<sub>f</sub>*G*° at 298.15 K for a
short table of eight to twelve compounds (water liquid and gas, carbon dioxide, methane, ammonia,
calcium carbonate and calcium oxide, a few with Δ<sub>f</sub>*G*° > 0 such as nitric oxide,
ethyne, benzene and diamond), from NIST-JANAF or the NBS tables. The registry already holds
Δ<sub>f</sub>*H*° and *S*<sub>m</sub>° for many species (Chapters 3 and 4); where it gives
Δ<sub>f</sub>*G*° directly, use it, and where Δ<sub>f</sub>*G*° is computed in your script from
Δ<sub>f</sub>*H*° and the *S*<sub>m</sub>° of the compound and its elements, say so in the table
note and check the result against a tabulated value. For the fuel cell, Δ<sub>f</sub>*H*° and
Δ<sub>f</sub>*G*° of liquid water; for glucose, its Δ<sub>c</sub>*H*° and *S*<sub>m</sub>° (both
in the registry) or a Δ<sub>c</sub>*G*° from a named source. A measured efficiency of a real fuel
cell (a government or manufacturer test with conditions), only if the registry supplies it with a
source. *R* comes from `gas_constant()` in `SB/compute/registry.py`. A needed value that is
missing is added by you to `SB/registry/data.json` with its exact source (NIST-JANAF table, NBS
tables, CODATA Key Values, CRC table with conditions) and reported in your note; never typed. No
aqueous ions (their standard values rest on a convention of Chapters 7 and 9).

**History.** The registry's `history` section holds no entry for Gibbs or Helmholtz yet. Any name
or date (Gibbs's papers of 1873 and 1876–1878, Helmholtz's "free energy" of 1882) needs a checked
source added to `history` before it appears, or leave the date out; the names alone are the names
of the functions.

Every number, including temperatures, efficiencies in percent, alt text, table entries and
solutions, reaches the text through `\val{s51-…}` from `compute/ch05/ch05_01.py`. Write 298.15 K
where the exact standard temperature is meant (`spec/formatting.md` §7); a converted temperature
keeps the decimals of its input. Percent with the sign and no space (83%).

## 6. Math to explain at first use

1. **Legendre transform in words** (the outline's Math note). Subtracting the product of a paired
   quantity, *TS* (or adding *pV*), from a function changes which variable the function is suited
   to. The reader has already seen it once: *H* = *U* + *pV* (Section 2.3) is the function whose
   change equals the heat at constant pressure, as Δ*U* does at constant volume. *A* = *U* − *TS*
   suits fixed temperature and volume, *G* = *H* − *TS* fixed temperature and pressure. One to
   four sentences, in words, where *A* is defined; no differentials (they are 5.2's). If you
   `\term` "Legendre transform", say once that it is the mathematicians' name.
2. **Signed sums**, at Δ<sub>r</sub>*G*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*G*°(B): Section 3.1's
   Math note explained them; a technique is explained again briefly at its first use in each
   chapter (`spec/formatting.md` §5a), so one sentence, citing Section 3.1.
3. If you integrate anything (for example Δ*A* of an isothermal expansion of an ideal gas), the
   ∫d*x*/*x* note of Section 2.2 is due again at the first use in Chapter 5; Sections 5.3 and 5.4
   may also need it and are written in parallel. Give it in one sentence and mention it in your
   note so the chapter reader can remove a duplicate. Better: take *w*<sub>rev</sub> from
   `eq-ch02-wrev` and integrate nothing.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch03_02.tex` (a table of standard values with its sum, a Derivation of the sum, a
Worked example on a reaction, the bond misconception), `book/src/ch03_01.tex` (the In practice
box on dry ice, signed sums), `book/src/ch02_05.tex` (the latest edited wave-1 section), their
`_exercises.tex` and `_solutions.tex`, and `book/compute/ch03/ch03_02.py` (reading formation
values from the registry, a table, CSV). Read Section 2.2 (reversible work) and 3.1–3.2 so nothing
is taught twice. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong), not from Chapters 2–3.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch05_01.tex` | replace the placeholder; starts `\section{Helmholtz and Gibbs energies}\label{sec-ch05-gibbs}` (numbers as 5.1) |
| `SB/src/ch05_01_exercises.tex` | starts `\exgroup{sec-ch05-gibbs}`, then exercises and problems |
| `SB/src/ch05_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch05/ch05_01.py` | every number; writes `SB/compute/out/ch05_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch05_01_*`; TikZ sources in `SB/figures/src/`; a historical image, if any, in `SB/figures/thirdparty/`, recorded in `SB/registry/images.json` |
| `work/ch05/05-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `gib-`: `eq-ch05-gib-…`, `fig-ch05-gib-…`,
`tab-ch05-gib-…`, `ex-ch05-gib-…`, `der-ch05-gib-…`, `exr-ch05-gib-…`. `\val` keys start with
`s51-`. Do not edit the chapter file `SB/src/ch05.tex`, the placeholders for 5.2–5.4, the opener,
Chapters 1–4, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s51/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch5\.S1|Ch5|Ch5\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s51/src/ch05_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example,
because the section introduces quantitative relations. Likely:

- a **Derivation**: the two criteria and the two maxima from the second law. Assumptions first
  (closed system, uniform temperature equal to that of the surroundings, constant *T* and *V*,
  or *T* and *p*). From the Clausius inequality of Section 4.3 at constant temperature,
  đ*q* ≤ *T* d*S*; with d*U* = đ*q* + đ*w* this gives đ*w* ≥ d*U* − *T* d*S* = d*A*, hence
  *w* ≥ Δ*A*, and with no work at all d*A* ≤ 0. Splitting đ*w* into −*p* d*V* and
  đ*w*<sub>nonexp</sub> at constant *p* gives đ*w*<sub>nonexp</sub> ≥ d*G*, and with no
  non-expansion work d*G* ≤ 0. Name each rule as you use it and check that every term is an
  energy. The simpler route to Δ*G* = −*T*Δ*S*<sub>tot</sub> through Δ*S*<sub>sur</sub> = −Δ*H*/*T*
  (Section 4.1) belongs in the text before the box, because it is the physical picture: *G* is
  the total entropy change measured in units of energy, with the minus sign;
- a **Worked example** with Δ<sub>r</sub>*G*° two ways, from Δ<sub>f</sub>*G*° values and from
  Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*° with Chapter 3's Δ<sub>f</sub>*H*° and Section 4.4's
  *S*<sub>m</sub>°, for a reaction of practical interest (the decomposition of calcium carbonate in
  a lime kiln is a good one; Section 5.3 extends it with Kirchhoff's law in a problem), then the
  temperature above which it becomes favorable with
  Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° taken as constant (state the approximation; Section 5.3
  shows when it holds); Your turn on a second reaction;
- an **In practice** box (`\begin{practice}{…}`): a hydrogen fuel cell. Its maximum electrical
  work per mole of water is −Δ<sub>r</sub>*G*°, the heat of burning the same hydrogen is
  −Δ<sub>r</sub>*H*°, and their ratio is the cell's thermodynamic limit at 298.15 K; compare it
  with the Carnot limit of a heat engine between realistic temperatures (Section 4.3), and say in
  a clause why a cell is not bound by Carnot (it converts no heat to work). Cell voltage and
  Δ<sub>r</sub>*G* = −*zFE* are Chapter 9's (at most the one forward pointer). If the registry
  supplies a measured efficiency of a real cell, set it beside the limit;
- a **Common misconception**, worded as the wrong idea and different from Section 3.1's box. The
  form that fits this section: "Many students read a negative Δ<sub>r</sub>*G*° as meaning that
  the reaction will happen, and soon." The reply is a number from your own table: diamond has
  Δ<sub>f</sub>*G*° > 0, so its conversion to graphite has Δ<sub>r</sub>*G*° < 0, yet diamonds
  last for ages; or a compound with Δ<sub>f</sub>*G*° > 0 (nitric oxide, benzene) that persists.
  Thermodynamics says whether a change can run and how much work it can give, never how fast
  (`spec/style_guide.md` §9). Do not use methane and air (3.1's example). The other common
  error, that Δ<sub>r</sub>*G*° < 0 means a reaction goes to completion, needs *Q* and *K*:
  give it at most one sentence (Δ<sub>r</sub>*G*° compares pure reactants with pure products,
  each in its standard state; a reacting mixture is decided by Δ<sub>r</sub>*G* at its actual
  composition, Chapter 8), not a box.

**Historical image** (optional; at most one, `spec/figures_and_accessibility.md` §1, §1a, as
revised 2026-11-12): only if the text tells Gibbs's history in a sentence or two with a checked
registry source. Then a figure from Gibbs's 1873 paper on the geometrical representation of
thermodynamic properties by surfaces (public domain in the US; check the license on the file page
itself, look at the scan for watermarks and damage, record it in `SB/registry/images.json`, set it
with `\figphoto` and a caption whose first sentence is a finding). Never a portrait. Sections
5.2–5.4 are told not to add one, so this is the chapter's only candidate; if you cannot verify the
license, propose it in your note.

Figures (one, or one plus a table): Δ<sub>r</sub>*H*° and *T*Δ<sub>r</sub>*S*° of the Worked
example's reaction against temperature, with Δ<sub>r</sub>*G*° as their difference crossing zero
at the crossover temperature (computed with constant Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*°, said
in the caption); one message: above the crossover the entropy term wins. Keep it to one panel and
label the curves directly (`spec/figures_and_accessibility.md` §2). A table of Δ<sub>f</sub>*G*° at
298.15 K beside Δ<sub>f</sub>*H*°, caption first sentence stating the point (most compounds have
Δ<sub>f</sub>*G*° < 0; a few that persist have Δ<sub>f</sub>*G*° > 0), elements in their reference
states at zero by definition (one sentence, citing Section 3.2's convention). Each figure with
caption (finding first), alt text and long description through `\val`, and CSV for data plots.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: Δ<sub>r</sub>*G*° of a combustion or a synthesis from
your table; the maximum non-expansion work from oxidizing a gram of glucose, and the equivalent
height to which it could lift a person (the muscle of the opener, without ATP, whose biochemical
standard state is Section 8.3's); Δ*A* for a reversible isothermal expansion of an ideal gas and
the check against `eq-ch02-wrev`; whether a compound is stable with respect to its elements at
298.15 K; the sign case (Δ*H*, Δ*S*) of a physical change such as ice melting, with the
temperature where Δ*G* changes sign compared with the measured melting point (no phase equilibrium
theory, Chapter 6); the thermodynamic limit of a methanol or methane fuel cell. Problems 1–3, for
example: which metal oxides carbon can reduce at a furnace temperature, from Δ<sub>r</sub>*G*° of
the oxides and of CO or CO<sub>2</sub> with constant Δ<sub>r</sub>*H*° and Δ<sub>r</sub>*S*° (the
comparison an Ellingham diagram draws; the name may appear, a date needs a registry source); a fuel
cell against a heat engine burning the same fuel (Section 4.3's limit); Δ<sub>r</sub>*G* and
Δ<sub>r</sub>*A* of a gas reaction with Δ*ν*<sub>g</sub> ≠ 0, using *G* − *A* = *pV* and
`eq-ch03-trn-hu`. Each with a full worked solution whose numbers come from the compute script.
Vary contexts (energy, industry, biology, materials). Avoid *K*, *Q* and *RT* ln *Q* (Chapter 8),
cell voltages (Chapter 9), and derivatives of *G* (5.2, 5.3).
