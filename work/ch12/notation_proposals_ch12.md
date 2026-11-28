# Chapter 12 notation proposals, one batch for the part editor

Chapter reader, 2026-11-14. Collected from the merged text (`book/src/ch12_0*.tex` with practice and
solution files) and from both writer notes (`work/ch12/12-0N/draft/writer_note.md`). The table follows
the format of `spec/notation.md` §9. Entries marked "local" appear only inside one box or one item.
None of these symbols collides with another symbol inside Chapter 12.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *J*<sub>B</sub> | flux of B: amount crossing unit area per unit time, mol m⁻² s⁻¹ (Fick's first law *J*<sub>B</sub> = −*D* d*c*<sub>B</sub>/d*x*); also named in outline Decision 7 | 12.1, 12.2 | proposed |
| *J*<sub>*q*</sub> | energy transferred as heat per unit area and time, W m⁻² (Fourier's law) | 12.1 | proposed |
| *J* | generic flux of a carried quantity, Derivation 12.1 only | 12.1 | proposed, local |
| *Q* | quantity carried per molecule (label, momentum or energy), Derivation 12.1 only. **Collides** with the reaction quotient *Q* (§3) and the canonical partition function *Q* (§7); see flag C9. Alternatives: a word, or a letter with no other meaning | 12.1 | proposed, local; decision needed |
| *x*, *z* (italic) | positions along and across a flow (*z* the height between plates); in 12.2 *x*, *y*, *z* are Cartesian axes. *z* is also the collision frequency of Section 1.2 and the charge number (§3), neither of which appears in Chapter 12 | 12.1, 12.2 | proposed |
| *v*<sub>*x*</sub> | flow velocity of a gas layer in the *x* direction; d*v*<sub>*x*</sub>/d*z* its gradient | 12.1 | proposed |
| *F*, *F*/*A* | viscous force on a plate and force per unit area (the flux of *x*-momentum), *A* an area. *F* is the Faraday constant in §2, and *A* is the pre-exponential factor and Helmholtz energy; neither appears in Chapter 12 | 12.1 | proposed |
| *A* (italic) | area of a plate (12.1) or of a slab face (Derivation 12.2 only); species labels A, B stay upright | 12.1, 12.2 | proposed |
| *L* | width of a gas gap (In practice 12.1, P12.7, C12.3) | 12.1 | proposed |
| Δ*T* | temperature difference across a gap | 12.1 | proposed |
| *ρ* | mass density (12.1; also 6.3 and 6.4, not yet listed in §3) | 12.1 (Part I) | proposed |
| *n*/*V* | amount of substance per volume of a pure gas (12.1's *κ* estimate; 0.2 uses it too) | 12.1 | proposed |
| *c*<sub>B</sub>(*x*, *t*) | concentration of B at position *x* and time *t* | 12.2 | proposed |
| ⟨*x*²⟩, *x*<sub>rms</sub> | mean square displacement along one direction; root-mean-square displacement, (2*Dt*)<sup>1/2</sup>, also the width of the spreading Gaussian | 12.2 | proposed |
| ⟨*r*²⟩ | mean square distance from the start in three dimensions, 6*Dt* (plain *r* is a distance; radii always carry a label) | 12.2 | proposed |
| *w* | width parameter of a general Gaussian exp(−*x*²/2*w*²), Math note in 12.2 only | 12.2 | proposed, local |
| *l* | step length of a random walk (*l* is a quantum number only in Part III) | 12.2 | proposed |
| *N* | number of steps of a random walk (said once in the text; elsewhere *N* counts molecules) | 12.2 | proposed |
| *s*<sub>*i*</sub> | displacement of step *i*, ±*l* (*s* is the spin quantum number in Part III) | 12.2 | proposed, local |
| Δ*t* | time per step (12.1's Derivation also uses it for a time interval; 10.3 uses it) | 12.1, 12.2 | proposed |
| *r*<sub>A</sub>, *r*<sub>B</sub> | hydrodynamic (Stokes–Einstein) radius of A, B; never *R*, which is the gas constant | 12.2 | proposed |
| *d*<sub>AB</sub> | center distance at contact, *r*<sub>A</sub> + *r*<sub>B</sub>; the same quantity as 11.1's pair diameter (*d*<sub>A</sub> + *d*<sub>B</sub>)/2 | 11.1, 12.2 | proposed |
| *D*<sub>A</sub>, *D*<sub>B</sub>, *D*<sub>AB</sub> | diffusion coefficients of A and B, and of their relative motion, *D*<sub>AB</sub> = *D*<sub>A</sub> + *D*<sub>B</sub> | 12.2 | proposed |
| *k*<sub>d</sub> | diffusion-controlled rate constant, 4π*d*<sub>AB</sub>*D*<sub>AB</sub>*N*<sub>A</sub> (8*RT*/3*η* for equal radii); outline Decision 7. 12.2 also uses it for the equal-radius value, and C12.6 writes a bare *k* (flag C10) | 12.2 | proposed |
| *C* | constant fixed by the amount of B in the full Gaussian profile, C12.4 only (not a heat capacity) | 12.2 | proposed, local |
| *λ* | mean free path (Section 1.2, used throughout 12.1); outline Decision 7. Wavelength in Section 0.1 and Part III; Kestin's thermal conductivity "λ" is written *κ* here | 1.2, 12.1 | proposed (with the Chapter 1 or 11 batch if already listed there) |

Not proposed: the two ratios *ρD*/*η* and *κM*/(*ηC*<sub>*V*,m</sub>) are written out, with no symbols, as the
packets asked. The kinematic viscosity is named in words only (*η*/*ρ*, no symbol). The drag on a sphere is
"6π*ηr*<sub>A</sub> times *v*", with no friction-coefficient symbol.

## Collisions to add to §8

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *η* | viscosity (Chapter 12); efficiency of a heat engine (Section 4.3, `ch04_03.tex`, Eq. eq-ch04-car-eff) | Different chapters; never both in one section. Not yet in §8 |
| *κ* | thermal conductivity (12.1); isothermal compressibility *κ*<sub>*T*</sub> (2.5) | Compressibility always carries the subscript *T* |
| *λ* | mean free path (1.2, 12.1); wavelength (0.1, Part III) | Never both in one section |
| *Q* | reaction quotient; canonical partition function; carried quantity (Derivation 12.1, if approved) | See flag C9 |
| *D* | diffusion coefficient; bond dissociation energy *D*(H–H) (Section 0.1, not in notation.md); centrifugal distortion *D̃* | Bond energy always with its bond in parentheses. 12.1's solution of P12.3 writes *D*(*p*<sub>2</sub>) for *D* at pressure *p*<sub>2</sub>, which is harmless in Chapter 12 |
| *F* | Faraday constant; force (12.1) | Different chapters |
| *z* | collision frequency (1.2); charge number (§3); position across a flow or Cartesian axis (12.1, 12.2) | Never two in one section |
| *v* | speed (*v*<sub>mean</sub>, *v*<sub>*x*</sub>, the drift speed *v* in 12.2); rate of reaction | Chapter 12 writes no rate *v* (rates as *k*<sub>d</sub>[A][B] or in words), as required |

## Related symbol choice across chapters (flag C11)

The acid-catalyzed sucrose constant is *k*<sub>H⁺</sub> in 11.2 and a bare *k* in P12.14. Use *k*<sub>H⁺</sub> in both.
