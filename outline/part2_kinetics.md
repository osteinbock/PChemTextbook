# Outline, Part II Kinetics (Chapters 10–12, 55 pages)

Draft 0.2, 2026-11-12, approved by the editor-in-chief (draft 0.1 of 2026-11-11 with his
changes: Section 11.3 recentered on oscillating reactions, the H<sub>2</sub> + Br<sub>2</sub>
chain moved to Section 10.5, static code in place of runnable Python; see `spec/CHANGELOG.md`).
Part II belongs to semester 1. The section titles, scope and math notes are binding; page
counts are targets (± 1 page per section). Writers start after Part I.

**How pages are counted.** As in Part I: a section is 4–6 printed pages
(`spec/style_guide.md` §13); each chapter adds about 3 pages for its opener, chapter summary and
exercises (4 pages for the 25-page chapter). Section pages plus that overhead equal the chapter
budget in the plan doc.

**Math notes** list the first use, in this chapter, of each technique the text explains
(`spec/style_guide.md` §5a). A later chapter that needs the same technique explains it again
briefly where it is first used there.

**Quantum mechanics stays out** (`spec/style_guide.md` §1). Part II comes before Part III, so
energy barriers, the Boltzmann factor and the activated complex are described in plain words and
with the Maxwell–Boltzmann distribution of Section 1.2; no energy levels, partition functions or
zero-point energies. Transition-state theory is qualitative here, with the Eyring equation stated
in its thermodynamic form only; Chapter 25 derives it.

**What Part I already provides:** collision frequency, mean free path and mean speed
(Section 1.2); *K* and Δ<sub>r</sub>*G*° (Section 8.1); the van 't Hoff equation (Section 8.2);
*S* = *k*<sub>B</sub> ln *W* (Section 4.1). Part II uses them without re-deriving them.

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 10 | Reaction rates and the steps behind them | 5 | 21 | 4 | 25 |
| 11 | Collisions, catalysts, and feedback | 3 | 15 | 3 | 18 |
| 12 | Diffusion, viscosity, and heat flow | 2 | 9 | 3 | 12 |
| | **Part II** | **10** | **45** | **10** | **55** |

---

## Chapter 10 Reaction rates and the steps behind them (25 pages)

