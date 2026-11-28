# Chapter 19 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch19_0N*.tex`) and the four
writer notes (`work/ch19/19-0N/draft/writer_note.md`); the finals carry no separate editor notes on
notation. Format of `spec/notation.md` §9. "Text" gives the first printed use. Rows marked
**decide** need a choice, not only an entry; the related flags in `work/ch19/flags_chapter.json`
are named in brackets.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *R* | internuclear distance (also the vector **R** between two charges in 19.4, `\vect{R}`) | 19.1 (`eq-ch19-pai-curve`); 19.2–19.4 | proposed; collides with the gas constant *R*, which no Chapter 19 section uses (thermal energies are written *N*<sub>A</sub>*k*<sub>B</sub>*T*) |
| *R*<sub>e</sub> | equilibrium bond length, the minimum of *V*(*R*) | 19.1; all four | proposed; 15.3 writes *r*<sub>e</sub> and *V*(*r*) for the same quantity, and 19.1 says so in one sentence ("It is the *r*<sub>e</sub> of Section 15.3") |
| *V*(*R*) | potential-energy curve of a diatomic molecule | 19.1 (`eq-ch19-pai-curve`) | proposed (15.3: *V*(*r*)) |
| *V*<sub>±</sub>(*R*) | bonding and antibonding curves of H<sub>2</sub><sup>+</sup>, *E*<sub>±</sub> plus the nuclear repulsion | 19.2 | proposed |
| *E*<sub>el</sub>(*R*) | electronic energy for fixed nuclei | 19.1 (`eq-ch19-pai-curve`) | proposed |
| *D*<sub>e</sub> | well depth below the separated atoms | 19.1; all four | proposed; *D* is the diffusion coefficient (Part II) and *D̃* the distortion constant (Part IV) |
| *D*<sub>0</sub> | dissociation energy from the lowest vibrational level | 19.1; all four | proposed |
| *E*<sub>0</sub> | zero-point energy (*D*<sub>e</sub> = *D*<sub>0</sub> + *E*<sub>0</sub>) | 15.3, 19.1 | in use in 15.3; note that 18.1 writes *E*<sub>0</sub> for the true ground-state energy (no section uses both) |
| *k*<sub>f</sub> | force constant | 15.3, 19.1 | in use (outline decision 9) |
| *x*<sub>e</sub> with *ν̃* | anharmonicity, written *x*<sub>e</sub>*ν̃* beside the harmonic wavenumber *ν̃* | 19.1 (`chl-ch19-pai-d2`), 19.2 (note of `tab-ch19-lca-ladder`) | *x*<sub>e</sub> is listed (§6); **decide**: 19.3 writes *ω*<sub>e</sub> and *ω*<sub>e</sub>*x*<sub>e</sub> for the same constants (`prc-ch19-dia-vib`, `chl-ch19-dia-states`), while *ω* is the angular frequency of 15.3 [C06] |
| *φ*<sub>A</sub>, *φ*<sub>B</sub>; *φ*<sub>A</sub>(1)*φ*<sub>B</sub>(2) | atom-centered orbitals, electrons labeled 1, 2, nuclei A, B upright (LaTeX `\varphi`) | 19.1 (`eq-ch19-pai-vb`), 19.2–19.4 | proposed; same glyph as the azimuthal angle *φ* of 16.2–17.3 and the fugacity coefficient of Part I (never in one section); 17.2 and 18.3 write the atomic orbital as *ψ*<sub>1s</sub>. The convention ("*φ* on one atom, *ψ* of the molecule") is stated in 19.2, after 19.1 has used it [C18] |
| *φ*<sub>1</sub> … *φ*<sub>4</sub> | sp<sup>3</sup> hybrids | 19.1 | proposed |
| *ψ*<sub>+</sub>, *ψ*<sub>−</sub> | bonding (sum) and antibonding (difference) orbital | 19.2 (`eq-ch19-lca-psi`) | proposed |
| *E*<sub>+</sub>, *E*<sub>−</sub> | their energies; *E*<sub>+</sub> is the bonding (lower) level, the subscript following the sign before *β* | 19.2 (`eq-ch19-lca-epm`), 19.4 (`eq-ch19-pol-levels`) | **decide**: 18.1 writes *E*<sub>±</sub> = mean ± root with *E*<sub>−</sub> the lower root; 19.4 writes the same formula with the labels the other way round and no note [C01] |
| *c*<sub>A</sub>, *c*<sub>B</sub> | LCAO coefficients | 19.2, 19.4 | proposed (18.1: *c*<sub>1</sub>, *c*<sub>2</sub>) |
| *S* | overlap integral | 19.2 | listed (§5) |
| *α* (*α*<sub>A</sub>, *α*<sub>B</sub>) | Coulomb integral, defined with the electronic Hamiltonian (no nuclear repulsion) | 19.2 (`eq-ch19-lca-alpha`), 19.4 | proposed (outline decision 9). Within Part III *α* is also 18.1's variational exponent and 18.3's spin function, and *α* the fine-structure constant in 17.3; Part I: expansion coefficient. No section meets two |
| *β* | resonance integral (19.2 computed; 20.2 fitted) | 19.2 (`eq-ch19-lca-beta`), 19.4, 20.2 | proposed (outline decision 9). Also 18.3's spin function and Part V's 1/*k*<sub>B</sub>*T*. Spins in Chapter 19 are written as arrows [C04] |
| Δ*α* | *α*<sub>A</sub> − *α*<sub>B</sub> > 0, B the atom with the lower level | 19.4 | proposed |
| *r*<sub>A</sub>, *r*<sub>B</sub> | electron–nucleus distances (upright labels) | 19.2 | proposed |
| *E*<sub>h</sub> | hartree | 17.1 (defined), 19.2, 20.3 | in use since 17.1; add to §2 or §5 |
| *E*<sub>1s</sub> | energy of the hydrogen 1s orbital, −*E*<sub>h</sub>/2 | 19.2 | proposed |
| *Z*<sub>eff</sub> | effective nuclear charge, as a varied 1s exponent | 18.2, 19.2 | in use (outline decision 9) |
| *W* | ½(Δ*α*<sup>2</sup> + 4*β*<sup>2</sup>)<sup>1/2</sup>, shorthand inside one derivation step | 19.4 | **decide**: not needed; collides with *W*, the number of microstates (Part V); a word or the root itself would do [C26] |
| *x* | 4*β*<sup>2</sup>/Δ*α*<sup>2</sup>, the small quantity of the expansion | 19.4 | local; fine as a dummy variable |
| *h* (step) | spacing of three points in a finite-difference curvature | 19.1 (Math note, `prc-ch19-pai-curv`, `chl-ch19-pai-vbcurve`) | **reject**: *h* is the Planck constant (§2), used in the same section [C05]; suggest Δ*R* |
| *θ* | bond angle (table heading *θ*/°) | 19.1 | proposed; also the polar angle (16–17) and, provisionally, Celsius temperature (Part I) |
| σ, π (upright) | bond and orbital labels | 19.1, 19.3 | proposed; upright label, against the italic collision cross-section *σ* of Part I and 11.1 |
| 1σ<sub>g</sub>, 1σ<sub>u</sub>, 2σ<sub>g</sub>, 2σ<sub>u</sub>, 3σ<sub>g</sub>, 3σ<sub>u</sub>, 1π<sub>u</sub>, 1π<sub>g</sub> | homonuclear orbital labels, g and u upright, numbered upward from the 1s pair; general-chemistry names σ2s, σ\*2s, … given once | 19.3 | proposed |
| 1π, 5σ (no g/u) | heteronuclear orbital labels, counted from the lowest, core included | 19.4 | proposed |
| (2σ<sub>g</sub>)<sup>2</sup>(2σ<sub>u</sub>)<sup>2</sup>… | molecular configurations, one orbital per parenthesis | 19.3 | proposed (18.3 writes atomic configurations without parentheses) |
| bond order | in words only, `eq-ch19-dia-order` | 19.3 | no symbol (good) |
| *I*, *I*(X) | ionization energy of species X | 19.3 (`ex-ch19-dia-ions`), 19.4, 20.1 (table heading) | proposed; collides with the moment of inertia *I* (16.x, 17.1 *I* = *μr*<sup>2</sup>); note that 18.2 writes the energy to remove an electron as *E*<sub>b</sub> [C27] |
| *E*<sub>ea</sub>, *E*<sub>ea</sub>(X) | electron affinity | 19.4 | proposed (IUPAC) |
| *E*<sub>k</sub> | kinetic energy of a photoelectron, *E*<sub>k</sub> = *hν* − *I* | 19.3 (`eq-ch19-dia-pes`) | in use (13.2 writes *E*<sub>k,max</sub>) |
| *T*<sub>e</sub> | term energy of an ion state (minimum above minimum) | 19.3 (`chl-ch19-dia-states` only, defined in words) | proposed; *T* is temperature elsewhere |
| *χ*, *χ*<sub>M</sub> | electronegativity; Mulliken electronegativity | 19.4 | proposed; *χ* names basis functions in 20.3 (different section) |
| Δ | Pauling's bond-energy excess, D<sub>0</sub>(AB) − ½[D<sub>0</sub>(AA) + D<sub>0</sub>(BB)] | 19.4 | **decide**: a bare Δ sits in the same section as Δ*α*; the writer suggests Δ<sub>P</sub> [C26] |
| **μ**, *μ* | dipole moment (bold vector, `\vect{\mu}`) and its size (italic) | 19.4 | **μ** listed (§6); the italic magnitude collides with the reduced mass *μ* (§8), absent from 19.4; the text says so once |
| *μ*<sub>ion</sub> | ionic limit *eR* | 19.4 | proposed |
| *δ* | partial charge as a fraction of *e* (charges ±*δe*) | 19.4 | proposed; chemical shift *δ* in Part IV |
| D (upright) | the debye, 3.335641 × 10<sup>−30</sup> C m | 19.4 | proposed as a unit; keep apart from *D*<sub>0</sub>, *D*<sub>e</sub> |
| ↑, ↓ | spin up, spin down, in spin functions ↑(1)↓(2) − ↓(1)↑(2) | 19.1, 19.3 (figure) | **decide**: 18.3 writes the same function as *α*(1)*β*(2) − *β*(1)*α*(2); arrows avoid the clash with the integrals *α*, *β*, but 19.1 needs one clause saying they are 18.3's *α* and *β* [C04] |

