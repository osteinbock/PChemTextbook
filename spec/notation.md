# Notation registry

Version 0.1 (2026-11-11). Starter list for the editor-in-chief and part editors to complete
on sprint days 1–2. Agents use only symbols listed here; a needed symbol that is missing is
proposed in this file, not invented in a section.

Basis: IUPAC Green Book (*Quantities, Units and Symbols in Physical Chemistry*, 3rd ed., 2007),
adapted where US teaching practice differs. Constants come from `registry/data.json`
(CODATA values), never typed.

## 1. Conventions that apply everywhere

- **Standard state:** superscript ° (for example Δ<sub>f</sub>*H*°), with standard pressure
  *p*° = 1 bar. The IUPAC plimsoll symbol ⦵ is mentioned once, where the standard state is
  introduced (a one-sentence nod to its history and to IUPAC usage), and never used after that
  (OS, 2026-11-11).
  The ° symbol is reserved for standard states and is never used for anything else.
- **Ideal gas, never "perfect gas"** (US usage; the two mean the same in chemistry, and
  "perfect gas" is Atkins's British term). Ideal-gas values carry superscript "id", as in
  *V*<sub>m</sub><sup>id</sup> = *RT*/*p*. (The pilot chapter wrote *V*<sub>m</sub>° here;
  that changes.)
- **First law:** Δ*U* = *q* + *w*, where *w* is the work done **on** the system.
- **Molar quantities:** subscript m (*V*<sub>m</sub>, *C*<sub>*p*,m</sub>).
  **Partial molar quantities:** subscript species label (*V*<sub>B</sub>, *μ*<sub>B</sub>).
- **Process subscripts**, written on the Δ: Δ<sub>r</sub> reaction, Δ<sub>f</sub> formation,
  Δ<sub>vap</sub>, Δ<sub>fus</sub>, Δ<sub>sub</sub>, Δ<sub>mix</sub>, Δ<sup>‡</sup> activation.
- **Typography:** quantity symbols italic; units, descriptive subscripts, d, e and i upright;
  vectors bold italic (**r**, **μ**), always through `\vect{}` (never Unicode bold letters or
  `\boldsymbol`; vector operators as `\hat{\vect{L}}`; OS kept bold italic over arrows,
  2026-11-14); operators with a hat (*Ĥ*); complex conjugate with
  an asterisk (*ψ*\*). The Greek *ν* is set from STIX Two Math so that it never looks like the
  italic *v*; the symbols stay as listed (`formatting.md` §11; OS, 2026-11-21).
- **Temperature:** *T* in kelvin. Celsius temperature, when needed, is *θ* (provisional; OS, 2026-11-11).

## 2. Constants

| Symbol | Meaning |
| --- | --- |
| *R* | gas constant |
| *k*<sub>B</sub> | Boltzmann constant (always with the subscript, because *k* is the rate constant) |
| *N*<sub>A</sub> | Avogadro constant |
| *h*, *ħ* | Planck constant, *h*/2π |
| *c* | speed of light (concentration is *c*<sub>B</sub>, always with a species label) |
| *e* | elementary charge (Euler's number is upright e) |
| *F* | Faraday constant |
| *ε*<sub>0</sub> | vacuum permittivity |
| *m*<sub>e</sub> | electron mass |
| *a*<sub>0</sub> | Bohr radius |

## 3. Part I Thermodynamics

| Symbol | Meaning |
| --- | --- |
| *p*, *V*, *T*, *n* | pressure, volume, temperature, amount of substance |
| *Z* | compression factor |
| *B*, *C* | second and third virial coefficients (volume expansion); *B*′, *C*′ for the pressure expansion |
| *a*, *b* | van der Waals constants |
| *p*<sub>c</sub>, *V*<sub>c</sub>, *T*<sub>c</sub>, *Z*<sub>c</sub> | critical pressure, molar volume, temperature, compression factor |
| *p*<sub>r</sub>, *V*<sub>r</sub>, *T*<sub>r</sub> | reduced variables |
| *T*<sub>B</sub> | Boyle temperature |
| *ε*, *σ* | Lennard-Jones well depth and size parameter |
| *U*, *H*, *S*, *G*, *A* | internal energy, enthalpy, entropy, Gibbs energy, Helmholtz energy |
| *q*, *w* | heat and work transferred to the system |
| *q*<sub>rev</sub>, *w*<sub>rev</sub> | heat and work on a reversible path |
| *q*<sub>*V*</sub>, *q*<sub>*p*</sub> | heat transferred at constant volume, at constant pressure (decided 2026-11-11) |
| đ*q*, đ*w* | infinitesimal heat and work, inexact differentials (settled by OS, 2026-11-12; δ*q* is the common alternative); LaTeX `$\dbar q$` |
| *p*<sub>ex</sub> | external (opposing) pressure, upright subscript |
| subscripts i, f | initial and final states (*V*<sub>i</sub>, *p*<sub>f</sub>), upright |
| *C*<sub>*p*</sub>, *C*<sub>*V*</sub> | heat capacities at constant pressure and volume |
| *γ* | heat-capacity ratio *C*<sub>*p*,m</sub>/*C*<sub>*V*,m</sub> (Chapter 2 only; see collisions) |
| *γ* | surface tension (Section 6.4 only; see collisions) (OS, 2026-11-22) |
| *θ* | contact angle (Section 6.4; see collisions) (OS, 2026-11-22) |
| *z* | collision frequency (Section 1.2; see collisions) (OS, 2026-11-22) |
| *α*, *κ*<sub>*T*</sub> | expansion coefficient, isothermal compressibility |
| *μ*<sub>JT</sub> | Joule–Thomson coefficient |
| *μ*<sub>B</sub> | chemical potential of species B (always with a species label) |
| *f*, *φ* | fugacity, fugacity coefficient |
| *x*<sub>B</sub>, *y*<sub>B</sub> | *x*<sub>B</sub>: mole fraction, the general symbol everywhere (gas mixtures, solutions, reaction mixtures); *y*<sub>B</sub> only where a liquid and its vapor appear together, for the vapor (T–x–y diagrams, Raoult and Dalton combined) (OS, 2026-11-13) |
| *z*<sub>B</sub> | mole fraction of B in the whole two-phase system, lever rule (Section 7.4; always with a species label) (OS, 2026-11-22) |
| *b*<sub>B</sub> | molality (not *m*, which is mass) |
| *c*<sub>B</sub> or [B] | amount concentration; in gas kinetics [B] may be a number concentration in molecule cm⁻³, the unit then always stated (OS, 2026-11-21) |
| *a*<sub>B</sub>, *γ*<sub>B</sub> | activity, activity coefficient (always with a species label) |
| *K*<sub>H</sub> | Henry's law constant |
| *Π* | osmotic pressure |
| *ξ*, *ν*<sub>B</sub> | extent of reaction, signed stoichiometric number |
| *K*, *Q* | thermodynamic equilibrium constant (dimensionless), reaction quotient |
| *E*, *E*° | cell potential, standard cell potential |
| *z* | charge number of the cell reaction (electrons transferred) |

## 4. Part II Kinetics

| Symbol | Meaning |
| --- | --- |
| *v* | rate of reaction (see collisions: speed *v* in kinetic theory) |
| *k* | rate constant |
| *α*, *β* | reaction orders (Section 10.1; see collisions) (OS, 2026-11-22) |
| *t*<sub>1/2</sub> | half-life |
| *E*<sub>a</sub>, *A* | activation energy, pre-exponential factor (see collisions) |
| Δ<sup>‡</sup>*G*, Δ<sup>‡</sup>*H*, Δ<sup>‡</sup>*S* | Gibbs energy, enthalpy and entropy of activation |
| *K*<sub>M</sub> | Michaelis constant |
| *D* | diffusion coefficient |
| *η* | viscosity |
| *κ* | thermal conductivity |
| *λ* | mean free path (Sections 1.2 and 12.1; see collisions) (OS, 2026-11-22) |

## 5. Part III Quantum

| Symbol | Meaning |
| --- | --- |
| *Ψ*, *ψ* | time-dependent and time-independent wavefunction |
| *Ĥ*, *E* | Hamiltonian operator, energy |
| *n*, *l*, *m*<sub>*l*</sub>, *s*, *m*<sub>*s*</sub>, *j* | quantum numbers |
| *μ* | reduced mass (see collisions) |
| *p* | linear momentum (pressure does not appear in this part) |
| *λ*, *ν* | wavelength, frequency |
| *Z* | atomic number (compression factor does not appear in this part) |
| *S* | overlap integral (entropy does not appear in this part) |
| *κ* | decay constant in a barrier, *κ*<sub>H</sub>, *κ*<sub>D</sub> (Section 15.2; see collisions) (OS, 2026-11-22) |
| *σ* | Stefan–Boltzmann constant (Section 13.2; see collisions) (OS, 2026-11-23); width of a Gaussian (Section 14.2; see collisions) (OS, 2026-11-22) |
| *L*, *S*, *J* | total orbital, total spin and total angular momentum quantum numbers (Section 18.4; see collisions) (OS, 2026-11-22) |
| *J* | rotational quantum number, from Section 16.3 on (moved from Part IV; OS, 2026-11-22) |
| *β* | Hückel resonance integral (see collisions) (OS, 2026-11-22) |
| *D*<sub>e</sub>, *D*<sub>0</sub> | well depth, dissociation energy (Section 19.1; always with their subscripts) (OS, 2026-11-22) |

## 6. Part IV Spectroscopy

| Symbol | Meaning |
| --- | --- |
| *ν̃* | wavenumber, in cm⁻¹ |
| *B̃*, *D̃* | rotational constant and centrifugal distortion constant, in cm⁻¹ |
| *v* | vibrational quantum number (the rotational quantum number *J* is listed in §5) |
| *x*<sub>e</sub> | anharmonicity constant |
| **μ**, **μ**<sub>fi</sub> | electric dipole moment, transition dipole moment (bold) |
| *A*, *ε* | absorbance, molar absorption coefficient |
| *g* | nuclear or electron *g*-factor: *g*<sub>e</sub> from Section 17.3 (electron spin), *g* in Part IV; degeneracy *g* only in Part V (OS, 2026-11-21) |
| *α* | polarizability (Section 22.4; see collisions) (OS, 2026-11-22) |
| *σ* | absorption cross-section (Section 23.3); shielding constant (Section 24.2) (see collisions) (OS, 2026-11-22) |
| *Λ* | quantum number of the axial orbital angular momentum of a linear molecule (Section 23.1; see collisions) (OS, 2026-11-22) |
| *α*, *β* | nuclear spin states (Chapter 24; see collisions) (OS, 2026-11-22) |

**Molecular symmetry (Chapter 21)** (OS, 2026-11-21)

| Symbol | Meaning |
| --- | --- |
| *R* | any symmetry operation of the group |
| **D**(*R*) | matrix representative of *R* |
| *χ*(*R*) | character of *R* (trace of **D**(*R*)) |
| *Γ*, *Γ*<sub>*i*</sub> | representation, its *i*th symmetry species |
| *h* | order of the group (see collisions) |
| *n*(*Γ*<sub>*i*</sub>) | number of times *Γ*<sub>*i*</sub> occurs in a reducible representation |

## 7. Part V Statistical thermodynamics

| Symbol | Meaning |
| --- | --- |
| *q*, *Q* | molecular and canonical partition functions (see collisions) |
| *g*<sub>*i*</sub> | degeneracy of level *i* |
| *β* | 1/*k*<sub>B</sub>*T* |
| *α* | Lagrange multiplier of the condition Σ*N*<sub>*i*</sub> = *N* in Section 25.1 (that of the energy condition is *β*) (OS, 2026-11-21) |
| *W* | number of microstates (*S* = *k*<sub>B</sub> ln *W*) |
| *Θ*<sub>R</sub>, *Θ*<sub>V</sub> | characteristic rotational and vibrational temperatures |
| *Λ* | thermal wavelength, *h*/(2π*mk*<sub>B</sub>*T*)<sup>1/2</sup> (OS, 2026-11-15; recorded 2026-11-22) |
| *σ* | symmetry number (see collisions) |
| *κ* | transmission coefficient of transition-state theory (see collisions) |
| *K*<sup>‡</sup> | equilibrium constant for forming the activated complex |
| Δ<sup>‡</sup>*E*<sub>0</sub>, Δ*E*<sub>0</sub> | difference in zero-point-corrected energy between activated complex and reactants; between products and reactants (molar) |

## 8. Known collisions and how they are resolved

A symbol may carry two meanings in the book only if they never meet in the same section.
If a section needs both, it uses the alternative given here.

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *k* | rate constant; Boltzmann constant | Boltzmann is always *k*<sub>B</sub> |
| *A* | Helmholtz energy; pre-exponential factor; absorbance | Different parts. A section needing two uses *A* for the main one and spells the other out in words |
| *μ* | chemical potential; reduced mass; dipole moment; Joule–Thomson coefficient | Chemical potential *μ*<sub>B</sub> (label), JT *μ*<sub>JT</sub>, dipole moment bold **μ**, reduced mass plain *μ* |
| *q* | heat; molecular partition function | Different parts; Chapter 26 writes heat as "energy transferred as heat" in words if both appear |
| *Q* | reaction quotient; canonical partition function | Chapter 26 writes the reaction quotient as *Q*<sub>r</sub> |
| *v* | molecular speed; rate of reaction; vibrational quantum number | Different parts; never two in one section |
| *B* | second virial coefficient; rotational constant | Rotational constant always carries a tilde (*B̃*) |
| *D* | diffusion coefficient; centrifugal distortion constant; well depth and dissociation energy | Distortion constant always with a tilde (*D̃*); well depth *D*<sub>e</sub> and dissociation energy *D*<sub>0</sub> always with their subscripts (Section 19.1) (OS, 2026-11-22) |
| *ε* | Lennard-Jones well depth; molar absorption coefficient; vacuum permittivity | Permittivity always *ε*<sub>0</sub>; the other two are in different parts |
| *γ* | heat-capacity ratio; activity coefficient; surface tension | Activity coefficient always with a species label (*γ*<sub>B</sub>); surface tension in Section 6.4 only; heat-capacity ratio in Chapter 2 only (OS, 2026-11-22) |
| *Z* | compression factor; atomic number | Different parts |
| *S* | entropy; overlap integral; total spin quantum number | Different sections: entropy outside Part III, total spin quantum number in 18.4, overlap integral in 19.2 (OS, 2026-11-22) |
| *p* | pressure; momentum | Momentum only in Part III |
| *g* | degeneracy; *g*-factor | Degeneracy only in Part V; *g*-factor in Part IV, and *g*<sub>e</sub> from Section 17.3 on (OS, 2026-11-21) |
| *α* | expansion coefficient; reaction order; Hückel Coulomb integral; spin function and spin state; polarizability; Lagrange multiplier | Different sections: expansion coefficient in Part I, reaction order (with *β*) in Section 10.1, Coulomb integral and spin function in Part III, polarizability in Section 22.4, spin state in Chapter 24, Lagrange multiplier in Section 25.1 only (OS, 2026-11-22) |
| *β* | reaction order; Hückel resonance integral; spin function and spin state; 1/(*k*<sub>B</sub>*T*) | Different sections: reaction order in Section 10.1, resonance integral in 19.2 and 20.2, spin function in Part III and spin state in Chapter 24, 1/(*k*<sub>B</sub>*T*) in Part V (OS, 2026-11-22) |
| *σ* | Lennard-Jones size parameter; collision cross-section; Stefan–Boltzmann constant; width of a Gaussian; absorption cross-section; shielding constant; symmetry number | Different sections: size parameter in the practice of Sections 0.2, 15.3 and 26.1, collision cross-section in 1.2, 11.1 and 27.1, Stefan–Boltzmann constant in 13.2, Gaussian width in 14.2, absorption cross-section in 23.3, shielding constant in 24.2, symmetry number in Part V; never two in one section (OS, 2026-11-22; Stefan–Boltzmann constant OS, 2026-11-23) |
| *κ* | thermal conductivity; decay constant in a barrier; transmission coefficient | Thermal conductivity in Part II, decay constant (*κ*<sub>H</sub>, *κ*<sub>D</sub>) in Section 15.2, transmission coefficient (*κ*(H), *κ*(D)) in Part V; the isothermal compressibility always carries its subscript, *κ*<sub>*T*</sub> (OS, 2026-11-22) |
| *h* | Planck constant; order of a group | Order of a group in Chapter 21 only; Planck constant elsewhere (OS, 2026-11-21) |
| *θ* | Celsius temperature; contact angle; polar angle | Different sections: contact angle in Section 6.4, polar angle in Part III (from Section 16.3); Celsius temperature where needed elsewhere (OS, 2026-11-22) |
| *z* | charge number of the cell reaction; collision frequency; mole fraction in the whole two-phase system | Collision frequency in Section 1.2; *z*<sub>B</sub> (always with a species label) in the lever rule of Section 7.4; charge number in Chapter 9 (OS, 2026-11-22) |
| *L* | length of a box or stretch; angular momentum; total orbital angular momentum quantum number | Different sections: length in 15.1 (and other boxes), angular momentum (vector **L**) in 16.1, total orbital quantum number in 18.4 (OS, 2026-11-22) |
| *J* | rotational quantum number; total angular momentum quantum number | Rotational quantum number from Section 16.3 on; total angular momentum quantum number in Section 18.4 (OS, 2026-11-22) |
| *λ* | wavelength; mean free path | Different sections: mean free path in 1.2 and 12.1, wavelength elsewhere (OS, 2026-11-22) |
| *Λ* | quantum number of the axial orbital angular momentum of a linear molecule; thermal wavelength | Different parts: quantum number in Section 23.1, thermal wavelength in Part V (OS, 2026-11-22) |

## 9. Proposed symbols awaiting a decision

Writers propose symbols here (through their notes); the part editor decides them in one batch
per chapter (decided 2026-11-11), and decided symbols move into §3–7.

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *τ* | reduced temperature *T*/(1000 K) in heat-capacity fits | 2.3 | proposed |
| *c*<sub>0</sub> … *c*<sub>−2</sub> | coefficients of a heat-capacity polynomial (not *a*, *b*, which are van der Waals constants) | 2.3 | proposed |
