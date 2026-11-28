# Section packet: 4.4 Entropy at absolute zero and above

Chapter 4 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited; you work only in your sandbox
`sandboxes/s44/` (called SB below), a copy of `book/` prepared by the orchestrator once Chapter 3
is merged. Sections 4.1, 4.2 and 4.3 are written at the same time in `sandboxes/s41/`, `s42/` and
`s43/`; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 4.4 *Entropy at absolute zero and above*, Chapter 4 *Entropy and the arrow of change*, the last section of the chapter.
- **Length:** the outline gives 6 pages; word target 6 × 800 = 4,800 words ± 20 percent
  (3,840–5,760) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 600 words on the third law and the perfect crystal, 1,600 on absolute entropies
  from heat-capacity data (the Debye extrapolation, the numerical integral with its Math note,
  the transition steps, the Worked example), 700 on standard molar entropies and their trends,
  900 on residual entropy (CO, ice), 1,000 on standard reaction entropies, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 4.4 | Entropy at absolute zero and above | 6 | Third law; entropies from heat-capacity data (Debye *T*<sup>3</sup> law); residual entropy (CO, ice); standard reaction entropies | Numerical integration of *C*<sub>*p*</sub>/*T* from data |

- **Chapter idea** (the opener stub `SB/src/ch04_opener.tex`, written by the orchestrator; do not
  edit it): "The first law would allow a cold cup of coffee to heat itself up; the second law
  explains why it never does, and sets the limit on every engine and power plant." This section
  closes the chapter by giving entropy an absolute zero point, so that a table of entropies can
  do for reactions what Chapter 3's table of formation enthalpies did: one short table, every
  reaction's Δ<sub>r</sub>*S*°. That parallel with Section 3.2 is worth one sentence.

## 2. Neighbors

**Who owns what in Chapter 4.** All four sections are written at the same time. In SB, Sections
4.1–4.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch04-spontaneous}`, `Section~\ref{sec-ch04-entropy}` and
`Section~\ref{sec-ch04-carnot}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Direction of change; microstates and counting; *S* = *k*<sub>B</sub> ln *W*; entropy is additive (ln of a product); not "disorder"; Δ*S*<sub>sur</sub>; Δ*S*<sub>tot</sub> ≥ 0 | 4.1 |
| d*S* = đ*q*<sub>rev</sub>/*T*; Δ*S* for expansion; Δ*S* = ∫*C*/*T* d*T* for heating with a constant or polynomial heat capacity (its Math note on ∫d*T*/*T*); Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub>; Trouton's rule | 4.2 |
| Heat engines, Carnot cycle, refrigerators, heat pumps, Clausius inequality, statements of the second law | 4.3 |
| **Third law (the perfect crystal at *T* → 0, *W* = 1); absolute entropies from measured heat capacities: the Debye *T*<sup>3</sup> extrapolation below the lowest data point, the numerical integral of *C*<sub>*p*</sub>/*T*, the transition steps; standard molar entropies *S*<sub>m</sub>° and their trends; residual entropy (CO, ice); standard reaction entropies Δ<sub>r</sub>*S*° = Σ*ν*<sub>B</sub>*S*<sub>m</sub>°(B)** | **4.4** |

So in this section: use Section 4.2's heating integral and Δ<sub>trs</sub>*S* by citing the section
(one clause each), not by re-deriving them; your new step is that the heat capacity comes as
measured points, so the integral is done numerically, and that it starts at 0 K. Use Section 4.1's
*S* = *k*<sub>B</sub> ln *W* and its counting for *W* = 1 and for the residual entropy, citing
the section. Do not repeat 4.1's misconception on disorder or 4.2's on the system's entropy.
Δ<sub>r</sub>*S*° is the system's entropy change; combining it with Δ*S*<sub>sur</sub> =
−Δ<sub>r</sub>*H*°/*T* to judge whether a reaction runs is fine in a problem (it uses only
Section 4.1), but do not define or name the Gibbs energy (Chapter 5).

- **4.1 Spontaneous change and molecular arrangements** (`sec-ch04-spontaneous`, parallel),
  outline row: "Direction of change; entropy as the number of accessible microstates, *S* =
  *k*<sub>B</sub> ln *W* (brief; developed in Chapter 23); not 'disorder'; entropy of the
  surroundings; Δ*S*<sub>tot</sub> ≥ 0", Math notes "Logarithm of a product; counting
  arrangements".
- **4.2 Entropy changes in physical processes** (`sec-ch04-entropy`, parallel), outline row:
  "d*S* = d*q*<sub>rev</sub>/*T*; expansion, heating and phase transitions; Trouton's rule and its
  exceptions", Math note "∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>)". If it draws the entropy
  of water against temperature, it does so relative to a temperature well above 0 K; the
  absolute curve from 0 K is yours.
- **4.3 Heat engines and the Carnot cycle** (`sec-ch04-carnot`, parallel), outline row: "Carnot
  cycle; maximum efficiency 1 − *T*<sub>c</sub>/*T*<sub>h</sub>; refrigerators and heat pumps;
  Clausius inequality; statements of the second law".

State your central results in numbered equations with clear labels (suggested
`eq-ch04-thl-abs` for *S*<sub>m</sub>(*T*) as the sum of integrals and transition terms,
`eq-ch04-thl-debye` for the low-temperature law, `eq-ch04-thl-rxn` for Δ<sub>r</sub>*S*°), because
Chapters 5 and 8 will cite them.

**Chapter 2, Key ideas verbatim** (all real in SB; cite with `\ref`):

- 2.1 Systems, work and heat (`sec-ch02-systems`): "Energy crosses the boundary of a closed
  system only as heat or as work; the change in internal energy is their sum, $\Delta U=q+w$,
  although $q$ and $w$ themselves depend on the path."
- 2.2 Expansion work and reversibility (`sec-ch02-work`): "The work a gas does while expanding
  depends on the path; of all isothermal expansions between two states, the reversible one,
  during which the external pressure matches the gas pressure at every stage, yields the most
  work."
- 2.3 Heat capacity and enthalpy (`sec-ch02-heatcap`): "Heat supplied at constant volume equals
  the change in internal energy and at constant pressure the change in enthalpy $H=U+pV$; the
  heat capacities are the slopes of $U$ and $H$ against temperature."
- 2.4 Adiabatic processes (`sec-ch02-adiabatic`): "In an adiabatic change the work alone changes
  the internal energy, so a gas warms when compressed and cools when it does work as it expands;
  on a reversible path an ideal gas keeps $pV^\gamma$ constant."
- 2.5 How internal energy and enthalpy depend on conditions (`sec-ch02-dependence`): "In a real
  substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a throttled
  real gas changes its temperature because its enthalpy depends on pressure."

**Chapter 3 Thermochemistry** (merged into SB before you start; read the parts you use; cite only
as `Section~\ref{…}`, because its equation labels may have changed at the merge):

- 3.1 Transition and reaction enthalpies (`sec-ch03-transitions`; renamed 2026-11-12): "Standard
  states; enthalpies of transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus
  Δ<sub>r</sub>*U*", Math note "Stoichiometric sums with signed coefficients". It defines the
  standard state (° with *p*° = 1 bar; for a gas the hypothetical ideal gas at *p*°), *ν*<sub>B</sub>
  (negative for reactants), Σ<sub>B</sub>, Δ*ν*<sub>g</sub>, Δ<sub>trs</sub>, and the book's one
  mention of the plimsoll, which you never repeat.
- 3.2 Standard enthalpies of formation (`sec-ch03-formation`): "Δ<sub>r</sub>*H*° from
  Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits". Its central sum,
  Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), is the model for yours. Note the one
  difference the reader must not miss: elements in their reference states have Δ<sub>f</sub>*H*° = 0
  by convention but a nonzero *S*<sub>m</sub>°, because entropy has a true zero; there is no
  "entropy of formation" in your sums.
- 3.3 Calorimetry and Kirchhoff's law (`sec-ch03-calorimetry`):
  "Bomb and constant-pressure calorimetry; differential scanning calorimetry (protein unfolding);
  Kirchhoff's law", Math note "Integrating Δ*C*<sub>*p*</sub>(*T*)". Heat capacities are measured
  by calorimetry; one clause pointing to Section 3.3 tells the reader where your *C*<sub>*p*</sub>
  data come from (low-temperature adiabatic calorimetry is a variant; one sentence at most).

**After this section (forward links).** Chapter 5 combines Δ<sub>r</sub>*S*° with
Δ<sub>r</sub>*H*° into Δ<sub>r</sub>*G*°; Chapter 8 uses both for equilibrium constants; Chapter 23
computes entropies from molecular properties, which is how the residual entropy of CO and ice was
recognized (calorimetric versus statistical entropy). At most one forward pointer outside Chapter 4
(`spec/voice_textbook.md` §6.4): if the residual-entropy story needs "the entropy computed from
molecular properties", spend the pointer there (Chapter 23); otherwise spend it on Chapter 5.
Pointers to Sections 4.1–4.3 are fine, one or two.

## 3. Prerequisites the reader brings

General chemistry: a table of standard entropies at 298 K and the rule of thumb that gases have
more entropy than liquids and solids, probably with "disorder" as the reason. Chapter 1: absolute
zero (`sec-ch01-ideal`), *R* = *N*<sub>A</sub>*k*<sub>B</sub> (`sec-ch01-speeds`). Chapter 2:
heat capacities as slopes (`eq-ch02-cap-cp`, `eq-ch02-cap-cv`), the heat-capacity polynomial
(`eq-ch02-cap-poly`), the power rule of integration (2.3's Math note near
`eq-ch02-cap-dh-int`). Chapter 3: standard states, *ν*<sub>B</sub> and Σ<sub>B</sub>, transition
enthalpies at their transition temperatures. Section 4.1: *S* = *k*<sub>B</sub> ln *W*, counting,
ln of a product and of a power. Section 4.2: Δ*S* = ∫*C*<sub>*p*</sub>/*T* d*T* at constant
pressure, Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub>.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *S*; molar subscript m and standard-state °, so
*S*<sub>m</sub> and *S*<sub>m</sub>° (`S_\mathrm{m}`, `S_\mathrm{m}^\circ`; superscript after
subscript as written here); *C*<sub>*p*,m</sub>, *C*<sub>*V*,m</sub> (`C_{p,\mathrm{m}}`);
Δ<sub>r</sub>*S*° (`\Delta_\mathrm{r}S^\circ`, process subscript on the Δ, §1); *ν*<sub>B</sub>
and Σ<sub>B</sub> (§3, with Section 3.1's sign convention); *T*, *R*, *k*<sub>B</sub>, *W*,
*N*, *N*<sub>A</sub>; Δ<sub>trs</sub>*H*, Δ<sub>trs</sub>*S*, *T*<sub>trs</sub> and
Δ*ν*<sub>g</sub> in the forms the merged Section 3.1 uses (check `SB/src/ch03_01.tex` and
`ROOT/spec/notation.md` §9 for the decision); Δ<sub>fus</sub>, Δ<sub>vap</sub> (§1).

**Not in notation.md; propose in your note:**
- ***Θ*<sub>D</sub>**, the Debye temperature (`\Theta_\mathrm{D}`), only if you write the Debye
  law with its constant; it matches *Θ*<sub>R</sub> and *Θ*<sub>V</sub> of notation.md §7. You may
  not need it: the law can be stated as *C*<sub>*p*,m</sub> ∝ *T*<sup>3</sup> at low temperature,
  which already gives *S*<sub>m</sub>(*T*) = *C*<sub>*p*,m</sub>(*T*)/3 at the lowest measured
  point, the only form the calculation uses. If you write the full form, its pure-number factor
  (12π<sup>4</sup>/5) is part of the equation, not a datum.
- Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub>, *T*<sub>hot</sub>, *T*<sub>cold</sub> if you need them, in
  the forms all four Chapter 4 writers use (`\Delta S_\mathrm{sur}`, `\Delta S_\mathrm{tot}`).
- A symbol for the residual entropy, if you need one in an equation: propose it (for example
  *S*<sub>m,0</sub>, the molar entropy remaining at *T* → 0, `S_{\mathrm{m},0}`); otherwise write
  "residual entropy" in words.

**Collisions:** never write the Debye law as *aT*<sup>3</sup> (*a* is the van der Waals constant,
§3) or with *c* (speed of light); use the proportionality or *Θ*<sub>D</sub>. *γ* is Chapter 2 only.
Never *T*<sub>f</sub> (final; Δ<sub>f</sub> formation) or *T*<sub>b</sub> (beside the Boyle
temperature *T*<sub>B</sub>) for a melting or boiling point; use *T*<sub>trs</sub> with the
transition named in words, or the words alone with `\val`. Δ<sub>f</sub>*S*° does not exist in this
book; do not write it. *W* is only the number of microstates. The ° is for standard states only.

**Terms** (`\term` once each): third law of thermodynamics, perfect crystal (if you define it),
absolute entropy (or "third-law entropy"; choose one, mention the other once), standard molar
entropy, Debye *T*<sup>3</sup> law (or "Debye extrapolation"), residual entropy, standard reaction
entropy. Do not `\term` entropy (4.1), heat capacity (2.3), standard state (3.1) or entropy of
transition (4.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 4 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch04/registry_values.md`, and the
registry agent's numbers check is `work/ch04/flags_registry.json`. Read **both in full**: a
finding there may concern every section, and this section is the most data-heavy of the chapter.
Likely needs here:

- one **low-temperature heat-capacity data set** for a single substance, from about 10–15 K up to
  298.15 K, with the temperatures and enthalpies of its transitions and the third-law entropy the
  original paper reports (so that your integration can be checked against it); a substance with a
  transition below 298.15 K shows the steps; the registry agent chooses, and you follow its
  choice rather than switching substances;
- *S*<sub>m</sub>° at 298.15 K for the species in your examples and exercises (CODATA Key Values
  first, NIST-JANAF otherwise), and for a short table that shows the trends (solids, liquids,
  gases; light and heavy; simple and complex molecules; diamond and graphite);
- the **measured residual entropies** of CO and of ice (or their calorimetric and statistical
  entropies, whose difference is the residual entropy), with the original papers named;
- the Debye temperature of a solid, only if you use *Θ*<sub>D</sub>;
- history entries (`history` section) for any name or date you write: the Nernst heat theorem,
  Planck's statement, Giauque's measurements, Pauling's count for ice. None of these exists yet;
  add each with a checked source, or leave the name out.

*R* comes from `gas_constant()` in `SB/compute/registry.py`. A needed value that is missing is
added by you to `SB/registry/data.json` with its exact source (paper, table, conditions) and
reported in your note; never typed. The ln 2 and ln(3/2) of the residual entropies are exact
consequences of the counting and may appear as such in equations; their numerical values in
J K⁻¹ mol⁻¹ come from the script.

Every number, including temperatures, alt text, table entries and solutions, reaches the text
through `\val{s44-…}` from `compute/ch04/ch04_04.py`. Write 298.15 K where the exact standard
temperature is meant, which is most of this section (`spec/formatting.md` §7).

## 6. Math to explain at first use

1. **Numerical integration of *C*<sub>*p*</sub>/*T* from data** (the outline's Math note). When a
   function is known only at measured points, the area under it is approximated by joining
   neighboring points with straight lines and adding the trapezoids, each of area (width) ×
   (average of its two heights); closer points give a better estimate. Place it where you first
   integrate the data. The compute script does the sum (for example `numpy.trapezoid`; the older
   name `numpy.trapz` is deprecated since NumPy 2.0, so check which one the installed NumPy has), and the Worked example shows two or three
   trapezoids by hand so the reader sees what the script does.
2. **The power rule, at the Debye extrapolation:** ∫*T*<sup>3</sup>/*T* d*T* = *T*<sup>3</sup>/3,
   which is why *S*<sub>m</sub> = *C*<sub>*p*,m</sub>/3 at the lowest point. Section 2.3's Math note
   taught the power rule; since this may be its first use in Chapter 4, one sentence in a Math
   note, citing Section 2.3.
3. **Signed sums**, at Δ<sub>r</sub>*S*° = Σ*ν*<sub>B</sub>*S*<sub>m</sub>°(B): Section 3.1's Math
   note explained them in Chapter 3, and a technique is explained again briefly at its first use
   in each chapter (`spec/formatting.md` §5a). One or two sentences (one term per species,
   *ν*<sub>B</sub> negative for reactants), citing Section 3.1.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5). Three Math notes are more than most sections carry;
keep the second and third to a sentence or two.

## 7. References to imitate for form, not content

`book/src/ch02_03.tex` (heat-capacity data, the polynomial table, a Worked example on integrating
a heat capacity, `\val` in tables and captions), `book/src/ch02_05.tex` (the latest edited wave-1
section), the merged Chapter 3 sections in SB (Section 3.2's table of formation enthalpies and its
sum are the closest model for your table and Δ<sub>r</sub>*S*°), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch02/ch02_03.py` (reading tabulated data from the registry,
writing CSV). For a data plot with CSV and a long description: `fig-ch02-cap-gases` in
`book/src/ch02_03.tex`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what
sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch04_04.tex` | replace the placeholder; starts `\section{Entropy at absolute zero and above}\label{sec-ch04-thirdlaw}` (numbers as 4.4) |
| `SB/src/ch04_04_exercises.tex` | starts `\exgroup{sec-ch04-thirdlaw}`, then exercises and problems |
| `SB/src/ch04_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch04/ch04_04.py` | every number; writes `SB/compute/out/ch04_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch04_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch04/04-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `thl-`: `eq-ch04-thl-…`, `fig-ch04-thl-…`,
`tab-ch04-thl-…`, `ex-ch04-thl-…`, `der-ch04-thl-…`, `exr-ch04-thl-…`. `\val` keys start with
`s44-`. Do not edit the chapter file `SB/src/ch04.tex`, the placeholders for 4.1–4.3, the opener,
Chapters 1–3, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`, defined 2026-11-12),
`lookback` and `mathnote`. No interactive elements during the sprint: no `tryit` and no
`\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s44/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch4\.S4|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s44/src/ch04_04.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Worked example**: the absolute molar entropy of the registry's substance at 298.15 K (or at
  a transition) from its heat-capacity table: the Debye term at the lowest point, the trapezoid
  sum (two or three trapezoids shown, the rest from the script), each transition's
  Δ<sub>trs</sub>*H*/*T*<sub>trs</sub>, the total compared with the value the paper reports; Your
  turn on the share of one segment or one transition;
- a **Derivation**: Pauling's count for ice, *W* = (3/2)<sup>*N*</sup> for *N* water molecules,
  hence a residual entropy *R* ln(3/2) per mole, from the rules the hydrogen atoms obey (each
  oxygen has two near and two far hydrogens; each hydrogen sits between two oxygens), told in
  plain words with Section 4.1's counting and logarithm rules; then the comparison with the
  measured value. Alternatively, if the derivation crowds the section, the simpler CO count
  (two orientations, *W* = 2<sup>*N*</sup>, *R* ln 2) in the text and ice as a problem;
- a **Common misconception**, worded as the wrong idea: "Many students expect every substance to
  have zero entropy at absolute zero." The third law speaks of perfect crystals; CO and ice keep
  orientations frozen in as they cool, and their residual entropies are measured (registry). This
  is a real misconception and in scope; the list in `spec/style_guide.md` §9 also has "all motion
  stops at absolute zero", which the text must never imply: *W* = 1 means one arrangement of
  lowest energy, not motionless atoms (one plain sentence, no zero-point energy formula, since
  quantum ideas stay qualitative in Part I, §1);
- a **Quick example**: Δ<sub>r</sub>*S*° for one reaction from the table, with the sign predicted
  first from Δ*ν*<sub>g</sub> (Section 3.1's symbol) and then confirmed, for example the ammonia
  synthesis or the decomposition of calcium carbonate.

An **In practice** box is optional and must replace a box above, not add a fifth; only if a real
application with a number fits naturally (for example why the ammonia synthesis loses entropy and
what that means for the heat its surroundings must gain, without equilibrium constants). No
historical image is needed; the third law's history is at most a sentence, and a portrait of
Nernst or Giauque is excluded by the 2026-11-12 rule.

Figures (one or two, plus a table): the measured *C*<sub>*p*,m</sub>/*T* against *T* for the
registry's substance from 0 K to 298.15 K, with the Debye extrapolation drawn differently from the
data (dashed, labeled directly), the area under it shaded and the transitions marked, and, if it
helps, a second panel sharing the temperature axis with *S*<sub>m</sub>(*T*) rising smoothly and
jumping at each transition (panels compared directly, labeled (a) and (b);
`spec/figures_and_accessibility.md` §2). One message: the absolute entropy is the area under
*C*<sub>*p*</sub>/*T* plus the transition steps. Data points as markers, the integral as a line;
CSV of both. A table of *S*<sub>m</sub>° at 298.15 K for about eight to twelve substances chosen to
show the trends, caption first sentence stating the point (gases far above liquids and solids;
heavier and more flexible molecules higher; diamond far below graphite), ordered by phase, never
by any visual encoding alone. Each figure with caption (finding first), alt text and long
description through `\val`.

**Quantum ideas stay qualitative** (`spec/style_guide.md` §1). The Debye law is stated as an
observed and explained low-temperature behavior of crystals ("at the lowest temperatures fewer and
fewer of the crystal's vibrations can take up energy"), not derived; no phonons, energy levels or
quantum numbers. The trends of *S*<sub>m</sub>° are explained with Section 4.1's picture (more ways
to share energy and to arrange the molecules), never with "disorder" alone.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the entropy at the lowest measured temperature from the
Debye law; the trapezoid estimate of ∫*C*<sub>*p*</sub>/*T* d*T* over a short stretch of a table,
and how it changes when every second point is dropped; the entropy a substance gains on melting,
added to its value at the melting point; Δ<sub>r</sub>*S*° for the combustion of methane, the
decomposition of calcium carbonate and the synthesis of ammonia, with the sign predicted from
Δ*ν*<sub>g</sub> before computing; the residual entropy of a crystal whose molecules can sit in two
orientations (CO, N<sub>2</sub>O) against the measured value; why diamond's *S*<sub>m</sub>° is so
much smaller than graphite's. Problems 1–3, for example: a full third-law entropy from a data table
with one transition, compared with the tabulated *S*<sub>m</sub>°; Δ<sub>r</sub>*S*° carried from
298.15 K to a reactor temperature with Δ<sub>r</sub>*C*<sub>*p*</sub>° (the entropy analog of
Kirchhoff's law of Section 3.3, with Section 4.2's integral); Δ*S*<sub>tot</sub> of a reaction at
298.15 K from Δ<sub>r</sub>*S*° and Δ*S*<sub>sur</sub> = −Δ<sub>r</sub>*H*°/*T* (Sections 4.1 and
3.2), and the temperature above which its sign changes, without naming the Gibbs energy. Each with
a full worked solution whose numbers come from the compute script. Vary contexts (materials,
industry, the atmosphere, biology). Avoid aqueous ions (their *S*<sub>m</sub>° rests on a
convention that belongs to Chapters 7 and 9) and equilibrium constants (Chapter 8).
