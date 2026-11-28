# Section packet: 4.1 Spontaneous change and molecular arrangements

Chapter 4 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited; you work only in your sandbox
`sandboxes/s41/` (called SB below), a copy of `book/` prepared by the orchestrator once Chapter 3
is merged. Sections 4.2, 4.3 and 4.4 are written at the same time in `sandboxes/s42/`, `s43/` and
`s44/`; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 4.1 *Spontaneous change and molecular arrangements*, Chapter 4 *Entropy and the arrow of change*, the first section of the chapter.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 600 words on the direction of change, 1,100 on microstates and counting (with the
  two Math notes), 700 on *S* = *k*<sub>B</sub> ln *W*, additivity and why entropy is not
  disorder, 700 on the entropy of the surroundings, 900 on Δ*S*<sub>tot</sub> ≥ 0 and the flow of
  heat from hot to cold, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 4.1 | Spontaneous change and molecular arrangements | 5 | Direction of change; entropy as the number of accessible microstates, *S* = *k*<sub>B</sub> ln *W* (brief; developed in Chapter 23); not "disorder"; entropy of the surroundings; Δ*S*<sub>tot</sub> ≥ 0 | Logarithm of a product; counting arrangements |

- **Chapter idea** (the opener stub `SB/src/ch04_opener.tex`, written by the orchestrator; do not
  edit it): "The first law would allow a cold cup of coffee to heat itself up; the second law
  explains why it never does, and sets the limit on every engine and power plant." This section
  carries the first half of that promise. By its end the reader should see why heat flows from
  the hot coffee to the cooler room and never back, with a number for the entropy produced.
  The engines and power plants are Section 4.3's.

## 2. Neighbors

**Who owns what in Chapter 4.** All four sections are written at the same time. In SB, Sections
4.2–4.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch04-entropy}`, `Section~\ref{sec-ch04-carnot}` and
`Section~\ref{sec-ch04-thirdlaw}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| **Direction of change; "spontaneous" (not "fast"); microstates and *W*; counting arrangements; *S* = *k*<sub>B</sub> ln *W*, briefly; entropy is additive; entropy is not "disorder"; entropy of the surroundings Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T* for surroundings large enough to keep their temperature; Δ*S*<sub>tot</sub> ≥ 0 (the second law, as this book first states it); heat flows from hot to cold** | **4.1** |
| d*S* = đ*q*<sub>rev</sub>/*T* for the system; entropy as a state function; Δ*S* for isothermal expansion (agreeing with your count), free expansion, heating (∫*C*/*T* d*T*), phase transitions; Trouton's rule; a finite body cooling (the coffee cup with numbers); misconception "the entropy of the system must increase" | 4.2 |
| Heat engines, the Carnot cycle, efficiency 1 − *T*<sub>cold</sub>/*T*<sub>hot</sub>, refrigerators and heat pumps; Clausius inequality; the Kelvin and Clausius statements of the second law | 4.3 |
| Third law, absolute entropies from heat capacities, Debye extrapolation, residual entropy, *S*<sub>m</sub>°, Δ<sub>r</sub>*S*° | 4.4 |

So in this section: state Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T* for large surroundings at
constant temperature, with the physical reason for the 1/*T* in words, but do **not** write
d*S* = đ*q*<sub>rev</sub>/*T* for a general system or integrate anything over temperature (4.2).
Give the entropy change for doubling the volume of a gas from counting (*nR* ln 2); Section 4.2
derives *nR* ln(*V*<sub>f</sub>/*V*<sub>i</sub>) from heat and cites your count, so do not do it
both ways here. Do not use "Clausius", "Kelvin statement" or "Clausius inequality" (4.3), and do
not compute a cooling cup with a logarithm of temperatures (4.2); your hot-to-cold example uses
two bodies large enough that their temperatures stay fixed. No reaction entropies and no
*S*<sub>m</sub>° values (4.4). You `\term` **second law of thermodynamics**; 4.3 adds the
historical statements and cites you.

- **4.2 Entropy changes in physical processes** (`sec-ch04-entropy`, parallel), outline row:
  "d*S* = d*q*<sub>rev</sub>/*T*; expansion, heating and phase transitions; Trouton's rule and its
  exceptions", Math note "∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>)". It needs from you, in
  numbered equations with clear labels: *S* = *k*<sub>B</sub> ln *W* (suggested
  `eq-ch04-spo-boltzmann`), Δ*S*<sub>sur</sub> = −*q*/*T* (suggested `eq-ch04-spo-sur`) and
  Δ*S*<sub>tot</sub> = Δ*S* + Δ*S*<sub>sur</sub> ≥ 0 (suggested `eq-ch04-spo-tot`). It will cite
  them only by section number until the merge.
