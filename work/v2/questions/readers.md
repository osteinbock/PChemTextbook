# Cross-chapter readers: questions for the editor-in-chief

Fix editor, 2026-11-22. Flags that would change a rule file are listed here with the exact proposed text; `spec/`
was not edited. No book text depends on them: in every case the two meanings never meet in one section, except
the one noted under σ. Locations are the readers'; spot-checked in `book/src`.

## 1. notation.md §8, collision rows (reader 0–9 C3, reader 10–20 C8, reader 21–27 R3, R13)

Replace the σ, κ and α rows and add rows for β, γ (extended), θ, z, L, S (extended), J, D (extended), λ and Λ:

| Symbol | Meanings | Rule |
| --- | --- | --- |
| *σ* | Lennard-Jones size parameter; collision cross-section; width of a Gaussian; absorption cross-section; shielding constant; symmetry number | Different sections: size parameter in the practice of Sections 0.2, 15.3 and 26.1, collision cross-section in 1.2, 11.1 and 27.1, Gaussian width in 14.2, absorption cross-section in 23.3, shielding constant in 24.2, symmetry number in Part V; never two in one section |
| *κ* | thermal conductivity; decay constant in a barrier; transmission coefficient | Thermal conductivity in Part II, decay constant (κ_H, κ_D) in Section 15.2, transmission coefficient (κ(H), κ(D)) in Part V; the isothermal compressibility always carries its subscript, *κ*<sub>*T*</sub> |
| *α* | expansion coefficient; reaction order; Hückel Coulomb integral; spin function and spin state; polarizability; Lagrange multiplier | Different sections: expansion coefficient in Part I, reaction order (with *β*) in Section 10.1, Coulomb integral and spin function in Part III, polarizability in Section 22.4, spin state in Chapter 24, Lagrange multiplier in Section 25.1 only |
| *β* | reaction order; Hückel resonance integral; spin function and spin state; 1/(*k*<sub>B</sub>*T*) | Different sections: reaction order in Section 10.1, resonance integral in 19.2 and 20.2, spin function in Part III and spin state in Chapter 24, 1/(*k*<sub>B</sub>*T*) in Part V |
| *γ* | heat-capacity ratio; activity coefficient; surface tension | Activity coefficient always with a species label (*γ*<sub>B</sub>); surface tension in Section 6.4 only; heat-capacity ratio in Chapter 2 only |
| *θ* | Celsius temperature; contact angle; polar angle | Different sections: contact angle in Section 6.4, polar angle in Part III (from Section 16.3); Celsius temperature where needed elsewhere |
| *z* | charge number of the cell reaction; collision frequency; mole fraction in the whole two-phase system | Collision frequency in Section 1.2; *z*<sub>B</sub> (always with a species label) in the lever rule of Section 7.4; charge number in Chapter 9 |
| *L* | length of a box or stretch; angular momentum; total orbital angular momentum quantum number | Different sections: length in 15.1 (and other boxes), angular momentum (vector **L**) in 16.1, total orbital quantum number in 18.4 |
| *S* | entropy; overlap integral; total spin quantum number | Different sections: entropy outside Part III, total spin quantum number in 18.4, overlap integral in 19.2 |
| *J* | rotational quantum number; total angular momentum quantum number | Rotational quantum number from Section 16.3 on; total angular momentum quantum number in Section 18.4 |
| *D* | diffusion coefficient; centrifugal distortion constant; well depth and dissociation energy | Distortion constant always with a tilde (*D̃*); well depth *D*<sub>e</sub> and dissociation energy *D*<sub>0</sub> always with their subscripts (Section 19.1) |
| *λ* | wavelength; mean free path | Different sections: mean free path in 1.2 and 12.1, wavelength elsewhere |
| *Λ* | quantum number of the axial orbital angular momentum of a linear molecule; thermal wavelength | Different parts: quantum number in Section 23.1, thermal wavelength in Part V |

And in §3–§7 the matching rows: §3 *z* (collision frequency, Section 1.2), *z*<sub>B</sub> (mole fraction of B in the
whole system, lever rule, Section 7.4), *γ* (surface tension, Section 6.4), *θ* (contact angle, Section 6.4);
§4 *α*, *β* (reaction orders, Section 10.1), *λ* (mean free path); §5 *κ* (decay constant, Section 15.2), *σ* (width
of a Gaussian, Section 14.2), *L*, *S*, *J* (total angular momentum quantum numbers, Section 18.4), *β* (resonance
integral), *D*<sub>e</sub>, *D*<sub>0</sub> (well depth, dissociation energy); *J* moves from §6 to §5 (rotational quantum
number from 16.3); §6 *α* (polarizability), *σ* (absorption cross-section, shielding constant), *Λ* (axial quantum
number), *α*, *β* (nuclear spin states). Default: add as written.

**One real collision found while checking:** the practice of Section 15.3 uses *σ* for the Lennard-Jones size
parameter (ch15_03_practice.tex:12) and, in another item, for the width of a Gaussian, *σ*² = ħ/(2*μω*)
(ch15_03_practice.tex:60). Each item defines its *σ*, but §8 says "never two in one section". Default: leave the
text and read the rule as one item; or rename the width in that item (for example *a*), your choice.

## 2. "(Concept)" label (reader 0–9 C5)

The D47 conceptual items carry "(Concept)" in Chapters 2 and 4–9 but not in 0, 1 and 3 (six items:
ch00_02_practice.tex:4, ch00_03_practice.tex:4, ch01_02_practice.tex:5, ch01_03_practice.tex:5,
ch03_01_practice.tex:5, ch03_03_practice.tex:5). formatting.md §10 allows the label "only where it helps".
The split runs through the rest of the book too: labeled in Chapters 2, 4–11, 13, 16, 18–20, 22 and 23, not in
0, 1, 3, 12, 14, 15, 17, 21 and 24–27 (by file; not checked item by item). Default: one choice for the whole
book, either the label on every conceptual item or on none. Not changed until you choose.
