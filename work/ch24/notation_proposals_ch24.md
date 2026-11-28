# Chapter 24 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch24_0N*.tex`), the three writer
notes (`work/ch24/24-0N/draft/writer_note.md`, "Symbols" tables) and the three editor logs (no deferred
notation question in any of them; 24.3's deferred N7 is the Bohr magneton's precision, flag C4, and B4 the
index sort key, flag C9). Format of `spec/notation.md` §9. "Text" says where the symbol is printed; the
collision column names the other meanings in the book and whether they meet.

## Proposed for §6 (Part IV Spectroscopy)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *I*, *m*<sub>*I*</sub> | nuclear spin quantum number, its component quantum number (*m*<sub>*I*</sub> = *I*, …, −*I*) | 24.1 (writer note; text, Table 24.1); used in 24.3 (¹⁴N, ¹⁵N labels) | proposed. Collides with the moment of inertia *I* (Ch. 16, 22.2) and the ionization energy *I* (19.3–19.4); neither appears in Ch. 24 |
| *μ*<sub>N</sub> | nuclear magneton, *eħ*/2*m*<sub>p</sub> | 24.1 | proposed |
| *g*<sub>N</sub> | nuclear *g*-factor (nucleus in parentheses where needed) | 24.1 (text, Table 24.1) | proposed; fits §6's *g* row |
| *g*<sub>e</sub> | electron *g*-factor, printed with its CODATA minus sign | 17.3; used in 24.1, 24.3 | pending from the Part III batch (outline decision 7); Chapter 24 prints it the same way as 17.3 (−2.0023) |
| *γ* | magnetogyric ratio, rad s⁻¹ T⁻¹; *γ*/2π in MHz T⁻¹; *γ*(¹H) with a label when two nuclei appear | 24.1 (owner); 24.3 | proposed. Collides with the heat-capacity ratio *γ* (Ch. 2) and the activity coefficient *γ*<sub>B</sub> (Part I); different parts. The unit is printed two ways today (flag C2) |
| **μ**, *μ*<sub>*z*</sub> | magnetic moment and its component (as in 17.3) | 24.1, 24.3 | proposed for Ch. 24 only. Collides with the electric dipole **μ** of 22.1 and the reduced mass *μ* (15.3); 24.1 says so in a clause |
| **L** | the nuclear spin as a classical angular-momentum vector (**μ** = *γ***L**; components *L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub>, *L*<sub>⊥</sub> in C24.2) | 24.1 text and challenge chl-ch24-nuc-components | **withdrawn** (chapter editor, 2026-11-15, flag C16): replaced by **I** below. **L** stays the orbital angular momentum of Ch. 16–18 |
| **I** (`\vect{I}`), *I*<sub>*x*</sub>, *I*<sub>*y*</sub>, *I*<sub>*z*</sub>, *I*<sub>⊥</sub>, \|**I**\| | nuclear spin vector (**μ** = *γ***I**), its components and length in the classical precession argument; the italic *I* alone stays the nuclear spin quantum number | 24.1 text (precession) and chl-ch24-nuc-components | proposed (chapter editor, 2026-11-15, flag C16). Bold italic against italic keeps vector and quantum number apart; the length is written \|**I**\|, never *I* |
| *B*<sub>0</sub>, **B**<sub>0</sub> | static field of the magnet | 24.1; 24.2, 24.3 | proposed. *B* without subscript stays 17.3's field (used so in 24.3's EPR condition). Collides with the second virial coefficient *B* (Part I) and *B̃* (tilde); no meeting |
| **B**<sub>1</sub>, *B*<sub>1</sub> | radio-frequency field and its amplitude | 24.3 | proposed |
| *B*<sub>loc</sub> | local field at the nucleus (upright "loc") | 24.2 | proposed |
| *B*<sub>c</sub> | field at the center of an EPR pattern | 24.3 (Figure 24.6 caption only) | proposed |
| *ν*<sub>L</sub>, *ω*<sub>L</sub> | Larmor frequency, *γB*<sub>0</sub>/2π, and its angular frequency *γB*<sub>0</sub> | 24.1 (owner); 24.3 | proposed |
| α, β (upright) | nuclear spin states *m*<sub>*I*</sub> = +½, −½, as 18.3's spin functions | 24.1, 24.2 | proposed. α and β are also 19.2/20.2's Coulomb and resonance integrals and 22.4's polarizability *α* (italic); different chapters |
| *N*<sub>α</sub>, *N*<sub>β</sub>, *N* | populations of the two spin states and their total | 24.1 | proposed (22.1 writes *N*<sub>u</sub>, *N*<sub>l</sub> for upper and lower levels; both forms are clear) |
| *x* | Δ*E*/*k*<sub>B</sub>*T*, a local variable of the population argument (as 13.2's Math note) | 24.1 | local; no entry needed. *x* is a coordinate in 24.3's gradient (another section) |
| *σ*, *σ*<sub>ref</sub> | shielding constant (dimensionless) and that of the reference | 24.2 | proposed. Collides with the Lennard-Jones size and the collision cross-section (Part I, 11.1), the mirror plane *σ* of Ch. 21 (the next-but-two chapter, cited by 24.2 for symmetry operations without its symbol), the symmetry number (Part V) and 14.2's Gaussian width; none in 24.2 |
| *δ* | chemical shift, ppm (written as a word after the number) | 24.2 (owner); 24.3 | proposed. Collides with 19.4's partial charge *δ* and 22.1's line width *δν̃* (the symbol *δ* as a "small width" prefix); different chapters |
| *ν*<sub>ref</sub> | frequency of the reference (TMS) protons | 24.2 | proposed (*ν*<sub>0</sub>, listed in the packet, was not needed) |
| *J*, ³*J*<sub>HH</sub> | spin–spin coupling constant in Hz, bond count as a left superscript | 24.2 | proposed. Collides with the rotational quantum number *J* (Ch. 16, 22) and the total angular momentum quantum number *J* (17.3, 18.4); different chapters |
| *n* | number of equivalent neighbors in the *n* + 1 rule (and in EPR hyperfine patterns) | 24.2, 24.3 | proposed (amount of substance absent) |
| *r* | number of neighbors in state β in the binomial count *n*!/[*r*!(*n* − *r*)!] | 24.2 Math note | local; the packet's *k* was avoided because *k* is the exchange rate constant in the same section (good). *r* is 23.2's distance (another chapter) |
| Δ*ν* | separation of two lines in hertz | 24.2; 24.3 (challenge chl-ch24-pul-resolve) | proposed |
| *k*, *k*<sub>c</sub> | first-order exchange rate constant; its value at coalescence | 24.2 | *k* listed (§4); *k*<sub>c</sub> proposed. A, B (upright) name the two sites once, in words |
| **M**, *M*<sub>0</sub>, *M*<sub>*z*</sub>, *M*<sub>*xy*</sub> | net magnetization (per unit volume), its equilibrium value, components along and across the field | 24.3 | proposed. Collides with the molar mass *M* (Part I), the third body M (upright, 10.5, 23.3) and 18.4's *M*<sub>*L*</sub>, *M*<sub>*S*</sub>; different chapters. The source writes *M*<sub>\mathit{xy}</sub> (italic *xy*), consistent with *M*<sub>*z*</sub> |
| *x*′, *y*′, *z* | axes of the rotating frame | 24.3 | proposed (23.1's primes for upper states are another chapter) |
| *θ* | flip angle of a pulse, *γB*<sub>1</sub>*t*<sub>p</sub> | 24.3 | proposed. 24.1 uses *θ* for the angle between moment and field, 16.3 for the polar angle, notation §1 provisionally for Celsius temperature; within Ch. 24 the two uses are the same geometric angle, so no conflict |
| *t*<sub>p</sub> | pulse duration (upright p) | 24.3 | proposed |
| *T*<sub>1</sub>, *T*<sub>2</sub> | longitudinal and transverse relaxation times, never without the subscript | 24.3 | proposed (outline decision 7). Collides with 23.2's upright state label T<sub>1</sub> (another chapter, upright against italic) and with temperature *T*; 24.3 avoids printing a temperature symbol |
| *T*<sub>1,w</sub>, *T*<sub>1,g</sub> | *T*<sub>1</sub> of white and gray matter | 24.3 (challenge chl-ch24-pul-optimum only) | local |
| *S*(*t*), *S*<sub>0</sub> | free-induction-decay signal and its starting amplitude | 24.3 | proposed. Collides with entropy *S* (Part I), the overlap integral *S* (Part III) and, nearest, 23.2's upright singlet labels S<sub>0</sub>, S<sub>1</sub> (the chapter before); consider *s*(*t*) or a word if the part editor prefers |
| *F*(*ν*) | Fourier (cosine) transform of *S*(*t*) | 24.3 | proposed. Collides with the Faraday constant *F* (Part I); no meeting |
| d*B*/d*x* | field gradient | 24.3 | no new letter needed |
| *g* | EPR *g*-value of a radical, a positive number | 24.3 | fits §6's *g* row ("nuclear or electron *g*-factor"); suggest adding "*g*-value (EPR, positive)" to that row |
| *a*, *a*<sub>1</sub>, *a*<sub>2</sub> | hyperfine coupling constant (mT); two such constants in C24 | 24.3 | proposed. Collides with the van der Waals *a* and activity *a*<sub>B</sub> (Part I); different parts |

