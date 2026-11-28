# Chapter 11 notation proposals, one batch for the part editor

Chapter reader, 2026-11-14. Collected from the merged text (`book/src/ch11_0*.tex` with practice and
solutions) and from the three writer notes (`work/ch11/11-0N/draft/writer_note.md`). Format of
`spec/notation.md` §9. "In text" means the merged chapter uses it; "note only" means a writer
proposed it but the merged text does not use it (withdraw unless a later section needs it). The
outline's Decision 7 (`outline/part2_kinetics.md`) already names *σ*, *P*, *k*<sub>cat</sub>,
[E]<sub>0</sub>, [S], *k*<sub>d</sub>, *J* and *λ* as symbols to propose; the Part II entries of
`spec/notation.md` §4 (*v*, *k*, *E*<sub>a</sub>, *A*, Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*,
Δ<sup>‡</sup>*S*, *K*<sub>M</sub>) are used as listed and are not repeated here.

## Section 11.1 Energetic collisions and the activated complex

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *d*<sub>A</sub>, *d*<sub>B</sub>, *d*<sub>AB</sub> | collision diameter of one species and of a pair, *d*<sub>AB</sub> = (*d*<sub>A</sub> + *d*<sub>B</sub>)/2; upright species subscripts (or formulas, *d*<sub>F</sub>) | 11.1 | proposed, in text |
| *σ* | collision cross-section, *σ* = π*d*<sup>2</sup> (1.2) and π*d*<sub>AB</sub><sup>2</sup> for a pair | 1.2, 11.1 | proposed, in text; collides with the Lennard-Jones size parameter *σ* of §3 (11.1 never writes the LJ *σ*: it calls the registry's LJ values "collision diameters" *d*). Add a row to §8 |
| *z* | collision frequency of one molecule | 1.2, 11.1 | proposed, in text |
| *v*<sub>rel</sub>, *v*<sub>mean</sub> | mean relative speed of a pair, (8*k*<sub>B</sub>*T*/π*μ*)<sup>1/2</sup>; mean speed (1.2) | 1.2, 11.1 | proposed, in text; 11.1 writes no rate *v* (§8 rule kept) |
| *μ* | reduced mass of a pair, *m*<sub>A</sub>*m*<sub>B</sub>/(*m*<sub>A</sub> + *m*<sub>B</sub>); *N*<sub>A</sub>*μ* for the reduced mass per mole | 11.1 | proposed, in text; §5 lists it under Part III only; §8 already says "reduced mass plain *μ*". Move to "everywhere" |
| *m*<sub>A</sub>, *m*<sub>B</sub> | molecular masses of the two partners | 11.1 | proposed, in text |
| *N*<sub>X</sub>/*V* | number density of species X (*N*<sub>F</sub>/*V*, *N*<sub>CH<sub>4</sub></sub>/*V*), species label upright, so that *N*<sub>A</sub> stays the Avogadro constant | 11.1 | proposed, in text |
| *E*<sub>min</sub> | least molar energy of approach along the line of centers for reaction (threshold energy) | 11.1 | proposed, in text; chosen over *E*<sub>0</sub> and *ε*<sub>0</sub> |
| *P* | steric factor, *P* = *A*/*A*<sub>coll</sub> (capital italic; product P is upright in 11.2 and 11.3) | 11.1 | proposed, in text |
| *A*<sub>coll</sub> | pre-exponential factor predicted by collision theory, *σv*<sub>rel</sub> | 11.1 | proposed, in text |
| *E* | molar relative energy of a colliding pair, dummy variable inside Derivation 11.1 only | 11.1 | proposed, in text (box only); bare *E* elsewhere is Chapter 9's cell potential |
| *b*, *b*<sub>max</sub> | impact parameter and its largest reactive value, inside Derivation 11.1 only | 11.1 | proposed, in text (box only); collides with the Langmuir *b* of 11.2 (next section) and the van der Waals *b* of Chapter 1; never in the same section, but add to §8 |
| *u* | substitution variable in Derivation 11.1 | 11.1 | in text (box only); no registry entry needed |
| *k*<sub>298</sub>, *k*<sub>310</sub>, *T*<sub>298</sub>, *T*<sub>310</sub> | rate constant and temperature labeled by the temperature in kelvins | 11.1 solutions (chl-ch11-cls-body) | in text, ad hoc; the part editor may prefer *k*(298 K) |

## Section 11.2 How catalysts and enzymes lower the barrier

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| [E], [S], [ES], [P], [I], [EI] | concentrations of enzyme, substrate, complex, product, inhibitor and enzyme–inhibitor complex, labels upright | 11.2 | proposed, in text |
| [E]<sub>0</sub>, [S]<sub>0</sub> | total enzyme concentration (constant during a run); initial substrate concentration | 11.2 | proposed, in text |
| *k*<sub>1</sub>, *k*<sub>−1</sub>, *k*<sub>cat</sub> | rate constants of E + S ⇌ ES and ES → E + P; *k*<sub>cat</sub> the turnover number | 11.2 | proposed, in text; *k*<sub>−1</sub> as in 10.5 |
| *k*<sub>cat</sub>/*K*<sub>M</sub> | specificity constant (catalytic efficiency) | 11.2 | proposed, in text |
| *K*<sub>i</sub> | inhibition constant, the dissociation constant of EI (a concentration, upright i) | 11.2 | proposed, in text |
| *K*<sub>M,app</sub> | apparent Michaelis constant with a competitive inhibitor | 11.2 | proposed, in text |
| *k*<sub>obs</sub> | observed pseudo-first-order rate constant (10.1's form) | 10.1, 11.2 | proposed, in text; not yet in §4 |
| *k*<sub>H<sup>+</sup></sub> | second-order rate constant of acid catalysis, *v* = *k*<sub>H<sup>+</sup></sub>[H<sup>+</sup>][sucrose] | 11.2 | proposed, in text (the packet suggested *k*<sub>H</sub>; the text writes `k_\mathrm{H^+}`) |
| *k*<sub>non</sub> | rate constant of the uncatalyzed reaction (11.1 writes it as *k* for sucrose; 11.2 says once that it is the same constant) | 11.2 | proposed, in text |
| Δ<sup>‡</sup>*G*<sub>non</sub>, Δ<sup>‡</sup>*G*<sub>cat</sub> | Gibbs energies of activation of the uncatalyzed and catalyzed paths | 11.2 | proposed, in text |
| *k*<sub>f</sub>, *k*<sub>r</sub> | forward and reverse rate constants of one step (10.3's form) | 10.3, 11.2, 11.3 | in text; add to §4 if Chapter 10's batch has not |
| *θ* | fractional coverage of a surface | 11.2 | proposed, in text; collides with the Celsius temperature *θ* (§1, provisional; used in 1.1). 11.2 writes Celsius temperatures only as numbers with °C. Add to §8: "*θ* is coverage in 11.2; Celsius *θ* never in a section that has coverage" |
| *b* | Langmuir constant, bar<sup>−1</sup> | 11.2 | proposed, in text; collides with the van der Waals *b* (Chapter 1, the text says so at first use) and with 11.1's impact parameter *b* (box only) |
| *k*<sub>ads</sub>, *k*<sub>des</sub> | rate constants of adsorption and desorption in the Langmuir derivation (not *k*<sub>d</sub>, which 12.2 uses for the diffusion-controlled rate constant) | 11.2 | proposed, in text and solutions |
| *v*<sub>A</sub>, *v*<sub>B</sub>, [EA], [EB], *K*<sub>M,A</sub>, *k*<sub>cat,A</sub>, (*k*<sub>cat</sub>/*K*<sub>M</sub>)<sub>A</sub> | rates and constants of two substrates A and B competing for one enzyme | 11.2 | proposed, in text |
| *b*<sub>0</sub>, Δ<sub>ads</sub>*U* | prefactor of *b* and molar internal energy of adsorption (negative), *b* = *b*<sub>0</sub> exp(−Δ<sub>ads</sub>*U*/*RT*) | 11.2 writer note | note only: the merged text quotes *b* at two temperatures without either symbol. Withdraw |
| *θ*<sub>A</sub>, *b*<sub>A</sub>, *p*<sub>A</sub> | coverage, constant and partial pressure of gas A in competitive adsorption | 11.2 writer note | note only: not in the merged text. Withdraw |
| *n*<sub>sat</sub> | amount adsorbed at saturation per kilogram | 11.2 packet | not used (the text writes the value in words). Withdraw |

