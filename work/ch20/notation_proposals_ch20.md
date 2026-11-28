# Chapter 20 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch20_0N*.tex`), the four writer
notes (`work/ch20/20-0N/draft/writer_note.md`) and the deferred notation questions of the four editor
logs. Format of `spec/notation.md` §9. "From" names the section that uses the symbol (and the source of
the proposal); "Status" is proposed throughout. Items marked **decision** need a choice, not just an entry;
the related flags in `work/ch20/flags_chapter.json` are given in brackets.

## Orbitals and their labels

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *ψ*<sub>1</sub>, *ψ*<sub>2</sub>, …; *ψ*<sub>*i*</sub> | delocalized (molecular) orbitals of the whole molecule | 20.1, 20.2, 20.3 (writer 20.1; chapter-wide rule from 19.1) | proposed |
| *φ*<sub>1</sub>, *φ*<sub>2</sub>, *φ*<sub>±</sub> (`\varphi`) | localized orbitals: hybrids, bond orbitals, lone pairs | 20.1 (writer 20.1; 19.1 uses the same) | proposed |
| *χ*<sub>*j*</sub> (`\chi_j`), numeric index | atom-centered function in an LCAO: the 2p orbital on carbon *j* (20.2), a basis function (20.3) | 20.2, 20.3 (writers 20.2 and 20.3; editor 20.2, deferred question 2) | proposed. **Decision:** 19.2 writes the atomic orbitals *φ*<sub>A</sub>, *φ*<sub>B</sub>. Recommendation: *χ* for atom-centered basis functions in Chapter 20 (20.2 needs *φ* as 16.1's azimuth in its ring Challenge), *φ* for localized orbitals, *ψ* for molecular orbitals; 20.3 adds the clause 20.2 already has [C22]. Collision: *χ*<sub>M</sub>, Mulliken electronegativity, 19.4 (always with its subscript, another section) |
| *c*<sub>*j*</sub> | coefficient of *χ*<sub>*j*</sub> in an orbital | 20.2, 20.3 (19.2 writes *c*<sub>A</sub>, *c*<sub>B</sub>) | proposed |
| 1b<sub>1</sub>, 3a<sub>1</sub>, 1b<sub>2</sub>, 2a<sub>1</sub> (`$1\mathrm{b}_1$`) | water's valence orbitals, names only (numeral counts orbitals of one kind from the lowest; 1a<sub>1</sub> is O 1s) | 20.1, 20.3 (writer 20.1) | proposed; 20.3 types them as `1b$_1$` [C23]; group theory is Chapter 21's |
| s, p<sub>1</sub> (upright) | the oxygen 2s orbital and a 2p orbital along bond 1 inside a hybrid | 20.1 (writer 20.1) | proposed (orbital names, not quantities) |
| *f*<sub>s</sub> (`f_\mathrm{s}`) | s character (fraction of the s orbital) of a hybrid | 20.1 (writer 20.1) | proposed; chosen over the mixing parameter *λ* (wavelength); *f* is the fugacity in Part I only. 19.1 gives the same quantity as a percentage [C34] |
| *θ* | H–A–H bond angle | 20.1, 20.4 (writers 20.1, 20.4) | proposed (polar angle of Chapters 16–17 and Celsius *θ* of Part I do not appear there) |
| *I*(1b<sub>1</sub>), *I*<sub>*i*</sub> | ionization energy from a named orbital, from orbital *i* | 20.1, 20.3 (writers 20.1, 20.3; 19.3 and 19.4 write *I*) | proposed |

## Hückel model (20.2)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *α*, *β* | Coulomb and resonance integrals; both negative, size written \|*β*\| | 19.2, 19.4, 20.2 (writer 20.2; outline decision 9) | proposed. Collisions: spin functions *α*, *β* of 18.3 (Chapter 20 writes spin in words); *β* = 1/*k*<sub>B</sub>*T* (Part V); *α* expansion coefficient (Part I); *α* Gaussian exponent in Example 18.1 (see *ζ*); *α* rotation angle in Challenge chl-ch20-hyb-rotate (20.1) [C20]: rename that angle |
| ***H***, ***c*** (`\vect{H}`, `\vect{c}`) | Hückel matrix, column of coefficients | 20.2 (writer 20.2) | proposed; distinct from the operator *Ĥ* |
| **1** (`\mathbf{1}`, bold upright) | unit matrix | 20.2 (editor 20.2, deferred question 1, style S23) | proposed. **Decision:** record it in §1 as the one exception to `\vect` (no bold italic digit in Unicode); not *I*, the ionization energy |
| *H*<sub>*jk*</sub> | matrix element, atom indices *j*, *k* (italic) | 20.2 (writer 20.2) | proposed (18.1 writes *H*<sub>11</sub>, *H*<sub>12</sub>) |
| *x* = (*E* − *α*)/*β* | reduced energy of a Hückel determinant, *E* = *α* + *xβ* | 20.2 (writer 20.2) | proposed; mole fraction *x*<sub>B</sub> always carries a label |
| *E*<sub>π</sub> (`E_\pi`) | total π-electron energy | 20.2 (writer 20.2) | proposed |
| *N* | number of carbon atoms in a π system | 20.2 (writer 20.2) | proposed; in 20.3–20.4 *N* is the number of basis functions (other sections) |
| *n*; *m* | chain level index (*n* = 1, …, *N*, as 15.1's box) and ring index (*m* = 0, ±1, …, in the role of 16.1's *m*<sub>*l*</sub>) | 20.2 (writer 20.2) | proposed |
| *n* in 4*n* + 2 | number of filled degenerate pairs (rule's name) | 20.2 (writer 20.2) | proposed. **Decision:** meets the chain index *n* in the same section [C16]; state the rule in words or give the count another letter |
| *θ* = 2π*m*/*N* | phase step of the ring coefficients (Challenge solution only) | 20.2 | proposed (local) |

## Hartree–Fock and basis sets (20.3)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *ε*<sub>*i*</sub>, *ε*<sub>HOMO</sub> (`\varepsilon`) | orbital energy, orbitals numbered from 1 | 20.3 (writer 20.3) | proposed; Lennard-Jones *ε* (Part I), molar absorption coefficient *ε* (Part IV) in other parts; *ε*<sub>0</sub> always with its subscript |
| *F̂* (`\hat{F}`) | Fock operator | 20.3 (writer 20.3) | proposed; Faraday constant *F* (Part I) |
| *E*<sub>HF</sub> | Hartree–Fock total energy (20.4: in the complete-basis limit) | 20.3, 20.4 (writers 20.3, 20.4) | proposed |
| *E*<sub>h</sub> | hartree, used as a unit | 17.1 (defines it), 18.2, 19.2, 20.3, 20.4 (writer 20.3) | proposed for §2 or a units note; 20.3 should cite 17.1 [C12] |
| *ζ* | exponent of a Slater function (*a*<sub>0</sub><sup>−1</sup>) and of a Gaussian function (*a*<sub>0</sub><sup>−2</sup>) | 20.3 (writer 20.3) | proposed. **Decision:** Example 18.1 calls the Gaussian exponent *α*, and *ζ* is 17.3's spin–orbit coupling constant (a wavenumber) [C21]; recommendation: keep *ζ* in Chapter 20 with one clause naming 18.1's *α*, and list *ζ* in §8 |
| *N* | number of basis functions | 20.3, 20.4 (writers 20.3, 20.4) | proposed |
| *J* | repulsion energy of helium's two electrons in one orbital (Common misconception box and Challenge only) | 20.3 (writer 20.3) | proposed (local); *J* is the total angular momentum quantum number of 18.4 and the rotational quantum number of Part IV |
| *x*<sub>*n*</sub>, *g*, *g*′ | iterate and iteration function; *n* counts the rounds | 20.3 (writer 20.3) | proposed, inside the Math note and Practice items only (*n* is the principal quantum number elsewhere in Part III) |
| *r*<sub>12</sub> | distance between two electrons | 18.2, 20.3 (writer 20.3) | proposed |
| *x*<sub>c</sub>, *d* | center of the product of two Gaussians, distance between their centers (one display) | 20.3 (text, line 182) | proposed (local) |
| *K*<sub>a</sub> | acid ionization constant (Practice items) | 8.3, 20.3 | listed already in Part I usage; no change |

## Correlation, density functionals and computed properties (20.4)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *E*<sub>corr</sub> = *E* − *E*<sub>HF</sub> | correlation energy (negative); "within a basis" when basis-limited | 20.4 (writer 20.4) | proposed |
| *ρ*(***r***) (`\rho(\vect{r})`) | electron density | 20.4 (writer 20.4) | proposed; *ρ* is the mass density in 1.1 and the spectral energy density *ρ*(*λ*, *T*) in 13.2 (other sections) |
| *E*<sub>xc</sub>[*ρ*] | exchange–correlation functional; square brackets mark a functional | 20.4 (writer 20.4) | proposed |
| *t* ∝ *N*<sup>*b*</sup> | wall-clock time and the cost exponent *b* (Math note only) | 20.4 (writer 20.4) | proposed; *b* is a van der Waals constant in Part I |
| *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> | water's symmetric stretch, bend, antisymmetric stretch (spectroscopists' numbering) | 20.4 (writer 20.4) | proposed; check against Chapter 22's usage |
| *R*<sub>e</sub> | equilibrium O–H bond length | 19.1, 20.4 (writer 20.4) | proposed. **Decision** (editor 20.4, deferred question 1; science S13): *R* is also the gas constant in *RT* in the same section [C6]. Proposed §8 line: "*R* gas constant; *R*, *R*<sub>e</sub> internuclear distance, the bond length always with its subscript wherever *RT* appears in the section" |
| *D*<sub>e</sub> | atomization energy of a polyatomic molecule from the bottom of the well | 20.4 (editor 20.4, deferred question 1) | proposed. **Decision:** 19.1 defines *D*<sub>e</sub> as the well depth of a diatomic; for water it is twice a bond's size [C7]. Options: a separate symbol such as *D*<sub>e</sub><sup>at</sup> or Σ*D*<sub>e</sub>, or the name in words |
| Δ<sub>at</sub>*H*° | standard enthalpy of atomization | 20.4 (writer 20.4) | proposed: add "at" to the process subscripts of §1 (3.2 names the quantity in words only) |
| *E*<sub>0</sub> | zero-point energy, ½*hc*(*ν̃*<sub>1</sub> + *ν̃*<sub>2</sub> + *ν̃*<sub>3</sub>) | 15.3, 20.4 | proposed; *E*<sub>0</sub> is the true ground-state energy in 18.1's variation principle (other section); consider *E*<sub>zp</sub> if both ever meet |
| HF, MP2, CCSD, CCSD(T), B3LYP; method/basis | method names upright as text; level of theory written method/basis (B3LYP/cc-pVTZ) | 20.3, 20.4 (packets 20.3, 20.4) | proposed; basis names set two ways (`\mathord{\text{…}}` in 20.3, `\mbox{…}` in 20.4) [C24] |

