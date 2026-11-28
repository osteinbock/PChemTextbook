# Section packet: 4.2 Entropy changes in physical processes

Chapter 4 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited; you work only in your sandbox
`sandboxes/s42/` (called SB below), a copy of `book/` prepared by the orchestrator once Chapter 3
is merged. Sections 4.1, 4.3 and 4.4 are written at the same time in `sandboxes/s41/`, `s43/` and
`s44/`; the orchestrator merges all four into `book/` afterward.

## 1. Assignment

- **Section:** 4.2 *Entropy changes in physical processes*, Chapter 4 *Entropy and the arrow of change*, the second of four sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent
  (3,200–4,800) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 700 words on d*S* = đ*q*<sub>rev</sub>/*T* and entropy as a state function, 800 on
  isothermal and free expansion, 800 on heating (with the Math note), 600 on phase transitions,
  600 on Trouton's rule and its exceptions, 500 on the total entropy of irreversible processes,
  boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 4.2 | Entropy changes in physical processes | 5 | d*S* = d*q*<sub>rev</sub>/*T*; expansion, heating and phase transitions; Trouton's rule and its exceptions | ∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>) |

  The outline writes d*q*<sub>rev</sub>; the book writes the inexact differential đ*q*<sub>rev</sub>
  (`$\dbar q_\mathrm{rev}$`, settled 2026-11-12).
- **Chapter idea** (the opener stub `SB/src/ch04_opener.tex`, written by the orchestrator; do not
  edit it): "The first law would allow a cold cup of coffee to heat itself up; the second law
  explains why it never does, and sets the limit on every engine and power plant." Section 4.1
  shows with two large bodies why heat flows from hot to cold; this section turns entropy into a
  number you can compute for any physical change, and it can put the actual cup of coffee
  cooling in an actual room on the page: the coffee's entropy falls, the room's rises by more.

## 2. Neighbors

**Who owns what in Chapter 4.** All four sections are written at the same time. In SB, Sections
4.1, 4.3 and 4.4 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch04-spontaneous}`, `Section~\ref{sec-ch04-carnot}` and
`Section~\ref{sec-ch04-thirdlaw}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Direction of change; microstates and *W*; *S* = *k*<sub>B</sub> ln *W*; entropy is additive; not "disorder"; Δ*S*<sub>sur</sub> = *q*<sub>sur</sub>/*T* for large surroundings; Δ*S*<sub>tot</sub> ≥ 0 (the second law); heat flowing between two bodies of fixed temperature; the entropy change *nR* ln 2 for doubling a gas's volume, from counting | 4.1 |
| **d*S* = đ*q*<sub>rev</sub>/*T* for the system; why the reversible heat; entropy as a state function (1/*T* turns the inexact đ*q*<sub>rev</sub> into an exact d*S*); Δ*S* for isothermal expansion of an ideal gas; free expansion through a reversible path; heating at constant pressure or volume; changes of *T* and *V* together; entropies of transition Δ<sub>trs</sub>*S* = Δ<sub>trs</sub>*H*/*T*<sub>trs</sub>; Trouton's rule and its exceptions; Δ*S*<sub>tot</sub> for irreversible physical processes (a finite body cooling, mixing hot and cold water, freezing of supercooled water)** | **4.2** |
| Heat engines, Carnot cycle, efficiency, refrigerators and heat pumps; Clausius inequality d*S* ≥ đ*q*/*T*; the Kelvin and Clausius statements | 4.3 |
| Third law; absolute entropies from heat-capacity data down to 0 K (numerical integration, Debye extrapolation); residual entropy; *S*<sub>m</sub>°; Δ<sub>r</sub>*S*° | 4.4 |

So in this section: cite Section 4.1 for Δ*S*<sub>sur</sub> and Δ*S*<sub>tot</sub> ≥ 0 rather than
re-deriving them, and say once that your *nR* ln(*V*<sub>f</sub>/*V*<sub>i</sub>) agrees with the
count of Section 4.1 for a doubling. Do not state the Clausius inequality or "d*S* > đ*q*/*T* for an
irreversible change" in general (4.3 owns it); for an irreversible process, compute Δ*S* along a
reversible path between the same states and the surroundings' share separately, which is exactly
what the inequality later summarizes. Your heating integrals are analytic (constant heat capacity,
or the polynomial of Section 2.3); integration of measured *C*<sub>*p*</sub>/*T* data from near 0 K,
the Debye law and absolute entropies are 4.4's. No reaction entropies (4.4).

- **4.1 Spontaneous change and molecular arrangements** (`sec-ch04-spontaneous`, parallel),
  outline row: "Direction of change; entropy as the number of accessible microstates, *S* =
  *k*<sub>B</sub> ln *W* (brief; developed in Chapter 23); not 'disorder'; entropy of the
  surroundings; Δ*S*<sub>tot</sub> ≥ 0", Math notes "Logarithm of a product; counting
  arrangements". It `\term`s entropy and the second law.
- **4.3 Heat engines and the Carnot cycle** (`sec-ch04-carnot`, parallel), outline row: "Carnot
  cycle; maximum efficiency 1 − *T*<sub>c</sub>/*T*<sub>h</sub>; refrigerators and heat pumps;
  Clausius inequality; statements of the second law". Its Carnot cycle uses your d*S* =
  đ*q*<sub>rev</sub>/*T*: state it in a numbered equation with a clear label (suggested
  `eq-ch04-ent-def`), and the isothermal-expansion result too (suggested `eq-ch04-ent-iso`).
- **4.4 Entropy at absolute zero and above** (`sec-ch04-thirdlaw`, parallel), outline row:
  "Third law; entropies from heat-capacity data (Debye *T*<sup>3</sup> law); residual entropy (CO,
  ice); standard reaction entropies". It uses your heating integral and your Δ<sub>trs</sub>*S*
  (suggested labels `eq-ch04-ent-heat`, `eq-ch04-ent-trs`).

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

- 3.1 Transition and reaction enthalpies (`sec-ch03-transitions`; renamed 2026-11-12): "Standard states;
  enthalpies of transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus
  Δ<sub>r</sub>*U*". It `\term`s the enthalpies of vaporization, fusion and sublimation and
  introduces Δ<sub>trs</sub> and, if needed, *T*<sub>trs</sub>; it states each transition enthalpy
  at one temperature. Its "After Chapter 3" list told it to leave Δ<sub>trs</sub>*H*/*T* and
  Trouton's rule to you.
