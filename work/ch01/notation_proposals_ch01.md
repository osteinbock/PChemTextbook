# Notation proposals, Chapter 1 Gases (one batch for the part editor)

Collected by the chapter reader, 2026-11-11, from the merged sources (`book/src/ch01_0*.tex`,
exercises, solutions) and the four writer notes (`work/ch01/01-0N/draft/writer_note.md`). Format
of `spec/notation.md` §9. Nothing here is decided; decided rows move into notation.md §3–8.
"Used in" gives the section where the symbol appears in the merged text.

## Symbols used in the text and not yet in notation.md

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *M* | molar mass; g mol⁻¹ in 1.1 (Worked example, E, P), kg mol⁻¹ in the 1.2 speed formulas (stated there) | 1.1, 1.2 (both writer notes); also 1.3, 1.4 in words | proposed |
| *m* | mass. Two uses: mass of a sample in 1.1 (*M* = *m*/*n*), mass of one molecule in 1.2 (*N*<sub>A</sub>*m* = *M*). Allowed by §8 (never in one section) but adjacent; see flag C14 | 1.1, 1.2 | proposed; decide whether 1.2 needs a distinct symbol |
| *n*<sub>B</sub> | amount of species B in a mixture | 1.1 (Eq. eq-ch01-ide-molefrac, Dalton's law) | proposed |
| *p*<sub>B</sub> | partial pressure of species B | 1.1 (writer note) | proposed |
| *y*<sub>B</sub> | mole fraction in a gas mixture. Not new: the existing row "mole fraction in a liquid, in a vapor" should read "in a liquid, in a gas or vapor" (packet 1.1 §4) | 1.1 (writer note) | row change proposed |
| *N* | number of molecules | 1.2 (writer note) | proposed |
| *N*/*V* | number density (a term, `\term{number density}`, no separate symbol) | 1.2 | proposed as written |
| *v*<sub>*x*</sub>, *v*<sub>*y*</sub>, *v*<sub>*z*</sub> | velocity components | 1.2 (writer note) | proposed |
| ⟨…⟩ | average over all molecules (⟨*v*²⟩, ⟨*v*<sub>*x*</sub>²⟩) | 1.2 (writer note) | proposed |
| *v*<sub>mp</sub>, *v*<sub>mean</sub>, *v*<sub>rms</sub> | most probable, mean and root-mean-square speeds; *v*<sub>mean</sub> = ⟨*v*⟩ | 1.2 (writer note) | proposed |
| *v*<sub>rel</sub> | mean relative speed, √2 *v*<sub>mean</sub> for one gas | 1.2 (writer note) | proposed |
| *f*(*v*) | Maxwell–Boltzmann distribution of speeds. Collision: *f* is fugacity in Chapter 5 (different chapter) | 1.2 (writer note) | proposed |
| *d* | collision diameter, italic (the differential d is upright; both appear in 1.2) | 1.2 (writer note) | proposed |
| *σ* | collision cross-section, π*d*². **Collision:** *σ* is the Lennard-Jones size parameter in notation.md §3 (Part I). Section 1.3 did not use the Lennard-Jones potential, so the two do not meet in Chapter 1, but both are Part I symbols | 1.2 (writer note) | needs a decision (keep *σ* here and qualify the Lennard-Jones *σ* where it first appears, or the reverse) |
| *z* | collision frequency. **Collisions:** *z* is the charge number in Chapter 9; *Z* (compression factor) follows in Section 1.3, and screen readers may voice *z* and *Z* alike (flag C15) | 1.2 (writer note) | needs a decision |
| *λ* | mean free path. Collision: wavelength in Part III (different part) | 1.2 (writer note) | proposed |
| *A* | area of a patch of wall, Derivation in 1.2 only. Collisions: Helmholtz energy (Part I, later chapters), pre-exponential factor (Part II), absorbance (Part IV); 1.1 avoided *A* by defining pressure in words | 1.2 (writer note) | proposed; alternative: spell out "area" |
| *t*, Δ*t* | time, short time interval (notation.md has only *t*<sub>1/2</sub>) | 1.2 (writer note) | proposed |
| *x*<sub>1</sub>, *x*<sub>2</sub>, *x* | dummy arguments in Math notes (exponential in 1.2; geometric series 1/(1 − *x*) in 1.3, with *x* = *b*/*V*<sub>m</sub> in 1.4); chosen to avoid *a*, *b* | 1.2 (writer note), 1.3, 1.4 | proposed |
| *x* = *V*<sub>m</sub>/(L mol⁻¹) | molar volume as a pure number in the van der Waals cubic (Worked example and problem exr-ch01-vdw-roots in 1.4). Packet 1.4 §4 asked for other letters to be proposed. Same section also uses *x* = *b*/*V*<sub>m</sub> and *x* = *V*<sub>m</sub> − *b* (flag C13) | 1.4 (text; not in the writer note) | proposed; needs a distinct letter or removal of the other two uses |
| *y*(*x*) | a generic smooth curve in the 1.4 Math note on maxima and inflection points. *y* without subscript; *y*<sub>B</sub> is the gas mole fraction | 1.4 (text) | proposed |
| exponent *n* in d(*x*<sup>*n*</sup>)/d*x* = *nx*<sup>*n*−1</sup> | power rule in Derivation 1.x (1.4); *n* is the amount of substance in the same section (flag C13) | 1.4 (text) | not proposed: recommend removing (write the two derivatives explicitly) |

## Terms without a symbol that need one name

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| amount density, 1/*V*<sub>m</sub> = *n*/*V* | amount of gas per volume, mol L⁻¹. 1.3 calls it "amount density"; 1.4 calls the same quantity "concentration" (line 37) and "density" (line 143, problem exr-ch01-vdw-estimate); flag C12. The 1.3 writer used no symbol (*ρ* only inside the compute script) | 1.3, 1.4 | needs a decision on the term; no symbol proposed |

## Already in notation.md and used as listed (no action)

*p*, *V*, *T*, *n*, *R*, *k*<sub>B</sub>, *N*<sub>A</sub>, *θ* (provisional, 1.1), *V*<sub>m</sub>,
*V*<sub>m</sub><sup>id</sup>, subscripts i and f, *Z*, *B*, *C*, *B*′, *C*′, *T*<sub>B</sub>, *a*, *b*,
*p*<sub>c</sub>, *V*<sub>c</sub> (a molar volume), *T*<sub>c</sub>, *Z*<sub>c</sub>, *p*<sub>r</sub>,
*V*<sub>r</sub>, *T*<sub>r</sub>, *v* (speed, Part I meaning). Section 1.4 introduces
(∂*p*/∂*V*<sub>m</sub>)<sub>*T*</sub> with the one-sentence explanation the packet asked for.
*a* and *b* are used only for the van der Waals constants throughout the chapter.
