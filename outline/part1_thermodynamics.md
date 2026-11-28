# Outline, Part I Thermodynamics (Chapters 1–9, 185 pages)

Draft 0.2, 2026-11-11. Order and section titles accepted by the editor-in-chief; the seven
content choices at the end use the defaults until he or the Part I editor changes them. Writers draft
from this file: the section titles, scope and math notes are binding once approved; page counts
are targets (± 1 page per section).

**Titles and commercial texts** (OS, 2026-11-12). Titles are checked against the chapter,
section and subsection headings of Atkins, Engel & Reid, McQuarrie & Simon and Levine
(`work/title_check_ch03-09.md`). Titles whose wording is borrowed are renamed. Titles made of
standard names (laws, quantities, equations, field names, such as "Thermochemistry",
"Standard enthalpies of formation", "Colligative properties") are kept even when a commercial
heading matches them.

**How pages are counted.** A section is 4–6 printed pages (`spec/style_guide.md` §13). Each
chapter also needs about 3 pages for its opener, chapter summary and exercises (4 pages for
the 25-page chapters, which have more sections and more exercises). Section pages plus that
overhead equal the chapter budget in the plan doc.

**Math notes** list the first use, in this chapter, of each technique the text explains
(`spec/style_guide.md` §5a). A later chapter that needs the same technique explains it again
briefly where it is first used there.

| Ch. | Title | Sections | Section pages | Overhead | Total |
| --- | --- | --- | --- | --- | --- |
| 1 | Gases | 4 | 17 | 3 | 20 |
| 2 | The first law | 5 | 21 | 4 | 25 |
| 3 | Thermochemistry | 3 | 12 | 3 | 15 |
| 4 | Entropy and the arrow of change | 4 | 21 | 4 | 25 |
| 5 | Gibbs energy and the fundamental relations | 4 | 17 | 3 | 20 |
| 6 | Phase equilibria of pure substances | 4 | 17 | 3 | 20 |
| 7 | Mixtures and solutions | 5 | 21 | 4 | 25 |
| 8 | Chemical equilibrium | 4 | 17 | 3 | 20 |
| 9 | Electrochemistry | 3 | 12 | 3 | 15 |
| | **Part I** | **36** | **155** | **30** | **185** |

---

## Chapter 1 Gases (20 pages)