## Notes for §8 (collisions inside Part III that Chapter 20 adds)

- *α*: Coulomb integral (19.2, 19.4, 20.2); spin function (18.3); Gaussian exponent (18.1); rotation angle (20.1 Challenge). Rename the last; 18.1's *α* is named in 20.3 by a clause.
- *β*: resonance integral (19.2, 19.4, 20.2); spin function (18.3); 1/*k*<sub>B</sub>*T* (Part V).
- *ζ*: spin–orbit coupling constant (17.3); Slater and Gaussian exponent (20.3).
- *χ*: atom-centered basis function (20.2, 20.3); Mulliken electronegativity *χ*<sub>M</sub> (19.4, with label).
- *φ*: localized orbital (19.1, 20.1); atomic orbital *φ*<sub>A</sub> (19.2); azimuthal angle (16–17, 20.2 Challenge).
- *n*: principal quantum number; chain index and 4*n* + 2 count (20.2, same section); iteration counter (20.3 Math note).
- *R*: gas constant; internuclear distance and *R*<sub>e</sub> (19.1, 20.4, same section in 20.4).
- *D*<sub>e</sub>: well depth of a bond (19.1); atomization energy of water (20.4).
- *N*: number of carbons (20.2); number of basis functions (20.3, 20.4); number of electrons in a Slater determinant (18.3).
- *J*: total angular momentum quantum number (18.4); helium's repulsion energy (20.3 box).
- *E*<sub>0</sub>: true ground-state energy (18.1); zero-point energy (15.3, 20.4).
