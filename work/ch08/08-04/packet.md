# Section packet: 8.4 Calculating equilibrium compositions

Chapter 8 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–6 are merged and edited and Chapter 7 is with its editors; you work
only in your sandbox `sandboxes/s84/` (called SB below), a copy of `book/` prepared by the
orchestrator. Sections 8.1, 8.2 and 8.3 are written at the same time in `sandboxes/s81/`, `s82/`
and `s83/`; the orchestrator merges all four into `book/` afterward. In SB, Chapters 1–6 are real;
Chapter 7 may still be a heading-only placeholder.

## 1. Assignment

- **Section:** 8.4 *Calculating equilibrium compositions*, Chapter 8 *Chemical equilibrium*, the last
  of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md` §13).
  Aim for the target itself; a writer who ends below it says why in the writer note. A fair split:
  about 700 words on the extent-of-reaction table and a closed-form case (the Worked example), 900 on
  the ammonia synthesis at converter conditions (the equation in *ξ*, the Math note, the numerical
  solution, the figure), 700 on simultaneous equilibria (two extents, two equations, how they are
  solved together), 900 on the In practice box (Haber–Bosch, its history and the historical image if
  one is verified) and the departure from ideal gases at high pressure.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 8.4 | Calculating equilibrium compositions | 4 | Extent-of-reaction tables; solving numerically (a runnable Python example in the web edition); simultaneous equilibria; ammonia synthesis | Solving a polynomial numerically |

- **The runnable Python example is deferred** (orchestrator, 2026-11-12): interactives come in a
  separate pass after Part I. During the sprint there is no `tryit` and no `\tryit`. Show the numerical
  method in the text and the Math note; name a library routine with `\texttt{…}` where it helps, as
  Section 1.4 does (`\texttt{numpy.roots}`). **No code listing**: `spec/formatting.md` defines no
  code-block environment, the style files define none, and a listing package would have to pass the
  tagging checks first. If you think a short listing is essential, ask for the command in your note
  instead of adding one. In the note, name where the runnable example should go (which paragraph, what
  it would let the reader change, for example *T*, *p* and the feed ratio of the ammonia synthesis)
  and what its static equivalent is (your figure).
- **Chapter idea** (the opener stub `SB/src/ch08_opener.tex`, written by the orchestrator; do not
  edit it): "The yield of ammonia that feeds half the world, the pH of blood and the energy budget of
  a cell are all set by equilibrium constants computed from tables." This section delivers the first
  promise: from *K* and a table of amounts to the fraction of ammonia leaving a converter, and why the
  plant is built the way it is.

## 2. Neighbors

**Who owns what in Chapter 8.** All four sections are written at the same time. In SB, Sections
8.1, 8.2 and 8.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch08-constant}`, `Section~\ref{sec-ch08-shifting}` and
`Section~\ref{sec-ch08-solution}`, never to their equations, figures or boxes. (Earlier placeholders
in `book/` carried the labels `sec-ch08-response` and `sec-ch08-composition`; your own section's label
is now `sec-ch08-compositions`, with a final s. If your SB still shows the old labels, references print
as ?? in your build; say so in your note and do not edit the placeholders.)