- **4.3 Heat engines and the Carnot cycle** (`sec-ch04-carnot`, parallel), outline row: "Carnot
  cycle; maximum efficiency 1 − *T*<sub>c</sub>/*T*<sub>h</sub>; refrigerators and heat pumps;
  Clausius inequality; statements of the second law", Math note "Cyclic integrals: a state
  function returns to its start".
- **4.4 Entropy at absolute zero and above** (`sec-ch04-thirdlaw`, parallel), outline row:
  "Third law; entropies from heat-capacity data (Debye *T*<sup>3</sup> law); residual entropy (CO,
  ice); standard reaction entropies", Math note "Numerical integration of *C*<sub>*p*</sub>/*T* from
  data". It uses your *W* = 1 for a perfect crystal and your counting for residual entropy.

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

- 3.1 Transition and reaction enthalpies (`sec-ch03-transitions`): "Standard states;
  enthalpies of transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus
  Δ<sub>r</sub>*U*", Math note "Stoichiometric sums with signed coefficients". It introduces the
  standard state (° with *p*° = 1 bar, and the book's one mention of the plimsoll, which you never
  repeat), Δ<sub>trs</sub>, Δ<sub>c</sub> and Δ*ν*<sub>g</sub>.
- 3.2 Standard enthalpies of formation (`sec-ch03-formation`): "Δ<sub>r</sub>*H*° from
  Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits".
- 3.3 Calorimetry and Kirchhoff's law (`sec-ch03-calorimetry`):
  "Bomb and constant-pressure calorimetry; differential scanning calorimetry (protein unfolding);
  Kirchhoff's law".

Chapter 3 carries a Common misconception that a large negative reaction enthalpy means a fast
reaction; 2.1 has "a hot object contains heat". Do not repeat either. Your "spontaneous is not
fast" point is one sentence with a pointer back to Section 3.1 at most, not a second box.

**After this section (forward links).** Chapter 5 turns Δ*S*<sub>tot</sub> at constant *T* and *p*
into the Gibbs energy (Δ*S*<sub>sur</sub> = −Δ*H*/*T* is the bridge, so state it cleanly, but do
not define *G*); Chapter 23 develops the statistical entropy (the outline asks you to say so);
Chapter 6 treats phase transitions. At most one forward pointer outside Chapter 4
(`spec/voice_textbook.md` §6.4): use it for Chapter 23. Pointers to Sections 4.2–4.4 are fine,
one or two.

## 3. Prerequisites the reader brings

General chemistry: the idea that some processes "go" and others do not, probably with the word
entropy attached to "disorder" (which this section replaces), and a first look at ΔG. Chapter 1:
absolute zero and the thermodynamic temperature (`sec-ch01-ideal`), the Boltzmann constant and
*R* = *N*<sub>A</sub>*k*<sub>B</sub> (`sec-ch01-speeds`, around `eq-ch01-spd-ke`), the
Maxwell–Boltzmann distribution (`eq-ch01-spd-mb`, `fig-ch01-spd-mb`) as the reader's one picture
of energy spread over molecules. Chapter 2: system, surroundings, isolated system, heat as energy
in transit (2.1; `eq-ch02-sys-firstlaw`); reversible and irreversible change (2.2); Δ*H* = *q*<sub>*p*</sub>
(`eq-ch02-cap-qp`), which gives *q*<sub>sur</sub> = −Δ*H* at constant pressure; the expansion of a
gas into a vacuum, in which *q* = 0 and *w* = 0 (2.5, Common misconception near
`eq-ch02-dep-mujt`), your cleanest example of a spontaneous change that the first law does not
explain. Chapter 3: Δ<sub>c</sub>*H*° and Δ<sub>r</sub>*H*° values for the heat a reaction gives
to its surroundings.