*Why it matters (idea):* thermodynamics says diamond should turn into graphite and a sugar
cube should burn in air; neither happens in a human lifetime. How fast a reaction runs, from a
drug's elimination half-life to the lifetime of ozone-destroying radicals, is a separate
question with its own laws.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 10.1 | Measuring how fast a reaction runs | 4 | Rate of reaction *v* defined through the stoichiometric numbers, so it is the same for every species; rate laws, partial and overall orders, the rate constant and its units; orders come from experiment, not from the balanced equation; following a reaction (absorbance, pressure, conductivity); fast reactions by stopped flow and flash photolysis, in words; method of initial rates; isolation and pseudo-first-order conditions | The derivative as the slope of a tangent (instantaneous rate); units of *k* by dimensional analysis; order as the slope of a log–log plot |
| 10.2 | Concentration as a function of time | 5 | First-order reactions: exponential decay, half-life independent of the starting concentration, the semi-log plot; second-order reactions (2A → products, with a note on A + B); zero-order reactions (a saturated enzyme or catalyst surface); telling the order from linear plots; drug elimination and radioactive dating as applications | Separating variables; ∫d*x*/*x* = ln *x* and ∫d*x*/*x*<sup>2</sup> = −1/*x*; the exponential as the solution of d*x*/d*t* = −*kx*; reading a semi-log plot |
| 10.3 | Reactions that run both ways or in sequence | 4 | Reversible first-order reaction A ⇌ B: relaxation toward equilibrium with rate constant *k*<sub>f</sub> + *k*<sub>r</sub>; *K* = *k*<sub>f</sub>/*k*<sub>r</sub> and the link to Section 8.1; temperature-jump relaxation, in words; consecutive reactions A → B → C, the maximum of the intermediate and the time it is reached; the rate-determining step | A linear first-order differential equation solved with a trial exponential; integrating coupled rate equations numerically, step by step (Euler; static code and a figure, a candidate for the interactives pass) |
| 10.4 | Activation energy and the Arrhenius plot | 4 | The Arrhenius equation; *E*<sub>a</sub> and *A* from an Arrhenius plot and from two temperatures; the energy profile of a reaction in words; *E*<sub>a,forward</sub> − *E*<sub>a,reverse</sub> and the reaction enthalpy; how far "rates double every 10 K" holds; curved Arrhenius plots and negative activation energies as signs of a composite mechanism | ln of an exponential; linearizing an equation; d ln *k*/d*T* and d ln *k*/d(1/*T*) as slopes |
| 10.5 | From elementary steps to rate laws | 4 | Elementary reactions and molecularity; the rate law of an elementary step; a mechanism as a sequence of elementary steps; pre-equilibrium; the steady-state approximation and the conditions under which it holds; the H<sub>2</sub> + Br<sub>2</sub> chain reaction (initiation, propagation, termination) as a Worked example of the steady-state approximation, with chain branching and explosions in two sentences; the Lindemann–Hinshelwood mechanism and the pressure dependence of unimolecular reactions; agreement with a rate law supports a mechanism but does not prove it | Eliminating an intermediate algebraically; limiting forms of a fraction at high and low concentration |

## Chapter 11 Collisions, catalysts, and feedback (18 pages)

*Why it matters (idea):* the Haber–Bosch catalyst, the enzymes that digest food and the
chemical clocks that keep circadian time all work by changing the path a reaction takes, not
its end point.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 11.1 | Energetic collisions and the activated complex | 5 | Reactive collisions from the collision frequency of Section 1.2; collision cross-section; the fraction of collisions with enough energy, exp(−*E*<sub>a</sub>/*RT*), from the Maxwell–Boltzmann distribution; the steric factor and why collision theory overestimates *A* for complex molecules; the activated complex and the reaction coordinate (a potential-energy surface as a picture, in words); the Eyring equation stated in thermodynamic form, *k* = (*k*<sub>B</sub>*T*/*h*) exp(−Δ<sup>‡</sup>*G*/*RT*), with Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* read from data (derived in Chapter 25); reactions in solution: the solvent cage and diffusion control, in words (rate constant in Section 12.2) | The Boltzmann factor as a fraction of molecules; order-of-magnitude estimates; ln of a product |
| 11.2 | How catalysts and enzymes lower the barrier | 5 | A catalyst opens a lower-barrier path and leaves *K* unchanged (misconception: a catalyst shifts the equilibrium); homogeneous acid catalysis; heterogeneous catalysis in words: adsorption, the Langmuir isotherm in about half a page, ammonia synthesis; enzymes: the Michaelis–Menten mechanism through the steady state; *K*<sub>M</sub>, *k*<sub>cat</sub> and *k*<sub>cat</sub>/*K*<sub>M</sub> as the measure of efficiency, with its diffusion limit; linearized plots and why they distort errors; competitive inhibition and drug design | A saturating (hyperbolic) function and its two limits; fitting a nonlinear model to data (static code and a figure, a candidate for the interactives pass) |
| 11.3 | Oscillating reactions | 5 | Centered on the Belousov–Zhabotinsky (BZ) reaction, in this order: why oscillations do not violate the second law (far from equilibrium: an open system, or a batch that winds down slowly); autocatalysis and feedback; the Lotka–Volterra model in about half a page, as the first model and its flaw (neutral cycles whose amplitude is set by the initial conditions, no limit cycle); a limit-cycle model (the Brusselator, simulated with the Euler method of Section 10.3; the phase plane in words); the BZ reaction: the experiment, the FKN mechanism in outline, the Oregonator named; one paragraph that waves exist (target patterns and spirals in unstirred layers). A historical image only if a free one exists | Nonlinear rate equations solved numerically (Euler, static code and a figure); reading a plot of one concentration against another (a phase plane, in words) |

## Chapter 12 Diffusion, viscosity, and heat flow (12 pages)

*Why it matters (idea):* oxygen crosses the lungs, a neurotransmitter crosses a synapse in about
a millisecond, and a drop of dye spreads in still water over hours; each time is set by one
quantity, the diffusion coefficient.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 12.1 | Fluxes driven by gradients in gases | 4 | Flux proportional to a gradient as one pattern for three processes: diffusion (Fick's first law), viscosity and thermal conduction; kinetic-theory estimates of *D*, *η* and *κ* from the mean free path and mean speed of Section 1.2; their dependence on pressure and temperature (the viscosity of a gas does not depend on pressure); estimates compared with measured values | A gradient as a derivative in space; the sign of a flux |
| 12.2 | Diffusion in liquids and encounter-limited reactions | 5 | The diffusion equation (Fick's second law) read as "change in time equals curvature in space"; the spreading Gaussian profile; the random walk and ⟨*x*<sup>2</sup>⟩ = 2*Dt*; the Stokes–Einstein relation and the viscosity of liquids; the diffusion-controlled rate constant, *k*<sub>d</sub> = 8*RT*/3*η*, outlined; diffusion times in cells and across a synapse | The second derivative as curvature; a partial differential equation in words; the Gaussian function and its width |

---

## Title check

This section is the record for Chapter 0 and Parts II–V; the other outline files list only
their own renamings and point here.

**Checked against** (2026-11-11, contents pages found online by a subagent; titles only):
- Atkins, de Paula & Keeler, *Atkins' Physical Chemistry*, 12th ed. (2023): every Focus, Topic,
  numbered section and lettered subsection, from its published table of contents, Topic titles
  cross-checked on WebAssign's 12th-edition page; the 11th edition's contents also seen.
- Engel & Reid, *Physical Chemistry*, 4th ed.: the thermodynamics, statistical thermodynamics
  and kinetics volume at section level (Pearson eLibrary); the quantum chemistry and
  spectroscopy volume at chapter level only (Pearson catalog), with section titles from its 2nd
  edition, which has the same 17 chapters (bookseller contents listing).
- McQuarrie & Simon, *Physical Chemistry: A Molecular Approach* (1997): every chapter, numbered
  section and MathChapter (published table of contents).
- Levine, *Physical Chemistry*, 6th ed. (2009): chapters and sections from the Library of
  Congress contents record, which was made before publication (24 chapters; the printed book
  has 23).

**Method.** Every chapter and section title in the five outlines was scored against every
title in the four books (word overlap and character similarity), and every pair scoring high
was read by eye. A title was renamed when it matched a commercial title word for word, was a
light rewording of one ("Rotation in a plane" for "Rotation in two dimensions"), or joined two
of one book's titles ("Self-consistent fields and basis sets"). A shared technical term alone
(Pauli principle, Raman, Hückel) was not a reason to rename.

**Renamed in this file** (closest commercial title in brackets):

| No. | Draft title | Closest title found | New title |
| --- | --- | --- | --- |
| 10 | Rate laws and mechanisms (plan doc) | "Reaction Mechanisms and Rate Laws" (Engel & Reid 19.1) | Reaction rates and the steps behind them |
| 10.1 | How fast a reaction runs: rates and rate laws | "Rate laws and rate constants" (Atkins 17A); "Rate Laws" (Engel & Reid 18.3) | Measuring how fast a reaction runs |
| 10.2 | Integrated rate laws (the usual name, avoided while drafting) | "Integrated rate laws" (Atkins 17B) | Concentration as a function of time |
| 10.4 | Temperature and the rate constant | "Temperature Dependence of Rate Constants" (Engel & Reid; Levine) | Activation energy and the Arrhenius plot |
| 11.1 | Molecular collisions and the activation barrier | "Molecular Collisions" (Engel & Reid) | Energetic collisions and the activated complex |
| 11.2 | Catalysis and enzymes | "Enzyme Catalysis" (Levine) | How catalysts and enzymes lower the barrier |
| 12 | Transport and diffusion (plan doc) | "Mass Transport: Diffusion" (Engel & Reid 17.2); "Transport Processes" (Levine) | Diffusion, viscosity, and heat flow |
| 12.1 | Fluxes and transport in gases | "Transport properties of a perfect gas" (Atkins 16A) | Fluxes driven by gradients in gases |
| 12.2 | Diffusion in liquids and diffusion-controlled reactions | "Diffusion-controlled reactions" (Atkins 18B; Engel & Reid) | Diffusion in liquids and encounter-limited reactions |

Kept after reading: 10.3, 10.5, 11.3 (Engel & Reid 19.5 "Radical-Chain Reactions" and 19.8
"Feedback, Nonlinearity, and Oscillating Reactions" share topics, not wording), and Chapter 11.
Section 11.3 was renamed "Oscillating reactions" by the editor-in-chief at approval
(2026-11-12): a standard name for the field, kept under the title principle of Part I.

**Not checked:** the section titles of Engel & Reid's 4th-edition quantum volume (its 2nd
edition stood in), the section titles of Levine's printed 6th edition (the pre-publication
record stood in), the list of Atkins's "The chemist's toolkit" boxes, and texts beyond the four
named in `CLAUDE.md` rule 4 (for example Silbey, Alberty & Bawendi; Ball; OpenStax-style open
texts).

