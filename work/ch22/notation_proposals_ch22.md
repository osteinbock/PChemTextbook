# Chapter 22: notation proposals for the part editor (one batch)

Collected by the chapter reader, 2026-11-15, from the merged text (`book/src/ch22_0N*.tex`), the writer notes
(`work/ch22/22-0N/draft/writer_note.md`) and the editor logs (deferred notation questions only: 22.4's B5, the
isotope markup; no other notation question was deferred). Format of `spec/notation.md` §9. "Where" gives the
section(s) that print the symbol; "Collisions" names every other meaning in the book that I found. Rows marked
**decide** need a choice, not only an approval.

## Proposed symbols

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *I*, *I*<sub>0</sub> | transmitted and incident intensity (Beer–Lambert law); transmitted fraction *I*/*I*<sub>0</sub>, never *T* | 22.1 | proposed. Collides with moment of inertia *I* (Ch. 16, 22.2, 22.4) and nuclear spin *I* (Ch. 24): other sections |
| *L* | path length in the Beer–Lambert law | 22.1 | proposed. Also box length (15.1) and cavity length (23.3): other chapters |
| [J] | concentration of a generic absorbing species J (upright label) | 22.1 | **decide**: J is also the italic rotational quantum number in the same section; notation.md §3 already gives [B]. Recommend [B] (flag C12) |
| *N*<sub>u</sub>, *N*<sub>l</sub> | numbers of molecules in the upper and lower level (upright subscripts) | 22.1 | proposed |
| *δν̃*, *δν̃*<sub>D</sub>, *δν̃*<sub>L</sub> | line width (full width at half maximum); Doppler and lifetime widths | 22.1 (cited by 23.3, 24.3) | proposed. *δ* is the partial charge (19.4) and the chemical shift (Ch. 24) |
| *τ* | lifetime of a level (1/e time of its population) | 22.1 | proposed. d*τ* is the volume element in the same section (Eq. 22.2), and *τ* the relaxation time of 10.3 and the fluorescence lifetime of 23.2 |
| *v*<sub>*x*</sub> | velocity component along the beam (Doppler) | 22.1 | proposed. Vibrational *v* is kept out of that subsection by writing the levels in words |
| *m* | mass of one molecule (Doppler width) | 22.1 | proposed (not *μ*) |
| ***μ̂*** (`\hat{\vect{\mu}}`) | electric dipole moment operator | 22.1 | proposed (form of notation.md §1) |
| *ε*<sub>O,red</sub>, *ε*<sub>D,ir</sub> … | molar absorption coefficients of oxy- and deoxyhemoglobin at the red and infrared wavelength | 22.1 (C22.3) | proposed |
| [Hb] | total hemoglobin concentration | 22.1 (C22.3) | proposed |
| *s* | oxygen saturation (fraction of hemoglobin carrying oxygen) | 22.1 (C22.3) | **decide**: *s* is the spin quantum number (notation.md §5); words or *S*<sub>O2</sub> instead |
| *R* | ratio of the red to the infrared absorbance | 22.1 (C22.3) | **decide**: *R* is the gas constant (notation.md §2); recommend writing *A*<sub>red</sub>/*A*<sub>ir</sub> (flag C9) |
| *F̃*(*J*), *F̃*<sub>*v*</sub>(*J*) | rotational term *E*<sub>*J*</sub>/*hc* in cm⁻¹; the same for vibrational level *v* | 22.2, 22.4 | proposed |
| *F̃*(*J*, *K*) | terms of a symmetric rotor | 22.2 | proposed |
| *B̃*<sub>0</sub>, *B̃*<sub>1</sub>, *B̃*<sub>e</sub> | rotational constant in *v* = 0, in *v* = 1, at the bottom of the well (upright subscripts) | 22.2, 22.4 | proposed. Subscript 0 means *v* = 0 here but the band origin in *ν̃*<sub>0</sub> (22.4) |
| *r*<sub>0</sub>, *r*<sub>1</sub> | bond lengths from *B̃*<sub>0</sub> and *B̃*<sub>1</sub>, beside *r*<sub>e</sub> | 22.2, 22.4 | proposed |
| *C̃* | rotational constant about the symmetry axis of a symmetric rotor | 22.2 | proposed. Not the heat capacity *C* (Part I) or the third virial coefficient |
| *K* | quantum number of rotation about a symmetric rotor's axis | 22.2 | proposed. *K* is the equilibrium constant (Part I): other part |
| *N*<sub>*J*</sub> | population of rotational level *J* | 22.2 | proposed |
| *J*<sub>max</sub> | most populated rotational level (continuous estimate) | 22.2 | proposed |
| *cB̃*, *cD̃* | rotational and distortion constants in frequency units (no new letter) | 22.2 | proposed usage |
| *ν̃*<sub>e</sub> | harmonic wavenumber (15.3's *ν̃*; the *ω*<sub>e</sub> of data tables) | 22.3 | proposed |
| *x*<sub>e</sub>*ν̃*<sub>e</sub> | anharmonic constant in cm⁻¹ | 22.3 | proposed (*x*<sub>e</sub> is listed in §6) |
| *G̃*(*v*), Δ*G̃*(*v* + ½) | vibrational term in cm⁻¹ and level spacing | 22.3, 22.4 | proposed |
| *a* | Morse range parameter | 22.3 | proposed. van der Waals *a* (Part I): other part |
| ***μ***(*x*), ***μ***<sub>e</sub>, (d***μ***/d*x*)<sub>e</sub> | dipole moment as a function of the stretch *x* = *r* − *r*<sub>e</sub>, its value and slope at *r*<sub>e</sub> | 22.3 | proposed. Subscript e also in *x*<sub>e</sub>, *r*<sub>e</sub>, *D*<sub>e</sub> |
| *b*, *m* | intercept and slope of the Birge–Sponer line | 22.3 | proposed (local). *b* is the van der Waals constant and the Wien constant (13.2, 22.5), *m* a mass in 22.1 |
| f, i (upright) | labels of final and initial states in ***μ***<sub>fi</sub>, *ψ*<sub>f</sub>, *ψ*<sub>i</sub> | 22.1, 22.3 | proposed: state in §6 that the subscripts are upright labels |
| R(*J*), P(*J*), Q | lines and branches of a vibration–rotation band, letters upright (`\operatorname{R}`) | 22.4 | proposed. Gas constant *R* and steric factor *P* are italic, other chapters |
| *ν̃*<sub>0</sub> | band origin | 22.4 | proposed. 22.5 uses *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> as mode labels |
| *α*, *α*<sub>0</sub>, *α*<sub>1</sub> | polarizability (mean), and its mean value and amplitude of change during a vibration | 22.4 (22.5 in words) | proposed (outline decision 7). *α* is the expansion coefficient (2.5), Coulomb integral (19–20), spin function (18.3) |
| ***μ***<sub>ind</sub>, ***E***, ***E***<sub>0</sub> | induced dipole; electric field of the light and its amplitude (bold, `\vect`) | 22.4 | proposed; energy is not written *E* in 22.4 |
| Δ*ν̃* = *ν̃*<sub>in</sub> − *ν̃* | Raman shift (positive for Stokes lines); *ν̃*<sub>in</sub> the wavenumber of the incident light | 22.4 | proposed. Note *δν̃* (line width, 22.1) beside Δ*ν̃* |
| *ν*<sub>in</sub>, *ν*<sub>vib</sub> | frequencies of the light and of the vibration (induced-dipole display) | 22.4 | proposed |
| *m* = +1, 0, −1 | projection labels of a nuclear spin with quantum number 1 (C22.x) | 22.4 | proposed usage; nuclear spin quantum numbers otherwise in words, because *I* is 22.2's moment of inertia |
| *N* | number of atoms in 3*N* − 6 (`eq-ch22-nor-count`; 21.3 uses the same) | 22.5 | proposed. Populations *N*<sub>u</sub> (22.1), *N*<sub>*J*</sub> (22.2): other sections |
| *ν̃*<sub>1</sub>, *ν̃*<sub>2</sub>, *ν̃*<sub>3</sub> | normal-mode labels in the spectroscopists' numbering (CO<sub>2</sub>: *ν̃*<sub>2</sub> the bend), said to be labels | 22.5 | proposed (as 20.4) |
| *μ*<sub>OH</sub>, *μ*<sub>OD</sub> | reduced masses of the O–H and O–D pairs | 22.5 | proposed (§5 *μ* with upright subscripts) |
| *ν̃*<sub>max</sub> | peak of blackbody emission per unit wavenumber | 22.5 (P22.x) | proposed |
| *R* (gas constant) in *RT* | thermal energy per mole compared with a zero-point energy | 22.5 (C22.x) | **decide**: the packets' chapter rule says *R* never means the gas constant in Chapter 22 (flag C9) |

## Book-level question (deferred by the 22.4 editor, B5)

| Question | Options |
| --- | --- |
| One isotope markup for the book. Chapters 15, 16 and 22 write `\mathrm{H^{35}Cl}` (MathML: "H to the 35", mass number on the wrong atom) beside `^{12}\mathrm{C}^{16}\mathrm{O}` and `^{35}\mathrm{Cl_2}`; 24.1 writes `{}^{12}\mathrm{C}` | A macro such as `\isotope{35}{Cl}` → `{}^{35}\mathrm{Cl}`, used as `\mathrm{H}\isotope{35}{Cl}`, replaced mechanically in Chapters 15–24 (flag C8). Orchestrator decides |

## Already in notation.md and used as listed

*ν̃*, *B̃*, *D̃*, *J*, *v*, *x*<sub>e</sub>, ***μ***, ***μ***<sub>fi</sub>, *A*, *ε*, *μ* (reduced mass, plain), *k*<sub>B</sub>, *h*, *ħ*, *c*, *N*<sub>A</sub>, *T*. Degeneracy is never *g* in the chapter ((2*J* + 1) or words); g and u appear only as upright inversion labels (22.5).