| Topic | Owner |
| --- | --- |
| *G*(*ξ*) and its minimum; Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); activities in *K*, including *f*<sub>B</sub>/*p*° for a real gas in general | 8.1 |
| Composition and pressure through *Q* and *K*, the factor (*p*/*p*°)<sup>−Δ*ν*<sub>g</sub></sup> on the equilibrium mole-fraction quotient, inert gases, Le Chatelier as a summary; catalysts; the van 't Hoff equation and ln *K* of the ammonia synthesis against 1/*T* | 8.2 |
| Acids and bases, pH, buffers, solubility products, coupled reactions, the biochemical standard state | 8.3 |
| **Extent-of-reaction tables: amounts *n*<sub>B</sub> = *n*<sub>B</sub>(0) + *ν*<sub>B</sub>*ξ*, total amount, mole fractions and partial pressures as functions of *ξ*; the limits on *ξ* set by the amounts; reducing an equilibrium to one equation in *ξ*; closed-form cases (a quadratic); numerical solution of a polynomial; equilibrium compositions against pressure and temperature (the quantitative result of 8.2's arguments); simultaneous equilibria with two extents; ammonia synthesis at converter conditions, including the feed ratio and inert gas; the departure from ideal gases at hundreds of bar (fugacity coefficients); Haber–Bosch in practice and its history** | **8.4** |

So in this section: start from *K* written with activities and, for ideal gases, partial pressures
(Section 8.1; display the ammonia quotient once, citing the section), and from the stoichiometric
bookkeeping Δ*n*<sub>B</sub> = *ν*<sub>B</sub>Δ*ξ* of Section 3.1. Number the amounts as functions of
*ξ* (suggested `eq-ch08-cmp-amounts`) and the ammonia equation in *ξ* (`eq-ch08-cmp-nh3`); others as you
need. Do not re-derive *K* or the van 't Hoff equation; take *K* at each temperature from the registry
(below). Section 8.2 argued that compression favors ammonia and heating disfavors it, and put a number
on the mole-fraction quotient; you turn that into mole fractions and yields, citing Section 8.2 by
label. Section 8.1 showed the minimum of *G*(*ξ*) for N<sub>2</sub>O<sub>4</sub> at 1 bar on a figure;
your extent table reproduces it algebraically (one sentence, citing the section).

**Chapter 8's shared examples, so that no calculation is done twice.** Dinitrogen tetroxide,
N<sub>2</sub>O<sub>4</sub>(g) ⇌ 2 NO<sub>2</sub>(g): 8.1 gives *K* at 298.15 K and *G*(*ξ*); 8.2 moves
*K* with temperature; you compute compositions at stated pressures (the Worked example). Ammonia,
N<sub>2</sub>(g) + 3 H<sub>2</sub>(g) ⇌ 2 NH<sub>3</sub>(g): 8.1 gives *K* at 298.15 K; 8.2 gives the
pressure factor, the nitrogen counterexample to a naive Le Chatelier and the ln *K* against 1/*T*
figure; you compute compositions at converter conditions and tell the Haber–Bosch story. **Use the
chapter's converter conditions:** 700 K, the temperature Sections 3.3 and 5.3 chose (recompute it in
your script as a stated value, do not read their keys), and 200 bar, the stated typical pressure that
8.2's Quick example also uses (a stated assumption in both scripts; say so in the text as a typical
value, and support the range with the registry's Haber–Bosch source). **One rule for the whole
chapter:** Δ<sub>r</sub>*G*° at 298.15 K comes from the registry's Δ<sub>f</sub>*H*° and *S*° by
Δ<sub>r</sub>*G*° = Δ<sub>r</sub>*H*° − *T*Δ<sub>r</sub>*S*°, as Section 5.1 did; it is printed to
0.01 kJ mol⁻¹, and *K* is computed from the printed Δ<sub>r</sub>*G*° and printed to two significant
figures. Above 298.15 K the ammonia values come from the registry's JANAF Gibbs-energy table
(Δ<sub>r</sub>*G*° is twice the tabulated Δ<sub>f</sub>*G*° of NH<sub>3</sub>), printed the same way.
Compositions computed from *K* carry the precision *K* justifies: mole fractions to two or three
significant figures, no more.

**Overlap with Chapters 1–6 to avoid.** Cite Chapters 1–6 with `\ref`; their labels are final.

- 1.1 (`sec-ch01-ideal`) owns mole fractions and partial pressures of a gas mixture,
  *y*<sub>B</sub> = *n*<sub>B</sub>/*n* (`eq-ch01-ide-molefrac`) and *p*<sub>B</sub> = *y*<sub>B</sub>*p*
  (`eq-ch01-ide-partial`); use them in the table.
- 1.4 (`sec-ch01-vdw`) has the Math note on solving a cubic numerically (bisection between two values
  of opposite sign, each step halving the interval; `\texttt{numpy.roots}` for all roots at once). Your
  Math note cites it and adds what is new here (below); do not repeat bisection.
- 3.1 (`sec-ch03-transitions`) `\term`s stoichiometric number and extent of reaction and gives
  Δ*n*<sub>B</sub> = *ν*<sub>B</sub>Δ*ξ*; do not `\term` them again.
- 3.3 (`sec-ch03-calorimetry`) computed the heat released in an ammonia converter at 700 K
  (`ex-ch03-cal-ammonia`), and 5.3 (`sec-ch05-gtp`) Δ<sub>r</sub>*G*° of the synthesis at 700 K
  (`ex-ch05-gtp-ammonia`) and said converters "run hot, because the reaction is slow at room
  temperature". Cite them where the In practice box needs heat or the reason for the temperature; do
  not recompute either.
- 5.4 (`sec-ch05-fugacity`) owns the fugacity and the fugacity coefficient, *φ* = *f*/*p*
  (`eq-ch05-fug-phi`), its estimate from the second virial coefficient, ln *φ* ≈ *Bp*/*RT*
  (`eq-ch05-fug-virial`), and its In practice box on hydrogen at several hundred bar; its misconception
  box promised that in Chapter 8 the fugacity decides "how far a reaction between gases at high pressure
  proceeds". You keep that promise with one number at converter or higher pressure (below).

**Chapter 7** (with its editors; cite only by section label). 7.2 (`sec-ch07-ideal`) owns the
chemical potential of a gas in an ideal mixture, and 7.5 (`sec-ch07-activities`) activities; an
acid equilibrium in an exercise uses 7.5's activities and 8.3's choices (below), cited by label.

**Chapters 1–6, key ideas you build on, verbatim:**

- 1.1 (`sec-ch01-ideal`): "At low pressure every gas obeys $pV=nRT$, whatever its molecules are; in a
  mixture, each gas contributes a partial pressure in proportion to its mole fraction."
- 1.4 (`sec-ch01-vdw`): "Correcting the ideal gas law for the size of molecules and for their
  attractions gives the van der Waals equation, which predicts a critical temperature above which no
  compression produces a liquid."
- 3.3 (`sec-ch03-calorimetry`): "A calorimeter turns a temperature rise into a reaction energy,
  $\Delta U$ at constant volume and $\Delta H$ at constant pressure, and Kirchhoff's law carries
  $\Delta_\mathrm{r}H^\circ$ to other temperatures through the reaction heat capacity."
- 5.4 (`sec-ch05-fugacity`): "The chemical potential of a pure substance is its molar Gibbs energy;
  in the chemical potential of a real gas the fugacity, obtained from the compression factor, takes
  the place of the pressure."

**After this section (forward links).** This is the chapter's last section; pointers back to 8.1–8.3
as needed. Outside Chapter 8 none is needed (`spec/voice_textbook.md` §6.4); if you use the one
allowed, Chapter 9 or the kinetics chapters for why a converter needs a catalyst, in one clause.

## 3. Prerequisites the reader brings

General chemistry: ICE tables (the name may be mentioned once, as the general-chemistry form of the
extent table); the quadratic formula; the "x is small" approximation; the Haber process by name.
Chapter 1: mole fractions, partial pressures, Dalton's law; solving a cubic numerically (1.4).
Chapter 3: stoichiometric numbers and the extent of reaction. Chapter 5: the fugacity coefficient and
its virial estimate. Section 8.1: *K* in activities, partial pressures for ideal gases. Section 8.2:
how pressure and temperature move *Q* and *K*.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** ***ξ*** extent of reaction in mol and
***ν*<sub>B</sub>*** signed stoichiometric number (§3), with B as the running label in sums over the
species of a reaction (the brief's *ν*<sub>J</sub> is the same symbol); ***K***, ***Q*** (§3);
*n*<sub>B</sub>, *n* (total amount); ***y*<sub>B</sub>*** for the mole fraction of a gas (§3 and
Section 1.1; Section 8.2 is told the same, so the chapter writes gas compositions with *y*); *x*<sub>B</sub>
only for a liquid in an exercise; *p*, *p*<sub>B</sub>, *p*° = 1 bar; Δ*ν*<sub>g</sub> (Section 3.1);
*f*<sub>B</sub>, ***φ*<sub>B</sub>*** fugacity and fugacity coefficient of B in a mixture (5.4's *f*, *φ*
with a species label, `\varphi_\mathrm{B}`, as Section 5.4 writes `\varphi`); *R*, *T*.

**Not in notation.md; use these forms and mention them in your note** (the four Chapter 8 writers
use the same forms; the chapter reader collects one batch):

- ***n*<sub>B</sub>(0)** for the amount of B before reaction (*ξ* = 0), the functional form Chapter 6
  used for *p*\*(*T*), so that *n*<sub>B</sub>(*ξ*) = *n*<sub>B</sub>(0) + *ν*<sub>B</sub>*ξ* needs no
  new symbol. Not *n*<sub>B,0</sub> or *n*<sub>B,i</sub>: the subscripts i and f mean initial and final
  states of a process in this book, and the subscript 0 is used for other things.
- ***ξ*<sub>eq</sub>** (`\xi_\mathrm{eq}`) for the equilibrium extent, if a symbol is needed (also
  proposed by 8.1).
- **Two reactions:** extents ***ξ*<sub>1</sub>, *ξ*<sub>2</sub>** and constants ***K*<sub>1</sub>,
  *K*<sub>2</sub>**, numbered as the reactions are numbered in the text, with stoichiometric numbers
  *ν*<sub>B,1</sub>, *ν*<sub>B,2</sub> if you write the general sum. Upright numerals as reaction labels.
  Do not use letters that look like 8.3's *K*<sub>a</sub>, *K*<sub>b</sub>.
- ***K*<sub>*φ*</sub>** (`K_\varphi`) for Π<sub>B</sub>*φ*<sub>B</sub><sup>*ν*<sub>B</sub></sup>, the
  correction factor that multiplies the ideal-gas quotient at high pressure, if you write it as a
  symbol; otherwise say it in words.
- **H⁺(aq)** for the hydrated proton, if an exercise has an acid equilibrium (Section 8.3's choice), with
  pH and p*K*<sub>a</sub> written with an upright p as 8.3 writes them.

**Collisions:**

- **No *α*** for a degree of dissociation: *α* is the expansion coefficient (Section 2.5). Say "the
  fraction of N<sub>2</sub>O<sub>4</sub> dissociated" in words, which with 1 mol of feed equals
  *ξ*/(1 mol); no new symbol.
- ***K* the constant against K the kelvin.** The constant is always italic *K*; the unit is `\kelvin`
  inside `\SI`. In alt text and long descriptions (plain text), write "equilibrium constant K" at the
  first mention and spell the unit "kelvin" in any sentence that also holds the constant; a legend that
  lists temperatures writes "600 K" etc. only where no constant is named on the same line.
- ***φ*<sub>B</sub>** always with a label here; a bare *φ* is 5.4's pure-gas fugacity coefficient.
  ***ν*<sub>B</sub>** always with a label; a bare *ν* is a frequency (Parts III–IV). ***Z*** is the
  compression factor (1.3) if you mention it. ***A*** is the Helmholtz energy only. ***θ*** is the
  Celsius temperature: write "450 °C (723 K)" in words with kelvin alongside, without the symbol.

**Terms** (`\term` once each): extent-of-reaction table (if you name it as a term; "ICE table" in plain
text, once), simultaneous equilibria, Haber–Bosch process (or ammonia synthesis loop, whichever you
define), recycle (if used). Do not `\term` extent of reaction, stoichiometric number (3.1), equilibrium
constant, reaction quotient (8.1), Le Chatelier's principle (8.2), fugacity, fugacity coefficient (5.4).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 8 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch08/registry_values.md`, and the
registry agent's numbers check is `work/ch08/flags_registry.json`. Read **both in full**: a finding
there may concern every section. If either file is missing when you start, say so in your note and
add the values you need yourself, with sources.

Already in the registry (checked 2026-11-12): NH<sub>3</sub>: Δ<sub>f</sub>*H*°, *S*°, `janaf_table`
and **`janaf_gibbs_table`** (Δ<sub>f</sub>*G*°(*T*) from 298.15 K to 1000 K in steps of 100 K above
300 K); *S*° and the JANAF table of N<sub>2</sub>, *S*° of H<sub>2</sub>; Δ<sub>f</sub>*H*° and *S*° at
298.15 K of NO<sub>2</sub>, N<sub>2</sub>O<sub>4</sub>, CH<sub>4</sub>, CO, CO<sub>2</sub>,
H<sub>2</sub>O(g) and CH<sub>3</sub>OH(l); H<sub>2</sub>O(g) also has `janaf_gibbs_table_gas`; virial
or critical data for the gases of Chapter 1 (check which of N<sub>2</sub>, H<sub>2</sub> and
NH<sub>3</sub> have second virial coefficients near 700 K before planning the fugacity paragraph);
NH<sub>3</sub> critical constants. *R* from `gas_constant()` in `SB/compute/registry.py`. A trial with
these values gives, for a 1:3 feed at 700 K and 200 bar treated as ideal gases, an ammonia mole fraction
of roughly 0.3, the right order for a converter (planning only, never a number to type). Likely needs,
from the Chapter 8 fill: JANAF Δ<sub>f</sub>*G*° of CH<sub>4</sub>, CO, CO<sub>2</sub> at the reformer
temperature (about 1000–1100 K), for the simultaneous equilibria, and typical steam-reformer conditions
(temperature, pressure, steam-to-carbon ratio) from one cited review; measured equilibrium ammonia
fractions at high pressure for a 1:3 feed (a classic data set such as Larson and Dodge's of the 1920s, if
the registry agent can verify it), or fugacity coefficients of N<sub>2</sub>, H<sub>2</sub> and
NH<sub>3</sub> at converter conditions from one evaluated source, for the nonideality number; for the
In practice box, from cited sources: typical converter temperature and pressure range, single-pass
conversion, the inert content of synthesis gas, world ammonia production, the share of global energy
use, the share of the world's population fed by synthetic nitrogen fertilizer (the opener's "half the
world"), and the main source of the hydrogen (steam reforming); history entries (Haber's laboratory
demonstration with Le Rossignol, Bosch's scale-up at BASF, the first plant and its year), each with a
checked source.

Every number, including temperatures, alt text and solutions, reaches the text through
`\val{s84-…}` from `compute/ch08/ch08_04.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs (when an estimate is compared
with a measured value, compute the difference from the two printed numbers' sources and print it
to the precision both justify). A numerical root is printed to the precision its *K* justifies, not to
the solver's tolerance; state the tolerance once in words if it helps. Large and small *K* go into
scientific notation in math mode: write the mantissa and the exponent as two keys, because `sig()`
returns plain decimals. Write 298.15 K only where the exact standard temperature is meant; a converted
temperature keeps the decimals of its input (`spec/formatting.md` §7). Values earlier chapters printed
are recomputed from the registry in your own script, never read from their `\val` keys. In matplotlib
labels write ° as the Unicode character.

## 6. Math to explain at first use

1. **Solving a polynomial numerically** (the outline's Math note), at the ammonia equation. Cite
   Section 1.4's Math note for bisection and `\texttt{numpy.roots}`, and add what is new here: the
   amounts cannot be negative, so *ξ* is confined to an interval set by the feed (from minus the
   smallest product amount over its *ν*<sub>B</sub> to the smallest reactant amount over its
   |*ν*<sub>B</sub>|); on that interval *Q*(*ξ*) rises steadily from zero toward infinity, so exactly one
   root lies inside it and bisection between its ends always finds it, while a routine that returns
   every root of the polynomial also returns roots outside the interval, which have no physical meaning
   and are discarded. One to four sentences.
2. **The closed-form case**, in the text, not a second Math note: for N<sub>2</sub>O<sub>4</sub> the
   equation in *ξ* is a quadratic, solved by the quadratic formula, and only the root inside the
   interval counts (one clause tying it to the Math note). For the ammonia synthesis with the
   stoichiometric 1:3 feed, both sides of the equation are perfect squares, so a square root reduces it
   to a quadratic, which makes a good check of the numerical solver; with inert gas in the feed, or any
   other ratio, it is a genuine quartic and the numerical route is the practical one. Use that contrast:
   it is the honest reason for the numerical method.
3. **Two equations in two unknowns**, in the text, one or two sentences: for the simultaneous equilibria,
   either solve one equation for *ξ*<sub>2</sub> at each trial *ξ*<sub>1</sub> and bisect on the other
   (nested bisection, built on the Math note), or name a library routine for systems of equations
   (`\texttt{scipy.optimize.fsolve}`) with a starting guess inside the allowed region; say which the
   script uses and check the result by inserting it back into both *K* expressions.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_04.tex` (a numerical solution in the text with its Math note on solving a cubic, the
closest model for the method), `book/src/ch03_03.tex` (the ammonia converter Worked example and an
apparatus schematic), `book/src/ch05_04.tex` (fugacity coefficients at high pressure and an In practice
box), `book/src/ch01_01.tex` (a historical image as a numbered figure with `\figphoto`,
`fig-ch01-ide-hemispheres`, and a history paragraph with registry sources), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch01/ch01_04.py` (a numerical root in a compute script) and
`book/compute/ch05/ch05_03.py` (reading the JANAF table). For a data plot with CSV and a long
description: `fig-ch05-fug-phi` in `book/src/ch05_04.tex`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–6. The voice file's
§5 sample includes a cooking story; do not borrow it or its setting.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch08_04.tex` | replace the placeholder; starts `\section{Calculating equilibrium compositions}\label{sec-ch08-compositions}` (numbers as 8.4) |
| `SB/src/ch08_04_exercises.tex` | starts `\exgroup{sec-ch08-compositions}`, then exercises and problems |
| `SB/src/ch08_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch08/ch08_04.py` | every number; writes `SB/compute/out/ch08_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch08_04_*`; TikZ sources in `SB/figures/src/`; a historical image in `SB/figures/thirdparty/`, recorded in `SB/registry/images.json` |
| `work/ch08/08-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `cmp-`: `eq-ch08-cmp-…`, `fig-ch08-cmp-…`,
`tab-ch08-cmp-…`, `ex-ch08-cmp-…`, `der-ch08-cmp-…`, `exr-ch08-cmp-…`. `\val` keys start with
`s84-`. Cross-reference an exercise with `\ref{exr-ch08-cmp-…}` (prints as E8.n; it works in both
editions). Do not edit the chapter file `SB/src/ch08.tex`, the placeholders for 8.1–8.3, the opener,
Chapters 1–7, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s84/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch8\.S4|Ch8|Ch8\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s84/src/ch08_04.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
**The extent table** is a real table (`tab-ch08-cmp-…`, caption above, finding first, quantity-calculus
headings, a marked header row, at most about 8 columns; `spec/formatting.md` §8), not an array in math
mode, so that screen readers can navigate it; check it at 320 px (the HTML wraps wide tables in a
scrolling container, but keep it narrow: species as rows and the quantities as columns reads better on a
phone than the reverse). The ammonia equation in *ξ* and the two *K* expressions of the simultaneous
equilibria are wide: set them as `align` lines and check the 320 px reflow. Wait for every build to
finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely, in this order:

- **The extent table, as text with a table.** For a stated feed, each species' amount is
  *n*<sub>B</sub>(0) + *ν*<sub>B</sub>*ξ*, the total amount follows by adding the column (it changes by
  Δ*ν*<sub>g</sub>*ξ* for gases, Section 3.1), and the mole fractions and partial pressures follow from
  Section 1.1; inserted into *K*, they give one equation in the one unknown *ξ*. The limits on *ξ* are
  stated once, with the reason (no amount can be negative).
- a **Worked example**: how much of the N<sub>2</sub>O<sub>4</sub> in a cylinder at 298.15 K is
  dissociated when a piston holds the total pressure at 1 bar, and at 0.1 bar; what changes is the pressure
  (§6.9 of the voice file). Method: extent table for 1 mol of N<sub>2</sub>O<sub>4</sub>, *K* (chapter
  rule) equal to the quotient in *ξ*, which gives a quadratic; keep the root between 0 and 1 mol.
  Answer: the dissociated fraction at each pressure and the mole fraction of NO<sub>2</sub>; the 1 bar
  result is the minimum of Section 8.1's figure, and the rise at low pressure is Section 8.2's argument
  in numbers. Your turn: the same at 10 bar, or the pressure at which half the N<sub>2</sub>O<sub>4</sub>
  is dissociated (an inverse question, which the same quadratic answers).
- **The ammonia synthesis, as text with the Math note and the figure.** Extent table for a 1:3 feed
  (and, as the case that needs the numerical method, a feed with a stated inert fraction from the
  registry, or the 1:3 feed with argon), *K* at 700 K from the JANAF table, the equation in *ξ*, the
  physical interval, the numerical solution, the mole fraction of ammonia at 200 bar, and the same at
  1 bar for contrast (both from the script). One sentence comparing the ideal-gas answer at 200 bar with
  8.2's factor (the reader sees how a factor of about 4 × 10⁴ on the quotient becomes a mole fraction).
  If space allows, one sentence on the feed ratio: for ideal gases the stoichiometric ratio gives the
  largest ammonia fraction (shown in an exercise or problem, not derived here).
- a **Quick example** (2–5 lines), optional: check a numerical root by inserting it back, *Q*(*ξ*) =
  *K* to the stated precision; or the methanol synthesis, CO + 2 H<sub>2</sub> ⇌ CH<sub>3</sub>OH, at a
  stated condition if the registry supports it. Leave it out if the section reads well without it.
- **Simultaneous equilibria, as text.** Two reactions sharing species need two extents and two
  equations, solved together, because each reaction's progress changes the other's quotient. The
  suggested case ties into ammonia: the hydrogen for the synthesis comes mostly from steam reforming of
  methane (registry), CH<sub>4</sub> + H<sub>2</sub>O ⇌ CO + 3 H<sub>2</sub>, together with the
  water-gas shift, CO + H<sub>2</sub>O ⇌ CO<sub>2</sub> + H<sub>2</sub>, at reformer conditions (registry
  review); the extent table with *ξ*<sub>1</sub> and *ξ*<sub>2</sub>, the two *K* from JANAF values, the
  method of the third Math item, and the composition (hydrogen fraction, methane left over). If the
  registry cannot support the reformer, choose another gas-phase pair of shared-species reactions that it
  can, and say why in your note. An acid with water's own ions is the solution-phase example, for an
  exercise (8.3 uses the approximation; you show where it fails).
- an **In practice** box (`\begin{practice}{…}`): the Haber–Bosch process. The converter runs at
  hundreds of bar and about 700 K (registry range; the chapter's 700 K and 200 bar inside it), on an iron
  catalyst, because the rate needs the temperature (Section 5.3) and the yield needs the pressure
  (Section 8.2, and your figure); the gas leaving the converter holds only part of the equilibrium
  ammonia (single-pass conversion, registry), so the ammonia is condensed out and the rest recycled, which
  keeps *Q* below *K* in the converter (Section 8.2's composition argument, by label); inert gases build
  up in the loop and are purged (one clause). The scale, in two numbers: world production and the share
  of the world's population fed by synthetic nitrogen (registry). The history, two or three sentences
  with registry sources (Haber's laboratory demonstration, with Le Rossignol, of a continuous
  high-pressure synthesis; Bosch's scale-up at BASF; the first plant), told only if every name and year
  is sourced.
- **Nonideal gases at high pressure, as text after the box or as its last paragraph** (Section 5.4's
  promise): at converter pressures the activities are *f*<sub>B</sub>/*p*° = *φ*<sub>B</sub>*y*<sub>B</sub>*p*/*p*°,
  so the ideal-gas quotient is multiplied by Π*φ*<sub>B</sub><sup>*ν*<sub>B</sub></sup>; one number, the
  measured equilibrium ammonia fraction at a high pressure against your ideal-gas value at the same
  conditions (registry data set), or the correction factor from fugacity coefficients, whichever the
  registry supports, and the direction of the effect in one sentence.

Box count: Worked example, (Quick example), In practice: at most four, no two of a type adjacent.

**History and the one possible historical image.** The section tells Haber–Bosch history in the In
practice box, so one historical image is allowed (`spec/figures_and_accessibility.md` §1, §1a): an
apparatus or a plant, never a portrait. Candidates to check: a drawing or photograph of Haber's
laboratory apparatus for the high-pressure synthesis from his own publication of the period, or a
photograph of the apparatus as preserved in a museum; an early photograph of the first BASF plant. Check
the license on the file page itself; for a public-domain claim, check publication before 1931 (US) and
the death dates of **all** creators (a joint work stays protected until 70 years after the last of them
died, so a co-authored figure may not be public domain in Germany even if one author died long ago);
museum photographs are often CC BY-SA (case by case, unmodified only) or CC BY. Look at the image for
watermarks. Record it in `SB/registry/images.json` and its history in the registry's `history` section;
use it as a numbered figure with `\figphoto`, as Section 1.1 did, with alt text and a long description
saying what the apparatus shows (the high-pressure vessel, the circulation of gas, where the ammonia
condensed). If no license can be verified, propose the image in your note instead.

Figures (one or two besides the optional historical image): (1) the equilibrium mole fraction of ammonia
against total pressure (1 bar to a few hundred bar, a logarithmic pressure axis if it reads better,
Section 6.1's Math note) at three temperatures around the converter (for example 600 K, 700 K and 800 K,
from the JANAF table), computed for a 1:3 feed and ideal gases, with the chapter's operating point
(700 K, 200 bar) marked, and, if the registry holds them, measured equilibrium fractions at one
temperature as markers. Message: the ammonia fraction rises with pressure and falls with temperature, and
at the operating point about the computed fraction of the gas is ammonia. Three lines and one data
series: use the four-series palette with dash patterns (`spec/figures_and_accessibility.md` §3), labels on
the plot; if the measured points make a second message (nonideality), give them a second panel. (2)
Optional: a schematic (TikZ) of the synthesis loop (compressor, converter, condenser, recycle, purge),
apparatus layout rule of `spec/figures_and_accessibility.md` §4, only if the In practice box needs it and
the box count and length allow. Each figure with caption (finding first, "computed" for lines,
"measured" for data), alt text and long description through `\val`, and CSV of the plotted data.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only
where it really helps), for example: the extent table and the equation in *ξ* for a stated reaction and
feed, without solving (setting up is the skill); the dissociation of water vapor or carbon dioxide at a
stated high temperature, where *K* is so small that *ξ* ≪ 1 and a cube root gives the answer (Math skill:
the small-*ξ* approximation and its check); the N<sub>2</sub>O<sub>4</sub> composition at a stated
temperature using *K* from Section 8.2's range (recomputed from the registry by the chapter rule, not
read from 8.2); the ammonia fraction at 700 K for a 1:2 and a 1:4 feed against the 1:3 feed; the methanol
synthesis at stated conditions (if the registry supports it); the exact pH of a very dilute solution of a
strong or weak acid, where water's own ions count (two equilibria, a cubic), against 8.3's approximation.
Problems 1–3, for example: the steam reformer, if the text does only part of it (the shift alone at a
stated feed, then both together); the recycle loop: with a stated single-pass approach to equilibrium and
complete condensation of the ammonia, the overall conversion after many passes and the purge loss of
reactants; the fugacity correction at a stated high pressure from virial or tabulated fugacity
coefficients (Section 5.4) and its effect on the ammonia fraction, against measured data if the registry
holds them. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(fertilizer and food, hydrogen production, combustion and the atmosphere, fuels, the laboratory). Avoid
re-deriving *K* or the van 't Hoff equation (8.1, 8.2), temperature dependence beyond reading *K* from the
JANAF table, and acid–base or solubility theory beyond the one simultaneous-equilibrium exercise (8.3).
