# Notation proposals, Chapter 16 (one batch for the part editor)

Chapter reader, 2026-11-15. Collected from the merged sources `book/src/ch16_0N*.tex` and from the
writer notes `work/ch16/16-0N/draft/writer_note.md`, in the format of `spec/notation.md` §9. None of
these symbols is in `spec/notation.md` §1–8 yet, except where the row says so. Decided rows move into
§5 (Part III), and the collisions at the end into §8.

## Symbols used in Chapter 16

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *φ* (`\varphi`) | angle around the ring (16.1) and azimuth of spherical polar coordinates, from +*x* in the *xy* plane, 0 to 2π (16.3); radians | 16.1, 16.2, 16.3 | proposed; the fugacity coefficient *φ* is Part I only. 17.1, 17.2 and 20.2 write `\phi`, and 14.4 uses `\phi` for a wavefunction: decide one glyph (flag C5) |
| *θ* | polar angle from +*z*, 0 to π (16.3, 17.x) | 16.3 | proposed (Celsius *θ* does not appear in Part III) |
| *θ* | angle between two vectors (cross product, ***r*** and ***p***) and the cone angle of ***L*** in the vector model, cos *θ* = *m*<sub>*l*</sub>/[*l*(*l* + 1)]<sup>1/2</sup> | 16.2 | proposed; meets the polar angle in 16.3's "trend with *m*<sub>*l*</sub>" paragraph (flag C11): keep with a warning clause, or use a subscript for the cone angle |
| *ω* | angular velocity d*φ*/d*t*, rad s⁻¹ (the same kind of quantity as 13.1's angular frequency, said once in 16.1) | 16.1, 16.2 | proposed (outline decision 9) |
| *I* | moment of inertia, *I* = *mr*² for a point mass, *I* = *μr*<sub>e</sub>² for a diatomic molecule; kg m² | 16.1, 16.3 | proposed (outline decision 9); ionic strength *I* (7.5) and intensity (Part IV) do not meet it |
| *L*, *L*<sub>*z*</sub>, *L̂*<sub>*z*</sub> | angular momentum (16.1: a signed number for motion in a plane), its component along the ring's axis, its operator −i*ħ* d/d*φ* | 16.1 | proposed (outline decision 9) |
| ***L*** = (*L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub>), *L* = \|***L***\| | angular momentum vector, components, length | 16.2 | proposed; vectors through `\vect{}` (§1) |
| *L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>, *L̂*<sub>*z*</sub>, *L̂*² | angular momentum operators | 16.2, 16.3 | proposed |
| *p̂*<sub>*x*</sub> = −i*ħ* ∂/∂*x* | momentum component operator | 16.2 | proposed (14.3's form with a partial derivative) |
| [*Â*, *B̂*] | commutator | 16.2 | 14.4's form; list it in §5 |
| ***a***, ***b***; *a*<sub>*x*</sub>, *a*<sub>*y*</sub>, *a*<sub>*z*</sub>; *a* = \|***a***\| | general vectors in the cross-product teaching, their components and lengths | 16.2 | proposed (14.4's Math note writes *a*<sub>1</sub>, *a*<sub>2</sub>, *a*<sub>3</sub>; flag C25) |
| ***r*** = (*x*, *y*, *z*), ***p*** = (*p*<sub>*x*</sub>, *p*<sub>*y*</sub>, *p*<sub>*z*</sub>) | position and momentum vectors | 16.2 | proposed |
| no unit-vector symbols | the axes written as (1, 0, 0) and so on; **i**, **j**, **k** would collide with the imaginary unit, *j* and *k* | 16.2 | proposed as a rule |
| *f*(*x*, *y*, *z*) | test function in Derivation 16.1 and two Practice items | 16.2 | proposed (the fugacity *f* is Part I only) |
| *r* | ring radius (16.1); distance from the center, the radial coordinate (16.3); distance from the *z* axis in chl-ch16-ang-phi (16.2) | 16.1–16.3 | proposed; never *R* (gas constant) or *a*<sub>0</sub>. The cylindrical meaning in chl-ch16-ang-phi is defined there; acceptable, or write *ρ* |
| *s* = *rφ* | arc length along the ring (only in the change of variable) | 16.1 | proposed |
| *m*<sub>*l*</sub> | quantum number, always with its subscript, also in exponents (e<sup>i*m*<sub>*l*</sub>*φ*</sup>) | 16.1–16.3 | listed in §5; add the rule "never a bare *m* in an exponent" (20.2's e<sup>i*mφ*</sup> breaks it) |
| *ψ*<sub>*m*<sub>*l*</sub></sub>, *E*<sub>*m*<sub>*l*</sub></sub> | ring states and energies | 16.1 | proposed |
| *A* | normalization constant of the ring state (one paragraph) | 16.1 | proposed; *A* is Helmholtz energy, pre-exponential factor and absorbance elsewhere (different parts) |
| *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*), *Y*<sub>*J*</sub><sup>*m*<sub>*J*</sub></sup> | spherical harmonics; with the sign convention stated (16.3 prints *Y*<sub>1</sub><sup>±1</sup> with ∓, 17.2 assumes a positive constant: flag C4) | 16.3 | proposed (outline decision 9); decide the sign convention for Part III |
| *J*, *m*<sub>*J*</sub>, *E*<sub>*J*</sub> | rotational quantum numbers of a molecule and the rotor level | 16.3 | *J* listed in §6 (Part IV); add *m*<sub>*J*</sub> and *E*<sub>*J*</sub> |
| *r*<sub>e</sub> | equilibrium bond length | 15.3, 16.3 | proposed; Chapter 19 writes *R*<sub>e</sub> and *R* (flag C9): decide one |
| *m*<sub>1</sub>, *m*<sub>2</sub>, *r*<sub>1</sub>, *r*<sub>2</sub> | masses of the two atoms and their distances from the center of mass (derivation of *I* = *μr*<sub>e</sub>²) | 16.3 | proposed |
| *m*<sub>H</sub>, *m*<sub>D</sub>, *m*<sub>Cl</sub>, *m*<sub>C</sub>, *m*<sub>O</sub> | atomic masses (nuclide masses) | 16.3 | proposed |
| *m*<sub>p</sub> | proton mass (C16.2 of 16.1) | 16.1 (also 15.2) | add to §2 |
| *m*<sub>u</sub> (and the unit u) | atomic mass constant, registry `constants.m_u`; reduced masses written in u | 16.3 (also 15.3) | add to §2 |
| *Ĥ* = *L̂*²/2*I* | Hamiltonian of the particle on a sphere | 16.3 | uses listed symbols |
| volume element written out, *r*² sin *θ* d*r* d*θ* d*φ*; area element sin *θ* d*θ* d*φ* | no symbol | 16.3 | proposed as a rule (d*τ* would collide with 2.3's proposed *τ*, d*V* with a potential energy); 17.2 writes d*τ*: decide |
| *u* = cos *θ* | substitution variable in one Practice item (italic; the upright unit u is the atomic mass unit) | 16.3 | proposed (local) |

## Cross-chapter decisions this chapter raises

1. **Azimuth glyph** (flag C5): `\varphi` everywhere in Part III, as Chapter 16 writes it, or `\phi`
   as 17.1, 17.2 and 20.2 write it. Chapter 16's form keeps `\phi` free for 14.4's wavefunction.
2. **One-electron angular momenta** (flag C8): 16.2 writes a p electron's orbital angular momentum
   as ***L***; 17.3 writes it ***l***, with ***s*** and ***j***, typed as Unicode bold letters. Proposal:
   `\vect{l}`, `\vect{s}`, `\vect{j}` for one electron from 17.3 on, said once there, with
   ***L***, ***S***, ***J*** for 18.4's totals.
3. **Sign convention of *Y*<sub>1</sub><sup>±1</sup>** (flag C4): with or without the factor (−1)<sup>*m*<sub>*l*</sub></sup>; 16.3
   and 17.2 must agree.
4. **Equilibrium bond length** (flag C9): *r*<sub>e</sub> (15.3, 16.3) or *R*<sub>e</sub> (19.1, 19.2, 19.4).
5. **Speed in Part III** (flag C7): no *v* (vibrational quantum number); 16.3 and 17.3 each write one.
6. **Square roots of *l*(*l* + 1)**: 16.2 and 16.3 write [*l*(*l* + 1)]<sup>1/2</sup>, 17.2 {*l*(*l* + 1)}<sup>1/2</sup>,
   17.3 √(*s*(*s* + 1)). A style choice for the part editor; one form reads better across chapters.

## Collisions to add to §8

| Symbol | Meanings | Rule (proposed) |
| --- | --- | --- |
| *J* | rotational quantum number (16.3, Part IV); total angular momentum quantum number (18.4); flux *J*<sub>B</sub> (Part II) | different sections; the flux always with a label |
| *L* | angular momentum and its length (Chapter 16); total orbital angular momentum quantum number (18.4); box length (Chapter 15) | different sections; Chapter 16 writes a box length as 2π*r* or in words |
| *I* | moment of inertia (Chapter 16, Part V); ionic strength (7.5); intensity (Part IV) | different parts or sections |
| *θ* | polar angle; angle between two vectors and cone angle (16.2); Celsius temperature (provisional, Part I) | see the table above |
| *φ* | azimuth (Part III); fugacity coefficient (Part I) | different parts |
| *r* vs *R* | distance and radius (*r*) against the gas constant (*R*) | Part III writes distances as *r*; see decision 4 |
