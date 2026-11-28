# Chapter 7 notation proposals (batch for the Part I editor)

Chapter reader, 2026-11-12. Collected from the merged text (`book/src/ch07_*.tex`) and the five
writer notes (`work/ch07/07-0N/draft/writer_note.md`). Every form below is used in the merged chapter
as listed; none is yet in `spec/notation.md` §3 or §8. Format of `spec/notation.md` §9. Chapter 8's
packets already rely on rows 1–3, 17–22 and 24 (b°, c°, γ±, ν±, z±, I, A_DH, μ_B° by state).

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| A, B (upright subscripts) | species labels: A the solvent or first component, B the solute or second; a named species takes its formula (*x*<sub>C<sub>6</sub>H<sub>6</sub></sub>, *γ*<sub>H<sub>2</sub>O</sub>). The upright label A is never the Helmholtz energy *A* | 7.1–7.5 | proposed |
| J (upright subscript) | running label in sums over components or ions: *G* = Σ<sub>J</sub>*n*<sub>J</sub>*μ*<sub>J</sub>, Σ<sub>J</sub>*y*<sub>J</sub> ln *y*<sub>J</sub>, *I* = ½Σ<sub>J</sub>*b*<sub>J</sub>*z*<sub>J</sub><sup>2</sup> (not *i*, which is "initial") | 7.1, 7.2, 7.5 | proposed |
| superscript \* | pure substance: *p*<sub>A</sub>\*, *μ*<sub>A</sub>\*(l), *V*<sub>m,A</sub>\*, *T*<sub>A</sub>\* (continues Chapter 6's *p*\*). Collision: complex conjugate *ψ*\* (§1), Part III only | 7.1–7.5 | proposed |
| *n*<sub>J≠B</sub> (subscript on a partial derivative) | the amounts of all components other than B, held fixed | 7.1 | proposed |
| *H*<sub>B</sub>, *V*<sub>B</sub>, generally *X*<sub>B</sub> | partial molar quantity of B (§1 rule written out); *G*<sub>B</sub> is not used, the partial molar Gibbs energy is *μ*<sub>B</sub> | 7.1 | proposed (clarifies §1) |
| *K*<sub>H</sub> in the form *p*<sub>B</sub> = *K*<sub>H</sub>*x*<sub>B</sub> | Henry's law constant, in bar, solute and solvent named in words; tabulated inverse forms (Sander's *H*<sup>cp</sup>) are converted in the script and get no symbol | 7.2 | proposed (fixes the convention of §3's *K*<sub>H</sub>) |
| *T*<sub>A</sub>\* | boiling or freezing point of pure A at the pressure in question, the transition named in words; the solution's is plain *T*. Never *T*<sub>b</sub>, *T*<sub>f</sub>, *T*<sub>m</sub> (beside Boyle *T*<sub>B</sub>, "final", "molar") | 7.3, 7.4 | proposed |
| Δ*T* | boiling-point elevation or freezing-point depression, defined positive in both cases, named in words at each use; never Δ*T*<sub>f</sub> | 7.3 | proposed |
| *K*<sub>b</sub>, *K*<sub>f</sub> | ebullioscopic and cryoscopic constants, K kg mol⁻¹, upright descriptive subscripts. Collisions: *K*<sub>b</sub> is also Section 8.3's base constant (never in one section); subscript f is "final" and Δ<sub>f</sub> "formation"; bare *K* is Chapter 8's | 7.3 | proposed |
| *M*<sub>A</sub> | molar mass of the solvent (species-labeled form of the *M* proposed in the Chapter 1 batch) | 7.3, 7.5 | proposed (depends on the Chapter 1 *M*) |
| *m*<sub>A</sub> | mass of the solvent (in *b*<sub>B</sub> = *n*<sub>B</sub>/*m*<sub>A</sub>). Collision: *m*<sub>e</sub> electron mass (§2), *m*<sub>*l*</sub> (Part III); different subscripts | 7.3 | proposed |
| *p*<sub>A</sub>\*(s, *T*), *p*<sub>A</sub>\*(l, *T*) | vapor pressure of pure solid and pure liquid A at *T*, phase first | 7.3 | proposed |
| *ρ* | mass density, in an equation (*c*<sub>B</sub> = *b*<sub>B</sub>*ρ*) | 7.3 (Chapter 6 batch) | proposed earlier; used once here |
| *z*<sub>A</sub> | overall mole fraction of A in a two-phase system (lever rule). Collisions: *z*<sub>+</sub>, *z*<sub>−</sub> (7.5), bare *z* (Chapter 9); never in one section | 7.4 | proposed (writer would keep it) |
| *n*(l), *n*(g) | amounts of substance in the liquid and in the vapor phase | 7.4 | proposed |
| *x*<sub>B</sub>(phase name) | composition of a named phase, *x*<sub>phenol</sub>(heptane-rich); never *α*, *β* or primes as phase labels | 7.4 | proposed |
| *F*, *C*, *P* | phase rule: degrees of freedom, number of components, number of phases. Collisions: *F* Faraday constant (§2, Chapter 9); *C* third virial coefficient (§3); *P* differs from *p* only by case, so prose writes "the number of phases *P*". The fixed-pressure form is written *F* = *C* − *P* + 1 with no new symbol | 7.4 | proposed |
| *b*° | standard molality, 1 mol kg⁻¹, so *a*<sub>B</sub> = *γ*<sub>B</sub>*b*<sub>B</sub>/*b*° is a pure number. Collision: van der Waals *b* (never in Chapter 7) | 7.5 (8.1, 8.3) | proposed |
| *c*° | standard concentration, 1 mol L⁻¹ (one clause in 7.5) | 7.5 (8.1) | proposed |
| *γ*<sub>+</sub>, *γ*<sub>−</sub>, *γ*<sub>±</sub> | single-ion and mean activity coefficients (within §3's labeled-*γ* rule) | 7.5 | proposed |
| *ν*<sub>+</sub>, *ν*<sub>−</sub>, *ν* = *ν*<sub>+</sub> + *ν*<sub>−</sub> | numbers of cations and anions per formula unit and their sum. Collisions: *ν*<sub>B</sub> signed stoichiometric number (§3, Chapter 8); bare *ν* frequency (Parts III–IV). **Decision needed:** the 7.5 packet both prescribes *ν* = *ν*<sub>+</sub> + *ν*<sub>−</sub> and says "never write a bare *ν*"; 7.5 uses the bare *ν* in Eq. eq-ch07-act-mean (exponent 1/*ν*) and in *ν RT* ln *γ*<sub>±</sub>, and 8.3's packet expects the same *ν*. Either accept the bare *ν* for Part I with this definition or rename it (for example *ν*<sub>±</sub>) | 7.5 | proposed, decision needed |
| *z*<sub>+</sub>, *z*<sub>−</sub>, *z*<sub>J</sub> | charge numbers of ions (IUPAC *z*<sub>B</sub>). Collisions: bare *z* electrons transferred (§3, Chapter 9); *z*<sub>A</sub> overall mole fraction (7.4) | 7.5 | proposed |
| *I* | ionic strength on the molality scale (IUPAC *I*<sub>*b*</sub>), mol kg⁻¹. Collisions: moment of inertia (Part IV), electric current (Chapter 9) | 7.5 | proposed |
| *A*<sub>DH</sub> | Debye–Hückel constant, dimensionless, with the law written in *I*/*b*° and log₁₀. Collision: Helmholtz *A* (the subscript stays) | 7.5 | proposed |
| *ε*<sub>r</sub> | relative permittivity of the solvent. Collisions: *ε* Lennard-Jones well depth (§3), *ε*<sub>0</sub> (§2), *ε* molar absorption coefficient (Part IV) | 7.5 | proposed |
| *μ*<sub>+</sub>, *μ*<sub>−</sub>, *μ*<sub>+</sub>°, *μ*<sub>−</sub>° | chemical potentials of the cation and anion of a salt (labels + and −, following *γ*<sub>+</sub>) | 7.5 | proposed |
| *r* | distance between two ions (local to one paragraph and one problem) | 7.5 | proposed (local) |
| *μ*<sub>B</sub>° by state | the standard chemical potential always refers to the standard state of the phase in question: pure ideal gas at *p*° (5.4, 7.2) or the solute's hypothetical ideal-dilute solution at *b*° (7.5). Text that switches states says so (flag C5) | chapter reader | proposed |
| log<sub>10</sub> | written `\log_{10}`, with ln *x* = (ln 10) log<sub>10</sub> *x* in one clause where the text switches (full Math note in 8.3) | 7.5 | convention |
| Antoine *A*, *B*, *C* | stay inside the compute scripts and are never printed (collide with Helmholtz *A*, virial *B*, *C* and the phase-rule *C*) | 7.2, 7.4 | convention |

Not proposed: *V*<sub>m</sub> for the molar volume of a mixture (§1 form), *G*<sub>i</sub>, *G*<sub>f</sub>
(§3 subscripts), *Π* (§3), *a*<sub>B</sub>, *γ*<sub>B</sub>, *b*<sub>B</sub>, *c*<sub>B</sub>,
*x*<sub>B</sub>, *y*<sub>B</sub> (§3), Δ<sub>mix</sub> (§1), all already listed. The van 't Hoff
factor has no symbol (7.3 names it in words).
