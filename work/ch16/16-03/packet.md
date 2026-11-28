# Section packet: 16.3 Motion on a sphere and the rigid rotor

Chapter 16 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 16 are written at once. You work only in your sandbox
`sandboxes/s163/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and classical physics is recalled, not assumed
(outline header). This is the shortest section of Chapters 15–16 and closes Chapter 16.

## 1. Assignment

- **Section:** 16.3 *Motion on a sphere and the rigid rotor*, Chapter 16 *Rotation and angular momentum*, the third
  of three.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840) including boxes,
  not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself: the
  outline asks the writers of Chapters 13–17 to write to the word target rather than stop early. A writer who ends
  below it says why in the writer note. A fair split: about 250 words on the entry and lead; 350 on spherical polar
  coordinates with Math note 1 and Figure 1; 500 on the particle on a sphere, its Hamiltonian, the energies
  *l*(*l* + 1)*ħ*²/2*I* and the (2*l* + 1)-fold degeneracy, with the *l* = 1 check; 600 on the spherical harmonics and
  their shapes with Figure 2; 450 on the rigid rotor and the moment of inertia of a diatomic molecule; 450 on the
  Worked example (HCl); 200 on the misconception; 400 on the In practice box (CO from space).
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 16.3 | Motion on a sphere and the rigid rotor | 4 | The particle on a sphere; spherical harmonics and the quantum numbers *l* and *m*<sub>*l*</sub>, with their shapes (the s, p and d patterns that return in Section 17.2); the rigid rotor, its energies and the moment of inertia of a diatomic molecule, as the model for molecular rotation (spectra in Chapter 22) | Spherical polar coordinates and the volume element |

  The title check found it clear (closest: Engel & Reid 7.7, "(Optional Review) Angular Motion and the Classical Rigid
  Rotor"). Avoid these subsection headings (Atkins 7F.2, Engel & Reid 7, McQuarrie & Simon 6, Levine 5–6, from memory,
  not from a checked contents page; the style checker checks): "Rotation in three dimensions" (Atkins 7F.2, identical
  to a draft-0.1 title), "The particle on a sphere" alone, "The spherical harmonics" alone, "The rigid rotor" or "The
  rigid rotator" alone, "The wavefunctions and energy levels", "Angular momentum" alone. Standard names are acceptable
  under the title principle, but headings that state the physics are better ("Where a point on a sphere is", "Energies
  set by *l* alone", "The shapes behind s, p and d", "Two atoms on a rigid rod", "A molecule's first step of
  rotation"). "(spectra in Chapter 22)" fixes what stays out (selection rules, line spacing, *B̃*, bond lengths from
  spectra, centrifugal distortion), not a pointer to print.
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch16_opener.tex` is the orchestrator's, do not
  edit it): "the microwave spectrum of a molecule in interstellar space, the ring currents of benzene and the shapes of
  atomic orbitals all follow from one quantity, angular momentum, and from the rule that it comes in fixed amounts."
  **You deliver the first and third clauses**: the shapes of the spherical harmonics (the s, p, d patterns) and the
  rotational energy step of CO, computed from its bond length and masses and compared with the measured line at
  115.27 GHz that radio telescopes receive from interstellar gas (In practice, §10). Deliver "spectrum" as one line and
  one comparison: the line pattern, selection rules and bond lengths from spectra are 22.2's.

## 2. Neighbors

