# Section packet: 12.1 Fluxes driven by gradients in gases

Chapter 12 wave, built 2026-11-13 by the orchestrator, following `agents/context_packet.md`. Paths
are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book source
is `book/`, where Chapters 1–9 are merged and edited (Part I is complete in draft); Chapters 0, 10 and 11
are being written in parallel. You work only in your sandbox `sandboxes/s121/` (called SB below), a
copy of `book/` prepared by the orchestrator. Section 12.2 is written at the same time in
`sandboxes/s122/`; the orchestrator merges both into `book/` afterward. In SB, Chapters 1–9 are real;
Chapters 0, 10 and 11 may be placeholders, and Section 12.2 is a heading-only placeholder. Your prompt
carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files differ,
the rule files win. Part II belongs to semester 1, and quantum mechanics stays out (outline header): the
temperature dependence of transport is explained with the kinetic model of Chapter 1, in plain words
where the model falls short, with no intermolecular potentials beyond "soft" repulsions and no collision
integrals.

## 1. Assignment

- **Section:** 12.1 *Fluxes driven by gradients in gases*, Chapter 12 *Diffusion, viscosity and heat
  flow*, the first of two.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent
  (2,560–3,840) including boxes, not counting Practice items, Challenges and solutions
  (`spec/style_guide.md` §13). Aim for the target itself; a writer who ends below it says why in the
  writer note. A fair split: about 550 words on flux and gradient with Fick's first law and the two Math
  notes; 350 on viscosity; 250 on thermal conduction; 550 on the kinetic-theory estimates (text and
  Derivation); 400 on the Worked example; 350 on pressure and temperature with the figures; 300 on the
  misconception; 300 on estimates against measured values (the ratios); 150–250 on the In practice box.
- **Outline row, verbatim** (`outline/part2_kinetics.md`, approved draft 0.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 12.1 | Fluxes driven by gradients in gases | 4 | Flux proportional to a gradient as one pattern for three processes: diffusion (Fick's first law), viscosity and thermal conduction; kinetic-theory estimates of *D*, *η* and *κ* from the mean free path and mean speed of Section 1.2; their dependence on pressure and temperature (the viscosity of a gas does not depend on pressure); estimates compared with measured values | A gradient as a derivative in space; the sign of a flux |

  The title was renamed by the title check (it was "Fluxes and transport in gases", close to Atkins
  16A "Transport properties of a perfect gas"). Avoid these subsection headings (Atkins 16A, Engel &
  Reid 17, Levine 16, from memory, not from a checked contents page; the style checker checks):
  "Transport properties", "The phenomenological equations", "The transport parameters", "Diffusion" alone,
  "Thermal conduction" alone, "Viscosity" alone, "Transport properties of a perfect gas", "Mass transport",
  "Kinetic theory of transport". Standard names ("Fick's first law") are acceptable under the title
  principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are better ("Downhill in
  concentration", "Layers that drag on each other", "Molecules carry what they had").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch12_opener.tex` is the
  orchestrator's, do not edit it): "oxygen crosses the lungs, a neurotransmitter crosses a synapse in
  about a millisecond, and a drop of dye spreads in still water over hours; each time is set by one
  quantity, the diffusion coefficient." **The synapse clause is wrong** (the registry agent's finding:
  diffusion across the cleft takes under a microsecond; 12.2 says so); the orchestrator will correct the
  opener. Do not repeat the millisecond anywhere. This section supplies the one pattern behind all three
  processes, a flux proportional to a gradient, and the molecular reason for it in a gas: molecules carry
  what they had, about one mean free path, before handing it on.

## 2. Neighbors

**Who owns what in Chapter 12.** Both sections are written at the same time. In SB, Section 12.2 is a
placeholder holding only its heading and label, so refer to it only as `Section~\ref{sec-ch12-liquids}`,
never to its equations, figures or boxes. Chapters 10 and 11 are being written in parallel as well; cite
them only by section label (`sec-ch10-…`, `sec-ch11-collisions`, `sec-ch11-catalysis`,
`sec-ch11-oscillations`), never their equations, figures or `\val` keys.

| Topic | Owner |
| --- | --- |
| The kinetic model; the Maxwell–Boltzmann distribution; *v*<sub>mean</sub> (`eq-ch01-spd-vmean`); *σ* = π*d*² (`eq-ch01-spd-sigma`); *z* (`eq-ch01-spd-z`); the mean free path *λ* = *k*<sub>B</sub>*T*/(√2 *σp*) (`eq-ch01-spd-mfp`); hard-sphere collision diameters from the measured viscosity (`tab-ch01-spd-collisions`); the high-vacuum example | 1.2 |
| Heat capacities, *C*<sub>*V*,m</sub> (`sec-ch02-heatcap`), 3*R*/2 for a monatomic gas | 2.3 |
| Heat as energy transferred because of a temperature difference (`sec-ch02-systems`) | 2.1 |
| Collision theory; collision diameters from Svehla's table used as *d*<sub>A</sub>; the solvent cage | 11.1 |
| **Flux and gradient as one pattern; Fick's first law and the term diffusion coefficient; viscosity as a flux of momentum between layers (Newton's law of viscosity, by name if you use it); thermal conduction (Fourier's law, by name if you use it); the two Math notes; the kinetic-theory estimates *D* = *λv*<sub>mean</sub>/3, *η* = *ρλv*<sub>mean</sub>/3, *κ* = *λv*<sub>mean</sub>*C*<sub>*V*,m</sub>[B]/3 (Derivation); their dependence on *p* and *T*; viscosity independent of pressure (misconception); estimates against measured values for Ar, N<sub>2</sub> (He with its caveat), including the diameter-free ratios; argon between window panes (In practice)** | **12.1** |
| Fick's second law, the Gaussian profile, the random walk, Stokes–Einstein, the viscosity of liquids, *k*<sub>d</sub> = 8*RT*/3*η*, diffusion times in cells and across a synapse | 12.2 |

So in this section: cite 1.2 for *v*<sub>mean</sub>, *σ*, *λ* and the collision diameters, 2.3 for
*C*<sub>*V*,m</sub>, 2.1 for heat (one clause each; do not re-teach them). Number Fick's first law (suggested
`eq-ch12-flx-fick`), the viscosity law (`eq-ch12-flx-visc`), the conduction law (`eq-ch12-flx-cond`) and
the three estimates (`eq-ch12-flx-d`, `eq-ch12-flx-eta`, `eq-ch12-flx-kappa`); 12.2 will cite Fick's first
law and *D* after the merge.

**Chapter 12's shared examples, so that no calculation is done twice.** Yours: all gas-phase transport
data (the WebBook thermal conductivities and viscosities at 298.15 K, the isobars and isotherms of N<sub>2</sub>,
Ar and He, the Kestin and Boushehri 300 K rows with *D*). 12.2's: everything in liquids (water's
viscosity and self-diffusion, O<sub>2</sub> in water, GFP, glutamate in the synaptic cleft, *k*<sub>d</sub>).