*Why it matters (idea):* gas cylinders, reactors and the atmosphere run at conditions where we
need to know when the ideal gas law holds and when it fails by a factor of two.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 1.1 | The ideal gas | 4 | Pressure and temperature as measured quantities; the gas laws combined into *pV* = *nRT*; mixtures, partial pressures and mole fractions (Dalton's law) | Rearranging an equation for one variable; proportionality |
| 1.2 | Molecular speeds and collisions | 5 | Pressure from molecular collisions; mean speed and its dependence on *T* and *M*; the Maxwell–Boltzmann distribution of speeds; collision frequency and mean free path (needed again in Chapters 11 and 12) | Probability distributions; the exponential function; reading an integral as an area |
| 1.3 | Real gases and the compression factor | 4 | *Z* as the signature of intermolecular forces; the virial expansion; the Boyle temperature | Series expansions (geometric series) |
| 1.4 | The van der Waals equation and the critical point | 4 | The two corrections; van der Waals isotherms and the critical point; critical constants; reduced variables and corresponding states | Solving a cubic numerically; maxima and inflection points from derivatives |

## Chapter 2 The first law (25 pages)

*Why it matters:* every engine, battery and metabolism is bookkeeping of energy; the first law
is that bookkeeping.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 2.1 | Systems, work, and heat | 4 | System and surroundings; work and heat as energy in transit (not content); sign convention (work done on the system); internal energy; Δ*U* = *q* + *w* | State functions versus path-dependent quantities |
| 2.2 | Expansion work and reversibility | 5 | Work against constant pressure; reversible change; isothermal reversible expansion of an ideal gas, *w* = −*nRT* ln(*V*<sub>f</sub>/*V*<sub>i</sub>); why the reversible path gives the most work | ∫d*x*/*x* = ln *x*; rules for logarithms; integral as area under *p*(*V*) |
| 2.3 | Heat capacity and enthalpy | 4 | Δ*U* = *q*<sub>*V*</sub>; enthalpy and Δ*H* = *q*<sub>*p*</sub>; *C*<sub>*V*</sub>, *C*<sub>*p*</sub> and *C*<sub>*p*</sub> − *C*<sub>*V*</sub> = *nR*; temperature-dependent heat capacities | Derivative as a slope; integrating a polynomial |
| 2.4 | Adiabatic processes | 4 | Reversible adiabatic expansion of an ideal gas; *pV*<sup>*γ*</sup> = constant; temperature change; adiabats versus isotherms (diesel engine, clouds) | Separating variables; integrating d*T*/*T* |
| 2.5 | How internal energy and enthalpy depend on conditions | 4 | Total differentials of *U* and *H*; internal pressure; expansion coefficient and isothermal compressibility; the Joule–Thomson effect and gas liquefaction | Partial derivatives; exact differentials; chain, inverse and cyclic rules |

## Chapter 3 Thermochemistry (15 pages)

*Why it matters:* the energy content of fuels and foods, and the heat a reactor must remove,
come from a short table of formation enthalpies.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 3.1 | Transition and reaction enthalpies | 4 | Standard states; enthalpies of transition; reaction enthalpy; Hess's law; Δ<sub>r</sub>*H* versus Δ<sub>r</sub>*U* | Stoichiometric sums with signed coefficients |
| 3.2 | Standard enthalpies of formation | 4 | Δ<sub>r</sub>*H*° from Δ<sub>f</sub>*H*°; mean bond enthalpies as estimates and their limits (misconception: breaking bonds releases energy) | — |
| 3.3 | Calorimetry and Kirchhoff's law | 4 | Bomb and constant-pressure calorimetry; differential scanning calorimetry (protein unfolding); Kirchhoff's law | Integrating Δ*C*<sub>*p*</sub>(*T*) |

## Chapter 4 Entropy and the arrow of change (25 pages)

*Why it matters:* the first law allows a cold cup of coffee to heat itself up; the second law
explains why it never does, and sets the limit on every engine and power plant.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 4.1 | Spontaneous change and molecular arrangements | 5 | Direction of change; entropy as the number of accessible microstates, *S* = *k*<sub>B</sub> ln *W* (brief; developed in Chapter 23); not "disorder"; entropy of the surroundings; Δ*S*<sub>tot</sub> ≥ 0 | Logarithm of a product; counting arrangements |
| 4.2 | Entropy changes in physical processes | 5 | d*S* = d*q*<sub>rev</sub>/*T*; expansion, heating and phase transitions; Trouton's rule and its exceptions | ∫d*T*/*T* = ln(*T*<sub>f</sub>/*T*<sub>i</sub>) |
| 4.3 | Heat engines and the Carnot cycle | 5 | Carnot cycle; maximum efficiency 1 − *T*<sub>c</sub>/*T*<sub>h</sub>; refrigerators and heat pumps; Clausius inequality; statements of the second law | Cyclic integrals: a state function returns to its start |
| 4.4 | Entropy at absolute zero and above | 6 | Third law; entropies from heat-capacity data (Debye *T*<sup>3</sup> law); residual entropy (CO, ice); standard reaction entropies | Numerical integration of *C*<sub>*p*</sub>/*T* from data |

## Chapter 5 Gibbs energy and the fundamental relations (20 pages)

*Why it matters:* one function, *G*, tells whether a reaction can run at constant temperature
and pressure and how much useful work it can deliver, from a fuel cell to a muscle.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 5.1 | Helmholtz and Gibbs energies | 5 | Criteria for spontaneity at constant *T*, *V* and at constant *T*, *p*; maximum work and maximum non-expansion work; Δ*G* = Δ*H* − *T*Δ*S*; standard Gibbs energies of formation | Legendre transform in words (changing the natural variables) |
| 5.2 | The fundamental equations and Maxwell relations | 4 | d*U*, d*H*, d*A*, d*G* in their natural variables; Maxwell relations; the thermodynamic equation of state; internal pressure of a van der Waals gas | Equality of mixed second derivatives |
| 5.3 | How Gibbs energy depends on temperature and pressure | 4 | (∂*G*/∂*T*)<sub>*p*</sub> = −*S*, (∂*G*/∂*p*)<sub>*T*</sub> = *V*; Gibbs–Helmholtz equation; *G* of an ideal gas, *G*° + *RT* ln(*p*/*p*°); liquids and solids | Derivative of a quotient |
| 5.4 | Chemical potential and fugacity | 4 | Chemical potential of a pure substance; fugacity and fugacity coefficient of a real gas, linked to the virial coefficients of Section 1.3 | Integrating *Z* − 1 over ln *p* |

## Chapter 6 Phase equilibria of pure substances (20 pages)

*Why it matters:* pressure cookers, freeze-drying, supercritical CO<sub>2</sub> extraction and
the melting of glaciers are all read off one diagram.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 6.1 | Phases and phase diagrams | 5 | Phase and phase transition; phase diagrams of water, CO<sub>2</sub> and carbon; triple and critical points; supercritical fluids | Reading a log-scaled axis |
| 6.2 | When two phases coexist | 4 | Equal chemical potentials; how *μ* changes with *T* (slope −*S*<sub>m</sub>) and *p* (slope *V*<sub>m</sub>); why solids melt and liquids boil | Comparing slopes of lines |
| 6.3 | Phase boundaries | 4 | Clapeyron equation; Clausius–Clapeyron equation for vapor pressure; boiling point at altitude; the misconception that pressure melting explains ice skating | Separating variables; integrating d*p*/*p* |
| 6.4 | Drops, bubbles, and capillary rise | 4 | Surface tension; Laplace pressure inside drops and bubbles; capillary rise; the Kelvin equation and why nucleation needs supersaturation | Geometry of a sphere (area, volume, their derivatives) |

## Chapter 7 Mixtures and solutions (25 pages)

*Why it matters:* almost all chemistry happens in mixtures, from blood plasma to a
distillation column; their thermodynamics rests on one idea, the chemical potential of each
component.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 7.1 | Partial molar quantities | 4 | Partial molar volume; chemical potential in a mixture; Gibbs–Duhem equation | Partial derivatives at constant composition |
| 7.2 | Ideal mixtures and ideal solutions | 5 | Gibbs energy and entropy of mixing; Raoult's law; ideal-dilute solutions and Henry's law | *x* ln *x* and why it is negative for 0 < *x* < 1 |
| 7.3 | Colligative properties | 4 | Boiling-point elevation; freezing-point depression; osmotic pressure (van 't Hoff); reverse osmosis and dialysis | Approximations for small *x*: ln(1 − *x*) ≈ −*x* |
| 7.4 | Phase diagrams of binary mixtures | 4 | Vapor-pressure and temperature–composition diagrams; lever rule; distillation and azeotropes; partially miscible liquids; simple eutectics; phase rule *F* = *C* − *P* + 2 | Lever rule as a mass balance |
| 7.5 | Real solutions and activities | 4 | Activity and activity coefficient for solvent and solute; ionic solutions; mean activity coefficient; Debye–Hückel limiting law | Square roots and log of a power |

## Chapter 8 Chemical equilibrium (20 pages)

*Why it matters:* the yield of ammonia that feeds half the world, the pH of blood and the energy
budget of a cell are all set by equilibrium constants computed from tables.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 8.1 | Reaction Gibbs energy and the equilibrium constant | 5 | *G* as a function of the extent of reaction; Δ<sub>r</sub>*G* = Δ<sub>r</sub>*G*° + *RT* ln *Q*; *K* = exp(−Δ<sub>r</sub>*G*°/*RT*); *K* in terms of activities (dimensionless) | Exponential and logarithm as inverse functions |
| 8.2 | Shifting an equilibrium | 4 | Pressure and composition, reasoned through *Q* and *K* (Le Chatelier only as a summary; a catalyst does not shift *K*); temperature and the van 't Hoff equation | d ln *K*/d(1/*T*) as a slope |
| 8.3 | Equilibria in solution and in biochemistry | 4 | Acids and bases from Δ<sub>r</sub>*G*°; solubility products with activity coefficients; coupled reactions; the biochemical standard state (ATP hydrolysis) | Base-10 and natural logarithms |
| 8.4 | Calculating equilibrium compositions | 4 | Extent-of-reaction tables; solving numerically (a runnable Python example in the web edition); simultaneous equilibria; ammonia synthesis | Solving a polynomial numerically |

## Chapter 9 Electrochemistry (15 pages)

*Why it matters:* batteries, fuel cells, corrosion and every nerve impulse turn Gibbs energy
into electrical work, or the reverse.

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 9.1 | Electrochemical cells | 4 | Half-reactions and cell notation; galvanic and electrolytic cells; electrode types; Δ<sub>r</sub>*G* = −*zFE* | — |
| 9.2 | Standard potentials and the Nernst equation | 4 | Standard potentials and the electrochemical series; Nernst equation; *K* from *E*°; pH and ion-selective electrodes; Δ<sub>r</sub>*S* and Δ<sub>r</sub>*H* from the temperature coefficient of *E* | ln versus log<sub>10</sub>: the factor 2.303 |
| 9.3 | Electrochemistry at work | 4 | Batteries (lead–acid, lithium-ion); fuel cells; corrosion; concentration cells and membrane potentials in nerve cells | — |

---

## Title check

Before approval, every chapter and section title is compared with the contents pages of the
major commercial texts (Atkins, Engel & Reid, McQuarrie & Simon, Levine). Near-identical
titles are renamed even when the phrase is generic. Done for Part I on 2026-11-11 (by hand,
against Atkins Focus 1 only): "The kinetic model of gases" became "Molecular speeds and
collisions". A full check against all four texts is still to be done.

## Decisions for the editor-in-chief

1. **Statistical entropy early.** Section 4.1 introduces *S* = *k*<sub>B</sub> ln *W* briefly,
   so entropy is never "disorder", and Chapter 23 develops it. The alternative is a purely
   thermodynamic entropy until Part V.
2. **Kinetic theory in Chapter 1.** Section 1.2 covers speeds, collision frequency and mean free
   path once, for use in Chapters 11 and 12. The alternative is to move it to Chapter 12.
3. **Joule–Thomson in Chapter 2.** Section 2.5 treats it with partial derivatives before the
   Maxwell relations exist; Section 5.2 then completes the argument. The alternative is to
   move it to Chapter 5.
4. **Surfaces (Section 6.4).** Often skipped in courses. Keep it, or replace it with a
   classification of phase transitions, or drop it and give the 4 pages to mixtures.
5. **Debye–Hückel in Chapter 7**, as part of activities, so Chapters 8 and 9 can use activity
   coefficients. The alternative is to put it in Chapter 9.
6. **Biochemical standard state (Section 8.3).** Included for students headed toward biochemistry
   and medicine; it costs about one page.
7. **Section 7.4 is tight** at 4 pages for all binary phase diagrams. The 1 page could come from
   Section 6.4 if surfaces are cut.
