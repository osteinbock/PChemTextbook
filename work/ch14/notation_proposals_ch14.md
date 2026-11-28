# Chapter 14 notation proposals, one batch for the part editor

Chapter reader, 2026-11-15. Collected from the merged text of Sections 14.1–14.4 (`book/src/ch14_0N*.tex`)
and the four writer notes (`work/ch14/14-0N/draft/writer_note.md`). Format of `spec/notation.md` §9; the
part editor decides them in one batch, and decided symbols move into §5 (Part III). Symbols already listed
in `notation.md` (*Ψ*, *ψ*, *ψ*\*, *Ĥ*, *E*, *p*, *h*, *ħ*, *m*<sub>e</sub>, *a*<sub>0</sub>, *λ*, *ν*, vectors through
`\vect{}`) are used as listed and are not repeated here.

## Proposals

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *k* | angular wavenumber, 2π/*λ* (rate constant *k* is Part II only) | 13.1; used in 14.1–14.4 | proposed (also 13.1's batch) |
| *ω* | angular frequency; *E* = *ħω*, *ω* = *E*/*ħ* for a stationary state | 13.1, 13.2; 14.1 | proposed (also 13.1's batch) |
| *k*<sub>0</sub> | central wavenumber of a wave packet | 14.2 | proposed |
| *V*(*x*), *V*<sub>0</sub> | potential energy of the particle; a constant potential energy (Example 14.1, P items) (volume *V* is Part I only; the text says "potential energy", not "potential") | 14.1; used in 14.2, 14.3, 15.x | proposed |
| *m*, *m*<sub>p</sub> | mass of the particle (also the baseball in 14.4); proton mass (`constants.m_p`; notation.md §2 lists only *m*<sub>e</sub>) | 14.1, 14.4 | proposed |
| *E*<sub>k</sub> | kinetic energy, *p*²/2*m* | 13.4; used in 14.1 | proposed (13.4's proposal) |
| *z* = *a* + i*b*; Re *z*, Im *z* (upright, `\operatorname`); *z*\*; \|*z*\| | complex number, real and imaginary parts, conjugate, modulus (*a*, *b* van der Waals and *z* collision frequency are Parts I–II) | 14.1 | proposed |
| *z*<sub>1</sub>, *z*<sub>2</sub>, *w* | two complex numbers of the Quick example; a second complex number in P14 (14.1 only) | 14.1 | proposed (local) |
| *θ*, *θ*<sub>1</sub>, *θ*<sub>2</sub> | angle of a point in the complex plane, *z* = \|*z*\| e<sup>i*θ*</sup>, in radians (13.4 uses *θ* for a diffraction angle, another section) | 14.1 | proposed |
| *f*(*t*) | time factor e<sup>−i*Et*/*ħ*</sup> in Derivation 14.1 (fugacity *f* is Part I); *f*(*x*) as a test function in 14.4's Math note and P items | 14.1, 14.4 | proposed (local) |
| *E*<sub>1</sub>, *E*<sub>2</sub>; *ψ*<sub>1</sub>, *ψ*<sub>2</sub> | energies and wavefunctions of two states in Challenges (14.1, 14.2, 14.3) and C14 of 14.4 | 14.1–14.4 | proposed (local labels) |
| *P*, *P*(*a* ≤ *x* ≤ *b*) | a probability (steric factor *P* is Part II) | 14.2 | proposed |
| *N*, *N*<sub>2</sub> | normalization constant (counts of molecules are other parts) | 14.2; used in 14.3 | proposed |
| *σ* | width of the shared Gaussian wavefunction, Δ*x* = *σ* (collision cross-section *σ* is Chapters 1, 11, 12) | 14.2; used in 14.3, 14.4 | proposed |
| *b* | a fixed length in e<sup>−\|*x*\|/*b*</sup>, one sentence of 14.2 and P14 only (van der Waals *b* is Part I) | 14.2 | proposed (local) |
| *Â*, *B̂*; *A*, *B* | a general operator and a second one; the observable it belongs to (Helmholtz energy and absorbance *A* are other parts; the hat marks the operator) | 14.3; used in 14.4 | proposed |
| *a*<sub>*n*</sub>, *ψ*<sub>*n*</sub>, *ψ*<sub>*m*</sub> | eigenvalues and eigenfunctions, *Âψ*<sub>*n*</sub> = *a*<sub>*n*</sub>*ψ*<sub>*n*</sub>; *n*, *m* are indices, not quantum numbers (said in the text) | 14.3; used in 14.4 | proposed |
| *x̂*, *p̂*, *p̂*<sub>*x*</sub> | position operator (multiply by *x*); momentum operator −i*ħ* d/d*x*; its *x* component in three dimensions (one sentence) | 14.3 | proposed |
| *c*<sub>*n*</sub> | coefficients of a superposition *ψ* = Σ*c*<sub>*n*</sub>*ψ*<sub>*n*</sub> (speed of light *c* is not written as a symbol in 14.3 or 14.4; it is in 14.1's Challenge, a different section) | 14.3; used in 14.4 | proposed |
| *P*<sub>*n*</sub> = \|*c*<sub>*n*</sub>\|² | probability of the outcome *a*<sub>*n*</sub> | 14.3; Table 14.1 | proposed |
| ⟨*A*⟩, ⟨*x*⟩, ⟨*x*²⟩, ⟨*p*⟩, ⟨*p*²⟩, ⟨*E*⟩ | expectation value, ∫*ψ*\**Âψ* d*x*; the same brackets as the averages of 1.2 and 12.2 (said in the text) | 14.3; used in 14.4, 15.1 | proposed |
| *L* | length of a stretch holding whole wavelengths (plane-wave normalization, 14.3) and of a confining region (14.4); compatible with the box length of 15.1 | 14.3, 14.4 | proposed |
| [*Â*, *B̂*] = *ÂB̂* − *B̂Â* | commutator | 14.4; used in 16.2 | proposed |
| Δ*A* = (⟨*A*²⟩ − ⟨*A*⟩²)<sup>1/2</sup>; Δ*x*, Δ*p*, Δ*v* | spread (standard deviation) of an observable; Δ here is not a change (said once in 14.4) | 14.4; used in 15.1, 16.x | proposed |
| \|*ψ*⟩, ⟨*φ*\|, ⟨*φ*\|*ψ*⟩, ⟨*ψ*\|*Â*\|*ψ*⟩ | ket, bra, bracket (= ∫*φ*\**ψ* d*x*), expectation value; 14.4 only (the book keeps writing integrals) | 14.4 (outline decision 9) | proposed |
| *ϕ* (`\phi`) | a second wavefunction in a bracket; `\varphi` stays the fugacity coefficient of Part I and the azimuthal angle of Chapter 16 | 14.4 | proposed (local) |
| ***a***, ***b***, ***s*** (`\vect`), components *a*<sub>1</sub>, *a*<sub>2</sub>, *a*<sub>3</sub> | vectors of 14.4's Math note and its Challenge | 14.4 | proposed (local) |
| *u*, *w* | the two functions of the product rule and of integration by parts, as 0.2 writes them | 0.2; used in 14.3 | existing (0.2) |

## Points for the decision

1. **Spread against uncertainty.** 14.4 makes "spread" the term for Δ*A* and keeps "uncertainty" for the
   principle; 15.1 calls Δ*x* and Δ*p* "uncertainties" (flag C16). One term for the quantity is needed.
2. **Two uses of *a* in 14.4.** The eigenvalues *a*<sub>*n*</sub> (Table 14.1, last subsection) and the vector
   components *a*<sub>1</sub>, *a*<sub>2</sub>, *a*<sub>3</sub> (Math note) appear in one section, and *a*<sub>1</sub> can be
   read either way; *a*<sub>0</sub> is there too (Worked example). 16.2 writes the same dot product with
   components *a*<sub>*x*</sub>, *a*<sub>*y*</sub>, *a*<sub>*z*</sub> and cites 14.4 for it. Using *x*, *y*, *z* components
   in 14.4's Math note as well would remove the clash and match Chapter 16.
3. **Integration by parts.** 14.3 writes ∫*u* d*w* = *uw* − ∫*w* d*u* (0.2's letters); 15.1's Challenge writes
   ∫*u* d*v* = *uv* − ∫*v* d*u*. One form for Part III.
4. **Modulus markup.** 14.2 writes `\lvert\psi\rvert`, 14.1, 14.3 and 14.4 write `|\psi|` (flag C15); a
   decision for the chapter (or the book) keeps the MathML uniform.
5. **Bohr radius rounding.** 52.92 pm in 13.4 and 14.4, 52.9 pm in 14.2 and the Chapter 17 drafts
   (flag C6); not a symbol question, but one convention for Part III belongs with this batch.
6. **ħ printed.** Chapters 13–15 print *ħ* = 1.055 × 10⁻³⁴ J s; the Chapter 16 finals print 1.0546 and
   1.05457 (`s161-hbar-m`, `s163-hbar-m`) and the 18.2 draft 1.0547. Not Chapter 14's to fix; noted for the
   part editor.
7. **Not used:** *δ*<sub>*mn*</sub> (orthonormality is stated in words), an italic index *i* or *j* (indices are *m*,
   *n*), a `\braket` macro (brackets are written with `\langle`, `\vert`, `\rangle`).