**One set of rules for the whole chapter** (both packets carry them):

- **Units.** *D* in m² s⁻¹ (scientific notation in math mode; the registry stores 10⁻⁵ cm² s⁻¹, cm² s⁻¹ and
  µm² ms⁻¹ in places: convert in the script); *η* in Pa s, printed as µPa s for gases and mPa s for
  liquids; *κ* in W m⁻¹ K⁻¹ (Kestin's table is in mW m⁻¹ K⁻¹ and calls it *λ*: convert the name and the unit);
  pressures in bar; Kestin's and Boushehri's rows are at 1 atm = 1.01325 bar, so convert *D* to 1 bar with
  *D* ∝ 1/*p* before you compare it with anything at 1 bar, and say so once.
- **Temperatures as stored.** The WebBook single values are at 298.15 K; the Kestin and Boushehri rows at
  300 K; the WebBook isobars at 200–700 K in 50 K steps (so 300 K is a grid point). One temperature per
  table; never put a 298.15 K value beside a 300 K value without saying so.
- **One source per table** (registry note): for an *η*–*κ*–*D* table use the Kestin rows (He, Ar: *η*,
  *κ*, *D*) and Boushehri's for N<sub>2</sub> (*η*, *D*; no *κ* there), or the WebBook 300 K isobar rows for *η*
  and *κ* with *D* from Kestin or Boushehri, saying so in the table note.
- **Measured against computed.** Viscosities, conductivities and diffusion coefficients are measured (the
  WebBook values are from reference equations fitted to measurements: "measured" is fair; "reference
  values" is better); estimates from the kinetic model are computed. Captions say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with the mantissa and exponent
  as two keys.

**Overlap with Chapters 0–9 to avoid.** Cite Chapters 1–9 with `\ref`; their labels are final.

- **1.2** (`sec-ch01-speeds`): read its subsection "Collisions and the mean free path" and its Worked
  example `ex-ch01-spd-n2` in full before you write. It derives *z* and *λ*, tabulates hard-sphere
  diameters "from the measured viscosity of each gas … converted to a diameter with the hard-sphere
  model", and closes on the high vacuum, where *λ* reaches the size of the chamber. Do not redo any of it;
  cite it. **A trap:** 1.2's compute script derives those diameters from the viscosity at 298.15 K with
  the complete hard-sphere result *η* = (5/16)(π*mk*<sub>B</sub>*T*)<sup>1/2</sup>/(π*d*²). If you put those
  diameters into this section's elementary estimate *η* = *ρλv*<sub>mean</sub>/3, you get the same fraction of
  the measured viscosity, about 0.68 (check in the script), for every gas, by construction: a circular
  test that says nothing about the gas. So do not "test" the viscosity estimate with Chapter 1's
  diameters. Use them, if at all, for *D* (where the comparison is not circular) and say where they come
  from; or use the independent Lennard-Jones size parameters of Svehla's table as diameters (11.1 uses
  them so), with one clause that they too come from a fit to viscosity data with a more complete model;
  and carry the comparison mainly with the diameter-free ratios (§5). Say in your note which you chose.
- **2.3** (`sec-ch02-heatcap`) owns *C*<sub>*V*,m</sub> and its value 3*R*/2 for a monatomic ideal gas; cite it.
  **2.1** owns heat; the conduction flux is energy transferred as heat per unit area and time; never say a
  gas "contains heat" (`spec/style_guide.md` §9).
- **1.3, 1.4** own real-gas behavior; at 50 bar the gases of the isotherm are slightly non-ideal; say so in
  a clause if you compute densities from the ideal gas law, or use the stored densities.
- **2.5** (`sec-ch02-dependence`) introduced partial derivatives; you need only ordinary derivatives here
  (one dimension, steady state).

**Chapter 0** (written in parallel; a placeholder in SB): Section 0.2 (`sec-ch00-calculus`) covers
derivatives; Section 0.1 units. You may cite one of them once; never its content.

**What Chapters 10 and 11 will establish** (written in parallel; cite only by section label, and only if
you need them): 11.1 uses Svehla's Lennard-Jones size parameters as collision diameters, calls them *d*,
never *σ*, and prints them in nm. Nothing else from Chapters 10–11 is needed here.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions."
- 2.1 (`sec-ch02-systems`): "Energy crosses the boundary of a closed system only as heat or as work; the
  change in internal energy is their sum, $\Delta U=q+w$, although $q$ and $w$ themselves depend on the
  path."
- 2.3 (`sec-ch02-heatcap`): "Heat supplied at constant volume equals the change in internal energy and
  at constant pressure the change in enthalpy $H=U+pV$; the heat capacities are the slopes of $U$ and $H$
  against temperature."

**After this section (forward links).** Forward pointers very sparingly (`spec/voice_textbook.md` §6
item 4): at most one, delivered by its target, and prefer none. If you spend it, the only candidate is
the next section: that Fick's first law, combined with the conservation of matter, tells how a
concentration profile changes in time, which Section~\ref{sec-ch12-liquids} works out (12.2 delivers it).
Nothing beyond Chapter 12.

## 3. Prerequisites the reader brings

General chemistry: diffusion and effusion as words (Graham's law), heat flowing from hot to cold.
Introductory physics: force, momentum, pressure as force per area, a heat flux through a wall (perhaps).
Calculus: the derivative as a slope (Chapter 0 is the refresher). Chapter 1: the kinetic model, mean
speed, collision cross-section, mean free path, collision diameters from viscosity (1.2). Chapter 2: heat
(2.1), heat capacities (2.3).

## 4. Notation (`spec/notation.md`)

**Listed:** ***D*** diffusion coefficient, ***η*** viscosity, ***κ*** thermal conductivity (§4); ***p***,
***T***, ***V***, ***n***, ***C*<sub>*V*,m</sub>** (§3); ***c*<sub>B</sub> or [B]** (§3); ***k*<sub>B</sub>, *R*,
*N*<sub>A</sub>** (§2); *v*<sub>mean</sub>, *σ*, *d*, *λ*, *z*, *N*/*V*, *m* as Section 1.2 writes them; *ρ*
mass density as Part I writes it.

**Not in notation.md; use these forms and list them in your note** (both Chapter 12 writers use the same
forms; the chapter reader collects one batch in the format of `spec/notation.md` §9; the outline's
Decision 7 names *J* and *λ*):

- ***J*<sub>B</sub>** (italic *J*, upright species label), the flux of B: amount crossing unit area per unit
  time, mol m⁻² s⁻¹; Fick's first law *J*<sub>B</sub> = −*D* d*c*<sub>B</sub>/d*x* (write *c*<sub>B</sub> or [B], never a
  bare *c*, which is the speed of light).
- ***x***, ***z*** (italic) positions along and across a flow; ***v*<sub>*x*</sub>** the flow velocity of a layer
  in the *x* direction (a speed: allowed here, see the collisions); d*v*<sub>*x*</sub>/d*z* its gradient.
- **Force per unit area *F*/*A*** for the viscous drag between layers (the flux of *x*-momentum; say so in
  words), with *A* an area. **Do not write *p* for momentum** (notation.md §8: momentum only in Part III;
  *p* is pressure here); write "momentum" in words.
- ***J*<sub>*q*</sub>** (`J_q`), the energy transferred as heat per unit area and time, W m⁻² (italic *q*
  because it names the quantity heat, as in *q*<sub>*V*</sub>); or write it in words. Propose it if you use it.
- **The temperature exponent** of *η* ∝ *T*<sup>…</sup> as a number only (no symbol; *n* is amount, *α* the
  expansion coefficient).
- **Ratios** *ρD*/*η* and *κM*/(*ηC*<sub>*V*,m</sub>) written out, without names as symbols (no Sc, no Eu, no
  *f*); you may name them once in words (the second is often called the Eucken factor; name it only if you
  add a source for the name).

**Collisions:**

- ***λ* mean free path against *λ* thermal conductivity (Kestin's symbol) and wavelength (Part III):**
  *λ* is the mean free path only; Kestin's "λ" is *κ* in this book; say so nowhere in the text (just use
  *κ*), but get it right in the script.
- ***κ* thermal conductivity against *κ*<sub>*T*</sub> compressibility (Part I):** no compressibility in this
  section; *κ* without subscript is conductivity.
- ***σ* cross-section against the Lennard-Jones *σ*:** *σ* = π*d*² only (1.2's meaning); Svehla's size
  parameters, if used, are diameters *d* (as 11.1 writes them), printed in nm.
- ***v* speed against *v* rate:** this section has speeds (*v*<sub>mean</sub>, *v*<sub>*x*</sub>) and no reaction
  rates; never write a rate *v* here.
- ***J* flux against J the generic species label of Chapter 10 ([J], *ν*<sub>J</sub>) and *J* the rotational
  quantum number (Part IV):** different chapters and parts; in this section use B (or real formulas) for
  species, never J.
- ***A* area against *A* pre-exponential factor and Helmholtz energy:** neither appears here; *A* is an
  area. ***D* against *D̃*:** *D* is diffusion only.
- ***T* temperature and *t* time;** ***M*** molar mass; ***m*** molecular mass (1.2's form).
- **° only for standard states;** no ° in this section except a °C for an everyday temperature with kelvin
  alongside.

**Terms** (`\term` once each): flux, gradient (if it reads well; the Math note may define it), Fick's first
law, diffusion coefficient, self-diffusion (if you use the self-diffusion data: the spreading of labeled
molecules among unlabeled ones of the same kind), viscosity, thermal conductivity, transport property (if
it reads well). Do not `\term` mean free path, collision cross-section, mean speed (1.2), heat (2.1),
heat capacity (2.3), Fick's second law, diffusion equation, Stokes–Einstein relation (12.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 11 and 12 values are in the registry (merged 2026-11-13). Read **in full**
`work/ch11/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch11/flags_registry.json` (0 errors, 6 should-fix, 5 suggestions;
every finding concerns every section; decide in your script how to handle any that touch you, and say so
in your note). For orientation: N1 the Oregonator *k*<sub>4</sub> units; N2 carbonic anhydrase II is 49 times
below the diffusion limit; N3 water's self-diffusion at 37 °C; N4 the FKN constants; N5 carbonic anhydrase
values third-hand; N6 the GFP radius's temperature. None of the flags is about the gas data; the
registry's "Missing" list has two that are: **helium** (below) and the unread **erratum to Boushehri et al.
1987** (content unknown; the N<sub>2</sub> *η* and *D* of that paper share one potential by construction: one
clause in your note, nothing in the text).

Your keys:

- **Thermal conductivities at 298.15 K, 1 bar:** `species.{N2,O2,Ar,He,CO2}.thermal_conductivity_298K_1bar`
  (0.025834682, 0.026339839, 0.017745133, 0.15530795, 0.016631825 W m⁻¹ K⁻¹; WebBook reference equations;
  round in the script).
- **Viscosities at 298.15 K, 1 bar:** `species.{N2,O2,Ar,He,CO2}.viscosity_298K_1bar` (µPa s; Chapter 1's
  keys, recompute).
- **Isobars and isotherms:** `species.{N2,Ar,He}.transport_isobar_1bar` (*ρ* in mol L⁻¹, *η*, *κ* at 1 bar,
  200–700 K in 50 K steps) and `species.{N2,Ar,He}.transport_isotherm_298K` (*ρ*, *η*, *κ* at 298.15 K,
  0–50 bar in 5 bar steps). Registry derive: *η*(50 bar)/*η*(0) = 1.048 (N<sub>2</sub>), 1.050 (Ar), 1.009 (He),
  while the density rises from 0 to about 2 mol L⁻¹; least-squares exponents of *η* ∝ *T*<sup>…</sup> over
  200–700 K: 0.741 (N<sub>2</sub>), 0.795 (Ar), 0.690 (He), against 0.5 for hard spheres. The 0-bar row is the
  zero-density limit of the reference equation, not a measurement at zero pressure: plot from 1 bar or
  say "extrapolated to zero density"; the ratio to the 1 bar value is the honest comparison.
- **Self-diffusion and the same-row *η*, *κ* at 300 K, 1 atm:** `species.Ar.self_diffusion_300K_1atm`
  (1.839 × 10⁻⁵ m² s⁻¹, ±0.7 percent), `species.N2.self_diffusion_300K_1atm` (2.146 × 10⁻⁵, ±1.0 percent,
  Boushehri), `species.{He,Ar,N2}.viscosity_300K_kestin` (20.04, 22.83, 18.02 µPa s),
  `species.{He,Ar}.thermal_conductivity_300K_kestin` (156.66, 17.83 mW m⁻¹ K⁻¹). Registry derive: *D* at
  1 bar = 1.01325 × *D*(1 atm): Ar 1.863 × 10⁻⁵, N<sub>2</sub> 2.174 × 10⁻⁵ m² s⁻¹; *ρD*/*η* (with *ρ* = *pM*/*RT*):
  Ar 1.307, N<sub>2</sub> 1.355 (He 1.477, see below); *κm*/(*k*<sub>B</sub>*η*) = 3.763 (He), 3.752 (Ar), i.e.
  *κM*/(*ηC*<sub>*V*,m</sub>) = 2.51 and 2.50 with *C*<sub>*V*,m</sub> = 3*R*/2. Kestin's *η* agree with the WebBook 300 K
  values within 0.7 percent.
- **Helium diffusion is not self-diffusion:** `species.He.diffusion_3He_4He_300K_1atm` (1.82 × 10⁻⁴ m² s⁻¹)
  is, on the registry agent's well-supported reading, the interdiffusion of ³He and ⁴He (its *ρD*/*η* is 10
  percent above Ar's and N<sub>2</sub>'s, as the mass difference predicts). Use Ar and N<sub>2</sub> for every *D*
  comparison; show helium's *D* only with that label, or leave it out.
- **Diameters for the estimates:** either Chapter 1's hard-sphere diameters, recomputed in your script
  from `species.*.viscosity_298K_1bar` exactly as `book/compute/ch01/ch01_02.py` does (then never use them
  to test *η*; see §2), or `kinetics.collision_parameters.lennard_jones_svehla` (Ar 3.542, N<sub>2</sub> 3.798,
  He 2.551 Å; Lennard-Jones size parameters used as hard-sphere diameters). Registry derive with Svehla
  at 300 K, 1 bar: *D* = *v*<sub>mean</sub>*λ*/3 = 9.88 × 10⁻⁶ (Ar), 1.03 × 10⁻⁵ (N<sub>2</sub>), 6.02 × 10⁻⁵ (He)
  m² s⁻¹, about half the measured values. One set of diameters per table.
- **Molar masses and constants:** `species.*.molar_mass`, `constants.k_B`, `constants.N_A`,
  `standards.atm`, `standards.bar`.

**The comparisons that teach.** The elementary model gives *ρD*/*η* = 1 and *κM*/(*ηC*<sub>*V*,m</sub>) = 1 for
every gas, whatever the diameter, because the same *λv*<sub>mean</sub>/3 appears in all three estimates. The
measured ratios are about 1.3 and 2.5 (script). These two numbers test the model's structure without
any assumed size, and they show where it falls short: a molecule's velocity after a collision still
remembers part of its velocity before, and faster molecules both carry more energy and cross a plane more
often, which the model, with one mean speed for all, cannot see (hedged as the explanation the complete
theory gives; if you quote the complete theory's values, 6/5 for hard spheres and 5/2 for monatomic gases,
add a source for them to the registry first). The pressure independence of *η* and the steeper than
*T*<sup>1/2</sup> rise are the two other tests: the first passes, the second fails in a way the hard-sphere model
explains in words (molecules are softer than hard spheres, so faster collisions bring centers closer and
the effective diameter shrinks as *T* rises; hedged).

**Missing.** No binary diffusion coefficients (O<sub>2</sub> in N<sub>2</sub>, CO<sub>2</sub> in air): diffusion examples
use self-diffusion (labeled molecules among unlabeled ones, for example ¹⁵N<sub>2</sub> in ordinary N<sub>2</sub>, in
words); no thermal conductivity of air (use N<sub>2</sub> as a stand-in and say so); no window data (gap width,
temperature difference: chosen, stated as illustrative); no low-pressure viscosity data showing the
breakdown when *λ* approaches the container size (keep it to one clause citing 1.2's vacuum example). A
value you need that is not there is proposed in your note with its source, never typed into the text.

Every number, including temperatures, alt text and solutions, reaches the text through `\val{s121-…}`
from `compute/ch12/ch12_01.py`. Values earlier chapters printed are recomputed from the registry in your
own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode
characters, never mathtext.

## 6. Math to explain at first use

1. **A gradient as a derivative in space**, at Fick's first law: d*c*<sub>B</sub>/d*x* is the slope of a plot of
   concentration against position, the change of concentration per meter, in mol m⁻⁴; just as d*x*/d*t* is
   how fast something changes in time, d*c*<sub>B</sub>/d*x* is how fast it changes along a line, and a straight
   profile has one gradient everywhere. One to three sentences (10.1's slope of a tangent, cite in a clause
   if you like).
2. **The sign of a flux**, in the same place or at the viscosity law: the flux counts what crosses a plane
   in the +*x* direction; matter moves from high to low concentration, so where the concentration falls
   with *x* (negative gradient) the flux is positive, and the minus sign in Fick's law says exactly that.
   One to three sentences; the same sign rule then serves the momentum and heat fluxes without a second
   explanation.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (the physics you build on, and the form of a kinetic-theory Worked example in SI
units with `align*` lines), `book/src/ch02_03.tex` (heat capacities; a Math note), `book/src/ch04_03.tex`
(a Derivation box), `book/src/ch05_04.tex` (an In practice box), their practice and solution files, and
`book/compute/ch01/ch01_02.py` (molecular masses, SI units, the hard-sphere diameters). The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–9. Do not borrow the
voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch12_01.tex` | replace the placeholder; starts `\section{Fluxes driven by gradients in gases}\label{sec-ch12-gases}` (numbers as 12.1) |
| `SB/src/ch12_01_practice.tex` | `\practicegroup{sec-ch12-gases}`, then `\practiceitem{prc-ch12-flx-…}{…}` and `\challengeitem{chl-ch12-flx-…}{…}` |
| `SB/src/ch12_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch12/ch12_01.py` | every number; writes `SB/compute/out/ch12_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch12_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch12/12-01/draft/writer_note.md` | your note |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P12.n and C12.n); the record
of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `flx-`: `eq-ch12-flx-…`, `fig-ch12-flx-…`,
`tab-ch12-flx-…`, `ex-ch12-flx-…`, `der-ch12-flx-…`, `prc-ch12-flx-…`, `chl-ch12-flx-…`. `\val` keys start
with `s121-`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do
not edit the chapter file `SB/src/ch12.tex`, the placeholder for 12.2, the opener, Chapters 0–11, the
style files (`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`,
`postprocess_html.py`) or the build scripts; if you need a new command, ask in your note. The box
environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`,
no code listings.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then
the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s121/html/index.html` in the browser pane (your own tab), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch12\.S1|Ch12|Ch12\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). Mind that `/^Ch1\./` would not match
`Ch12.` but an unanchored `Ch1` would. The `static` preview server (`ROOT/.claude/launch.json`, port
8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s121/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s121/src/ch12_01.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run
Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the three
estimates with their symbols defined, the Derivation's flux difference and any line with numbers and
units (the Worked example's *λ* and *D*); set them as `align` lines and check the 320 px reflow. The
comparison table (gas, *D*, *η*, *κ* measured and estimated, the two ratios: choose at most six columns;
split into two tables or move the ratios into the text if it grows wider) needs a marked header row and
quantity-calculus headings (*D*/(10⁻⁵ m² s⁻¹), *η*/(µPa s), *κ*/(W m⁻¹ K⁻¹)); check that numeric cells
right-align in HTML. Check that MathML reads d*c*<sub>B</sub>/d*x*, *v*<sub>mean</sub>, *C*<sub>*V*,m</sub> and the minus sign of
the fluxes sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely,
in this order:

- **One pattern for three fluxes, as text with Math notes 1 and 2.** Lead with a concrete case and a
  number: argon conducts heat about 30 percent less well than nitrogen at room temperature, and helium
  about six times better (ratios from the stored 298.15 K values), which the kinetic model explains with
  the masses and the heat capacities. Then the pattern: in each process something (amount of a
  substance, momentum of flow, energy) moves down a gradient at a rate proportional to the gradient.
  **Diffusion:** Fick's first law (`eq-ch12-flx-fick`), *D* in m² s⁻¹. **Viscosity:** two plates with gas
  between them, one moving; each layer drags its neighbors; the force per unit area needed to keep the
  shear going is *η* d*v*<sub>*x*</sub>/d*z* (`eq-ch12-flx-visc`), and this force is the flux of *x*-momentum
  across the layers (one sentence: a molecule from a fast layer carries extra forward momentum into a slow
  one). **Thermal conduction:** the energy transferred as heat per unit area and time is −*κ* d*T*/d*z*
  (`eq-ch12-flx-cond`) (2.1 for heat, cite). One table of the three laws is not needed; three short
  displays carry it. Notice that all three are statements about flows driven by gradients, not about
  equilibrium (one clause).
- **Molecules carry what they had: the kinetic-theory estimates, as text with a Derivation.** The
  picture: a molecule crossing a plane last collided about one mean free path away and carries the
  concentration label, the flow momentum or the energy of that place; more molecules come from the side
  where there is more of it, so a net flux results, proportional to *λ*, to *v*<sub>mean</sub> and to the
  gradient. The three results (`eq-ch12-flx-d`, `eq-ch12-flx-eta`, `eq-ch12-flx-kappa`) and what they
  mean: *D* is a length times a speed; *η* and *κ* carry the number density in front, which *λ* divides
  out again.
- a **Derivation** (`der-ch12-flx-kinetic`, "Counting molecules across a plane"; may be skipped on a
  first reading). Assumptions first: an ideal gas of hard spheres; *λ* much larger than the molecular
  diameter but much smaller than the distance over which the gradient changes; one mean speed for all
  molecules; about one sixth of the molecules moving toward the plane from each side. Steps: molecules
  crossing per unit area and time from each side, (1/6)(*N*/*V*)*v*<sub>mean</sub>; each carries the value of
  the transported quantity from a distance *λ* on its side; the net flux is the difference, with the
  value at ±*λ* written as the value at the plane plus or minus *λ* times the gradient (name the step:
  a linear approximation over a short distance); the result has the factor 1/3. One sentence that a
  careful average over directions and free paths gives the same 1/3 at this level of the model. Then the
  three substitutions: the number of B molecules per volume (for *D*), *mv*<sub>*x*</sub> (for *η*, with *ρ* =
  *m N*/*V*), the energy per molecule *C*<sub>*V*,m</sub>*T*/*N*<sub>A</sub> (for *κ*, citing 2.3). Units check at the
  end.
- a **Worked example** (`ex-ch12-flx-n2`): "How fast do nitrogen molecules spread among themselves?"
  Self-diffusion of labeled N<sub>2</sub> in N<sub>2</sub> at 300 K and 1 bar: *v*<sub>mean</sub> and *λ* (1.2's
  equations, cite; with the diameter set you chose), *D* = *λv*<sub>mean</sub>/3, against the measured value
  converted from 1 atm to 1 bar; the estimate is about half (ratio from the script). What the student
  would ask: is the factor two a failure? (The model has the right size and the right dependence on *p*
  and *T*; the factor comes from its simplifications, as the ratios in the next subsection show.) Your
  turn: argon under the same conditions (answer in brackets). Print the printed result from the printed
  inputs.
- **How the fluxes depend on pressure and temperature, as text with Figures 1 and 2.** From the
  estimates: *λ* ∝ *T*/*p* and *v*<sub>mean</sub> ∝ *T*<sup>1/2</sup>, so *D* ∝ *T*<sup>3/2</sup>/*p*, while in *η* and
  *κ* the pressure cancels and only *T*<sup>1/2</sup> remains. Measured: *η* of N<sub>2</sub> at 298.15 K rises by about
  5 percent from 1 to 50 bar while its density grows about fiftyfold (script); with temperature *η* rises as
  *T* to a power between 0.69 and 0.80 (script, by gas), steeper than ½ (the soft-repulsion explanation in
  words, hedged). The pressure independence fails at both ends, at high density (the few percent at
  50 bar, where molecules spend a noticeable share of the time in collision) and when *λ* approaches the
  size of the apparatus (1.2's vacuum example, cite; no numbers, none stored).
- a **Common misconception** worded as the wrong idea: "Many students expect a compressed gas to flow
  less easily, the way a denser liquid does." Reply with the numbers of Figure 1 and the reason: twice the
  density means twice as many molecules carrying momentum across a layer, but each carries it only half as
  far. Notice that this was a surprising prediction of the kinetic model, confirmed by measurement (history
  only with a `history` entry; no names or dates otherwise). Answer with "not X but rather Y" if it reads
  naturally.
- **Estimates against measured values, as text with Table 1.** Table `tab-ch12-flx-compare` for Ar and N<sub>2</sub>
  (He only with the ³He–⁴He label) at 300 K: the measured *D*, *η*, *κ* and the two ratios *ρD*/*η* and
  *κM*/(*ηC*<sub>*V*,m</sub>) (the second for the monatomic gases only, since *C*<sub>*V*,m</sub> of N<sub>2</sub> includes
  rotation; say so), one source per table as in §2's rules. Caption finding first ("The simple model
  predicts both ratios to be 1; real gases give about 1.3 and 2.5"). Text: the elementary model gets the
  magnitudes and the dependence on *p* and *T* right and the numerical factors wrong; the ratios show
  which simplification costs most, without any assumed molecular size (see §5, hedged).
- an **In practice** box (`\begin{practice}{…}`, for example "Argon between the panes"): insulating
  windows filled with argon instead of air. The conduction flux across a gap of a stated width (chosen,
  said to be illustrative) for a stated temperature difference, with N<sub>2</sub> as a stand-in for air and
  with argon (script), and the reason from the estimates (heavier atoms, smaller *v*<sub>mean</sub>; *C*<sub>*V*,m</sub>
  of 3*R*/2 against nitrogen's larger value, cite 2.3; hedged where the diameters differ too). One clause
  that a real window also loses heat by radiation and by convection in the gap, which this estimate leaves
  out. No product claims, no prices.

Box count: Derivation, Worked example, Common misconception, In practice, plus two Math notes; no two of
a type adjacent.

**History.** None needed, and no historical image. If you say who predicted or measured the pressure
independence of viscosity, add a checked `history` entry first; otherwise give no names.

Figures (two):

1. **Denser, but no more viscous** (`fig-ch12-flx-pressure`), two panels compared directly, at 298.15 K
   from 1 to 50 bar for N<sub>2</sub>, Ar and He: (a) the density in mol L⁻¹; (b) the viscosity divided by its
   1 bar value. Message: the density grows about fiftyfold while the viscosity changes by a few percent at
   most. Reference values from the stored isotherms ("reference values from measured data" or "measured",
   consistently with the text). Three series: the brand palette with fixed dash patterns and markers
   (`spec/figures_and_accessibility.md` §3); labels on the plot.
2. **Steeper than hard spheres** (`fig-ch12-flx-temp`): *η* against *T* from 200 to 700 K at 1 bar for N<sub>2</sub>,
   Ar and He on logarithmic axes, with, for each gas, a thin line of slope ½ through its 300 K point (the
   hard-sphere prediction); the fitted exponents in the labels. Message: every gas becomes more viscous with
   temperature faster than the hard-sphere model allows. Axes in quantity calculus (*T*/K, *η*/(µPa s)).

An optional schematic (TikZ, `fig-ch12-flx-plane`) of molecules crossing a plane from ±*λ*, for the
Derivation, only if it says something a sentence cannot; schematics get a human editor's review, and an
unclear one is cut.

Each figure with caption (finding first; "measured" or "reference values"; "computed from the kinetic
model" for estimates), alt text and long description through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label
only where it really helps), for example: the flux of labeled N<sub>2</sub> down a stated concentration gradient
(chosen) and its direction (Math skill: the sign of a flux); *D* of argon at 1 bar from Kestin's 1 atm value,
and at 10 bar and 300 K from *D* ∝ 1/*p*; the viscosity of N<sub>2</sub> at 600 K predicted from its 300 K value
with *T*<sup>1/2</sup> and with the fitted exponent, against the stored isobar value; *κ* of He from the
elementary estimate with a stated diameter set, against the measured value; the ratio *κM*/(*ηC*<sub>*V*,m</sub>)
for argon from the Kestin row; the conduction flux through a stated layer of helium against argon
(why helium is used where heat must be carried away, in words, only if sourced; otherwise drop the
application). Challenges 1–3, for example: show that the three estimates give *ρD*/*η* = 1 and
*κM*/(*ηC*<sub>*V*,m</sub>) = 1 for any diameter, and compare with the measured ratios; show that with Chapter
1's hard-sphere diameters the elementary *η* is the same fraction of the measured value for every gas,
compute that fraction, and explain why such a test cannot judge the model (Math skill: following a
constant through a substitution); the pressure at which the mean free path of N<sub>2</sub> at 298 K equals a
stated gap (chosen, for example 1 mm), and what happens to the pressure independence of *η* below it, in
words. Each with a full worked solution whose numbers come from the compute script. Vary contexts (the
laboratory, energy, the atmosphere, materials). Avoid liquids, Fick's second law and random walks (12.2),
and collision theory of reactions (11.1).