## Collisions to add to §8

| Symbol | Meanings | Rule (proposed) |
| --- | --- | --- |
| *γ* | heat-capacity ratio; activity coefficient; magnetogyric ratio | Activity coefficient always *γ*<sub>B</sub>; heat-capacity ratio Ch. 2 only; magnetogyric ratio Ch. 24 only |
| *σ* | Lennard-Jones size; cross-section; mirror plane; symmetry number; shielding constant | Never two in one section (as outline decision 7 says) |
| *δ* | partial charge (19.4); chemical shift (24.2–24.3); line-width prefix *δν̃* (22.1) | Different chapters |
| *J* | rotational and total angular momentum quantum numbers; coupling constant | Coupling constant only in Ch. 24, in Hz, often with ³*J*<sub>HH</sub> |
| *I* | moment of inertia; ionization energy; nuclear spin quantum number | Nuclear spin quantum number only in Ch. 24 |
| *T*<sub>1</sub> | relaxation time (italic *T*); triplet state T<sub>1</sub> (upright) | Typography keeps them apart; never in one section |
| *S*<sub>0</sub> | FID amplitude (italic, 24.3); singlet ground state S<sub>0</sub> (upright, 23.2) | As above, or rename the amplitude |
| **L** | orbital angular momentum; nuclear spin vector in 24.1 | Resolved: 24.1 now writes the nuclear spin vector **I** (flag C16) |
| *M* | molar mass; magnetization components (*M*<sub>0</sub>, *M*<sub>*z*</sub>) | Different parts |