## Decisions for the editor-in-chief

**Decided 2026-11-12 (approval of draft 0.2):** the new chapter titles (item 1); the Eyring
equation in thermodynamic form in 11.1 (item 2); Section 11.3 recentered on oscillating
reactions, with the H<sub>2</sub> + Br<sub>2</sub> chain moved to 10.5 (item 3, changed from
the draft); photochemistry to Chapter 21, no Marcus theory or reaction dynamics in version 1
(item 4); ionic conductivity left out of version 1 (item 5); the Langmuir isotherm in half a
page in 11.2 (item 6). Item 7 stays with the part editor. The items below are the draft's
original wording.

1. **Chapter titles differ from the plan doc.** Chapter 11, "Collision theory, catalysis,
   enzymes and oscillating reactions" in the plan doc, is shortened to "Collisions, catalysts
   and feedback" (four topics are too many for a title, and "Collision theory" is Atkins Topic
   18A). Chapters 10 and 12 are renamed by the title check above. Approve the new titles, or
   keep the plan doc's.
2. **The Eyring equation in Section 11.1.** Stated in thermodynamic form, without derivation, so
   that Δ<sup>‡</sup>*H* and Δ<sup>‡</sup>*S* (already in `spec/notation.md` §4) can be read
   from data in semester 1. It contains *h*, but as a constant in *k*<sub>B</sub>*T*/*h*, not as
   quantum mechanics. The alternative is only a picture of the activated complex in Part II and
   every formula in Chapter 25.
3. **Oscillations get a full section (11.3)**, together with chain reactions and autocatalysis,
   which share the feedback idea. The alternative gives chain reactions and explosions their
   own section and folds oscillations into an In practice box. The part editor for kinetics
   should look closely at this section; it is the editor-in-chief's research field.
4. **Photochemistry** (quantum yield, photostationary states) is not in Part II; it goes to
   Chapter 21 after excited states are introduced. Electron-transfer (Marcus) theory and
   molecular reaction dynamics are left out of version 1, as the plan doc says.
5. **Ionic conductivity and mobility** (Kohlrausch, molar conductivity) are not covered:
   Chapter 9 does not include them and Chapter 12 has no room at 12 pages. Add them to
   Section 12.2 (at the cost of the diffusion-in-cells material) or leave them out.
6. **Surfaces.** The Langmuir isotherm gets about half a page in Section 11.2 as part of
   heterogeneous catalysis; solids and surfaces otherwise stay out of version 1.
7. **Symbols to propose in `spec/notation.md`** (by the part editor, not here): collision
   cross-section *σ* (collides with the Lennard-Jones *σ* of Part I; Section 1.2 may already use
   it), steric factor *P* (capital, distinct from pressure *p*), flux *J*, mean free path *λ*
   (wavelength in Part III), *k*<sub>cat</sub>, enzyme and substrate concentrations
   [E]<sub>0</sub> and [S], the diffusion-controlled rate constant *k*<sub>d</sub>.