- 3.2 Standard enthalpies of formation (`sec-ch03-formation`): "Δ<sub>r</sub>*H*° from
  Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits".
- 3.3 Calorimetry and Kirchhoff's law (`sec-ch03-calorimetry`):
  "Bomb and constant-pressure calorimetry; differential scanning calorimetry (protein unfolding);
  Kirchhoff's law". Its Kirchhoff's law carries a transition enthalpy to another temperature,
  which a supercooled-water problem needs; its DSC data (enthalpy and midpoint temperature of a
  protein's unfolding) give a biological Δ<sub>trs</sub>*S* exercise.

**After this section (forward links).** Chapter 5 uses Δ*S* and Δ*S*<sub>tot</sub> to build the
Gibbs energy; Chapter 6 uses Δ<sub>trs</sub>*S* and Δ<sub>trs</sub>*H* in the Clapeyron equation
(do not mention vapor pressure or phase boundaries); Chapter 23 computes entropies from molecular
properties. At most one forward pointer outside Chapter 4 (`spec/voice_textbook.md` §6.4), and
none is needed. Pointers to Sections 4.3 and 4.4 are fine, one or two.

## 3. Prerequisites the reader brings

Section 4.1 (entropy, Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub> ≥ 0). Chapter 2: reversible change
and the reversible isothermal work *w* = −*nRT* ln(*V*<sub>f</sub>/*V*<sub>i</sub>)
(`eq-ch02-wrev`, with `eq-ch02-wrev-p` for pressures; Derivation `der-ch02-wrev`); Δ*U* = 0 for an
isothermal ideal gas, so *q*<sub>rev</sub> = −*w*<sub>rev</sub>; *C*<sub>*V*</sub>,
*C*<sub>*p*</sub> as slopes (`eq-ch02-cap-cv`, `eq-ch02-cap-cp`), *C*<sub>*p*</sub> − *C*<sub>*V*</sub>
= *nR* (`eq-ch02-cap-cpcv`), the heat-capacity polynomial (`eq-ch02-cap-poly`,
`tab-ch02-cap-coeffs`); inexact and exact differentials and đ*q* (2.5, `sec-ch02-dependence`,
around `eq-ch02-dep-du`); the expansion of a gas into a vacuum with *q* = *w* = 0 (2.5, in its
misconception on throttling). Section 2.1's Math note on state functions is the basis of "Δ*S*
along any path equals Δ*S* along a reversible one"; cite it, do not restate it. Chapter 3: the
transition enthalpies and the temperatures at which they hold.

## 4. Notation (`spec/notation.md`)

**Listed:** *S*; *q*<sub>rev</sub>, *w*<sub>rev</sub> (§3); đ*q* as `$\dbar q$`, so
`\mathrm{d}S=\dbar q_\mathrm{rev}/T`; *T*, *V*, *p*, *n*, *R*; *C*<sub>*p*</sub>, *C*<sub>*V*</sub>,
*C*<sub>*p*,m</sub> (`C_{p,\mathrm{m}}`), *C*<sub>*V*,m</sub>; subscripts i and f; process
subscripts on the Δ: Δ<sub>vap</sub>*S*, Δ<sub>fus</sub>*S*, Δ<sub>sub</sub>*S* (§1), and
Δ<sub>trs</sub>*S* as Chapter 3 writes Δ<sub>trs</sub> (`\Delta_\mathrm{trs}S`). Standard values
carry ° (`\Delta_\mathrm{vap}S^\circ`) only when they are at *p*° = 1 bar; Trouton's rule is
usually stated at the normal boiling point (1 atm), so check which pressure the registry values
refer to and say it once.

**Not in notation.md; use these forms and propose them in your note** (all four Chapter 4 writers
use the same forms): Δ*S*<sub>sur</sub>, Δ*S*<sub>tot</sub> (`\Delta S_\mathrm{sur}`,
`\Delta S_\mathrm{tot}`; the label is on *S*, because it names a body, not a process; plain Δ*S*
is the system's); *T*<sub>hot</sub>, *T*<sub>cold</sub> if you need two temperatures of bodies
(`T_\mathrm{hot}`, `T_\mathrm{cold}`; never *T*<sub>c</sub>, the critical temperature of
Chapter 1). For the temperature of a transition use *T*<sub>trs</sub> in the form the merged
Section 3.1 uses (check `SB/src/ch03_01.tex` and `ROOT/spec/notation.md` §9 for the decision) and
name the transition in words ("where *T*<sub>trs</sub> is the normal boiling point").

**Collisions:** never *T*<sub>f</sub> for a fusion or freezing temperature (f is "final", and
Δ<sub>f</sub> "formation"); never *T*<sub>b</sub> for the boiling point (it sits next to the Boyle
temperature *T*<sub>B</sub> of Chapter 1, and a screen reader hardly separates them); never
*T*<sub>c</sub> for a cold body. *γ* is the heat-capacity ratio in Chapter 2 only (notation.md
§3): write *C*<sub>*V*,m</sub>/*R* or *R*/*C*<sub>*V*,m</sub> instead. *a*, *b*, *c* are taken
(van der Waals constants, speed of light); the Chapter 2 polynomial uses *c*<sub>0</sub> … and
*τ* as Section 2.3 prints them (proposed there). The generic letters of Math notes are *x*, *y*,
*z*. Write a protein's unfolding entropy in words, not with a new process subscript.

**Terms** (`\term` once each): entropy of vaporization, entropy of fusion (or one term,
"entropy of transition", if you treat them together), Trouton's rule. Do not `\term` entropy,
second law or surroundings (4.1, 2.1), reversible change (2.2), exact or inexact differential
(2.5), enthalpy of vaporization (3.1).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 4 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch04/registry_values.md`, and the
registry agent's numbers check is `work/ch04/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: Δ<sub>vap</sub>*H* **at the normal
boiling point** and the normal boiling point for about eight to ten liquids (a run of nonpolar
ones near the Trouton value; hydrogen-bonded ones above it, such as water, ethanol and ammonia;
small or light ones below it, such as methane or hydrogen; and one with associated vapor, such as
acetic acid); Δ<sub>fus</sub>*H* and the melting point of water; *C*<sub>*p*,m</sub> of liquid
water, ice and water vapor; *C*<sub>*p*,m</sub> of a gas or the Chapter 2 polynomial coefficients
(`cp_shomate` entries); the protein unfolding enthalpy and midpoint temperature Chapter 3 used
(`dH_unfold`, `Tm`). Beware that Chapter 3's Δ<sub>vap</sub>*H* entries may hold values at
298.15 K: Trouton's rule needs the value at the boiling point, and mixing the two is the most
likely numbers error in this section. *R* comes from `gas_constant()` in
`SB/compute/registry.py`. A needed value that is missing is added by you to
`SB/registry/data.json` with its exact source (NIST Chemistry WebBook, CODATA Key Values, or a CRC
Handbook table, with conditions) and reported in your note; never typed. The value "about 85 J K⁻¹
mol⁻¹" of Trouton's rule is not a datum to type: compute the mean (or the range) of your nonpolar
liquids in the script and let the text cite that through `\val`.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s42-…}` from `compute/ch04/ch04_02.py`. A converted temperature keeps the decimals of its
input (`spec/formatting.md` §7: 20.0 °C becomes 293.2 K, 25 °C becomes 298 K); write 298.15 K
only for the exact standard temperature. Ratios such as *V*<sub>f</sub>/*V*<sub>i</sub> = 2 that
define a chosen process may be stated in words ("doubles its volume").

## 6. Math to explain at first use

1. **∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>)** (the outline's Math note): the integral of
   1/*x* is ln *x*, the difference of two logarithms is the logarithm of the ratio, and the
   result is positive for heating and negative for cooling. Sections 2.2 and 2.4 explained these
   steps in Chapter 2; explain them again briefly here, at the first integral of the chapter
   (`spec/formatting.md` §5a), citing Section 2.2 if you like. The same note serves a
   constant-*C* heating and the first time you need ∫d*V*/*V*, whichever comes first.
2. If you integrate the Chapter 2 polynomial heat capacity divided by *T* (in a problem, or in the
   text), the power rule was Section 2.3's Math note; a one-sentence reminder at that point, not a
   new note, unless it is the first use in Chapter 4.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_02.tex` (Derivation with its Math notes, a Worked example with Your turn),
`book/src/ch02_04.tex` (separating variables and integrating d*T*/*T*; the form your derivation
of the combined *T*, *V* change can follow), `book/src/ch02_05.tex` (the latest edited wave-1
section), the merged Chapter 3 sections in SB, their `_exercises.tex` and `_solutions.tex`, and
`book/compute/ch02/ch02_03.py` (heat-capacity data and the polynomial). Read 2.2 (reversible
work), 2.5 (đ*q*, exact differentials, expansion into a vacuum) and Chapter 3's transition
enthalpies so nothing is taught twice. The voice comes from `spec/voice_textbook.md` (§5 samples,
§6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch04_02.tex` | replace the placeholder; starts `\section{Entropy changes in physical processes}\label{sec-ch04-entropy}` (numbers as 4.2) |
| `SB/src/ch04_02_exercises.tex` | starts `\exgroup{sec-ch04-entropy}`, then exercises and problems |
| `SB/src/ch04_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch04/ch04_02.py` | every number; writes `SB/compute/out/ch04_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch04_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch04/04-02/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `ent-`: `eq-ch04-ent-…`, `fig-ch04-ent-…`,
`tab-ch04-ent-…`, `ex-ch04-ent-…`, `der-ch04-ent-…`, `exr-ch04-ent-…`. `\val` keys start with
`s42-`. Do not edit the chapter file `SB/src/ch04.tex`, the placeholders for 4.1, 4.3 and 4.4, the
opener, Chapters 1–3, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`, defined 2026-11-12),
`lookback` and `mathnote`. No interactive elements during the sprint: no `tryit` and no
`\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s42/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch4\.S2|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s42/src/ch04_02.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: Δ*S* for an ideal gas whose temperature and volume both change,
  *nC*<sub>*V*,m</sub> ln(*T*<sub>f</sub>/*T*<sub>i</sub>) + *nR* ln(*V*<sub>f</sub>/*V*<sub>i</sub>),
  by two reversible steps between the same end states (heating at constant volume, then
  isothermal expansion), with the assumptions first (ideal gas, *C*<sub>*V*,m</sub> constant over
  the range) and the units checked at the end. A reversible adiabatic change then gives Δ*S* = 0
  and returns the result of Section 2.4 without *γ*, which is a satisfying check; one sentence;
- a **Worked example** that strings steps together: for example the entropy change when ice at a
  temperature below its melting point is warmed, melted and warmed to room temperature, at
  constant pressure, with each step's share and the observation that the transition step
  dominates; or a gas compressed and cooled; state the process by the quantities that change
  (`spec/voice_textbook.md` §6.9);
- a **Common misconception**, worded as the wrong idea: "Many students expect that the entropy of
  a system must increase in every spontaneous process." The reply is a number: a hot cup of
  coffee cooling to room temperature (its Δ*S* from your heating integral, negative; the room's
  Δ*S*<sub>sur</sub> = −*q*/*T* from Section 4.1, larger; the total positive), or supercooled water
  freezing, or water vapor condensing on a cold window. The coffee answers the chapter opener and
  is the cleanest; leave supercooled water to a problem;
- a **Quick example** on Trouton's rule: estimate Δ<sub>vap</sub>*H* of a liquid from its boiling
  point with the computed Trouton value, and compare with the measured value from the registry.

No In practice box is expected; if one fits (for example, why a refrigerant or a cryogenic liquid
is chosen by its Δ<sub>vap</sub>*S*), it must replace a box above, not add a fifth. No historical
image: the section tells no history (Trouton's name is enough, and a date would need a registry
source).

Figures (one or two): Trouton's rule as a plot of Δ<sub>vap</sub>*S* at the normal boiling point
against the boiling point (or as Δ<sub>vap</sub>*H* against *T*<sub>trs</sub>, where the rule is a
straight line through the origin), with the nonpolar liquids clustered near the computed value and
the hydrogen-bonded and light liquids labeled directly; one message: most liquids gain about the
same entropy on boiling, and the exceptions have a molecular reason. Alternatively a table with
the point in its caption. A second, optional figure: the entropy of a sample of water against
temperature through melting and boiling at 1 bar, relative to its value at the lowest temperature
shown (not from 0 K, which is 4.4's), showing the smooth rise on heating and the vertical steps at
the transitions; if you draw it, keep its lowest temperature well above 0 K and say "relative to"
in the axis label, so it does not compete with 4.4's absolute-entropy figure. Each figure with
caption (finding first), alt text and long description through `\val`, and CSV for data plots.

**Explaining the Trouton exceptions** stays in plain words (`spec/style_guide.md` §1): hydrogen
bonds hold molecules of the liquid in fewer arrangements, so boiling releases more; a vapor made
of pairs (acetic acid) gains less; light molecules boiling at a few kelvin are a special case that
Chapter 23 explains (one clause, no quantum mechanics). Never "the liquid is more ordered" as an
explanation without the microstates behind it (`spec/style_guide.md` §9).

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: Δ*S* for the isothermal compression of a gas in a
scuba tank or a reactor; Δ*S* and Δ*S*<sub>tot</sub> for the free expansion of a gas into an
evacuated vessel (zero surroundings' share, so a positive total); Δ*S* for heating a liquid at
constant pressure with a constant heat capacity; the ratio of Δ*S* at constant pressure and at
constant volume for a gas heated over the same range; Δ<sub>fus</sub>*S* of water and
Δ<sub>vap</sub>*S* of a liquid, and which is larger and why; Trouton's estimate of a
Δ<sub>vap</sub>*H*; the entropy of unfolding of the protein of Section 3.3 at its midpoint
temperature. Problems 1–3, for example: supercooled water freezing at a temperature below 0 °C
(three-step path; ΔS of the water negative, the surroundings' share from the transition
enthalpy at that temperature, which needs Kirchhoff's law of Section 3.3; total positive);
mixing hot and cold water in an insulated cup (Δ*S*<sub>tot</sub> > 0 although no heat leaves the
cup); a gas heated with the temperature-dependent heat capacity of Section 2.3. Each with a full
worked solution whose numbers come from the compute script. Vary contexts (biology, the
atmosphere, materials, the laboratory). Avoid efficiencies (4.3), absolute entropies and
reaction entropies (4.4).
