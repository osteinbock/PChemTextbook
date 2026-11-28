# Chapter 10 notation proposals (batch for the part editor)

Chapter reader, 2026-11-13. Collected from the five writer notes (`work/ch10/10-0N/draft/writer_note.md`)
and from the merged text (`book/src/ch10_0*.tex`, practice and solution files), in the format of
`spec/notation.md` §9. "From" names the section that uses the symbol first in Chapter 10. The part
editor decides the batch; decided symbols move into `spec/notation.md` §4.

## Proposals

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| [J] | amount concentration of species J in mol L⁻¹, the species label upright inside the brackets (`[\mathrm{NO}]`, `[\mathrm{A}]`); notation.md §3 already lists [B], so this confirms the generic label and the upright formula | 10.1 (all sections) | proposed |
| *ν*<sub>J</sub> | signed stoichiometric number with J as the generic species label (3.1's *ν*<sub>B</sub>; 9.3 used J the same way), because A and B name species in Chapter 10 | 10.1 | proposed |
| [J]<sub>0</sub>, *v*<sub>0</sub> | initial concentration, initial rate (subscript 0 = initial) | 10.1 | proposed; see collision with *k*<sub>0</sub> below |
| *v*<sub>0,*i*</sub>, [A]<sub>0,*i*</sub> | initial rate and initial concentration of run *i* in the method of initial rates (second subscript numbers the run, defined where used) | 10.1 | proposed |
| *α*, *β* | partial orders in *v* = *k*[A]<sup>*α*</sup>[B]<sup>*β*</sup>; overall order *α* + *β* | 10.1 | proposed; collides with *α* expansion coefficient (Ch. 2), *β* = 1/*k*<sub>B</sub>*T* (Part V) and the names α- and β-lactose (10.3); never in the same section |
| *k*<sub>obs</sub> | rate constant an experiment observes under isolation, *k*[B]<sub>0</sub> (pseudo-first-order); 10.1's C10 item also uses it for a pseudo-second-order constant *k*[O<sub>2</sub>]<sub>0</sub> | 10.1 | proposed |
| *y*<sub>CH<sub>4</sub></sub>, *y*<sub>O<sub>2</sub></sub> | mole fraction (mixing ratio) of a component of a gas mixture; notation.md §3 has *y*<sub>B</sub> "in a vapor", so this confirms its use for any gas mixture | 10.1 | proposed |
| *N*, *N*<sub>0</sub> | number of radioactive nuclei, and at *t* = 0 (activity in words, never *A*) | 10.2 | proposed |
| a | unit symbol for the year (a⁻¹ for a rate constant), named once where used; "years" in words in prose | 10.2 | proposed (Chapter 0 meets the same choice) |
| Δ*t* | a time interval; the Euler step (never *h*) | 10.2, 10.3 | proposed |
| [J]<sub>eq</sub> | concentration at equilibrium (upright eq) | 10.3 | proposed |
| *k*<sub>f</sub>, *k*<sub>r</sub> | forward and reverse rate constants of one reversible reaction (f = forward, not final or formation; initial values written with subscript 0, never i, where *k*<sub>f</sub> appears) | 10.3, 10.4 | proposed |
| *k*<sub>1</sub>, *k*<sub>2</sub>, …, *k*<sub>−1</sub> | rate constants of numbered steps; the minus sign marks the reverse of a step; steps are numbered afresh in each mechanism | 10.3 (A → B → C), 10.5 | proposed |
| *K*<sub>c</sub> | equilibrium constant written with concentrations (used in 8.1); in Chapter 10 it carries units (mol L⁻¹, molecule cm⁻³, cm³ molecule⁻¹) | 8.1, 10.3, 10.4, 10.5 | proposed; decide whether *K*<sub>c</sub> carries units (8.1 prints 6.0 × 10⁻³ without one; flag C8) |
| *c*° | standard concentration, 1 mol L⁻¹ (already printed in 7.5, 8.1 and 8.3) | 7.5, 10.3, 10.4 | proposed (° is used for a standard state, consistent with §1) |
| *τ* | relaxation time 1/(*k*<sub>f</sub> + *k*<sub>r</sub>) | 10.3 | proposed; §9 already proposes *τ* for the reduced temperature of 2.3 (different part, never the same section) |
| *t*<sub>max</sub> | time at which an intermediate peaks | 10.3 | proposed |
| *u* | deviation [A] − [A]<sub>eq</sub> from equilibrium | 10.3 | proposed; the challenge chl-ch10-seq-water writes it *x* (flag C10); note that 8.2's Math note uses *u* = 1/*T* (different chapter) |
| *s* | decay constant in a trial exponential (*u* = *C*e<sup>−*st*</sup>, found to be *k*<sub>f</sub> + *k*<sub>r</sub>); 10.5's challenge chl-ch10-mec-ssa uses it in the same role, *s* = *k*<sub>−1</sub>[M] + *k*<sub>2</sub> | 10.3, 10.5 | proposed (*λ* avoided: mean free path, 1.2) |
| *C*, *P*, *Q* | constants of a trial solution (*C* in *u* = *C*e<sup>−*st*</sup>; *P*, *Q* in [B] = *P*e<sup>−*k*<sub>1</sub>*t*</sup> + *Q*e<sup>−*k*<sub>2</sub>*t*</sup>) | 10.3 | proposed by the writer, **not recommended**: *Q* is the reaction quotient (§3) and italic *C* stands beside species C in the same section (flag C9); suggest other letters |
| *x*, *y*; *f*, *g*; *x*<sub>*n*</sub> | generic concentrations and their rate functions in the general Euler step d*x*/d*t* = *f*(*x*, *y*, …); value after *n* steps (italic *n*, an index) | 10.3 | proposed (written in general form for 11.3); *x*<sub>B</sub> and *y*<sub>B</sub> are mole fractions in Part I, and 10.1 uses *y*<sub>CH<sub>4</sub></sub> |
| *ε* | small difference *k*<sub>2</sub> − *k*<sub>1</sub> in the limit *k*<sub>1</sub> = *k*<sub>2</sub> (challenge chl-ch10-seq-equal only) | 10.3 | proposed; collides with the Lennard-Jones *ε* (Ch. 1), not in the same section |
| *E*<sub>a,f</sub>, *E*<sub>a,r</sub> | activation energies of the forward and reverse reactions | 10.4 | proposed |
| *E*<sub>a,2</sub> | activation energy of step 2 of a mechanism (pattern *E*<sub>a,*i*</sub>) | 10.5 | proposed |
| *C*, *n*, *D* | parameters of the three-parameter form *k* = *C*(*T*/K)<sup>*n*</sup> exp(−*D*/*T*) (IUPAC's letters; also *C*(*T*/300 K)<sup>*n*</sup> exp(−*D*/*T*) in prc-ch10-arr-balance) | 10.4 (practice and challenge only; the text prints the numbers) | proposed with reservations: *D* is the diffusion coefficient of §4 (Part II, Chapter 12), *n* the amount of substance (10.1 writes *n* = *n*<sub>0</sub> − *ξ*) and the Euler index (10.3), *C* the third virial coefficient and 10.3's trial constant; none meet in one section |
| ln(*k*/unit) | a logarithm is taken of a quantity divided by its unit (ln[*k*/(cm³ molecule⁻¹ s⁻¹)] on axes); no new symbol | 10.1, 10.4 | proposed as a convention |
| *K*<sub>1</sub> | equilibrium constant of a fast pre-equilibrium (step 1), *k*<sub>1</sub>/*k*<sub>−1</sub>, written with concentrations; read aloud once as a capital K against the rate constant *k*<sub>1</sub> | 10.5 | proposed |
| M | third body, any collision partner that supplies or removes energy (upright); [M] = *p*/(*k*<sub>B</sub>*T*) in molecule units | 10.5 | proposed; collides with the molar unit M (never used in the book outside the solutions chapter) and molar mass *M* (italic); not in the same section |
| A\* | energized molecule in the Lindemann–Hinshelwood mechanism; the asterisk means "energized" only (not a standard state, not a complex conjugate) | 10.5 | proposed |
| *k*<sub>0</sub>, *k*<sub>∞</sub> | low- and high-pressure limits of a unimolecular rate constant (IUPAC's names); *k*<sub>0</sub> ∝ [M] | 10.5 | proposed; subscript 0 means "initial" everywhere else in Chapter 10 ([J]<sub>0</sub>, *v*<sub>0</sub>, *N*<sub>0</sub>); 10.5 says so once and writes initial values [A]<sub>init</sub> |
| [A]<sub>init</sub> | initial concentration where *k*<sub>0</sub> is in use | 10.5 | proposed |
| *v*<sub>1</sub>, …, *v*<sub>5</sub> | rates of the individual steps of a mechanism (pattern *v*<sub>*i*</sub>, *v*<sub>−1</sub> for a reverse step) | 10.5 (writer's own addition) | proposed; collides in form with *v*<sub>0</sub> (initial rate) and *v*<sub>0,*i*</sub> (run *i*) of 10.1, and *v*<sub>0</sub> would read as "step 0"; acceptable because the two never meet in one section, but the part editor may prefer *v*<sub>(*i*)</sub> or words |
| [I] | concentration of a generic intermediate in the steady-state condition d[I]/d*t* ≈ 0 | 10.5 | proposed |
| *k*<sub>2</sub>*K*<sub>c</sub><sup>1/2</sup>, *k*<sub>4</sub>/*k*<sub>3</sub> | composite constant and inhibition ratio of H<sub>2</sub> + Br<sub>2</sub>, written out in step constants (no *k*′) | 10.5 | proposed as a convention (no new symbol) |

## Not proposed (handled in words)

- Drug plasma concentration: no symbol; 10.2 writes "the fraction of the dose remaining" (the packet's *c*<sub>p</sub> was not used).
- Mean lifetime 1/*k*: written out; no *τ* (10.3's relaxation time). The term itself is never defined (flag C11).
- Falloff broadening factor: in words, no *F* or *F*<sub>c</sub> (*F* is the Faraday constant and the phase-rule *F*).
- Absorbance and molar absorption coefficient: in words in 10.1 (*A* is the pre-exponential factor of 10.4 and a species label).
- Number of half-lives: in words (no *n*).

## Collisions to decide in this batch

1. **Subscript 0**: initial ([J]<sub>0</sub>, *v*<sub>0</sub>, *N*<sub>0</sub>; 10.1–10.3) against the low-pressure limit *k*<sub>0</sub> (10.5). 10.5 states the switch once; confirm.
2. **Trial constants *C*, *P*, *Q* (10.3)** against species C, the reaction quotient *Q* and the third virial coefficient *C*; recommend other letters (flag C9).
3. **Three-parameter *C*, *n*, *D* (10.4)** against *D* the diffusion coefficient (same part) and *n* the amount of substance and the Euler index (same chapter).
4. ***v*<sub>*i*</sub> step rates (10.5)** against *v*<sub>0</sub> and *v*<sub>0,*i*</sub> (10.1).
5. ***α*, *β* partial orders (10.1)** against α- and β-lactose (10.3) and Part I/V uses.
6. ***K*<sub>c</sub> with or without units** (8.1 against 10.3–10.5; flag C8), and ***K*** against ***K*<sub>c</sub>** in 10.3's Key idea (flag C7).
7. ***u***: deviation (10.3) against *u* = 1/*T* in 8.2's Math note; and *u* against *x* for the same deviation inside 10.3 (flag C10).