## Collisions to add to §8

| Symbol | Meanings | Rule proposed |
| --- | --- | --- |
| *α*, *β* | Coulomb and resonance integrals (19–20); spin functions (18.3); variational exponent *α* (18.1); fine-structure constant *α* (17.3); expansion coefficient *α* (Part I); *β* = 1/*k*<sub>B</sub>*T* (Part V) | never two in one section; Chapters 19–20 write spins as arrows or in words |
| *φ* | atomic orbital (19–20); azimuthal angle (16–17); fugacity coefficient (Part I) | never two in one section |
| *E*<sub>±</sub> | 18.1: roots of the 2 × 2 problem, *E*<sub>−</sub> lower; 19.2, 19.4: *E*<sub>+</sub> bonding (lower) | one convention for Part III, or a note at every use that departs from 18.1 |
| *R* | internuclear distance (Part III–IV); gas constant | no gas constant in a section that uses *R* as a distance |
| *I* | ionization energy (19–20); moment of inertia (16–17) | different sections |
| *χ* | electronegativity (19.4); basis function (20.3) | different sections |
| *δ* | partial charge (19.4); chemical shift (Part IV) | different parts |
| *W* | (if kept) a shorthand in 19.4; number of microstates (Part V) | better not kept |
| *h* | Planck constant; never a step size | step written Δ*R* (or Δ*x*) |
