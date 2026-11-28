# Section packet: 6.4 Drops, bubbles, and capillary rise

Chapter 6 wave, built 2026-11-12 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–3 are written and edited, Chapter 4 is with its editors and Chapter 5
is being written; you work only in your sandbox `sandboxes/s64/` (called SB below), a copy of
`book/` prepared by the orchestrator. Sections 6.1, 6.2 and 6.3 are written at the same time in
`sandboxes/s61/`, `s62/` and `s63/`; the orchestrator merges all four into `book/` afterward. In
SB, Chapters 1–3 are real; Chapters 4 and 5 may still be heading-only placeholders.

## 1. Assignment

- **Section:** 6.4 *Drops, bubbles, and capillary rise*, Chapter 6 *Phase equilibria of pure
  substances*, the last section of the chapter.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting exercises and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair
  split: about 800 words on surface tension (the molecular picture, energy per area, values and
  their order, the misconception), 800 on the Laplace pressure (the Math note, the Derivation, drops
  and bubbles, the soap bubble), 700 on capillary rise and the contact angle, 900 on the Kelvin
  equation and nucleation (why a new phase needs supersaturation, supercooling or superheating),
  boxes included.
- **Outline row, verbatim** (`outline/part1_thermodynamics.md`):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 6.4 | Drops, bubbles, and capillary rise | 4 | Surface tension; Laplace pressure inside drops and bubbles; capillary rise; the Kelvin equation and why nucleation needs supersaturation | Geometry of a sphere (area, volume, their derivatives) |

  The outline still lists decision 4 (keep surfaces, or replace or drop 6.4) as open; the
  editor-in-chief approved this section's new title on 2026-11-12 and the orchestrator has assigned
  it, so write it in full to the outline's scope.
- **Chapter idea** (the opener stub `SB/src/ch06_opener.tex`, written by the orchestrator; do not
  edit it): "Pressure cookers, freeze-drying, supercritical extraction and the melting of
  glaciers are all read off one diagram." Sections 6.1–6.3 treat phases as large, flat-bounded
  bodies. This section adds what the diagram leaves out, the cost of the surface between two
  phases, which raises the pressure inside a small drop, lifts water up a narrow tube, and explains
  why clouds, ice and bubbles need a push to form.

## 2. Neighbors

**Who owns what in Chapter 6.** All four sections are written at the same time. In SB, Sections
6.1, 6.2 and 6.3 are placeholders holding only their heading and label, so refer to them only as
`Section~\ref{sec-ch06-diagrams}`, `Section~\ref{sec-ch06-criterion}` and
`Section~\ref{sec-ch06-boundaries}`, never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Phase and phase transition; diagrams of water, carbon dioxide and carbon; vapor pressure, boiling point; triple and critical points; supercritical fluids | 6.1 |
| Equal *μ*<sub>B</sub> in coexisting phases; slopes −*S*<sub>m</sub> and *V*<sub>m</sub> compared across phases; the *μ*<sub>B</sub>–*T* plot; Δ<sub>trs</sub>*G* ≈ Δ<sub>trs</sub>*S*(*T*<sub>trs</sub> − *T*) near a transition; **metastable phases (`\term`ed there), described by their higher chemical potential** | 6.2 |
| Clapeyron and Clausius–Clapeyron; vapor pressure against temperature; boiling at altitude; pressure melting and skating | 6.3 |
| **Surface tension *γ* (molecular picture; work per unit area at constant *T* and *p*; values and their temperature dependence); Laplace pressure 2*γ*/*r* for a drop or a bubble in a liquid, 4*γ*/*r* for a soap bubble; capillary rise and depression with the contact angle; the Kelvin equation for the vapor pressure over a curved surface; homogeneous nucleation: the Gibbs energy of a small drop or bubble against its radius, the critical radius, and why a vapor must be supersaturated, a liquid supercooled or superheated, before the new phase appears; what dust, boiling chips and scratches do** | **6.4** |

