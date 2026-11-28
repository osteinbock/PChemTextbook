# Notation proposals, Chapter 15 (one batch for the part editor)

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch15_0{1,2,3}*.tex`) and the
three writer notes (`work/ch15/15-0N/draft/writer_note.md`), in the format of `spec/notation.md` §9.
"From" names the section that prints the symbol first. Symbols already in `spec/notation.md` are not
repeated (h, ħ, c, e, k_B, N_A, m_e, ψ, Ĥ, E, n, p, λ, ν, μ, ν̃, v, T, R, E_a). Decided symbols move
into §5 (Part III) of `spec/notation.md`.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *L* | length of a one-dimensional box (Chapter 15 only; Chapter 16 uses *L* for angular momentum, never in the same section) | 15.1 | proposed |
| *L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub> | side lengths of a rectangular box (16.2 writes *L*<sub>*x*</sub> for a component of angular momentum; different chapters) | 15.2 | proposed |
| *V*(*x*) | potential energy as a function of position (the form of 14.1, `eq-ch14-sch-tise`); no volume appears in Chapter 15 | 14.1 (term), 15.1 | proposed |
| *V*<sub>0</sub> | height of a rectangular barrier | 15.2 | proposed |
| *E*<sub>*n*</sub>, *ψ*<sub>*n*</sub>(*x*) | energy and wavefunction of the box state with quantum number *n* | 15.1 | proposed |
| *E*<sub>*n*<sub>*x*</sub>,*n*<sub>*y*</sub></sub>, *ψ*<sub>*n*<sub>*x*</sub>,*n*<sub>*y*</sub></sub> | energy and wavefunction of a two-dimensional box state | 15.2 | proposed |
| *n*<sub>*x*</sub>, *n*<sub>*y*</sub>, *n*<sub>*z*</sub> | quantum numbers of a box along *x*, *y*, *z* | 15.2 | proposed |
| *E*<sub>*x*</sub>, *E*<sub>*y*</sub> | separation constants, the energies of the motion along *x* and *y* (inside 15.2 only) | 15.2 | proposed (local) |
| *k* | angular wavenumber inside the box (13.1's *k*; no rate constant in 15.1) | 13.1, 15.1 | proposed (collision rule: never with a rate constant in one section) |
| *A*, *B* | constants of the general solution *A* sin *kx* + *B* cos *kx* (inside 15.1 only) | 15.1 | proposed (local) |
| Δ*E* | transition energy (HOMO to LUMO) | 15.1 | proposed |
| *N* | number of π electrons in the free-electron model ("where *N* counts electrons here"); 20.2 uses *N* for the number of carbons of a chain, which is the same number for a neutral polyene | 15.1 | proposed |
| *d* | 15.1: length of one bond of the conjugated chain (*L* = *Nd*); 15.2: width of a barrier and the STM gap | 15.1, 15.2 | **conflict, decide**: the 15.1 packet asked for `d_\mathrm{CC}`; *d* is also the molecular diameter of 1.2 and *d*<sub>AB</sub> of 11.1. Recommendation: *d*<sub>CC</sub> in 15.1, *d* for the barrier width (flag C12) |
| Δ*d* | distance the STM tip moves | 15.2 | proposed (local) |
| *λ*<sub>calc</sub>, *λ*<sub>max</sub> | computed and measured absorption wavelengths (Table 15.1 headings) | 15.1 | proposed |
| HOMO, LUMO | highest occupied and lowest unoccupied molecular orbital (abbreviations, termed in 15.1; termed again in 19.3 and 20.2, flag C29) | 15.1 | proposed |
| *κ* | decay constant inside a barrier, in nm⁻¹ (thermal conductivity in Part II, transmission coefficient in Chapter 27: different parts) | 15.2 | proposed; add to §8 collisions |
| *κ*<sub>H</sub>, *κ*<sub>D</sub> | decay constants for a hydrogen and a deuterium atom | 15.2 | proposed |
| *m*<sub>H</sub>, *m*<sub>D</sub> | masses of the hydrogen and deuterium atoms (nuclides ¹H, ²H) | 15.2 | proposed |
| *m*<sub>p</sub> | proton mass (in the registry; printed in 14.4 and 15.1 as a ratio) | 14.4 | proposed for §2 constants |
| *m*<sub>u</sub> | atomic mass constant, one twelfth of the mass of a ¹²C atom (unit u) | 15.3 | proposed for §2 constants |
| *m*<sub>eff</sub> | effective mass of an electron in a crystal or surface state (never *m*\*, the asterisk is the complex conjugate) | 15.2 | proposed |
| *E*<sub>F</sub> | Fermi energy | 15.2 | proposed |
| *λ*<sub>F</sub> | Fermi wavelength (wavelength of the surface electrons at *E*<sub>F</sub>) | 15.2 | proposed |
| *r*<sub>0</sub> | radius of a quantum corral (not *R*, the gas constant of the Arrhenius equation in the same section) | 15.2 | proposed |
| *k*<sub>cat,H</sub>/*k*<sub>cat,D</sub> | kinetic isotope effect on the turnover number (11.2's *k*<sub>cat</sub> with an upright isotope label) | 15.2 | proposed |
| *k*<sub>f</sub> | force constant of a spring or bond, in N m⁻¹ (never bare *k*) | 15.3 | proposed (outline decision 9) |
| *ω* | angular frequency of an oscillator, rad s⁻¹ (13.1's quantity; Chapter 16 uses it for angular velocity, same unit) | 13.1, 15.3 | proposed |
| *F* | restoring force in Hooke's law (Faraday constant in Chapter 9, a different part) | 15.3 | proposed (local) |
| *x* | displacement from equilibrium, *x* = *r* − *r*<sub>e</sub> (mole fraction always carries a label) | 15.3 | proposed |
| *r*, *r*<sub>e</sub> | bond length and its equilibrium value | 15.3 (also 16.3) | **conflict, decide**: 19.1 writes *R* and *R*<sub>e</sub> for the same quantities (flag C11). Recommendation: *r*, *r*<sub>e</sub> throughout Part III (Part IV's usage), *R* reserved for the gas constant |
| *x*<sub>tp</sub> | classical turning point (amplitude of a classical oscillation of energy *E*) | 15.3 | proposed |
| *y* | scaled displacement *x*(*μω*/*ħ*)<sup>1/2</sup> (vapor mole fraction *y*<sub>B</sub> always carries a label) | 15.3 | proposed |
| *E*<sub>*v*</sub>, *ψ*<sub>*v*</sub> | energy and wavefunction of oscillator level *v* | 15.3 | proposed |
| *E*<sub>0</sub> | zero-point energy of an oscillator (also used so in 19.1, `eq-ch19-pai-de`) | 15.3 | proposed |
| *v* | vibrational quantum number, used first in Part III (§6 lists it for Part IV); no speed symbol in 15.3 | 15.3 | proposed: extend §5 |
| *m*<sub>1</sub>, *m*<sub>2</sub>, *x*<sub>1</sub>, *x*<sub>2</sub> | masses and positions of the two atoms in the reduced-mass derivation (11.1 wrote *m*<sub>A</sub>, *m*<sub>B</sub>) | 15.3 | proposed (local); consider *m*<sub>A</sub>, *m*<sub>B</sub> to match 11.1 |
| *a* | width constant of the trial function e<sup>−*ax*²</sup>, inside Derivation 15.1 only (van der Waals *a* is Part I) | 15.3 | proposed (local) |
| ⟨*x*⟩, ⟨*x*²⟩, ⟨*V*⟩ | expectation values (14.3's notation) | 14.3, 15.3 | no decision needed |

Named in words only, with no symbol (as the outline and packets ask): Bessel functions (15.2), Hermite
polynomials (15.3), the transmitted fraction (15.2), degeneracy ("twofold degenerate"; *g* stays Part V's).
Not printed, as required: *ω*<sub>e</sub>, *θ*<sub>vib</sub>/*Θ*<sub>V</sub>, *m*\*, *k* for the force constant.

## Collisions to add to `spec/notation.md` §8

- ***d***: molecular diameter (1.2), bond length of the box model (15.1), barrier width (15.2). Rule
  proposed: bond length always *d*<sub>CC</sub> (or another label), barrier width plain *d*.
- ***r*** **against** ***R***: bond length *r*, *r*<sub>e</sub> (15.3, 16.3) against *R*, *R*<sub>e</sub> (19.1);
  *R* is also the gas constant (15.2 prints the Arrhenius equation). Rule proposed: *r* for distances in
  Part III, *R* only for the gas constant.
- ***κ***: thermal conductivity (Part II), decay constant (15.2), transmission coefficient (Chapter 27).
- ***L***, ***L***<sub>*x*</sub>: box length and sides (Chapter 15) against angular momentum and its component
  (Chapter 16). Already handled by the "never in one section" rule; list it.
- ***a***: van der Waals constant (Part I), Gaussian width constant (Derivation 15.1), semi-major axis of an
  ellipse (the arrow label "a" inside the photograph of Figure 15.5, part of the third-party image).