**Who owns what in Chapters 13–16.** Chapters 13–15 and the other two sections of Chapter 16 are written
at the same time as yours. In SB they are heading-only placeholders, so cite them only as
`Section~\ref{…}`, never their equations, figures, boxes or `\val` keys. What each will establish comes
from the approved outline; if a merged section later differs, the chapter reader reconciles.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency, period; **angular frequency *ω* = 2π*ν* in rad s⁻¹ and radians against cycles** (Math notes there); the wavenumber *ν̃*; standing waves; the sine in radians | 13.1 `sec-ch13-waves` |
| The photon, *E* = *hν* = *ħω*; *h* and *ħ* and why the book writes each where it does | 13.2 `sec-ch13-photons` |
| Line spectra and discrete levels; the Balmer formula as data (explained in 17.1) | 13.3 `sec-ch13-discrete` |
| *p* = *h*/*λ* = *ħk*; electron diffraction | 13.4 `sec-ch13-matterwaves` |
| The Schrödinger equation; the free particle; **complex numbers, the complex conjugate, the modulus and Euler's formula e<sup>i*θ*</sup> = cos *θ* + i sin *θ*** (taught there, beyond a Math note) | 14.1 `sec-ch14-schrodinger` |
| \|*ψ*\|² as a probability density; normalization; acceptable wavefunctions, **single-valued** among them | 14.2 `sec-ch14-born` |
| Operators, eigenvalue equations, the momentum operator −i*ħ* ∂/∂*x*, Hermitian operators, orthogonality, expectation values, superpositions | 14.3 `sec-ch14-operators` |
| **Commutators** and expanding them (Math note there); the uncertainty principle; the postulates; Dirac notation in a nod | 14.4 `sec-ch14-uncertainty` |
| The particle in a one-dimensional box, **zero-point energy (term)**, nodes, the correspondence principle (term); cyanines | 15.1 `sec-ch15-box` |
| Boxes in two and three dimensions, **separation of variables (Math note), degeneracy (term)**; tunneling; the corral, with **Bessel functions named** for a circular box | 15.2 `sec-ch15-tunneling` |
| The oscillator; **reduced mass (term) for a vibrating pair**; force constants and zero-point energies of diatomic molecules (HCl, CO, H<sub>2</sub>, D<sub>2</sub> and others) | 15.3 `sec-ch15-oscillator` |
| **Classical rotation in a plane recalled (angle in radians, angular velocity *ω*, *I* = *mr*², *L* = *Iω*, *E* = *L*²/2*I*); the particle on a ring: cyclic boundary condition, *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*, *E* = *m*<sub>*l*</sub>²*ħ*²/2*I*, twofold degeneracy, no zero-point energy; π electrons of benzene on a ring; Math notes on radians and angular velocity, and on periodic functions and e<sup>i*m*<sub>*l*</sub>*φ*</sup>** | **16.1** `sec-ch16-ring` |
| **The cross product (taught in the text, beyond a Math note): size, right-hand rule, components; ***L*** = ***r*** × ***p***; the operators for the three components; [*L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>] = i*ħL̂*<sub>*z*</sub> (Derivation); only *L*² and *L*<sub>*z*</sub> sharp together; *L*² = *l*(*l* + 1)*ħ*² and *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* stated; the vector model and space quantization (terms); Math note on components of a vector** | **16.2** `sec-ch16-angmom` |
| **The particle on a sphere; spherical harmonics *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup> and the quantum numbers *l* and *m*<sub>*l*</sub> with their shapes (the s, p and d patterns, as \|*Y*\|²); the energies *l*(*l* + 1)*ħ*²/2*I* and their (2*l* + 1)-fold degeneracy; the rigid rotor, *E*<sub>*J*</sub> = *J*(*J* + 1)*ħ*²/2*I*, the moment of inertia *μr*<sub>e</sub>² of a diatomic molecule; Math note on spherical polar coordinates and the volume element** | **16.3** `sec-ch16-rotor` |
| The hydrogen atom's angular part from 16.3; real p and d orbitals as combinations of the complex ones; spin and the addition of angular momenta in the vector model | 17.1, 17.2, 17.3 (later) |
| Rotational spectra, *B̃*, selection rules, line spacing and bond lengths from spectra, centrifugal distortion; ring currents in NMR; rotational partition functions | 22.2, 24.2, 25.3 (later; no pointers to them) |

**Chapter 16's shared examples, so that no calculation is done twice.** 16.1: the π electrons of benzene
on a ring of the C–C bond length, and the energy scale of an electron on that ring. 16.2: no data; the
angles of the vector model computed for chosen *l*. 16.3: moments of inertia and rotational level
spacings of diatomic molecules (HCl, DCl as an isotope variant, CO), the CO line from space.

**One set of rules for the whole chapter** (all three packets carry them):

- **Units.** Angles in radians in every formula (degrees only for a printed angle the reader pictures, such
  as a cone angle, with the conversion done in the script); angular velocity and angular frequency in
  rad s⁻¹ (write s⁻¹ with "radians per second" in words once, following 13.1); angular momentum in J s and
  as multiples of *ħ*; moments of inertia in kg m²; bond lengths and ring radii in pm (the registry stores Å:
  convert in the script and never print Å); electron energies in eV; molecular rotational energies per
  molecule in J (or zJ, meV), per mole in kJ mol⁻¹ or J mol⁻¹, and as frequencies *E*/*h* in GHz; line
  frequencies as stored (MHz in the registry; print GHz). Wavenumbers *B̃* belong to Chapter 22: if you
  convert a stored cm⁻¹ value, do it in the script and print the frequency or energy.
- **Temperatures.** Room-temperature comparisons with *k*<sub>B</sub>*T* at 298 K (25 °C); no other temperature
  appears unless the registry holds it.
- **Constants.** *h*, *c*, *k*<sub>B</sub>, *N*<sub>A</sub>, *m*<sub>e</sub>, *m*<sub>u</sub> from `constants`; *ħ* = *h*/2π
  computed. Nuclide masses from `nuclides.<X-A>.relative_atomic_mass` times *m*<sub>u</sub>.
- **Measured against computed.** Bond lengths, band maxima and line frequencies are measured; ring and rotor
  energies, moments of inertia, angles of the vector model and model wavelengths are computed. Captions and
  text say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs;
  scientific notation in math mode with mantissa and exponent as two keys. In matplotlib labels write °, * and
  ħ as plain Unicode characters, never mathtext.
