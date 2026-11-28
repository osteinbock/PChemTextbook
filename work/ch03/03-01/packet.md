# Section packet: 3.1 Transition and reaction enthalpies

Sprint wave 2, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 1 and 2 are written and edited; you work only in your sandbox
`sandboxes/s31/` (called SB below), a copy of `book/` prepared by the orchestrator. Sections 3.2
and 3.3 are written at the same time in `sandboxes/s32/` and `sandboxes/s33/`; the orchestrator
merges all three into `book/` afterward.

## 1. Assignment

- **Section:** 3.1 *Transition and reaction enthalpies*, Chapter 3 *Thermochemistry*, the
  first section of the chapter.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Not a floor, but aim for the target: in wave 1 four of six writers ended below the lower
  edge. The scope has five parts; a fair split is about 500 words on standard states, 800 on
  transitions, 700 on reaction enthalpy and the signed sums, 600 on Hess's law and 600 on
  Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U*, boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 3.1 | Transition and reaction enthalpies | 4 | Standard states; enthalpies of transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U* | Stoichiometric sums with signed coefficients |

- **Chapter idea:** the energy content of fuels and foods, and the heat a reactor must remove,
  come from a short table of formation enthalpies. The opener is `SB/src/ch03_opener.tex` (an
  orchestrator stub); do not edit it. The table itself belongs to Section 3.2; this section lays
  the ground it stands on: what "standard" means, why enthalpy changes add, and how they relate
  to the heat measured.

## 2. Neighbors