So in this section: number the Laplace equation (suggested `eq-ch06-srf-laplace`), the capillary
rise (`eq-ch06-srf-rise`) and the Kelvin equation (`eq-ch06-srf-kelvin`). Build the Kelvin
equation from parts that exist: the chemical potential of a liquid rises by *V*<sub>m</sub>Δ*p*
under an extra pressure Δ*p* (Section 5.3's result for a condensed phase, cited), the vapor's
chemical potential is *μ*<sub>B</sub>° + *RT* ln(*p*/*p*°) for an ideal gas (Section 5.4, cited),
and the two are equal at equilibrium (Section 6.2, cited). Supercooled and superheated liquids are
6.2's in terms of *μ*<sub>B</sub>; you explain why they persist (the barrier at the critical radius),
citing 6.2 for the word "metastable". Section 6.3 owns the vapor pressure as a function of
temperature; if a bubble in a superheated liquid needs the temperature at which *p*\* reaches
*p*<sub>ex</sub> + 2*γ*/*r*, take the vapor pressure from registry data, not from 6.3's equations.

**Overlap to avoid.** Do not treat adsorption, surfactants in solution, the Gibbs adsorption
isotherm or the change of surface tension with concentration (mixtures are Chapter 7; surface
chemistry is outside Part I's outline). A soap film may appear as a film of fixed surface tension,
with one sentence that soap lowers water's surface tension, no more. Thermodynamics says nothing
about rates (`spec/style_guide.md` §9): the critical radius and the barrier height tell why
nucleation is rare, not how fast it runs; the rate is kinetics (Part II), and no exponential rate
law appears here.

- **6.1 Phases and phase diagrams** (`sec-ch06-diagrams`, parallel), outline row: "Phase and phase
  transition; phase diagrams of water, CO<sub>2</sub> and carbon; triple and critical points;
  supercritical fluids", Math note "Reading a log-scaled axis". It `\term`s vapor pressure; cite it
  for *p*\*.
- **6.2 When two phases coexist** (`sec-ch06-criterion`, parallel), outline row: "Equal chemical
  potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope *V*<sub>m</sub>);
  why solids melt and liquids boil", Math note "Comparing slopes of lines".
- **6.3 Phase boundaries** (`sec-ch06-boundaries`, parallel), outline row: "Clapeyron equation;
  Clausius–Clapeyron equation for vapor pressure; boiling point at altitude; the misconception that
  pressure melting explains ice skating", Math notes "Separating variables; integrating
  d*p*/*p*". It also proposes *ρ*, *g*, *h* for a hydrostatic column (glacier); you share the forms.

**Chapters 4 and 5** (with their editors or being written; cite only by section label): 4.2
(`sec-ch04-entropy`) computes the entropy change when supercooled water freezes; 5.1
(`sec-ch05-gibbs`) spontaneity at constant *T* and *p* as a fall in *G*, and Δ*G* as the maximum
non-expansion work (surface work is non-expansion work; one clause if it helps); 5.3
(`sec-ch05-gtp`) *G*<sub>m</sub> of a liquid rises as *V*<sub>m</sub>(*p* − *p*°) with pressure; 5.4
(`sec-ch05-fugacity`) *μ*<sub>B</sub> = *G*<sub>m</sub> and the ideal-gas *μ*<sub>B</sub>.

**Chapters 1–3** (real in SB; cite with `\ref`). Key ideas you build on, verbatim:

- 1.3 (`sec-ch01-real`): "The compression factor $Z=p\Vm/RT$ measures how far a real gas departs
  from the ideal gas law; attractions between molecules push $Z$ below 1, and repulsions push it
  above 1." Its picture of intermolecular attractions (`fig-ch01-rea-potential`) is the origin of
  surface tension: a molecule at the surface has fewer neighbors to attract it.
- 1.4 (`sec-ch01-vdw`): its Math note on maxima and minima from derivatives (first derivative zero
  at a maximum); you need the same at the critical radius, explained again briefly because this is
  a new chapter (`spec/formatting.md` §5a), citing 1.4.
- 2.2 (`sec-ch02-work`): "The work a gas does while expanding depends on the path; of all
  isothermal expansions between two states, the reversible one, during which the external pressure
  matches the gas pressure at every stage, yields the most work." Work against a pressure, *p*
  d*V*, is the other half of your Laplace balance.
- 3.1 (`sec-ch03-transitions`): the enthalpy of vaporization as the cost of separating molecules
  from their neighbors; a rough link between it and surface tension is a good exercise.

**After this section (forward links).** Kinetics (Part II) gives nucleation its rate; Chapter 7
treats mixtures, where solutes change surface tension. At most one forward pointer outside Chapter 6
(`spec/voice_textbook.md` §6.4), and none is needed; if you use one, spend it on the rate of
nucleation. Pointers to Sections 6.1–6.3 are fine, one or two each.

## 3. Prerequisites the reader brings

General chemistry: surface tension as "why water beads up", hydrogen bonding, perhaps capillary
action in words. Physics: pressure as force per area, work as force times distance, the weight of
a column of liquid. Calculus: area and volume of a sphere, possibly without their derivatives.
Chapter 1: intermolecular attractions. Chapter 2: work against a pressure. Chapter 5: the chemical
potential of a liquid under pressure and of an ideal gas. Section 6.2: equal chemical potentials,
metastable phases.

## 4. Notation (`spec/notation.md`)

**Listed or following the listed conventions:** *p*, *T*, *V*, *R*, *k*<sub>B</sub> (§2, always
with its subscript, if you compare a nucleation barrier with *k*<sub>B</sub>*T*), *N*<sub>A</sub>;
*V*<sub>m</sub> of the liquid, `\Vm(\mathrm{l})` or `V_\mathrm{m}(\mathrm{l})`; *μ*<sub>B</sub>
**always with a species label** and the phase in parentheses (§3, §8), for water
`\mu_\mathrm{H_2O}(\mathrm{l})`; *μ*<sub>B</sub>°; *p*° = 1 bar. Δ*p* for the pressure inside a
curved surface minus the pressure outside it, defined in words at first use.

**Not in notation.md; use these forms and propose them in your note** (the four Chapter 6 writers
use the same forms; the chapter reader collects one batch):

- ***γ* for surface tension** (`\gamma`, IUPAC Green Book symbol, in N m⁻¹ = J m⁻²; print mN m⁻¹ for
  values). notation.md lists *γ* only as the heat-capacity ratio *C*<sub>*p*,m</sub>/*C*<sub>*V*,m</sub>,
  marked "Chapter 2 only", and its collision table separates that *γ* from the activity coefficient
  only by the species label (*γ*<sub>B</sub>, Chapter 7). Surface tension is listed nowhere. A bare
  *γ* in this section therefore meets neither listed meaning, and §8's rule (two meanings only if
  they never meet in one section) allows it: propose *γ* for surface tension with a new collision row
  (heat-capacity ratio, Chapter 2 only; surface tension, Section 6.4 and later; activity coefficient,
  always *γ*<sub>B</sub>). Do not use the heat-capacity ratio anywhere in this section, and never
  attach a species label to the surface tension (write "the surface tension of water, *γ*"). The
  alternative IUPAC symbol *σ* is not available: it is the collision cross-section of Section 1.2
  and the Lennard-Jones size parameter of notation.md §3.
- ***A*<sub>s</sub> for the area of a surface** (IUPAC's *A*<sub>s</sub>, `A_\mathrm{s}`), so that
  the definition reads *γ* = (∂*G*/∂*A*<sub>s</sub>)<sub>*T*,*p*</sub>. Never a bare *A*, which is
  the Helmholtz energy (notation.md §3), introduced in Section 5.1; a reader who sees *G* and *A*
  side by side will read two energies.
- ***r*** for the radius of a drop, a bubble or a capillary tube; say which at each use, and use
  the tube's radius in the capillary-rise equation. Never *R* for a radius (*R* is the gas
  constant).