- **Symbols shared by the chapter** (details in each packet's §4): *ω* angular velocity (the same quantity in
  rad s⁻¹ as 13.1's angular frequency; say so once in 16.1); *I* moment of inertia; *L* angular momentum, bold
  italic ***L*** for the vector, *L* its magnitude, *L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub> its components,
  hats for operators (*L̂*<sub>*z*</sub>, *L̂*²); *φ* the angle around the ring and the azimuth, *θ* the polar angle;
  *m*<sub>*l*</sub> always with its subscript (never a bare *m* in an exponent: *m* is a mass); *r* a radius or distance
  (never *R*, the gas constant, nor *a*<sub>0</sub>, the Bohr radius); degeneracy in words ("twofold", "2*l* + 1
  states"), never *g* (`spec/notation.md` §8). Chapter 15 used *L* for a box length; in Chapter 16 write a box
  length in words or as the circumference 2π*r*.

**The sections before and after yours, verbatim from the outline.** Before: 16.2, "Angular momentum as a vector | 5 |
The cross product: its size, the right-hand rule and its components; classical angular momentum **L** = **r** × **p**;
the quantum operators for the components; why the components do not commute, so that only *L*<sup>2</sup> and *L*<sub>*z*</sub>
have sharp values together; the vector model and space quantization | The cross product (taught here, beyond a Math
note); components of a vector". After: 17.1 (the next chapter), "The energy levels and spectrum of hydrogen | 5 | The
Coulomb potential; separating the radial from the angular motion (angular part from Section 16.3); energies
proportional to −1/*n*<sup>2</sup>; the Rydberg constant; the Lyman and Balmer series (the Balmer formula of Section 13.3
explained); ionization energy; hydrogen-like ions and the *Z*<sup>2</sup> scaling; the reduced-mass correction | Spherical
polar coordinates (again, briefly); an effective potential as the sum of two terms". Sections 16.1 and 16.2 do not
exist yet: 16.1 will establish the classical rotation quantities (*I* = *mr*², *L* = *Iω*, *E* = *L*²/2*I*, termed there),
the ring's e<sup>i*m*<sub>*l*</sub>*φ*</sup>/(2π)<sup>1/2</sup> and *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*; 16.2 the operators *L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>, *L̂*<sub>*z*</sub>,
the commutator, and the statement *L*² = *l*(*l* + 1)*ħ*² with *m*<sub>*l*</sub> = −*l*, …, +*l*, **with a pointer to you: "Section
16.3 finds the functions that carry these values"**. 15.3 will establish the reduced mass (term) and the stored
diatomic data for vibration.

**So in this section:** deliver 16.2's pointer in a clause ("the eigenvalues stated in Section 16.2"); show *l*(*l* + 1)
for *l* = 1 by applying *L̂*² to cos *θ* (§10). Cite 16.1 for *E* = *L*²/2*I* and the ring functions (the *φ* part of every
spherical harmonic), 16.2 for the eigenvalues and the vector model (do not redraw its cones), 15.3 for the reduced mass
(recompute *μ* in your own script; HCl's *μ* is its Worked example's input too, but your quantity, the moment of inertia,
is new), 14.2 for normalization, 15.1 for nodes (the term). Never `\ref` their equations.

Number the particle-on-a-sphere energies (`eq-ch16-rot-sphere`, *E* = *l*(*l* + 1)*ħ*²/2*I*), the spherical harmonics you
display (`eq-ch16-rot-ylm`, one aligned display for *l* = 0, 1, 2 with *m*<sub>*l*</sub> = 0, and the ±1 pair), the moment of
inertia of a diatomic (`eq-ch16-rot-inertia`, *I* = *μr*<sub>e</sub>²) and the rotor energies (`eq-ch16-rot-rotor`,
*E*<sub>*J*</sub> = *J*(*J* + 1)*ħ*²/2*I*). 17.1 uses your angular part; 17.2 builds real p and d orbitals from your complex
ones; 22.2 converts your rotor levels to wavenumbers and the rotational constant; 25.3 builds the rotational partition
function on them.

**Your one forward pointer** (optional, recommended by the outline): "the s, p and d patterns return in Section 17.2",
in one clause where the shapes appear; 17.2 is two sections on, and its packet delivers real orbitals as combinations of
your complex functions. **Do not build p<sub>*x*</sub>, p<sub>*y*</sub> or the five real d functions yourself** (17.2's), and keep
no pointer to Chapter 22.

## 3. Prerequisites the reader brings

General chemistry: the shapes of s, p and d orbitals as drawn in general chemistry (two lobes, a doughnut, four
lobes), and that a molecule rotates. Calculus: partial derivatives (2.5), the chain and product rules, integrals of
sin and cos, substitution (u = cos *θ*) if a Practice item needs it. Chapter 1: the sphere of radius *v* with area 4π*v*²
in velocity space (1.2). Chapter 2: rotation of a linear molecule adds *R* to *C*<sub>*V*,m</sub> (2.3). Chapters 13–14
(parallel): the Schrödinger equation, normalization, operators, eigenvalues. Sections 15.3 and 16.1–16.2 (parallel): the
reduced mass, *E* = *L*²/2*I*, e<sup>i*m*<sub>*l*</sub>*φ*</sup>, the angular momentum operators and their eigenvalues.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *k*<sub>B</sub>, *N*<sub>A</sub>** (§2); ***ψ*, *Ĥ*, *E*, *l*, *m*<sub>*l*</sub>, *μ*** (reduced mass) (§5);
***J*** the rotational quantum number (§6, Part IV's symbol; you introduce it for the rotor); ***ν*** frequency, ***λ***
wavelength (§5).

**Not in notation.md; use these forms and list them in your note** (the outline's decision 9 names *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>,
*I* and *L*; the chapter reader collects one batch in `work/ch16/notation_proposals_ch16.md`):

- **Spherical polar coordinates *r*, *θ*, *φ***: *θ* the polar angle from the +*z* axis (0 to π), *φ* the azimuth around
  it (0 to 2π, 16.1's angle); the volume element *r*² sin *θ* d*r* d*θ* d*φ* and, on the sphere, sin *θ* d*θ* d*φ*. State the
  convention once (mathematics texts sometimes swap the two angles).
- ***Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*)**, the spherical harmonics (LaTeX `Y_l^{m_l}`; check that the superscript reads well in
  MathML). Write each as a function of *θ* times 16.1's e<sup>i*m*<sub>*l*</sub>*φ*</sup>/(2π)<sup>1/2</sup>; do not introduce Θ(*θ*) and Φ(*φ*)
  for the factors (Θ<sub>R</sub> and Θ<sub>V</sub> are Part V's characteristic temperatures).
- ***I***, the moment of inertia (16.1's symbol): *I* = *mr*² for a particle on a sphere of radius *r*, *I* = *μr*<sub>e</sub>² for a
  diatomic molecule.
- ***r*<sub>e</sub>** (`r_\mathrm{e}`), the equilibrium bond length (15.3's form).
- ***J*** and ***m*<sub>*J*</sub>**, the rotational quantum numbers of a molecule: say once that for a rotating molecule *J* takes the
  place of *l* and *m*<sub>*J*</sub> of *m*<sub>*l*</sub>, as in Part IV. ***E*<sub>*J*</sub>** the rotor level.
- ***m*<sub>H</sub>, *m*<sub>D</sub>, *m*<sub>Cl</sub>, *m*<sub>C</sub>, *m*<sub>O</sub>** atomic masses from the nuclides; isotopes as `$^{35}\mathrm{Cl}$`.
- ***L̂*²** the operator (16.2's form); the Hamiltonian on the sphere *Ĥ* = *L̂*²/2*I*.

**Collisions:**

- ***J*:** the rotational quantum number here; the flux *J*<sub>B</sub> is Part II's, the total angular momentum quantum number
  *J* is 18.4's (another section), and the Bessel functions of 15.2 are named in words. Fine.
- **No *B̃* and no *D̃*:** the rotational and centrifugal distortion constants are Chapter 22's (`spec/notation.md` §6). The
  registry stores *B*<sub>e</sub> in cm⁻¹; use it at most as a check inside the script, and print energies, frequencies *E*/*h*
  and moments of inertia, not *B̃*.
- ***θ*:** polar angle only (Celsius *θ* does not appear in Part III; 16.2's angle between ***L*** and *z* is the same angle:
  say so once).
- ***φ*:** azimuth only (the fugacity coefficient is Part I's).
- ***r*:** a radius or the radial coordinate; never *R* (gas constant) or *a*<sub>0</sub> (Bohr radius).
- ***m*<sub>*l*</sub>, *m*<sub>*J*</sub>:** always with subscripts; a bare *m* is a mass.
- **No *g*:** "2*l* + 1 states of equal energy", "(2*J* + 1)-fold degenerate".
- ***T*:** temperature (the *k*<sub>B</sub>*T* comparison at 298 K); no other *T*.
- **° only for standard states;** degrees of angle for the nodal cone of *Y*<sub>2</sub><sup>0</sup> in the book's existing form.

**Terms** (`\term` once each): spherical polar coordinates, volume element, particle on a sphere, spherical harmonics,
angular node (if you use the phrase; "node" itself is 15.1's term), rigid rotor, rotational quantum number (if it reads
well). Do not `\term` moment of inertia, angular momentum (16.1), reduced mass (15.3), vector model (16.2), degeneracy
(15.2), node (15.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 15 and 16 values are in the registry (merged 2026-11-14). Read **in full** `work/ch15/registry_values.md`
(it covers Chapters 15 and 16; your part is "16.3 Motion on a sphere and the rigid rotor", and the diatomic data are
listed under 15.3) and its numbers check `work/ch15/flags_registry.json` (complete: 0 errors, 4 should-fix, 4
suggestions; every finding concerns every section: read it before you finalize any number and say in your note how you
handled those that touch you). **Yours:**

- **N1 (should-fix): the 1970 CO record.** `history.co-interstellar-1970` says its locator is "title and bibliographic
  record only", which does not support the line, frequency and wavelength in its statement; the checker read the paper
  (ADS scan, p. L43): it reports "2.6-mm line radiation from nine galactic sources" in the *J* = 1 → 0 transition and
  does **not** claim to be the first detection. The editor will fix the locator. You may say that Wilson, Jefferts and
  Penzias reported carbon monoxide in the Orion Nebula from this line in July 1970 (and, if you like, in eight other
  sources in our Galaxy); **never call it the first interstellar CO detection.**
- **N5 (suggestion): the CO wavelength is 2.6008 mm** to five figures (the derive string's 2.6007 truncates); compute it
  in the script and print what the inputs justify.
- **N6 (suggestion): trailing zeros.** H<sub>2</sub>'s *B*<sub>e</sub> is stored as 60.853 (printed 60.8530); you do not need H<sub>2</sub>.
- **N4:** the `nuclides` note (no effect on your numbers).

Your keys:

- **Diatomic constants:** `species.HCl.diatomic_constants_X_huber_herzberg` (`r_e` 1.274552 Å = 127.4552 pm; `B_e`
  10.593416 cm⁻¹ as a script check only) and `species.CO.diatomic_constants_X_huber_herzberg` (`r_e` 1.128323 Å; `B_e`
  1.93128087 cm⁻¹; `alpha_e` 0.01750441 cm⁻¹, for the one hedged clause below). Use the WebBook *r*<sub>e</sub>, not CO's CCCBDB
  `bond_length_CO_cccbdb` (1.128 Å), so that the masses and the bond length come from one compilation.
- **Masses:** `nuclides.{H-1, H-2, C-12, O-16, Cl-35}.relative_atomic_mass` times `constants.m_u` (H-2 for DCl, an isotopic
  variant whose bond length you take equal to HCl's: one clause on why, the same potential curve, as 15.3 shows for H<sub>2</sub>
  and D<sub>2</sub>, cite).
- **The CO line:** `species.CO.rotational_lines_cdms` (rest frequencies of ¹²C¹⁶O, *J* = 1 → 0 at 115271.2018 MHz,
  ±0.0005 MHz; the *J* = 2 → 1 and 3 → 2 lines are stored but belong to 22.2: do not print them or their ratios). History:
  `history.co-interstellar-1970` (flag N1).
- **Constants:** `constants.h`, `constants.c`, `constants.k_B`, `constants.N_A`, `constants.m_u`.
- **Registry derive (orientation; your script decides):** *B* computed from *r*<sub>e</sub> and the nuclide masses reproduces *B*<sub>e</sub>
  to the printed digits for HCl and CO (a check for your script). My rough checks: CO *I* = *μr*<sub>e</sub>² ≈ 1.449 × 10⁻⁴⁶ kg m²;
  the step *E*<sub>1</sub> − *E*<sub>0</sub> = *ħ*²/*I*, as a frequency (*E*<sub>1</sub> − *E*<sub>0</sub>)/*h* ≈ 115.8 GHz against the measured
  115.2712 GHz, about 0.46 percent high; HCl *I* ≈ 2.642 × 10⁻⁴⁷ kg m², step ≈ 635 GHz (2.63 meV), about a tenth of
  *k*<sub>B</sub>*T* at 298 K; DCl with the same *r*<sub>e</sub>, ≈ 327 GHz; for CO at 298 K the classical angular momentum
  (2*Ik*<sub>B</sub>*T*)<sup>1/2</sup> is about 10*ħ* (rotation is far into the many-level regime).
- **Why the computed CO step is 0.46 percent high (one hedged clause, no more):** *r*<sub>e</sub> is the bond length at the bottom
  of the well, while the measured line belongs to the molecule in its lowest vibrational state, which samples a slightly
  longer average bond (the registry check: CDMS's *B*<sub>0</sub> equals *B*<sub>e</sub> − *α*<sub>e</sub>/2 from the WebBook row); the
  remaining 0.73 MHz is centrifugal distortion, Chapter 22's: leave it out.

**Missing.** No polyatomic moments of inertia; no measured rotational line of HCl or DCl in the registry (your HCl Worked
example is computed only; compare it with *k*<sub>B</sub>*T*, not with a spectrum); no observations of CO beyond the 1970 record
(no mapping surveys, no abundances): the In practice box stays with the stored facts. A value you need that is not there
is proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s163-…}` from `compute/ch16/ch16_03.py`.
Values that earlier chapters printed are recomputed from the registry in your own script, never read from their `\val`
keys.

## 6. Math to explain at first use

1. **Spherical polar coordinates and the volume element**, at the start, with Figure 1: a point is fixed by its distance
   *r* from the center, the polar angle *θ* from the +*z* axis and the azimuth *φ*, so *x* = *r* sin *θ* cos *φ*,
   *y* = *r* sin *θ* sin *φ*, *z* = *r* cos *θ*; a small box with sides d*r*, *r* d*θ* and *r* sin *θ* d*φ* has the volume
   *r*² sin *θ* d*r* d*θ* d*φ*, and on a sphere of unit radius the area element sin *θ* d*θ* d*φ* adds up to 4π, the sphere's
   area (1.2's 4π*v*² with *v* = 1, cite). Up to four sentences; if it needs more, move the coordinate formulas into the
   text and keep the note for the volume element (17.1 explains the coordinates again briefly, per the outline).

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text.

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (Math notes in the flow, a Worked example with Your turn, an In practice box),
`book/src/ch01_02.tex` (the sphere in velocity space, a computed figure through `\val`), `book/src/ch05_04.tex` and
`book/src/ch04_03.tex` (In practice boxes), `book/src/ch11_01.tex` (a misconception opened with "Some students"; vary
yours), their practice and solution files, and `book/compute/ch12/ch12_02.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch16_03.tex` | replace the placeholder; starts `\section{Motion on a sphere and the rigid rotor}\label{sec-ch16-rotor}` (numbers as 16.3) |
| `SB/src/ch16_03_practice.tex` | `\practicegroup{sec-ch16-rotor}`, then `\practiceitem{prc-ch16-rot-…}{…}` and `\challengeitem{chl-ch16-rot-…}{…}` |
| `SB/src/ch16_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch16/ch16_03.py` | every number; writes `SB/compute/out/ch16_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch16_03_*`; TikZ sources in `SB/figures/src/` |
| `work/ch16/16-03/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P16.n and C16.n; your numbers follow 16.2's);
the record of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `rot-`: `eq-ch16-rot-…`, `fig-ch16-rot-…`, `tab-ch16-rot-…`,
`ex-ch16-rot-…`, `der-ch16-rot-…`, `prc-ch16-rot-…`, `chl-ch16-rot-…`. `\val` keys start with `s163-`. Cross-reference a
Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch16.tex`, the
placeholders for 16.1 and 16.2, the opener, Chapters 0–15, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings.
Name in your note where an interactive would go (candidate: a rotatable three-dimensional view of \|*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>\|²
with selectors for *l* and *m*<sub>*l*</sub>; its static equivalent is Figure 2).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s163/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch16\.S3|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s163/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s163/src/ch16_03.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the coordinate transformation, the volume element, *L̂*² in spherical coordinates if you display it (two
aligned lines at least), the *l* = 1 check, the spherical harmonics with their normalization constants, the chain
*μ* → *I* → *E*<sub>1</sub> − *E*<sub>0</sub> → (*E*<sub>1</sub> − *E*<sub>0</sub>)/*h* with numbers, and any line with numbers and units; set them as `align`
lines and check the 320 px reflow. Check that MathML reads *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>, sin *θ* d*θ* d*φ*, *J*(*J* + 1), *ħ*²/2*I*
and GHz sensibly.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Where a point on a sphere is, as text with Math note 1 and Figure 1.** Short, because the next subsection needs the
  coordinates immediately.
- **Energies set by *l* alone: the particle on a sphere, as text.** A particle of mass *m* held at distance *r* from a center
  but free to move over the sphere has only rotational kinetic energy, so by 16.1's *E* = *L*²/2*I* (cite) its Hamiltonian
  is *L̂*²/2*I* with *I* = *mr*². The eigenfunctions of *L̂*² are the spherical harmonics (term), and with 16.2's eigenvalues
  (deliver its pointer) the energies are `eq-ch16-rot-sphere`, each shared by the 2*l* + 1 functions with *m*<sub>*l*</sub> = −*l*, …,
  +*l*. Check one case in the text: *L̂*² written in *θ* and *φ* (display it once, or say in words that it contains second
  derivatives in both angles) acting on cos *θ* returns 2*ħ*² cos *θ*, which is *l*(*l* + 1)*ħ*² for *l* = 1. Limiting case: *l* = 0,
  *E* = 0, no zero-point energy (as on the ring, 16.1, cite in a clause; do not repeat 16.1's misconception).
- **The shapes behind s, p and d: the spherical harmonics, as text with Figure 2.** Display *Y*<sub>0</sub><sup>0</sup>, *Y*<sub>1</sub><sup>0</sup>, *Y*<sub>1</sub><sup>±1</sup>
  and *Y*<sub>2</sub><sup>0</sup> with their normalization constants (`eq-ch16-rot-ylm`; normalization over sin *θ* d*θ* d*φ*, 14.2, cite);
  each is a function of *θ* times 16.1's ring function of *φ*, so \|*Y*\|² does not depend on *φ*. Shapes of \|*Y*\|²: *l* = 0 a sphere
  (s); *Y*<sub>1</sub><sup>0</sup> ∝ cos *θ* two lobes along *z* with a nodal plane (p<sub>*z*</sub>); \|*Y*<sub>1</sub><sup>±1</sup>\|² ∝ sin²*θ*, a doughnut about *z*;
  *Y*<sub>2</sub><sup>0</sup> ∝ 3 cos²*θ* − 1, two lobes and a collar with two nodal cones at the angle where cos²*θ* = 1/3 (script, about
  54.7°). Count: *Y*<sub>*l*</sub><sup>0</sup> has *l* nodal surfaces through the center (cones or a plane). The general-chemistry p<sub>*x*</sub> and
  p<sub>*y*</sub> are combinations of *Y*<sub>1</sub><sup>+1</sup> and *Y*<sub>1</sub><sup>−1</sup> (one clause, your one pointer to 17.2 if you keep it; build none).
  Notice that these functions are not hydrogen's alone: they are the angular shapes of any particle moving freely over a
  sphere, and of any electron in a central field (17.1's).
- **Two atoms on a rigid rod: the rigid rotor, as text.** Classical recall in two sentences: two masses at fixed separation
  *r*<sub>e</sub> rotating about their center of mass have the moment of inertia *μr*<sub>e</sub>² (`eq-ch16-rot-inertia`; the reduced mass
  of 15.3, cite: the same quantity that moved as one mass in the vibration now turns as one mass on a sphere of radius
  *r*<sub>e</sub>). The rigid rotor (term) is the particle on a sphere with this *I*; for a molecule the quantum number is *J*
  (`eq-ch16-rot-rotor`), each level (2*J* + 1)-fold degenerate, the spacing between neighbors 2(*J* + 1)*ħ*²/2*I*, growing with
  *J*. The model's assumptions in one sentence: a bond that neither stretches nor vibrates while the molecule turns (a good
  first model; its small failure shows in the In practice box).
- a **Worked example** (`ex-ch16-rot-hcl`): "How much energy does HCl need for its first step of rotation?" Method: *μ*
  from the nuclide masses (15.3, cite), *I* = *μr*<sub>e</sub>², *E*<sub>1</sub> − *E*<sub>0</sub> = *ħ*²/*I*, as a frequency, per mole, and
  against *k*<sub>B</sub>*T* at 298 K. Answer (script): about 635 GHz, 2.63 meV, about a tenth of *k*<sub>B</sub>*T*: at room temperature
  many rotational levels hold molecules, unlike the vibrational levels of 15.3 (cite; no populations, which are Part V's),
  which is why rotation already counts fully in 2.3's heat capacities (cite `sec-ch02-heatcap` in a clause). What the
  student would ask: why is HCl's step so much larger than CO's? (Its reduced mass is small, close to one hydrogen atom.)
  Your turn: DCl with the same bond length (answer in brackets: about 327 GHz; the step nearly halves because *μ* nearly
  doubles).
- a **Common misconception**, worded as the wrong idea and opened differently from 16.1 ("It is tempting") and 16.2
  ("Some students"): "A common expectation, carried over from the oscillator of Section 15.3, is that the rotational levels
  of a molecule are equally spaced." Reply: the levels grow as *J*(*J* + 1), so the steps grow in proportion to *J* + 1; for
  HCl the first three steps are about 2.6, 5.3 and 7.9 meV (script). (Keep it short; if the section runs long, this box is
  the one to drop.)
- an **In practice** box (`\begin{practice}{A molecule's rotation seen across the Galaxy}` or similar): the step from
  *J* = 0 to *J* = 1 of ¹²C¹⁶O, computed from its bond length and masses, is about 115.8 GHz, a wavelength near 2.6 mm (script);
  the measured laboratory line is at 115.2712 GHz (CDMS), so the rigid rotor misses by about 0.46 percent, because the
  vibrating molecule's average bond is slightly longer than *r*<sub>e</sub> (one hedged clause, §5). In July 1970 Wilson,
  Jefferts and Penzias reported carbon monoxide in the Orion Nebula from this line (flag N1: never "first"). Since cold gas
  hardly emits visible light, a line from rotation is how such gas can be seen at all (hedged, in words, no number). This
  delivers the chapter idea's first clause.

Box count: Worked example, Common misconception, In practice, plus one Math note; no two of a type adjacent.

**History.** Only the 1970 record (flag N1). No historical image: the registry holds none for CO in space, and the record's
figures are not free. Names (Wilson, Jefferts, Penzias) only with that entry.

Figures (two):

1. **Spherical polar coordinates** (`fig-ch16-rot-coords`, TikZ schematic): the axes, a point at distance *r*, the polar
   angle *θ* from +*z*, the azimuth *φ* in the *xy* plane, and the small volume element with its three sides marked d*r*,
   *r* d*θ*, *r* sin *θ* d*φ*. Message: three numbers locate a point, and the volume element grows with *r*² and sin *θ*. Keep it
   simple (a schematic gets a human editor's review); gold only as fill.
2. **The shapes behind s, p and d** (`fig-ch16-rot-harmonics`, computed): polar plots of \|*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>\|² in a plane
   containing the *z* axis (the shapes are symmetric about *z*), for (*l*, *m*<sub>*l*</sub>) = (0, 0), (1, 0), (1, ±1), (2, 0), (2, ±1),
   (2, ±2), as a grid of small panels with labels on each; the nodal directions drawn as thin dashed lines. Message: the
   number of lobes and nodal directions grows with *l*, and \|*m*<sub>*l*</sub>\| moves the density away from the axis. One
   message, shown as small multiples; one color, with labels, not a legend.

Each figure with caption (finding first; "computed from the spherical harmonics"), alt text and long description through
`\val` (literal Unicode), and CSV of the plotted data for the computed figure.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: the area of a unit sphere by integrating sin *θ* d*θ* d*φ* (Math skill: the volume element); show that
*Y*<sub>1</sub><sup>0</sup> is normalized (Math skill: the substitution *u* = cos *θ*); the angle of the nodal cones of *Y*<sub>2</sub><sup>0</sup>; the energy
and the number of states of the *l* = 3 level of a particle on a sphere of a chosen radius (said to be illustrative), as a
multiple of *ħ*²/2*I*; the moment of inertia of CO and its first three rotational energies in meV, and the *J* at which *E*<sub>*J*</sub>
first exceeds *k*<sub>B</sub>*T* at 298 K; the ratio of the moments of inertia of H³⁵Cl and D³⁵Cl from the masses alone (Math skill:
the reduced mass of a light atom on a heavy one); the wavelength of the CO line from its stored frequency. Challenges 1–3,
for example: show that *L̂*² *Y*<sub>2</sub><sup>0</sup> = 6*ħ*² *Y*<sub>2</sub><sup>0</sup> (Math skill: the product rule with sin *θ*; give *L̂*² in the statement);
show that \|*Y*<sub>1</sub><sup>−1</sup>\|² + \|*Y*<sub>1</sub><sup>0</sup>\|² + \|*Y*<sub>1</sub><sup>+1</sup>\|² does not depend on the angles, so that a filled set of p states is
spherical; compare the classical rotational energy *k*<sub>B</sub>*T* of CO at 298 K with the rotor levels and find the *J* whose
energy is closest, then compare (2*Ik*<sub>B</sub>*T*)<sup>1/2</sup>/*ħ* with [*J*(*J* + 1)]<sup>1/2</sup>. Each with a full worked solution whose numbers
come from the compute script. Avoid selection rules, line spacings, *B̃* and bond lengths from spectra (22.2), real p and d
orbitals (17.2), the hydrogen atom (17.1) and partition functions (25.3).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification after it
rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** What happens when a particle can move over the whole surface of a sphere, as two atoms of a rotating
  molecule do about their center of mass?
- **Answer:** Its wavefunctions are the spherical harmonics, labeled by *l* and *m*<sub>*l*</sub>, with energies *l*(*l* + 1)*ħ*²/2*I*
  shared by 2*l* + 1 functions; their shapes are the s, p and d patterns of general chemistry, and with *I* = *μr*<sub>e</sub>² the same
  ladder gives a diatomic molecule's rotational levels, whose first step for CO matches the line received from interstellar
  gas to within half a percent.
- **Steps** (one per planned subsection; the CO line is the In practice box at the end):
  1. Where a point on a sphere is (spherical polar coordinates; Math note 1; Figure 1).
  2. Energies set by *l* alone (the particle on a sphere; the *l* = 1 check; delivering 16.2's pointer).
  3. The shapes behind s, p and d (the spherical harmonics; Figure 2).
  4. Two atoms on a rigid rod (the rigid rotor; the HCl Worked example; the misconception).
- **Entry (suggested): a familiar picture.** The s, p and d orbitals that every general-chemistry student has drawn, a
  sphere, two lobes and a cloverleaf, are not peculiar to hydrogen: they are the shapes of any particle that moves freely
  over a sphere. The lead then says that the same mathematics, with a different moment of inertia, describes a rotating
  molecule, and that the section ends with a molecule's rotation measured from across the Galaxy. 16.1 opens with the
  result itself and 16.2 with a puzzle; keep yours a familiar picture, or choose another entry that differs from both.
  By the end of the first printed page the reader knows that the section goes from the sphere's shapes to rotating
  molecules.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **1.2** `sec-ch01-speeds`: the Maxwell–Boltzmann distribution's factor from "a sphere of radius *v*, whose area, 4π*v*²,
  grows with the square of the speed" (`book/src/ch01_02.tex`, line 203). Cite it in Math note 1; the volume of a thin
  spherical shell, 4π*r*²d*r*, is 17.2's Math note.
- **2.3** `sec-ch02-heatcap` and **2.4** `sec-ch02-adiabatic`: a linear molecule "stores energy by rotating about the two axes
  perpendicular to its bond, and this rotation adds *R* to *C*<sub>*V*,m</sub>" (2.3, lines 197–199); nitrogen's heat-capacity ratio
  with rotation only (2.4). Your HCl step against *k*<sub>B</sub>*T* gives the reason in one clause; the rotational heat capacity is
  25.3–25.4's.
- **2.5** `sec-ch02-dependence`: partial derivatives (for *L̂*² in two angles).
- **CO and HCl in Part I:** formation enthalpies (3.2), CO's residual entropy (4.4, revisited in 26.2). No earlier section uses
  a bond length, a moment of inertia or a rotational line of either. 15.3 (parallel) uses HCl and CO for force constants and
  zero-point energies: your quantities (moments of inertia, rotational steps) are new; cite 15.3 for the reduced mass.
- **Taken examples:** none in Chapters 0–12 concern rotation of molecules quantitatively. Do not reuse an earlier worked
  example, and do not repeat 15.3's HCl force-constant calculation.