## Section 11.3 Oscillating reactions

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| [X], [Y], [A], [B] | concentrations of model species (Lotka–Volterra, Brusselator), in scaled units without a unit; A, B reservoirs, X, Y intermediates; P, D, E products, all upright | 11.3 | proposed, in text. Upright E and P here and in 11.2 against italic *E*<sub>a</sub>, *P* (11.1): typography carries the distinction; add to §8 |
| *k*<sub>1</sub> … *k*<sub>4</sub> | rate constants "of the steps of this model", defined separately for each model | 11.3 | proposed, in text; the same symbols mean other steps in 10.5 and 11.2 (each defined where used) |
| *k*<sub>R1</sub> … *k*<sub>R6</sub> (used: *k*<sub>R2</sub>, *k*<sub>R5</sub>) | forward rate constants of the FKN steps, with the registry's step names R1–R6, R5a | 11.3 | proposed, in text |
| [Br<sup>−</sup>]<sub>crit</sub> | critical bromide concentration, *k*<sub>R5</sub>[BrO<sub>3</sub><sup>−</sup>]/*k*<sub>R2</sub> | 11.3 | proposed, in text |
| Δ*t*, [X]<sub>*n*</sub>, *t*<sub>*n*</sub> | Euler step, value after *n* steps, time after *n* steps (10.3's forms; never *h* for the step) | 10.3, 11.3 | in text; add to §4 with 10.3 |
| BrO<sub>2</sub><sup>•</sup> | the bromine dioxide radical (`\mathrm{BrO_2^{\bullet}}`), one form throughout | 11.3 | proposed, in text |
| Ce(III), Ce(IV) | oxidation states of the cerium catalyst, upright | 11.3 | in text |
| *v*<sub>f</sub>, *v*<sub>r</sub> | forward and reverse rates of one elementary step (misconception box) | 11.3 | proposed, in text |
| *t*<sub>c</sub> | duration of one Lotka–Volterra cycle (Challenge on time averages only) | 11.3 | proposed, in practice and solutions only |
| (none) | the period of an oscillation and the conserved Lotka–Volterra quantity are written in words, no symbol (*T* temperature, *τ* relaxation time, *P* steric factor, *V* volume) | 11.3 | decision to record, no symbol |

## Collisions to add to `spec/notation.md` §8

| Symbol | Meanings in Chapter 11 and nearby | Rule as practiced |
| --- | --- | --- |
| *σ* | collision cross-section (1.2, 11.1); Lennard-Jones size parameter (§3) | 11.1 calls LJ values collision diameters *d*; *σ* means π*d*<sup>2</sup> only |
| *θ* | fractional coverage (11.2); Celsius temperature (§1, provisional; 1.1) | never in one section; 11.2 writes °C as numbers |
| *b* | van der Waals constant (Ch. 1); impact parameter (11.1, box only); Langmuir constant (11.2) | never in one section; 11.2 says "not the van der Waals *b*" |
| *P*, P | steric factor (11.1, italic); product (11.2, 11.3, upright) | typography |
| *E*, E | dummy energy (11.1 box); enzyme (11.2) and product (11.3), upright; cell potential (Ch. 9) | typography; no bare italic *E* outside the 11.1 box |
| *A*, A | pre-exponential factor (italic); species A (upright subscripts in 11.1, reservoir species in 11.3) | typography |
| *k*<sub>1</sub>, *k*<sub>2</sub>, … | steps of 10.5's mechanisms, 11.2's Michaelis–Menten steps, 11.3's model steps | defined with the steps in each section |