- ***θ* for the contact angle**, measured through the liquid. notation.md §1 gives *θ* to the
  Celsius temperature (provisional; Section 1.1 `\term`s it). The two must not meet: write every
  temperature in this section in kelvin, or as "20 °C (293.2 K)" in words without the symbol *θ*.
  Propose the contact angle with that collision row.
- ***ρ*** for mass density (kg m⁻³ or g mL⁻¹), ***g*** for the acceleration of free fall (registry
  `standards.g_n`), ***h*** for the height of capillary rise; the weight of a liquid column per unit
  area is *ρgh*, explained in one clause. notation.md gives *h* to the Planck constant (§2) and *g*
  to degeneracy (Part V) and the *g*-factor (Part IV); none appears in Part I, so propose them with
  those collision rows. Section 6.3 uses the same three letters for an ice sheet.
- ***p*\*** for the vapor pressure of the pure liquid over a flat surface (`p^*`), and *p* for the
  vapor pressure over a drop of radius *r*; the Kelvin equation compares *p* with *p*\*. Section
  5.4's packet deferred the superscript \* to Chapter 7; Chapter 6 needs it first and proposes it.
  The ratio *p*/*p*\* is the supersaturation (a word, not a symbol): **never *S*** for it, which is
  entropy.
- The critical radius: name it in words first, then propose *r*<sub>crit</sub> (`r_\mathrm{crit}`,
  upright). **Not** *r*\* (in this chapter \* marks the pure substance, as in *p*\*), and **not**
  *r*<sub>c</sub> (subscript c is the critical point of 1.4 and 6.1, a different meaning of
  "critical"; say in one clause that the two uses of the word are unrelated). The barrier height,
  if you write it, Δ*G*<sub>crit</sub> in the same form, in joules per nucleus.

**Collisions:** *A* is the Helmholtz energy only (see *A*<sub>s</sub> above). *S* is entropy only.
*σ* is not used. *n* is the amount of substance; if you count the molecules in a nucleus, write *N*
(Chapter 1's batch) or "the amount in the drop, *n* = (4π*r*<sup>3</sup>/3)/*V*<sub>m</sub>". *k* is
never the Boltzmann constant without its subscript.

**Terms** (`\term` once each): surface tension, Laplace pressure (or "Laplace equation"), contact
angle, capillary rise (with capillary depression in the same sentence if you show mercury), Kelvin
equation, supersaturated (or supersaturation), nucleation, critical radius; homogeneous and
heterogeneous nucleation, if you name both. Do not `\term` vapor pressure (6.1), metastable (6.2),
chemical potential (5.4).

## 5. Registry values (`SB/registry/data.json`)

The registry agent is filling `book/registry/data.json` for Chapter 6 now; it is copied into SB
before you start. The keys for each section are listed in `work/ch06/registry_values.md`, and the
registry agent's numbers check is `work/ch06/flags_registry.json`. Read **both in full**: a
finding there may concern every section. If either file is missing when you start, say so in your
note and add the values you need yourself, with sources.

Already in the registry: `standards.g_n`; water's molar mass, liquid densities
(`H2O.liquid_density_isobar_1bar`, `liquid_density_isotherm_298K`) and saturation data at 298.15 K
and the normal boiling point (`H2O.saturation_enthalpies`, which gives *p*\*); mercury's molar volume
(`Hg.Vm_298_l`); benzene's liquid density; `constants.k_B`, `N_A`. Likely needs, from the Chapter 6
fill: the surface tension of water against temperature (IAPWS release on the surface tension of
ordinary water), of mercury, ethanol, benzene and one nonpolar liquid (for the order with
intermolecular forces); the contact angle of water on clean glass and of mercury on glass, each from
a source (if no source gives a value, take water on clean glass as wetting, *θ* ≈ 0, and say so as
an assumption); the vapor pressure of water at one or two temperatures (IAPWS); for an application,
its sourced conditions (the supersaturations reached in clouds; the radius of xylem vessels and the
height of tall trees; the superheat a clean liquid sustains). A needed value that is missing is added
by you to `SB/registry/data.json` with its exact source and reported in your note; never typed. *R*
comes from `gas_constant()` in `SB/compute/registry.py`.

Every number, including radii, temperatures, alt text and solutions, reaches the text through
`\val{s64-…}` from `compute/ch06/ch06_04.py`. Round with the shared `sig()` in
`SB/compute/registry.py`; printed results follow from printed inputs. Chosen sizes (a 1 μm cloud
drop, a 0.1 mm capillary) are inputs set in the compute script and named as chosen in the text.
Write 298.15 K only where the exact standard temperature is meant; a converted temperature keeps the
decimals of its input (`spec/formatting.md` §7). Values other sections print (the vapor pressure and
molar volume of water) are recomputed from the registry in your own script, never read from their
`\val` keys.

## 6. Math to explain at first use

1. **Geometry of a sphere** (the outline's Math note), at the Laplace Derivation: a sphere of
   radius *r* has area 4π*r*<sup>2</sup> and volume 4π*r*<sup>3</sup>/3; by the power rule their
   derivatives with respect to *r* are 8π*r* and 4π*r*<sup>2</sup>, so when the radius grows by
   d*r* the area grows by 8π*r* d*r* and the volume by 4π*r*<sup>2</sup> d*r*, and d*A*<sub>s</sub> =
   (2/*r*) d*V*. That ratio is the whole of the Laplace result. One to four sentences.
2. **A maximum from a zero derivative**, at the critical radius: Δ*G*(*r*) rises as *r*<sup>2</sup>
   and falls as *r*<sup>3</sup>, so it has a maximum where its derivative is zero (Section 1.4's Math
   note, cited; one or two sentences, because this is Chapter 6's first use).
3. **Logarithm and exponential as inverses**, if you solve the Kelvin equation for *p*/*p*\*: one
   clause, citing Section 2.4's Math note.

