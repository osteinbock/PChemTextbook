# Chapter 17 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged sections (`book/src/ch17_0N*.tex`) and the three
writer notes (`work/ch17/17-0N/draft/writer_note.md`), in the format of `spec/notation.md` §9. Status
"proposed" everywhere; the part editor decides, and decided symbols move into §2–7. "From" gives the
section that uses the symbol first and, where it matters, the later sections that rely on it.

## Constants, energies and lengths

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *R*<sub>∞</sub> (`R_\infty`) | Rydberg constant, a wavenumber in cm⁻¹ (never bare *R*, the gas constant; outline Decision 9) | 17.1; 17.2, 17.3, 18.2 | proposed |
| *R*<sub>H</sub> = (*μ*/*m*<sub>e</sub>)*R*<sub>∞</sub> | Rydberg constant of hydrogen; other nuclei written (*μ*/*m*<sub>e</sub>)*R*<sub>∞</sub> in full, no *R*<sub>D</sub> or *R*<sub>He</sub> | 17.1 | proposed |
| *E*<sub>h</sub> (`E_\mathrm{h}`) | hartree, *e*²/(4π*ε*<sub>0</sub>*a*<sub>0</sub>) = 2*hcR*<sub>∞</sub> (CODATA symbol) | 17.1; 18.1, 18.2, 19.2 | proposed |
| *E*<sub>*n*</sub> | energy of level *n* of a one-electron atom | 17.1 | proposed |
| *E*<sub>so</sub> | spin–orbit energy (descriptive upright subscript) | 17.3 | proposed |
| *ζ* | spin–orbit coupling constant, a wavenumber in cm⁻¹; *E*<sub>so</sub> = (*hcζ*/*ħ*²) **l**·**s**. **Collision:** *ζ* is the Slater exponent in 20.3 (draft). Different chapters; record both with "never in one section" | 17.3 | proposed |
| *α* | fine-structure constant, *e*²/(4π*ε*<sub>0</sub>*ħc*) (CODATA). **Collisions:** expansion coefficient *α* (Part I), spin function *α* (18.3), Coulomb integral *α* (19.2). Also the line names "Lyman α", "Balmer α" of 17.1: propose an upright α for line labels so that they are not read as the constant | 17.3; 17.1 for the labels | proposed |
| *μ*<sub>B</sub> (`\mu_\mathrm{B}`) | Bohr magneton, *eħ*/(2*m*<sub>e</sub>) (CODATA). **Collision:** chemical potential *μ*<sub>B</sub> of species B (Part I); different parts, and no species B appears in 17.3 or 18.4 | 17.3; 18.4, 19.3 | proposed |
| *g*<sub>e</sub> (`g_\mathrm{e}`) | electron *g*-factor, with CODATA's negative sign (*μ*<sub>*z*</sub> = *g*<sub>e</sub>*μ*<sub>B</sub>*m*<sub>*s*</sub>). **Conflicts with §6/§8** ("*g*-factor only in Part IV"): propose widening to "the electron *g*-factor *g*<sub>e</sub> also in Section 17.3". Degeneracy *g* stays Part V only and does not appear here | 17.3 | proposed (needs rule change) |
| *μ*<sub>*z*</sub> | *z* component of a magnetic moment; never bold **μ** (the electric dipole moment of Part IV) and never plain *μ* (reduced mass) | 17.3 | proposed |
| *B*, **B** | magnetic flux density ("magnetic field" in prose), magnitude and vector. Collisions: second virial coefficient *B* (Part I), rotational constant *B̃* (Part IV, tilde) | 17.3 | proposed |
| *r*<sub>e</sub> | classical electron radius *e*²/(4π*ε*<sub>0</sub>*m*<sub>e</sub>*c*²), used in C17 (sphere) only. **Collision:** *r*<sub>e</sub> is the equilibrium bond length in 16.3 and Part IV. Recommend plain *r*, as the misconception box of 17.3 already writes, rather than a new symbol | 17.3 | proposed; recommend withdrawing |
| *m*<sub>N</sub> (`m_\mathrm{N}`) | mass of the nucleus in the reduced mass *μ* = *m*<sub>e</sub>*m*<sub>N</sub>/(*m*<sub>e</sub> + *m*<sub>N</sub>) | 17.1 | proposed |
| *m*<sub>p</sub>, *m*<sub>d</sub> | proton and deuteron masses (CODATA names); the helium-4 nucleus written *m*<sub>N</sub> with words, not *m*<sub>α</sub> | 17.1 | proposed |
| *μ*<sub>H</sub>, *μ*<sub>D</sub> | reduced masses of hydrogen and deuterium (C17 deuterium solution only); plain *μ* stays the reduced mass (§8) | 17.1 | proposed (local) |

## Coordinates, functions and operators

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *r*, *θ*, *φ* | spherical polar coordinates, with the azimuth written `\varphi` (the interim Part III choice of 16.1–16.3 and 17.1). **17.2 writes `\phi` throughout** (flag C2); the fugacity coefficient *φ* is Part I. **Further collisions:** 14.4 uses `\phi` for a second wavefunction; 19.2 (draft) uses `\varphi`<sub>A</sub> for atomic orbitals | 16.3; 17.1, 17.2 | proposed (settle the glyph) |
| d*τ* | volume element *r*² sin *θ* d*r* d*θ* d*φ*. 16.3 defines the element but no symbol; 17.2 uses d*τ* once and attributes it to 16.3 | 17.2 | proposed |
| *V*(*r*) | potential energy in Part III (14.1 already writes *V*(*x*); volume *V* is Part I) | 14.1; 17.1 | proposed (confirm) |
| *V*<sub>eff</sub>(*r*) (`V_\mathrm{eff}`) | effective potential of the radial equation | 17.1 | proposed |
| ∇² | Laplacian, defined in a clause | 17.1 | proposed |
| *L̂*², *l*(*l* + 1)*ħ*² | squared angular momentum operator and its eigenvalue (as 16.2–16.3 write them; outline Decision 9 "the angular momentum operator") | 16.2–16.3; 17.1 | proposed |
| *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*) | spherical harmonics, with 16.3's sign convention *Y*<sub>1</sub><sup>±1</sup> ∝ ∓sin *θ* e<sup>±i*φ*</sup>, which 17.2 follows (Decision 9) | 16.3; 17.1, 17.2 | proposed |
| *R*<sub>*nl*</sub>(*r*) | radial wavefunction (Decision 9, "with a note": never the gas constant or *R*<sub>∞</sub>). Named orbitals: *R*<sub>1s</sub>, *R*<sub>2p</sub> (letter upright). Bare *R* only inside 17.1's radial equation and Derivation, where the text says "*R* stands for *R*<sub>*nl*</sub>(*r*)", and in C17 (substitution) | 17.1; 17.2 | proposed |
| *ψ*<sub>*nlm*<sub>*l*</sub></sub> | hydrogen-like orbital; with numbers *ψ*<sub>2,1,+1</sub> (commas); named orbitals *ψ*<sub>1s</sub>, *ψ*<sub>2p<sub>*x*</sub></sub> | 17.2 | proposed |
| 1s, 2p<sub>*x*</sub>, 3d<sub>*xy*</sub>, 3d<sub>*z*²</sub> | orbital labels: letter upright, coordinate subscripts italic | 17.2 | proposed |
| *ρ* = *Zr*/*a*<sub>0</sub> | dimensionless distance in the table of radial functions and two Practice items. **Collisions:** density *ρ* (Part I, *p* = *ρgh*) and spectral energy density *ρ*(*λ*, *T*) (13.2, Part III) | 17.2 | proposed |
| *P*(*r*) | radial distribution function, probability per unit radius (pressure is lowercase *p* and absent from Part III) | 17.2; 18.2 | proposed |
| *r*<sub>mp</sub> (`r_\mathrm{mp}`) | most probable radius, parallel to 1.2's *v*<sub>mp</sub> | 17.2; 18.2 | proposed |
| ⟨*r*⟩, ⟨*r*⟩<sub>*nl*</sub> | mean radius, in 14.3's expectation-value notation | 17.2 | proposed |
| *a* | trial decay length of e<sup>−*r*/*a*</sup> (Derivation 17.1; reused in 18.1, 18.2). The van der Waals *a* is Part I | 17.1 | proposed (local) |
| *F*(*ρ*) | cumulative probability inside *ρ* (one Practice item of 17.2). **Collision:** Faraday constant *F* (§2, book-wide). Recommend words instead | 17.2 | proposed; recommend withdrawing |
| *s* (integration variable), *N* (normalization constant) | local symbols in two 17.2 Challenges. *s* collides with the spin quantum number of 17.3 and the unit s; *N* is 14.2's normalization constant (fine) | 17.2 | proposed (local); prefer *u* or *x* for the integration variable |