**Who owns what in Chapter 3.** All three sections are written at the same time. In SB, Sections
3.2 and 3.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch03-formation}` and `Section~\ref{sec-ch03-calorimetry}`, never to their
equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Standard state, standard pressure *p*°, the one mention of the plimsoll ⦵, the conventional temperature | **3.1** |
| Enthalpies of vaporization, fusion and sublimation; Δ<sub>sub</sub>*H* = Δ<sub>fus</sub>*H* + Δ<sub>vap</sub>*H*; reverse process changes the sign | **3.1** |
| Reaction enthalpy per mole of reaction; signed stoichiometric numbers *ν*<sub>B</sub> (the Math note); thermochemical equations | **3.1** |
| Hess's law (as a consequence of *H* being a state function) | **3.1** |
| Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U*, the gas term Δ*ν*<sub>g</sub>*RT*; Δ<sub>vap</sub>*U* versus Δ<sub>vap</sub>*H* | **3.1** |
| Δ<sub>f</sub>*H*°, reference states of the elements, Δ<sub>r</sub>*H*° = Σ*ν*<sub>B</sub>Δ<sub>f</sub>*H*°(B), tables, fuel and food values per gram, bond enthalpies | 3.2 |
| How enthalpies are measured: bomb and constant-pressure calorimetry, calorimeter calibration, DSC; temperature dependence of any Δ*H* (Kirchhoff's law, Δ<sub>r</sub>*C*<sub>*p*</sub>) | 3.3 |

So in this section: no Δ<sub>f</sub>*H*° (if a Hess's-law example needs data, use enthalpies of
combustion or of transition from the registry); no description of calorimeters beyond one
sentence; and no temperature dependence of a transition enthalpy (state the temperature at which
each value holds, and leave the difference between two temperatures to Section 3.3).

- **3.2 Standard enthalpies of formation** (`sec-ch03-formation`, parallel), outline row:
  "Δ<sub>r</sub>*H*° from Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits
  (misconception: breaking bonds releases energy)". It uses your Hess's law and your sign
  convention for *ν*<sub>B</sub> without re-teaching them.
- **3.3 Calorimetry and Kirchhoff's law**
  (`sec-ch03-calorimetry`, parallel), outline row: "Bomb and constant-pressure calorimetry;
  differential scanning calorimetry (protein unfolding); Kirchhoff's law", Math note "Integrating
  Δ*C*<sub>*p*</sub>(*T*)". It converts bomb-calorimeter Δ<sub>c</sub>*U* into
  Δ<sub>c</sub>*H* with your relation, citing your section by number; so state that relation in a
  numbered equation with a clear label (suggested `eq-ch03-trn-hu`).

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
- 2.4 Adiabatic processes (`sec-ch02-adiabatic`; renamed by the editor-in-chief, 2026-11-12): "In an
  adiabatic change the work alone changes the internal energy, so a gas warms when compressed and
  cools when it does work as it expands; on a reversible path an ideal gas keeps $pV^\gamma$
  constant."
- 2.5 How internal energy and enthalpy depend on conditions (`sec-ch02-dependence`): "In a real
  substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a throttled
  real gas changes its temperature because its enthalpy depends on pressure."

Things Chapter 2 already did that you must not repeat: Section 2.1 defines **exothermic**
(*q* < 0) and **endothermic** (*q* > 0) with `\term` (use the words, do not `\term` them again)
and says that chemists measure an energy change along one convenient path and apply it to
another (build Hess's law on that sentence). Section 2.3 has a Common misconception on enthalpy as
"the heat a substance contains" and Δ*H* as the heat in any process, so do not use that one.
Section 2.5 shows that *H* of a real gas depends slightly on pressure, which is why the standard
state of a gas is the hypothetical ideal gas at *p*° (one sentence, citing
`Section~\ref{sec-ch02-dependence}`).

**After Chapter 3 (do not teach):** Section 4.2 (entropy of transition, Δ<sub>trs</sub>*H*/*T*,
and Trouton's rule: no Trouton here, not even in an exercise); Section 5.1 (Δ<sub>r</sub>*G*°;
whether a reaction runs is not decided by the sign of Δ<sub>r</sub>*H*, but do not explain the
Gibbs energy); Section 6.3 (vapor pressure and the Clausius–Clapeyron equation, which use
Δ<sub>vap</sub>*H*: no vapor pressures here); Section 8.2 (van 't Hoff). Quantum ideas stay
qualitative (`spec/style_guide.md` §1): "molecules in a liquid attract their neighbors" is the
level. At most one forward pointer outside Chapter 3, and preferably none
(`spec/voice_textbook.md` §6.4); pointers to Sections 3.2 and 3.3 are fine but keep them to one or
two.

## 3. Prerequisites the reader brings

General chemistry: balanced equations, phases and state labels, "heat of reaction", and probably a
first encounter with Hess's law as a recipe; pitch it here as a consequence of *H* being a state
function, with signed sums. Chapter 1: the ideal gas law (`eq-ch01-ide-law`), the molar volume
(`eq-ch01-ide-vm`). Chapter 2, labels you will likely cite: `eq-ch02-sys-firstlaw`
(Δ*U* = *q* + *w*), `eq-ch02-wconst` (*w* = −*p*<sub>ex</sub>Δ*V*), `eq-ch02-cap-qv`
(Δ*U* = *q*<sub>*V*</sub>), `eq-ch02-cap-h` (*H* = *U* + *pV*), `eq-ch02-cap-qp`
(Δ*H* = *q*<sub>*p*</sub>), `eq-ch02-cap-cp`, `eq-ch02-dep-dh` (d*H* with its pressure term),
`fig-ch02-sys-paths` (two paths, same Δ*U*). Section 2.1's Math note on state functions
(Δ*U* depends only on the end states) is the basis of Hess's law; cite it, do not restate it.

## 4. Notation (`spec/notation.md`)

*p*, *V*, *T*, *n*, *R*, *U*, *H*, *q*, *w*, *q*<sub>*V*</sub>, *q*<sub>*p*</sub>,
*V*<sub>m</sub>, *C*<sub>*p*,m</sub>, subscripts i and f; *ν*<sub>B</sub> signed stoichiometric
number (negative for reactants, positive for products) and *ξ* extent of reaction, both §3.
*U*<sub>m</sub>, *H*<sub>m</sub> as Chapter 2 prints them (pending in the Chapter 2 batch, usable).

**Standard state:** superscript ° (`spec/notation.md` §1), with *p*° = 1 bar; this section is
where the standard state is introduced, so it carries the book's **one** mention of the IUPAC
plimsoll ⦵ (one sentence, its history and IUPAC usage; `spec/style_guide.md` §7a) and never uses
it again. No macro exists: write `^\circ`, as in `\Delta_\mathrm{r}H^\circ` and `p^\circ`, the
form all three Chapter 3 writers use, so that the editor can change it globally. Check that ⦵
renders in both editions (unicode-math glyph in TeX Gyre Termes Math; LaTeXML output) and note
how a screen reader announces `^\circ` in the HTML; report both in your note, and if the glyph
fails, describe the sign in words. Do not define a macro.

**Process subscripts**, upright, on the Δ: Δ<sub>r</sub>, Δ<sub>f</sub> (name only, owned by
3.2), Δ<sub>vap</sub>, Δ<sub>fus</sub>, Δ<sub>sub</sub> (all in §1). **Not in notation.md, propose
in your note:** Δ<sub>trs</sub> for a general transition (IUPAC "trs") and Δ<sub>c</sub> for
combustion (IUPAC "c"), written `\Delta_\mathrm{trs}H`, `\Delta_\mathrm{c}H^\circ`; Sections 3.2
and 3.3 use the same forms.

**Change in the amount of gas:** notation.md has nothing. Use and propose
Δ*ν*<sub>g</sub> = Σ*ν*<sub>B</sub> over the gaseous species, a pure number, so that
Δ<sub>r</sub>*H* − Δ<sub>r</sub>*U* = Δ*ν*<sub>g</sub>*RT* has the units of the molar reaction
enthalpy, J mol⁻¹ (`\Delta\nu_\mathrm{g}`). Avoid Δ*n*<sub>g</sub>, whose units (mol) do not match
a molar Δ<sub>r</sub>*H*. Section 3.3 uses the same symbol.

**Chemical formulas and states:** upright, `\mathrm{H_2O(l)}`, `\mathrm{C(graphite)}`, state
labels (s), (l), (g); in running text N$_2$ or $\mathrm{N_2}$, as Chapters 1 and 2 do. No mhchem.
Stoichiometric coefficients and formula subscripts are part of the chemistry, not data, and are
typed; an exact count that follows from them (Δ*ν*<sub>g</sub> = −2) may be typed where the count
is shown; every measured or computed number goes through `\val`.

**Collisions to avoid:** the subscript f means "final" (§3) and Δ<sub>f</sub> "formation", so
never write a freezing or fusion temperature as *T*<sub>f</sub>; write "normal boiling point" and
"melting point" in words with `\val` (or propose *T*<sub>trs</sub> if you need a symbol). *c*,
*a*, *b* are taken (speed of light, van der Waals constants; *c*<sub>0</sub> … in 2.3). The
generic letters of Math notes are *x*, *y*, *z* (Chapter 2 batch, §C); for the Math note on sums
use B for the species label, as notation.md does. Do not invent a symbol silently and do not edit
`spec/`.

**Terms:** "enthalpy of vaporization (often called the heat of vaporization)", once
(`spec/style_guide.md` §6); "boiling point", "melting point", never "boiling temperature" as a
name (§7a). `\term` each new term once: standard state, standard pressure (if you name it),
enthalpy of vaporization, of fusion, of sublimation, reaction enthalpy, standard reaction
enthalpy, thermochemical equation, Hess's law, and standard enthalpy of combustion (your Hess's-law
example will likely use it first; Sections 3.2 and 3.3 do not `\term` it again). Do not `\term`
calorimeter or calorimetry (3.3), or enthalpy of formation (3.2).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 3 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch03/registry_values.md`, and the
registry agent's own numbers check is `work/ch03/flags_registry.json`. Read **both in full**: a
finding there may concern every section. Likely needs here: Δ<sub>vap</sub>*H* and the normal
boiling point of water and of a few contrasting liquids (a nonpolar one, a hydrogen-bonded one, a
cryogenic one such as N2); Δ<sub>fus</sub>*H* and the melting point of water; values for
Δ<sub>sub</sub>*H* of ice if listed (otherwise the sum, with both terms at one temperature, which
the registry must support); Δ<sub>c</sub>*H*° of graphite and diamond, of CO and of H2 or CH4 for
Hess's law; liquid densities if you show that the liquid's volume is negligible; *p*° from
`standards.p_standard`; the conventional temperature 298.15 K if the registry has a key (if not,
add one with the IUPAC Green Book as source). A needed value that is missing is added by you to
`SB/registry/data.json` with its exact source (NIST Chemistry WebBook, CODATA Key Values, or a CRC
Handbook table, with conditions) and reported in your note; never typed. *R* comes from
`gas_constant()` in `SB/compute/registry.py`. Every number, including 1 bar, 298.15 K, alt text
and solutions, reaches the text through `\val{s31-…}` from `compute/ch03/ch03_01.py`.

