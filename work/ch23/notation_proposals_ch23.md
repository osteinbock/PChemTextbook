# Chapter 23 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged sources (`book/src/ch23_0*.tex` with their practice and
solution files), the three writer notes (`work/ch23/23-0N/draft/writer_note.md`) and the editor logs' deferred
notation items (23.1 only: "the notation proposals ... still open"; 23.2 and 23.3 defer none). Format of
`spec/notation.md` §9. "Used" says where the symbol prints; "Collision" names what it meets elsewhere in the book.

## Section 23.1 Electronic transitions in molecules

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| Σ, Π, Δ (upright), 2*S* + 1 as left superscript, g/u right subscript, + or − right superscript (`${}^{3}\Sigma_\mathrm{g}^{-}$`) | molecular term symbols | 23.1 (writer note; editor log deferred) | proposed. The upright Δ of a term meets the change Δ (ΔΛ, Δ*R*<sub>e</sub>, Δ*S*) in the same subsection; the text keeps them apart |
| *Λ* | quantum number of the component of the electrons' orbital angular momentum along the axis (0, 1, 2 for Σ, Π, Δ) | 23.1 | proposed. Note for the part editor: with unicode-math's default math style the book prints capital Greek upright, so $\Lambda$ looks like the upright labels Σ, Π, Δ; decide whether quantum-number capitals (Λ here, and *Φ*, *Π*, *Θ* elsewhere) stay upright book-wide |
| *M*<sub>Λ</sub> | total component of orbital angular momentum along the axis of one microstate (Challenge `chl-ch23-ele-o2terms`) | 23.1 | proposed (by analogy with 18.4's *M*<sub>*L*</sub>) |
| X; A, B, C; a, b, c (upright, before the term symbol) | state letters: ground state; excited states of the ground state's multiplicity; states of the other multiplicity | 23.1 | proposed. Upright A against italic absorbance *A*: the text says so in one sentence |
| *v*′, *v*″, *R*<sub>e</sub>′, *R*<sub>e</sub>″, *ψ*<sub>*v*′</sub>, *ψ*<sub>*v*″</sub> | one prime for the upper state, two for the lower (spectroscopic convention) | 23.1 | proposed |
| Δ*R*<sub>e</sub> = *R*<sub>e</sub>′ − *R*<sub>e</sub>″ | displacement of the two potential minima | 23.1 | proposed |
| *λ*<sub>max</sub>, *ε*<sub>max</sub> | wavelength and molar absorption coefficient at a band maximum | 23.1 (also 15.1, 20.2) | proposed. Collision: 13.2's Wien law writes *λ*<sub>max</sub>*T* = *b* for the peak of a blackbody; same idea (wavelength of a maximum), different chapter |
| π\*, n (upright) | antibonding π orbital; nonbonding (lone-pair) orbital | 23.1 | proposed. Upright n against the italic principal quantum number *n*: said once in the text |
| *s* | exponent *μω*(Δ*R*<sub>e</sub>)²/2*ħ* of Eq. 23.fc00 (Challenge `chl-ch23-ele-progression` only) | 23.1 | proposed as a local symbol, or write it out. Collision: *s* is the spin quantum number (§5) |
| *a*, *d* | *μω*/*ħ* and Δ*R*<sub>e</sub> inside Challenge `chl-ch23-ele-gauss` | 23.1 | local to one Challenge, defined there; the Challenge itself notes the clash with 15.3's *a* |

No letter for the Franck–Condon factor (written as the squared integral, as the packet asked). The upright
state label A and italic *A* (absorbance) both occur in Part IV; 22.1 owns *A*.

## Section 23.2 Fluorescence and phosphorescence

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| S<sub>0</sub>, S<sub>1</sub>, S<sub>2</sub>, T<sub>1</sub> (upright) | ground singlet, excited singlets, lowest triplet of a polyatomic molecule (labels) | 23.2 | proposed. Collisions: italic total spin *S* (18.4, used as Δ*S* = 0 in the same section; see flag C17), temperature *T*, and Chapter 24's italic relaxation times *T*<sub>1</sub>, *T*<sub>2</sub> |
| *k*<sub>F</sub>, *k*<sub>IC</sub>, *k*<sub>ISC</sub>, *k*<sub>q</sub>, *k*<sub>T</sub> | rate constants of fluorescence (radiative), internal conversion, intersystem crossing, quenching (second order), energy transfer | 23.2 | proposed. *k*<sub>T</sub> (transfer) could be misread as *k* times *T* next to *k*<sub>B</sub>*T*; they do not meet in 23.2 |
| *τ*, *τ*<sub>0</sub>, *τ*<sub>D</sub>, *τ*<sub>DA</sub> | lifetime of the excited state; without quencher; donor alone; donor with acceptor | 23.2 (22.1 also uses *τ* for a level's lifetime) | proposed. Collision: *τ* is proposed in §9 for the reduced temperature of 2.3 (Part I only) |
| *Φ*<sub>F</sub>, *Φ*<sub>F,0</sub>, *Φ*<sub>T</sub> | fluorescence quantum yield (without quencher); efficiency (quantum yield) of energy transfer | 23.2 | proposed. Collision: *Φ* is the work function in 13.2 (different chapter) |
| *r*, *R*<sub>0</sub> | donor–acceptor distance; Förster distance | 23.2 | proposed. *R*<sub>0</sub> always with its subscript (gas constant *R*, bond length *R*<sub>e</sub>) |
| *λ*<sub>abs</sub>, *λ*<sub>em</sub>, *ν̃*<sub>abs</sub>, *ν̃*<sub>em</sub> | wavelength and wavenumber of the absorption and emission maxima | 23.2 | proposed |
| [Q], [S<sub>1</sub>] | concentrations of quencher and of excited molecules | 23.2 | covered by §3 ([B]) |
| *v*<sub>abs</sub> | rate of absorption, amount per volume and time (Challenge `chl-ch23-flu-steady` only) | 23.2 | proposed, or in words. Uses the rate symbol *v* of §4; *v* is the vibrational quantum number in 23.1, a different section |

Not used as symbols: *K*<sub>SV</sub> (written *k*<sub>q</sub>*τ*<sub>0</sub>, "often called the Stern–Volmer constant"); *E*
for the FRET efficiency (named once in words); *k*<sub>r</sub>, *k*<sub>nr</sub>.

## Section 23.3 Lasers and photochemistry

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *N*<sub>0</sub>, *N*<sub>1</sub>, *N*<sub>2</sub>, *N*<sub>3</sub>, *N* | populations of laser levels (number per unit volume), numbered upward from the ground level 0; *N* the total | 23.3 | proposed. Collision: *N*<sub>A</sub> in the same section. Note: level 1 is the upper laser level in the two- and three-level schemes and the lower laser level in the four-level scheme; the text states the roles in words each time |
| *k*<sub>p</sub>, *k*<sub>10</sub>, *k*<sub>21</sub>, *k*<sub>32</sub> | pump rate constant (upright p, proportional to the pump intensity) and first-order rate constants between levels | 23.3 | proposed |
| *Φ* | quantum yield of a reaction (product formed or reactant used per photon absorbed) | 23.3 | proposed (23.2 writes *Φ*<sub>F</sub>; 13.2's work function is another chapter) |
| *n*<sub>ph</sub> | amount of photons absorbed, in mol | 23.3 | proposed. 23.3 also uses *n* for the integer of the standing-wave condition (*nc*/2*L*, after Eq. 13.7) and *n*(reactant) for an amount; consider "a whole number *n*" in words there |
| *P* | power of a light source, W | 23.3 | proposed. Collision: steric factor *P* (11.1), pressure *p* (lowercase) |
| *σ* | absorption cross-section of one molecule, cm² (In practice box and `prc-ch23-las-column`) | 23.3 | proposed. Collisions: collision cross-section *σ* = π*d*² (1.2, the same idea), Lennard-Jones *σ* (Part I), σ orbitals (23.1), shielding constant *σ* (24.2), mirror plane σ (21.1); never two in one section |
| *l* (path length), *L* (mirror spacing) | as printed in 23.3 | 23.3 | **not recommended**: 22.1's Beer–Lambert law uses *L* for the path length; see flag C8 |
| *q*, *K* | photon flux (mol s⁻¹) and a first-order rate parameter in the solution of `chl-ch23-las-bleach` | 23.3 | **not recommended**: *q* is heat and the partition function, *K* the equilibrium constant; see flag C9 |
| *k*′ | pseudo-first-order rate constant of O-atom loss (`prc-ch23-las-oatom`) | 23.3 | **not recommended**: 10.1 writes the pseudo-first-order constant as *k*<sub>obs</sub> (Eq. 10.x, `eq-ch10-rat-pseudo`); use that form |
| *hν*, M | photon in a reaction equation; third body | 23.3 | standard shorthand (10.5's M), said once in the text |

## For the part editor

- Every symbol above prints in the merged chapter; none clashes inside one section except as noted (Δ in 23.1,
  *S* in 23.2, *n* and *L*/*l* in 23.3).
- The Part IV outline's decision 7 already lists *Φ* (quantum yield) and *R*<sub>0</sub>; the registry note
  (`work/ch23/registry_values.md`) adds *K*<sub>SV</sub>, which the text does not use.
