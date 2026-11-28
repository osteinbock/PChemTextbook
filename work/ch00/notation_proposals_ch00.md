# Notation proposals, Chapter 0 (one batch for the part editor)

Chapter reader, 2026-11-13. Collected from the merged text (`book/src/ch00_0N*.tex`) and the three
writer notes (`work/ch00/00-0N/draft/writer_note.md`). Format of `spec/notation.md` §9; decided symbols
move into §1–7, collisions into §8. "Record" means the symbol is already in use in Chapters 1–10 but
missing from `notation.md`.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| Δ*ν*<sub>Cs</sub> | cesium-133 hyperfine transition frequency, the defining constant of the second (SI Brochure symbol); only in Table 0.2 and the sentence listing the seven constants | 0.1 | proposed |
| *K*<sub>cd</sub> | luminous efficacy of 540 THz radiation, the defining constant of the candela; same limited use; written in words in alt text so that it is not read as K, the kelvin | 0.1 | proposed |
| *E*, *E*<sub>m</sub> | energy of one photon; energy of a mole of photons, *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* (molar subscript m, §1). *E* is the cell potential in Chapter 9 (different chapters) | 0.1 | proposed |
| *D*(A–B) | bond dissociation enthalpy, *D*(H–H) = 2Δ<sub>f</sub>*H*°(H, g) in Example 0.1. Section 3.2 defines the quantity with no symbol. Collides with *D*, the diffusion coefficient (§4), and with *D* for a diameter in the 0.3 solutions (below) | 0.1 | **needs a decision**: adopt *D*(A–B) book-wide (and add it to 3.2), or write "the H–H bond enthalpy" in words in 0.1 |
| *p*\* | vapor pressure (0.1's axis-label example "Vapor pressure, ln(*p*\*/*p*°)") | 0.1; already used in 6.3, 8.2 | record |
| *M*, *m* | molar mass, mass | 0.1, 0.2, 0.3; already used in 1.2 | record |
| *λ*, *ν* | wavelength, frequency; §5 lists them for Part III only | 0.1 | extend to all parts |
| *N*, *N*<sub>0</sub> | number of radioactive nuclei at time *t* and at *t* = 0 (as 10.2 writes them) | 0.2 | proposed |
| *k* (decay constant) | §4 lists *k* as the rate constant; 0.2 calls the same constant of e<sup>−*kt*</sup> "the decay constant" (no `\term`), Chapter 10 the rate constant | 0.2 | extend the §4 entry |
| *c*<sub>ibu</sub>, *c*<sub>ibu,0</sub> | serum concentration of ibuprofen and its peak value (species label as §2–3 require; bare *c* is the speed of light) | 0.2 | proposed |
| *x*, *y*, *a*, *b*, *n*, *u*, *w*, *f*(*x*), *F*(*x*), *C* | general symbols in the statement of a rule; *u*, *w* (not *u*, *v*) because *v* is a speed in the same section; *C* the constant of integration. The exponent *n* and the amount *n* meet in 0.2; the text says "the exponent −1" and "the amount *n*" | 0.2 | proposed |
| *x*, *v* (motion) | distance fallen by a stone and its speed; *v* is never the rate of reaction in 0.2 (§8: speed against rate) | 0.2 | proposed |
| *g* | acceleration of gravity (standard gravity *g*<sub>n</sub> from the registry); collides with degeneracy (Part V) and the *g*-factor (Part IV), different parts | 0.2, 0.3; already used in 5.1, 6.3, 6.4, 7.3 | record; add to §8 |
| *v*<sub>rms</sub> | root-mean-square speed | 0.2; already used in 1.2 | record |
| *V*′, *t*′ | variables of integration ("the volume along the way"), so that the limit keeps its letter | 0.2 | proposed (5.4 already writes *p*′) |
| *E*<sub>p</sub>(*r*) | potential energy of a pair of atoms at separation *r* (Lennard-Jones, Challenge C0.2); *V*(*r*) avoided because *V* is a volume. *ε*, *σ* as in §3 | 0.2 | proposed |
| *r*, *r*<sub>min</sub> | distance between two particles; position of the minimum of *E*<sub>p</sub> | 0.2 | proposed |
| pH, [H<sup>+</sup>] | pH with upright p; hydrogen-ion concentration | 0.2; already used in 8.3 | record |
| *V*<sub>1</sub>, *V*<sub>2</sub> | initial and final volume in 0.2's integral and the solution of `prc-ch00-clc-triple` | 0.2 | **reject**: use *V*<sub>i</sub>, *V*<sub>f</sub> (§3), as 0.1 and 2.2 do (flag C8) |
| *d* | thickness of a film (italic; not the upright differential d) | 0.3 | proposed |
| *A*<sub>s</sub> | area of a surface or film; bare *A* is the Helmholtz energy | 0.3; already used in 6.4 | record |
| *h* | altitude above the ground; *h* is the Planck constant in 0.1 (the two never meet in one section) | 0.3 | proposed; add *h* to §8 |
| *p*<sub>0</sub> | pressure at the ground (the reference altitude); distinct from *p*° = 1 bar | 0.3 | proposed |
| *RT*/(*Mg*) | characteristic height of the atmosphere, written out, never *H* (enthalpy) | 0.3 | proposed (no symbol) |
| *θ* | angle of a pendulum, in radians; §1 lists *θ* provisionally as the Celsius temperature (no Celsius temperature in 0.3) | 0.3 | **needs a decision**: keep *θ* for angles in Chapter 0 and add the pair to §8, or choose another Celsius symbol |
| *x*, Δ*x*, *x*<sub>0</sub>, *f*′, *f*″, *f*‴ | small dimensionless quantity of a linear approximation; step from the point *x*<sub>0</sub>; first, second and third derivatives in the Taylor series. 0.3 uses *x* for −*Mgh*/(*RT*) and, three paragraphs later, for the fractional pressure change (redefined in the text) | 0.3 | proposed |
| ≈, ≪ | approximately equal; much smaller than (conditions such as \|*x*\| ≪ 1) | 0.3 | proposed |
| *D* (diameter) | diameter of Rayleigh's dish, *A*<sub>s</sub> = π*D*²/4 (solution of `prc-ch00-est-rayleigh`) | 0.3 | proposed to drop: write "the diameter" in words, since *D* is also the diffusion coefficient and 0.1's bond enthalpy |

## Collisions to add to §8 if the proposals are accepted

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *h* | Planck constant; altitude | never in one section (0.1 against 0.3) |
| *θ* | Celsius temperature (provisional); angle | never in one section |
| *D* | diffusion coefficient; bond dissociation enthalpy *D*(A–B), if adopted | the bond enthalpy always with its bond in parentheses |
| *E* | energy; cell potential | different chapters (0, 9) |
| *g* | acceleration of gravity; degeneracy; *g*-factor | different parts |
| *k* | rate constant, decay constant; Boltzmann constant | Boltzmann always *k*<sub>B</sub> (already in §8) |