## Angular momentum and spectra

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| **l**, **s**, **j** (`\vect{l}` …) | one-electron orbital, spin and total angular momentum vectors, lowercase for one electron (16.2's **L** for a general angular momentum; 18.4's **L**, **S**, **J** for many electrons) | 17.3 | proposed |
| *m*<sub>*j*</sub> | *z* component quantum number of **j** (pattern of *m*<sub>*l*</sub>, *m*<sub>*s*</sub>) | 17.3 | proposed |
| *L*, *L*<sub>*z*</sub> | magnitude and *z* component of a classical orbital angular momentum (one paragraph of 17.3; Decision 9 lists *L*) | 16.1; 17.3 | proposed |
| Magnitude of an angular momentum | one written form for Part III: 16.2 writes [*l*(*l* + 1)]<sup>1/2</sup>, 17.2 {*l*(*l* + 1)}<sup>1/2</sup>*ħ*, 17.3 √(*s*(*s* + 1)) *ħ* (flag C12) | 16.2; 17.2, 17.3 | to decide |
| <sup>2</sup>S<sub>1/2</sub>, <sup>2</sup>P<sub>3/2</sub>, 3p <sup>2</sup>P<sub>3/2</sub> | one-electron term symbols, written `{}^{2}\mathrm{P}_{3/2}` (upright letter, prescript 2*s* + 1, subscript *j*); 18.4 extends them to *L*, *S*, *J* | 17.3; 18.4 | proposed |
| *n*<sub>1</sub>, *n*<sub>2</sub> | lower and upper level of a line (13.3's Math note) | 13.3; 17.1 | proposed |
| *λ*<sub>calc</sub>, *λ*<sub>meas</sub> | computed and measured vacuum wavelengths (table headings) | 17.1 | proposed (local) |
| Δ*ν̃* | level relative to the weighted mean of a split pair (figure axis) | 17.3 | proposed (local) |
| *θ* as the angle between two vectors | 16.2 and 17.3 use *θ* both for the polar angle and for the angle between **l** and **s**; never in one equation so far | 16.2; 17.3 | note |
| ° for plane angles | 16.2, 16.3 and 17.3 print angles with `\degree` (54.7°, 65.9°, 144.7°); 17.2 writes "about 55 degrees" because §1 reserves ° for standard states. The editor-in-chief's open question (flag C3) | 16.2–17.3 | to decide by the editor-in-chief |