Each Math note is one to four sentences; a step explained in a Math note is not explained again
in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_04.tex` (a Derivation with a Math note on maxima, a misconception box),
`book/src/ch02_02.tex` (work against a pressure, Derivation, Worked example with Your turn),
`book/src/ch01_02.tex` (a model built from a simple geometric picture), their `_exercises.tex` and
`_solutions.tex`, and `book/compute/ch01/ch01_04.py` (a curve with a maximum, CSV). For a data plot
with CSV and a long description: `fig-ch02-cap-gases` in `book/src/ch02_03.tex`. For a TikZ
schematic: the apparatus rule of `spec/figures_and_accessibility.md` §4. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–2.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch06_04.tex` | replace the placeholder; starts `\section{Drops, bubbles, and capillary rise}\label{sec-ch06-surfaces}` (numbers as 6.4) |
| `SB/src/ch06_04_exercises.tex` | starts `\exgroup{sec-ch06-surfaces}`, then exercises and problems |
| `SB/src/ch06_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch06/ch06_04.py` | every number; writes `SB/compute/out/ch06_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch06_04_*`; TikZ sources in `SB/figures/src/` |
| `work/ch06/06-04/draft/writer_note.md` | your note |

Labels, hyphens only, free part starting with `srf-`: `eq-ch06-srf-…`, `fig-ch06-srf-…`,
`tab-ch06-srf-…`, `ex-ch06-srf-…`, `der-ch06-srf-…`, `exr-ch06-srf-…`. `\val` keys start with
`s64-`. Do not edit the chapter file `SB/src/ch06.tex`, the placeholders for 6.1–6.3, the opener,
Chapters 1–5, the style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`,
`opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are those the style files define: `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements during the sprint: no `tryit` and no `\tryit`.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`.
Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s64/html/index.html` in the browser pane, and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch6\.S4|Ch6|Ch6\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
exercise and solution pages, the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop
a server you did not start. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s64/src/ch06_04.tex`
from ROOT and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons
per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools.
The Kelvin equation and the Gibbs energy of a nucleus are wide: set them as `align` lines and check
the 320 px reflow; check how the HTML reads *γ*, *θ* and *A*<sub>s</sub> aloud. Wait for every build
to finish before reporting. Render every figure and look at it; a capillary schematic needs the
apparatus rule (labels on one side, no leader crossing the tube) and gets a human editor's review.