## 4. Notation (`spec/notation.md`)

**Listed:** *S* entropy (§3); *k*<sub>B</sub> always with its subscript (§2, §8); *W* number of
microstates (§7, Part V; you introduce it early, as the outline asks); *N*<sub>A</sub>, *R*;
*q*, *w* (heat and work **to** the system), *q*<sub>rev</sub> (§3); đ*q* written `$\dbar q$`
(settled 2026-11-12) if you need an infinitesimal heat at all; *T*, *U*, *H*; subscripts i and f;
Δ<sub>r</sub>*H*°, Δ<sub>c</sub>*H*° as Chapter 3 writes them (`\Delta_\mathrm{r}H^\circ`).
Chapter 1 writes the number of molecules as *N*.

**Not in notation.md; use these forms and propose them in your note** (all four Chapter 4 writers
use the same forms):
- Δ*S*<sub>sur</sub> and Δ*S*<sub>tot</sub>, entropy change of the surroundings and of system plus
  surroundings: `\Delta S_\mathrm{sur}`, `\Delta S_\mathrm{tot}`. The label sits on *S*, not on the
  Δ, because it names a body, not a process (process subscripts on the Δ, as in
  Δ<sub>vap</sub>*S*, are 4.2's). Plain Δ*S* is the system's. *q*<sub>sur</sub> = −*q* likewise.
- *T*<sub>hot</sub> and *T*<sub>cold</sub> for two bodies or reservoirs: `T_\mathrm{hot}`,
  `T_\mathrm{cold}`. Not *T*<sub>c</sub>, which is the critical temperature (§3, Chapter 1) and
  returns in Chapter 6; not *T*<sub>h</sub> alone either, so the pair stays symmetric. Section 4.3
  uses the same forms, although the outline writes *T*<sub>c</sub>/*T*<sub>h</sub>.
- A symbol for the number of molecules in one half of a box, if you need one in an equation:
  propose it; prefer words where a count appears once. The generic letters of Math notes are *x*,
  *y*, *z*.

**Collisions:** *W* (microstates) and *w* (work) differ only in case; never use *W* for work or
for anything else, and say "number of microstates" in words beside the first few uses. *k* alone
is the rate constant. *β* (1/*k*<sub>B</sub>*T*) and *Ω* are not to be used for anything here.
Subscript f is "final"; Δ<sub>f</sub> is "formation". The ° is for standard states only.

**Terms** (`\term` once each): spontaneous change (often "spontaneous process"), microstate,
macrostate (only if you use it; otherwise "state" with an explanation), entropy, second law of
thermodynamics. "Isolated system", "reversible change", "surroundings" are Chapter 2's terms: use
them, do not `\term` them again. Leave "heat reservoir" to 4.3; you can say "surroundings large
enough that their temperature does not change". Write "Gibbs energy" nowhere here.

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 4 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch04/registry_values.md`, and the
registry agent's numbers check is `work/ch04/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: `constants.k_B`, `constants.N_A`;
*R* from `gas_constant()` in `SB/compute/registry.py`; one standard reaction or combustion
enthalpy from Chapter 3's entries (for example the combustion of methane or of glucose) for
Δ*S*<sub>sur</sub> = −Δ*H*/*T*; the conventional temperature 298.15 K from the key Chapter 3
added. Conditions you choose (an amount of heat, two temperatures, a number of molecules) are set
in the compute script and reach the text through `\val`, like data. A needed value that is
missing is added by you to `SB/registry/data.json` with its exact source and reported in your
note; never typed. Facts about history (Boltzmann, the formula on his grave) need a checked
source in the registry's `history` section, or leave them out.

Every number, including temperatures, counts derived from your toy model (2<sup>*N*</sup>, a
binomial coefficient, a probability), alt text and solutions, reaches the text through
`\val{s41-…}` from `compute/ch04/ch04_01.py`. The integers that define a model ("four
molecules", "two halves") are part of its statement and may be written as words; everything
derived from them is computed. A converted temperature keeps the decimals of its input
(`spec/formatting.md` §7: 20.0 °C becomes 293.2 K); write 298.15 K only for the exact standard
temperature.

## 6. Math to explain at first use

Both are in the outline's Math notes; Chapter 2 explained the rules for logarithms (2.2, 2.4),
but a technique is explained again briefly at its first use in each chapter
(`spec/formatting.md` §5a).

1. **Counting arrangements.** How many ways *N* distinguishable molecules can be placed in two
   halves (2<sup>*N*</sup>, because each molecule has two choices and choices multiply), and how
   many of them put a given number in the left half (the binomial coefficient, with the factorial
   explained in a clause). Place it at the first count.
2. **Logarithm of a product.** ln(*xy*) = ln *x* + ln *y* and ln(*x*<sup>*N*</sup>) = *N* ln *x*:
   why multiplying the microstates of two independent systems adds their entropies, and why
   *k*<sub>B</sub> ln 2<sup>*N*</sup> becomes *N**k*<sub>B</sub> ln 2 = *nR* ln 2. Place it where
   additivity is argued.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (Math notes on logarithms, a Derivation, a Worked example with Your turn),
`book/src/ch02_05.tex` (the latest edited wave-1 section), the merged Chapter 3 sections in SB
(the newest edited prose), their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch02/ch02_02.py`. For a data plot with CSV and long description: `fig-ch01-spd-mb`
in `book/src/ch01_02.tex` with its compute function. For a TikZ schematic whose labels carry
numbers: `book/figures/src/ch02_01_signs.tex` with its `_svg.tex` twin and the values file
`figures/src/ch02_01_values.tex` written by the compute script. Read Section 2.1 (isolated system,
heat in transit) and 1.2 (*k*<sub>B</sub>, the speed distribution) so nothing is taught twice.
The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from
Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch04_01.tex` | replace the placeholder; starts `\section{Spontaneous change and molecular arrangements}\label{sec-ch04-spontaneous}` (numbers as 4.1) |
| `SB/src/ch04_01_exercises.tex` | starts `\exgroup{sec-ch04-spontaneous}`, then exercises and problems |
| `SB/src/ch04_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch04/ch04_01.py` | every number; writes `SB/compute/out/ch04_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch04_01_*`; TikZ sources in `SB/figures/src/`; a third-party image, if any, in `SB/figures/thirdparty/` |
| `work/ch04/04-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `spo-`: `eq-ch04-spo-…`, `fig-ch04-spo-…`,
`tab-ch04-spo-…`, `ex-ch04-spo-…`, `der-ch04-spo-…`, `exr-ch04-spo-…`. `\val` keys start with
`s41-`. Do not edit the chapter file `SB/src/ch04.tex`, the placeholders for 4.2–4.4, the opener,
Chapters 1–3, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`, defined 2026-11-12),
`lookback` and `mathnote`. No interactive elements during the sprint: no `tryit` and no
`\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s41/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch4\.S1|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s41/src/ch04_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example,
because the section introduces quantitative relations (*S* = *k*<sub>B</sub> ln *W*,
Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub>). Likely:

- a **Common misconception**, worded as the wrong idea: "Many students picture entropy as
  disorder, so that a state that looks tidier must have less entropy." The reply goes through
  microstates and the dispersal of energy (`spec/style_guide.md` §9). Choose a counterexample
  the reader can check with a number: two snapshots of a gas at two temperatures look equally
  "disordered", yet the hotter gas has more ways to share its energy (the Maxwell–Boltzmann
  distribution of Section 1.2 is broader); or a shuffled deck of cards, whose
  *k*<sub>B</sub> ln(52!) is a vanishing number of J K⁻¹ next to the entropy a mole of gas gains
  on doubling its volume. Avoid a crystallization or freezing example: that is 4.2's
  misconception (the entropy of the system may fall when the total rises).
- a **Worked example** on the second law with heat: a quantity of heat passing from a hot body to
  a cold one, both large enough to keep their temperatures, with Δ*S*<sub>tot</sub> =
  *q*(1/*T*<sub>cold</sub> − 1/*T*<sub>hot</sub>) > 0, and the reverse giving a negative total;
  choose a chemical or everyday setting (a reaction vessel in a cooling bath, a cold pack, the
  coffee and the room of the opener) and state why the bodies keep their temperatures;
- a **Quick example**: Δ*S*<sub>sur</sub> = −Δ<sub>r</sub>*H*°/*T* at 298.15 K for a strongly
  exothermic reaction from Chapter 3, per mole of reaction in J K⁻¹ mol⁻¹, with one sentence that
  the system's own Δ*S* is still needed to decide the direction (4.4 supplies it; Chapter 5 then
  combines the two, with no pointer needed);
- optionally a **Derivation** or a Worked example that counts: the probability that all *N*
  molecules of a gas are found in one half, for *N* = 10, 100 and a mole, and the entropy
  change *nR* ln 2 for doubling the volume, done from 2<sup>*N*</sup> and the two Math notes.

No In practice box is expected here; a real application with a number fits 4.3 better. No
historical image is needed. If the text names Boltzmann and his formula with a registry source,
a photograph of his grave in Vienna (with *S* = *k* log *W* engraved) would be a historical result
rather than a bare portrait, but such photographs on Wikimedia Commons are usually CC BY-SA, which
is decided case by case (`spec/figures_and_accessibility.md` §1a); propose it in your note rather
than adding it. The engraving writes *k* without the subscript; if you show it, say so.

Figures (one or two): a plot of the number of microstates (or the probability) against the number
of molecules in the left half, for a small and a larger *N*, with the fraction on the horizontal
axis so the narrowing is visible (one message: the even split becomes overwhelmingly probable as
*N* grows), drawn by the compute script with CSV and a long description; optionally a small TikZ
schematic of four molecules in two halves with their 16 arrangements grouped by count (labels from
a values file, not typed). Each figure with caption (finding first), alt text and long
description through `\val`, as in Section 1.2.

**Quantum ideas stay qualitative** (`spec/style_guide.md` §1). Count positions, which needs no
quantum mechanics. Describe the dispersal of energy in words, with the Maxwell–Boltzmann
distribution as the picture: more energy, or more room, gives more ways to arrange the molecules
and their motion. No energy levels, no quanta shared among oscillators, no partition functions.
If you find you cannot make the 1/*T* of Δ*S*<sub>sur</sub> plausible without a parcel-of-energy
model, write the plain-words argument (the same heat opens up relatively more arrangements in a
cold body than in a hot one, which already has many) and propose the model in your note for the
editor.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the number of arrangements of a few molecules and the
probability of a lopsided split; the entropy change when a sample of gas doubles its volume (or
spreads into a vessel three times larger) from counting; the entropy of two independent systems
together (additivity through the logarithm); Δ*S*<sub>sur</sub> for a fuel burning, for sweat
evaporating from skin (sign only, or with Δ<sub>vap</sub>*H* from Chapter 3), for an endothermic
dissolution; Δ*S*<sub>tot</sub> for heat leaking into a freezer or out of a warm room. Problems
1–3, for example: how the entropy produced by a fixed heat transfer shrinks as the temperature
difference shrinks, and what that says about reversible change; the chance of a 1 percent
departure from an even split for a nanoscale droplet versus a laboratory sample. Each with a full
worked solution whose numbers come from the compute script. Vary contexts (the atmosphere, the
laboratory, biology). Avoid anything that needs d*S* = đ*q*<sub>rev</sub>/*T* integrated over
temperature (4.2), an efficiency (4.3) or *S*<sub>m</sub>° (4.4).
