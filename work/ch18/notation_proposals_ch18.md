# Notation proposals, Chapter 18 (one batch for the part editor)

Chapter reader, 2026-11-15. Collected from the merged sources `book/src/ch18_0N*.tex` and from the
writer notes `work/ch18/18-0N/draft/writer_note.md`, in the format of `spec/notation.md` §9. None of
these symbols is in `spec/notation.md` §1–8 yet, except where the row says so. Decided rows move into
§5 (Part III), and the collisions at the end into §8. Flag numbers refer to
`work/ch18/flags_chapter.json`. No Chapter 17 batch was found in `work/ch17/`; rows marked "from 17"
should be checked against it when it exists.

## Symbols used in Chapter 18

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *ψ*<sub>trial</sub>, *E*<sub>trial</sub> (`\psi_\mathrm{trial}`) | trial function and its energy, Eq. `eq-ch18-app-trial` | 18.1, 18.2 | proposed |
| *E*<sub>0</sub> | the true lowest energy of a system, in general statements; for the box it is 15.1's *E*<sub>1</sub> (said in 18.1) | 18.1 | proposed |
| *α* | variational parameter, the Gaussian exponent in e<sup>−*αr*²</sup> and e<sup>−*αx*²</sup> | 18.1 | proposed; the same width constant is *a* in 15.3 (e<sup>−*ax*²</sup>) and *ζ* in 20.3 (Gaussian basis function): decide one symbol for Part III (flag C20) |
| *c*<sub>1</sub>, *c*<sub>2</sub>; *c*<sub>*n*</sub> | coefficients of a linear trial function; expansion coefficients in Derivation 18.1 | 18.1 | proposed; 19.2 writes *c*<sub>A</sub>, *c*<sub>B</sub> and 20.3 *c*<sub>*j*</sub> (same role, different index: acceptable) |
| *H*<sub>11</sub>, *H*<sub>12</sub>, *H*<sub>22</sub>, *H*<sub>*ij*</sub> = ∫*ψ*<sub>*i*</sub>\**Ĥψ*<sub>*j*</sub>d*τ* | matrix elements of the Hamiltonian | 18.1 | proposed; enthalpy *H* is Part I. 19.2 writes the same elements as *α* and *β* for H₂⁺ |
| *E*<sub>±</sub> | the two roots of the secular quadratic, *E*<sub>−</sub> the lower | 18.1 | **decision needed (flag C5):** 19.2 uses *E*<sub>+</sub> for the lower (bonding) energy. Options: 18.1 names the roots by position (*E*<sub>low</sub>, *E*<sub>high</sub>) or in words; or 19.2 writes *E*<sub>b</sub>, *E*<sub>a</sub> and keeps *ψ*<sub>±</sub> |
| *Ĥ*<sup>(0)</sup>, *Ĥ*<sup>(1)</sup>, *E*<sub>*n*</sub><sup>(0)</sup>, *E*<sub>*n*</sub><sup>(1)</sup>, *ψ*<sub>*n*</sub><sup>(0)</sup>; *E*<sup>(0)</sup>, *E*<sup>(1)</sup> | perturbation orders as superscripts in parentheses; no bookkeeping *λ* | 18.1, 18.2 | proposed |
| Δ*V* | rise of the sloped box floor from wall to wall, *Ĥ*<sup>(1)</sup> = Δ*V x*/*L*; also the step height in P18.5 | 18.1 | proposed (volume does not appear in Part III) |
| *x*<sub>0</sub> | shift of the oscillator minimum in an electric field (chl-ch18-app-linear only) | 18.1 | proposed (local) |
| *P*<sub>*n*</sub> | probability of finding the particle in the last quarter of the box (solution of prc-ch18-app-step only) | 18.1 | proposed (local; pressure does not appear in Part III) |
| *f*<sub>1</sub>, *f*<sub>2</sub>, *c*, *T*<sub>*ij*</sub>, *S*<sub>*ij*</sub> | polynomial basis, mixing coefficient, kinetic-energy and overlap integrals (chl-ch18-app-improve only) | 18.1 | proposed (local); *S*<sub>*ij*</sub> agrees with §5 (*S* = overlap integral); see the *S* collision below (flag C21) |
| *Z*<sub>eff</sub> (`Z_\mathrm{eff}`) | effective nuclear charge: the variational parameter of 18.2 (Eq. `eq-ch18-hel-zeff`) and the charge inferred from a binding energy (Eq. `eq-ch18-hel-zeffie`); 19.2 uses it for the H₂⁺ orbital exponent | 18.2, 18.3, 19.2 | proposed (outline decision 9) |
| *r*<sub>1</sub>, *r*<sub>2</sub>, *r*<sub>12</sub> | distances of electrons 1 and 2 from the nucleus and from each other | 18.2, 20.3 | proposed |
| ∇<sub>1</sub><sup>2</sup>, ∇<sub>2</sub><sup>2</sup> | Laplacians acting on electron 1 and electron 2 (17.1's ∇²) | 18.2 | proposed |
| *ψ*(1, 2), *ψ*(2, 1) | two-electron wavefunction; the label stands for the coordinates (18.2) or the coordinates and spin (18.3) of an electron | 18.2, 18.3 | proposed; never *Ψ* (time-dependent) |
| *ψ*<sub>1s</sub>(1), *ψ*<sub>2s</sub>(2) | orbitals with an upright subshell label | 18.2, 18.3 | proposed; Chapter 19 writes atom-centered orbitals as *φ*<sub>A</sub> (`\varphi`), the glyph Chapter 16's batch proposes for the azimuth (flag C5 of Chapter 16): the part editor decides whether *φ* may name an orbital in Chapter 19 |
| *E*<sub>exp</sub>, *E*<sub>calc</sub> | measured energy and estimate in a percent deviation (upright subscripts) | 18.2 | proposed |
| *E*<sub>h</sub>, *hcR*<sub>∞</sub> = *E*<sub>h</sub>/2 | hartree; Rydberg energy | from 17; 18.1–18.3, 19.2, 20.3 | proposed in outline decision 9 (*R*<sub>∞</sub>); add *E*<sub>h</sub> to §2. Printed value of *E*<sub>h</sub>/2 differs by section (flag C3) |
| *E*<sub>b</sub> | binding energy of an electron in a given orbital, the energy to remove it (equal to the first ionization energy for the ground level) | 18.2, 18.3 | **decision needed (flag C19):** Chapter 19 writes the ionization energy *I* (19.3, 19.4, with *E*<sub>ea</sub> for the electron affinity). Proposal: *I* for an ionization energy, *E*<sub>b</sub> for an orbital binding energy, one sentence linking them in 18.2 |
| *n*\* | effective quantum number, *E*<sub>b</sub> = *hcR*<sub>∞</sub>/*n*\*² (prc-ch18-hel-quantum only) | 18.2 | proposed (local) |
| *α*(1), *β*(1) | spin functions of electron 1 with *m*<sub>*s*</sub> = +1/2 and −1/2 | 18.3, 18.4 | **decision needed (flag C7):** 19.1 writes the same functions as ↑(1), ↓(2) and quotes 18.3's helium spin part in arrows; *α* and *β* are also 18.1's Gaussian exponent, 17.3's fine-structure constant (18.3 writes it in words) and 19.2's Coulomb and resonance integrals. Options: *α*, *β* for spins in Chapter 18 and arrows from Chapter 19 on, with one linking clause in 19.1; or arrows throughout Part III |
| 1s*α*(1) = *ψ*<sub>1s</sub>(1)*α*(1) | short form of a spin–orbital (upright 1s, italic *α*), defined once | 18.3 | proposed |
| *a*, *b* | two general spin–orbitals in the Slater determinant, Eq. `eq-ch18-pau-slater`, and chl-ch18-pau-general | 18.3 | proposed (local; van der Waals *a*, *b* are Part I) |
| *w*, *x*, *y*, *z* | entries of the generic 2 × 2 determinant (Math note only) | 18.3 | proposed (local) |
| *v*/*c*; *x* = *v*/*c* | speed of a 1s electron as a fraction of the speed of light; *x* only in prc-ch18-pau-speed | 18.3 | proposed (molecular speed *v* is Part I; vibrational *v* Part IV) |
| *N* | number of electrons (an *N* × *N* Slater determinant in 18.3; electrons in a subshell in Eq. `eq-ch18-ter-count`) | 18.3, 18.4 | proposed; 4.1 uses *N* for molecules, 15.1 for π electrons, 20.3 for basis functions (different sections) |
| *L*, *S*, *J* | total orbital, spin and total angular momentum quantum numbers | 18.4 | proposed (outline decision 9) |
| *M*<sub>*L*</sub>, *M*<sub>*S*</sub>, *M*<sub>*J*</sub> | their *z*-component quantum numbers (italic subscripts) | 18.4 | proposed |
| *l*<sub>1</sub>, *l*<sub>2</sub>, *s*<sub>1</sub>, *s*<sub>2</sub>; *m*<sub>*l*,1</sub>, *m*<sub>*s*,1</sub> | quantum numbers of the individual electrons | 18.4 | proposed |
| ***L***, ***S***, ***J*** (`\vect{}`) | total angular momentum vectors of the vector model | 18.4 | proposed (Chapter 16 batch lists ***L***) |
| <sup>2*S*+1</sup>*L*<sub>*J*</sub>, e.g. `{}^{3}\mathrm{P}_{0}` | term symbol with upright letter (S, P, D, F for *L* = 0–3), prescript multiplicity, subscript *J*; "term" without *J*, "level" with it; configuration and level joined by a thin space (`1\mathrm{s}2\mathrm{s}\,{}^{3}\mathrm{S}_{1}`, 17.3's `3p\,{}^{2}\mathrm{P}_{3/2}`) | 17.3, 18.4 | proposed as a rule; the upright term letter S and the italic total spin *S* never confused (18.4 says so once) |
| *W* | number of microstates of a configuration, Eq. `eq-ch18-ter-count` | 18.4 | listed in §7 (Part V) and used in 4.1; note its Part III use in §5 |
| *E*(*J*) | energy of the level with quantum number *J* (interval rule) | 18.4 | proposed |
| Δ*S*, Δ*L*, Δ*J* | changes in the selection rules (17.3's Δ*l*, Δ*j*) | 18.4 | proposed |
| configurations, typeset | one form for the book, decided once: upright subshell letters, explicit superscript 1, thin space between subshells (18.3's script form `1\mathrm{s}^{2}\,2\mathrm{s}^{1}`, `[\mathrm{Ar}]3\mathrm{d}^{5}\,4\mathrm{s}^{1}`) | 18.2–18.4 | **decision needed (flag C16):** 18.2 writes `\mathrm{1s^22s^1}` and 18.4 `1\mathrm{s}^2 2\mathrm{s}^2 2\mathrm{p}^2` |

Not used in Chapter 18, on purpose: *J* and *K* for the Coulomb and exchange integrals (20.3 introduces
*J* for the Coulomb repulsion integral; *J* is also 18.4's total angular momentum quantum number, in
another chapter); *μ*<sub>B</sub> for the Bohr magneton in 18.4 (written "one Bohr magneton", because
*μ*<sub>B</sub> is also the chemical potential of species B; 17.3 uses the symbol); *g* for degeneracy
(18.4 writes "three times as many states"); *A* for emission rates (ratios only); *ζ* for the
spin–orbit constant.

## Collisions to add to `spec/notation.md` §8

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *α*, *β* | Gaussian exponent (18.1); spin functions (18.3, 18.4); fine-structure constant (17.3); Coulomb and resonance integrals (19.2, 20.2 Hückel *β*); expansion coefficient (Part I); 1/*k*<sub>B</sub>*T* (Part V) | never two in one section; 18.3 writes the fine-structure constant in words; decide the spin notation from Chapter 19 on (flag C7) |
| *S* | overlap integral (18.1 C18.2, 19.2); total spin quantum number (18.4, term symbols of 19.3); entropy (Parts I and V) | never two in one section; §5's "entropy does not appear in this part" stays true, but total spin needs its own entry (flag C21) |
| *L* | box length (15.1, 18.1); angular momentum magnitude (16.x); total orbital angular momentum quantum number (18.4) | never two in one section; the vector is ***L*** |
| *J* | total angular momentum quantum number (18.4); rotational quantum number (16.3, Part IV); Coulomb integral (20.3); flux (Part II) | never two in one section |
| *E*<sub>±</sub> | roots of 18.1's quadratic (*E*<sub>−</sub> lower); bonding and antibonding energies of 19.2 (*E*<sub>+</sub> lower) | **opposite meanings; resolve before Chapter 19 is merged** (flag C5) |
| *I* | moment of inertia (16.x, Part IV); ionization energy (19.3, 19.4) | never two in one section (if *I* is adopted for the ionization energy, flag C19) |
| *μ*<sub>B</sub> | chemical potential of species B (Part I); Bohr magneton (17.3) | never two in one section; elsewhere write "Bohr magneton" in words |
| *N* | number of molecules (4.1); π electrons (15.1); electrons (18.3, 18.4); basis functions (20.3) | defined where used; never two in one section |