## 6. Math to explain at first use

1. **Stoichiometric sums with signed coefficients** (the outline's Math note): what
   Σ<sub>B</sub> means (add one term per species B), why *ν*<sub>B</sub> is negative for
   reactants, and what happens to a sum when the equation is reversed (every sign flips) or
   multiplied by a factor (every term scales). Place it where you first write such a sum; it serves
   both Δ*ν*<sub>g</sub> and the combination of equations in Hess's law. Section 3.2 relies on it
   without repeating it, so make it complete in one to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in
the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch02_03.tex` (enthalpy, Quick example, Worked example, Math note, `\val` in captions and
tables), `book/src/ch02_05.tex` (the latest edited wave-1 section), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch02/ch02_03.py`. For a TikZ schematic whose labels carry
numbers: `book/figures/src/ch02_01_signs.tex` with its `_svg.tex` twin and the values file
`figures/src/ch02_01_values.tex` written by the compute script. Read the parts of Chapter 2 you
build on (2.1 on exothermic and on paths, 2.3 on enthalpy) so nothing is taught twice. The voice
comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapter 2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch03_01.tex` | replace the placeholder; starts `\section{Transition and reaction enthalpies}\label{sec-ch03-transitions}` (numbers as 3.1) |
| `SB/src/ch03_01_exercises.tex` | starts `\exgroup{sec-ch03-transitions}`, then exercises and problems |
| `SB/src/ch03_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch03/ch03_01.py` | every number; writes `SB/compute/out/ch03_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch03_01_*`; TikZ sources in `SB/figures/src/` |
| `work/ch03/03-01/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `trn-`: `eq-ch03-trn-…`, `fig-ch03-trn-…`,
`tab-ch03-trn-…`, `ex-ch03-trn-…`, `der-ch03-trn-…`, `exr-ch03-trn-…`. `\val` keys start with
`s31-`. Do not edit the chapter file `SB/src/ch03.tex`, the placeholders for 3.2 and 3.3, the
opener, Chapters 1 and 2, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a
new command, ask in your note. The only box environments are those the style files define:
`derivation`, `example`, `quick`, `misconception`, `practice`, `lookback`, `mathnote` and `	ryit`. The In practice box (`egin{practice}{title}`, a real application with a number attached) was added by the editor-in-chief on 2026-11-12 after this packet was written; use it where a real application fits (for example a fuel or food value, a reactor's heat load, a DSC measurement), within the four-box limit.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s31/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch3\.S1|Ch3|Ch3\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s31/src/ch03_01.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Quick example**: Δ<sub>vap</sub>*U* = Δ<sub>vap</sub>*H* − *RT* for water (vapor as an ideal
  gas, liquid volume neglected, with the ratio of the two volumes from the registry to justify the
  neglect); it shows that most of the enthalpy of vaporization goes into separating the molecules
  and a small part into pushing back the atmosphere;
- a **Derivation**: Δ<sub>r</sub>*H* = Δ<sub>r</sub>*U* + Δ*ν*<sub>g</sub>*RT* from *H* = *U* + *pV*,
  with the assumptions stated first (constant *T* and *p*, gases ideal, the volumes of liquids and
  solids negligible against those of the gases) and the units checked at the end;
- a **Worked example** on Hess's law with a reaction that cannot be run cleanly on its own, for
  example graphite to diamond from the two enthalpies of combustion, or carbon to carbon monoxide
  from the combustion of carbon and of CO; show the equations added with signed multipliers and the
  enthalpy diagram of the cycle. Avoid a setup taken from a commercial text; choose your own
  reaction if these feel stock;
- a **Common misconception**, worded as the wrong idea: "Many students take a large negative
  reaction enthalpy to mean that a reaction runs fast." Diamond, or a mixture of methane and air at
  room temperature, has a large negative Δ<sub>c</sub>*H*° from the registry and yet does not react
  measurably; the reaction enthalpy fixes how much heat is released, not how quickly (rates are
  Part II; one clause, no forward pointer needed). Do not use the "Δ*H* is the heat in every
  process" misconception: Section 2.3 has it.

Figures (one or two): a TikZ enthalpy-level diagram for solid, liquid and gas with
Δ<sub>fus</sub>*H*, Δ<sub>vap</sub>*H* and Δ<sub>sub</sub>*H* as arrows (one message: the
sublimation arrow equals the sum of the other two), or the Hess cycle of the Worked example; and
optionally a small table of transition enthalpies and boiling points for contrasting liquids, with
the point in its caption (hydrogen bonding raises Δ<sub>vap</sub>*H*). Each figure with caption
(finding first), alt text and long description through `\val`, as in 2.3.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really helps; OS, 2026-11-12), for example (writing Δ*ν*<sub>g</sub> or a signed sum for a
given equation, and what reversing or doubling it does), and problems 1–3, each with a full worked
solution whose numbers come from the compute script. Vary contexts (a cryogenic liquid, a fuel,
the atmosphere, the laboratory). Problems may combine a phase change and a reaction, for example
the enthalpy of a combustion whose water ends as vapor rather than as liquid; avoid anything that
needs Δ<sub>f</sub>*H*° (3.2) or a temperature change of Δ*H* (3.3).