## 10. Boxes, figures and exercises

At most about four boxes; never two of the same type back to back; at least one Worked example.
Likely:

- a **Derivation**: the Laplace pressure. Assumptions first (a spherical drop or bubble in
  equilibrium with its surroundings at constant *T*, a surface tension that does not depend on the
  radius). When the radius grows by d*r*, the work done by the excess pressure, Δ*p* d*V*, must equal
  the work needed to make new surface, *γ* d*A*<sub>s</sub>; with the Math note's d*A*<sub>s</sub> =
  (2/*r*) d*V*, Δ*p* = 2*γ*/*r*. Then the soap bubble, whose film has two surfaces, 4*γ*/*r*. Units
  checked at the end (N m⁻¹ over m is Pa). The capillary rise follows in the text: under a meniscus of
  radius *r*/cos *θ* the liquid's pressure is lower by 2*γ* cos *θ*/*r*, and the column rises until
  its weight per area, *ρgh*, makes up the difference;
- a **Worked example**: the rise of water in a glass capillary of a chosen radius, with the contact
  angle taken as zero (stated), and the depression of mercury in the same tube from its contact angle
  and density; or a chain of steps for a cloud drop (Laplace pressure, then the Kelvin ratio
  *p*/*p*\* for a drop of a chosen radius). State the question by what changes (the tube's radius, the
  drop's radius), `spec/voice_textbook.md` §6.9. Your turn on a narrower tube or another liquid;
- a **Common misconception**, worded as the wrong idea: "Many students picture the surface of water
  as a stretched elastic skin." The reply: a stretched skin pulls harder the more it is stretched,
  while a liquid surface pulls with the same *γ* however far it is extended, because new surface is
  made of molecules brought up from the bulk, not of stretched bonds, so each new square meter of a
  pure liquid's surface costs the same *γ* however much surface exists already. (Avoid a stretched
  soap film as the proof: surfactant films do stiffen when stretched fast, which would confuse the
  point.) One consequence follows from the Laplace equation: two soap bubbles of different radii
  joined by a tube do not even out, because Δ*p* = 4*γ*/*r* is larger in the small one, which empties
  into the large one (numbers from the compute script for two chosen radii). Do not contrast this
  with rubber balloons, which can do the same thing for other reasons;
- an **In practice** box (`\begin{practice}{…}`), one of: (a) boiling chips and bumping: a vapor
  bubble of radius *r* in a liquid needs an inside pressure *p*<sub>ex</sub> + 2*γ*/*r*, so a clean
  liquid can be heated above its boiling point before it erupts, while the gas trapped in the pores of
  a boiling chip offers bubbles of large radius from the start (numbers: the excess pressure for a
  small and a large radius, and the vapor pressure of water needed, from registry data; no
  Clausius–Clapeyron); (b) clouds: a cloud drop forms on a dust or salt particle because a drop of a
  few nanometers made from vapor alone would need a supersaturation far above what the atmosphere
  reaches (needs a registry source for atmospheric supersaturation); (c) water in plants: capillary
  rise in xylem vessels lifts water about a meter, far short of a tall tree, which shows capillarity
  alone cannot explain the ascent (needs sources for vessel radius and tree height; one sentence on
  what does work, no more). Choose the one whose numbers the registry supports.

No historical image (6.1 holds the chapter's one candidate). Laplace and Kelvin may be named as the
namesakes of their equations without history; any date or biographical statement needs a checked
registry source.

Figures (one or two): (1) the Gibbs energy of forming a spherical water drop from supersaturated
vapor at a chosen temperature and supersaturation, against the drop's radius: the surface term
(rising as *r*<sup>2</sup>), the bulk term (falling as *r*<sup>3</sup>) and their sum with its
maximum at the critical radius marked; computed from the registry's surface tension and molar volume
of water; message: a small drop costs more surface Gibbs energy than its bulk returns, so a new
phase must cross a barrier, and the barrier shrinks as the supersaturation grows. A second curve at a
higher supersaturation may share the axes if it reads clearly; label the curves directly. Give the
energy in units that make sense for one drop (for example in multiples of *k*<sub>B</sub>*T* or in
zeptojoules) and say which. (2) Optional, schematic (TikZ): a capillary tube in a liquid with the
meniscus, the contact angle *θ* drawn in the liquid, the radius *r* and the height *h* labeled, beside
mercury's depressed, convex meniscus; message: a liquid that wets the wall rises and one that does
not is pushed down. Each figure with caption (finding first, "computed" for figure 1), alt text and
long description through `\val`, and CSV for the data plot.

Exercises 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the pressure inside a cloud drop of a chosen radius and
inside an air bubble of the same radius in water; the pressure inside a soap bubble against that in
an air bubble of the same size in soapy water (two surfaces against one); the height to which water
rises in a capillary of a chosen radius, and the radius needed for a chosen height; the depression of
mercury in a glass tube; the vapor pressure over a water drop of radius 10 nm relative to a flat
surface (Kelvin), and the radius at which the excess is 1% (Math skill, if it helps: solving the
logarithm); the critical radius for water drops at a supersaturation of 4 at a chosen temperature and
the number of molecules in such a drop; a rough estimate of water's surface tension from its enthalpy
of vaporization per molecule and a guess at the fraction of neighbors a surface molecule lacks,
compared with the measured value (a model check, stated as such). Problems 1–3, for example: the
Gibbs energy barrier for forming a water drop from vapor at two supersaturations, compared with
*k*<sub>B</sub>*T*, and what the comparison says about why clouds need nuclei (no rate equation);
the superheat needed for a vapor bubble of a given radius to grow in water at 1 atm, from the
Laplace pressure and registry vapor-pressure data; the size of ice crystals or drops below which the
Kelvin effect makes them evaporate in favor of larger ones (the reason large drops grow at the
expense of small ones in a cloud, in words). Each with a full worked solution whose numbers come from
the compute script. Vary contexts (weather, lungs or plants only with sources, the laboratory,
materials, everyday observations). Avoid surfactant adsorption and solutions (Chapter 7), the
vapor-pressure curve in equations (6.3), the phase diagrams (6.1), and rates of nucleation (Part II).
