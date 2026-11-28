# Chapter 13 notation proposals (one batch for the part editor)

Chapter reader, 2026-11-15. Collected from the merged text (`book/src/ch13_0N*.tex`) and the four writer
notes (`work/ch13/13-0N/draft/writer_note.md`). The format is that of `spec/notation.md` §9. Symbols
already listed in `spec/notation.md` (λ, ν, ν̃, c, h, ħ, e, k_B, N_A, m_e, a_0, p, E, T, C_V,m, C_p,m)
are left out. "From" gives the section that introduces the symbol; "also" gives the other sections that
use it.

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *T* | period of a wave (13.1 only; no temperature appears there; from 13.2 on the period is written 1/*ν* or in words) | 13.1 | proposed |
| *v* | speed of a wave or of a particle (as for molecular speeds in 1.2); *c* for light only | 13.1; also 13.4 | proposed |
| *ω* | angular frequency 2π*ν*, in rad s⁻¹ (outline decision 9) | 13.1; also 13.2 | proposed |
| *k* | angular wavenumber 2π/*λ*, in m⁻¹ (or nm⁻¹); *p* = *ħk*; never meets the rate constant (13.1 says so once) | 13.1; also 13.4 | proposed |
| *y*(*x*, *t*) | displacement of a wave at position *x* and time *t* | 13.1 | proposed |
| *A* | amplitude (Helmholtz energy, pre-exponential factor and absorbance do not appear in Chapter 13) | 13.1 | proposed |
| *L* | length of a string held at both ends, as 15.1's box length (*λ* = 2*L*/*n*) | 13.1 | proposed; 13.4 also writes *L* for the distance from the slits to a screen (one sentence): flag C11 suggests words there |
| *n* | a counting integer, said each time: half-wavelengths on a string and wavelengths in a path difference (13.1); steps of *hν*, *E* = *nhν* (13.2); the label of a hydrogen line or level, *n* = 3, 4, … (13.3); the order of a fringe or diffracted beam, *n* = 0, ±1, … (13.4) | 13.1; also 13.2–13.4 | proposed (the amount of substance does not appear; the principal quantum number not before Chapter 17) |
| *n*₁, *n*₂ | the two whole numbers of a difference of terms, 1/*n*₁² − 1/*n*₂² (Math note) | 13.3 | proposed |
| Δ*s*, *s*₁, *s*₂ | path difference and the distances from two sources | 13.1 | proposed (13.4 keeps the path difference in words) |
| Δ*ν*_Cs | cesium-133 hyperfine frequency (the SI's defining constant) | 0.1; also 13.1 | already printed in Table 0.2; add to §2 |
| *ρ*(*λ*, *T*), *ρ*(*ν*, *T*) | spectral energy density per unit wavelength and per unit frequency, said once to be different functions with different peaks (*ρ* is the mass density only in Parts I–II) | 13.2 | proposed |
| *b* | Wien constant, *λ*_max*T* = *b* (CODATA's symbol; the per-frequency peak is written 2.821*k*_B*T*/*h*, with no *b*′); the van der Waals and Langmuir *b* are in other parts | 13.2 | proposed (registry flag N7) |
| *λ*_max, *ν*_max | wavelength and frequency of a spectral peak (upright max) | 13.2 | proposed |
| *T*_eff | effective temperature of a star (upright eff) | 13.2 | proposed |
| *Φ* | work function (capital phi; *φ* is the fugacity coefficient and, from Chapter 16, the azimuthal angle) | 13.2 | proposed |
| *ν*₀, *λ*₀ | threshold frequency and threshold wavelength of the photoelectric effect | 13.2 | proposed |
| *E*_k,max | largest kinetic energy of the electrons ejected by light (upright k, max) | 13.2 | proposed |
| *E*_k | kinetic energy, *E*_k = *p*²/2*m* | 13.4 | proposed (same family as *E*_k,max) |
| *V*_s | stopping potential (upright s); *eV*_s = *E*_k,max | 13.2 | proposed |
| *V* | accelerating potential difference, *E*_k = *eV*, kept apart from the unit V ("54 V") | 13.4 | proposed (*V* is the volume in Part I and the potential energy *V*(*x*) from 14.1 on; neither appears in 13.4) |
| ⟨*E*⟩ | mean energy of an oscillator, measured from its lowest level (angle brackets as in 1.2) | 13.2; also 13.3 | proposed |
| *x* | generic dimensionless ratio, said each time: *hν*/*k*_B*T* or *hc*/*λk*_B*T* in 13.2's Math notes, Derivation and practice; *Θ*_E/*T* in 13.3's Worked example and P13 "half" | 13.2; also 13.3 | local use; position *x* appears in 13.1 only |
| *y* | *Θ*_E/*T* in the solution of chl-ch13-dis-einstein | 13.3 | local use; collides with 13.1's displacement *y* in the same chapter (different sections) — consider *x* as in the rest of 13.3 |
| *q* | ratio e^(−*x*) of the geometric series in chl-ch13-pho-mean and its solution | 13.2 | **not proposed by the writer**; collides with heat (Part I) and with the molecular partition function (Part V), of which 1/(1 − *q*) here is an instance; use *r* or write e^(−*x*) (flag C12) |
| *λ*_∞ | series limit of Balmer's formula, *λ* = *λ*_∞*n*²/(*n*² − 4) (air value 364.600 nm); keeps *R* and *R*_∞ out of 13.3 | 13.3 | proposed |
| Δ*E*, *E*_upper, *E*_lower, *E*_*n* | energy difference of two levels and the level energies (upright descriptive subscripts; *E*_*n* with a stated zero) | 13.3 | proposed |
| *Θ*_E | Einstein temperature, *hν*/*k*_B (upright E), in analogy to Part V's *Θ*_V | 13.3 | proposed |
| *m* | mass of a particle (the baseball, a proton in words) | 13.4 | proposed (as in 1.2) |
| *d* | spacing of two slits (center to center) or of the rows of atoms on a crystal face; also the distance between two dippers in 13.1's Challenge solution (same sense) | 13.4; also 13.1 | proposed (*d* is the molecular diameter in Parts I–II) |
| *w* | width of one slit, or of an opening (envelope zero at sin *θ* = *λ*/*w*) | 13.4 | proposed (lowercase *w* is work in Part I) |
| *θ* | angle of a diffracted beam or fringe from the straight-through direction (from the normal for the crystal) | 13.4 | proposed (*θ* is the provisional Celsius temperature of notation.md §1, the contact angle of 6.4 and the coverage of 11.2; none appears in 13.4) |
| ° for angles | "a full turn of 360°" (13.1); Davisson's 50°, the fringe spacing 0.0102° and 90° in a Challenge (13.4), as `\SI{…}{\degree}` following Section 0.3 | 13.1, 13.4 | **decision for the editor-in-chief**: notation.md §1 reserves ° for standard states; both writers followed 0.3's precedent and used radians in every calculation |

Notes for the part editor:

- No symbol collides within one section. The cross-section reuses are *L* (13.1 string, 13.4 screen
  distance), *y* (13.1 displacement, 13.3 solution ratio), *x* (13.1 position, 13.2/13.3 ratio) and *n*
  (four counting meanings, each said where it is used).
- 13.2 names *k* only in words, as its packet asked; 13.4 writes *p* = *ħk* with 13.1's *k*.
- The Chapter 14 drafts take over *k*, *ħ*, *E*_k and *V*(*x*); 14.4 also uses the baseball's *m*.
