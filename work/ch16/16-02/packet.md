# Section packet: 16.2 Angular momentum as a vector

Chapter 16 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 16 are written at once. You work only in your sandbox
`sandboxes/s162/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and **classical physics is recalled, not assumed**
(outline header; the editor-in-chief asked specifically that the rotation material explain the cross product).
The outline's decision 3 settles that the cross product is taught inside this section, beyond a Math note. This
section has no registry data: its numbers are computed from *ħ* and from chosen quantum numbers.

## 1. Assignment

- **Section:** 16.2 *Angular momentum as a vector*, Chapter 16 *Rotation and angular momentum*, the second of
  three.
- **Length:** the outline gives 5 pages (raised from 4 in draft 0.2 because the cross product is taught here);
  word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800) including boxes, not counting Practice items,
  Challenges and solutions (`spec/style_guide.md` §13). Aim for the target itself: the outline asks the writers
  of Chapters 13–17 to write to the word target rather than stop early. A writer who ends below it says why in
  the writer note. A fair split: about 300 words on the entry and lead; 300 on vectors and their components (Math
  note 1); 800 on the cross product (size, direction, the right-hand rule, components, its algebra), with the
  Quick example and Figure 1; 450 on classical angular momentum ***L*** = ***r*** × ***p***, checked against 16.1's
  *L* = *Iω*; 450 on the operators for the three components; 450 on the Derivation of the commutator; 450 on what
  can be known at once (*L*² and *L*<sub>*z*</sub>, their eigenvalues stated); 550 on the vector model and space
  quantization with the Worked example and Figure 2; 250 on the misconception.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 16.2 | Angular momentum as a vector | 5 | The cross product: its size, the right-hand rule and its components; classical angular momentum **L** = **r** × **p**; the quantum operators for the components; why the components do not commute, so that only *L*<sup>2</sup> and *L*<sub>*z*</sub> have sharp values together; the vector model and space quantization | The cross product (taught here, beyond a Math note); components of a vector |

  The title check found the title clear (a standard name with our own wording; Atkins 7F.2 and Levine use "Angular
  momentum"). Avoid these subsection headings (Atkins 7F.2, Engel & Reid 7, Levine 5, from memory, not from a checked
  contents page; the style checker checks): "Angular momentum" alone, "Space quantization" alone, "The vector model"
  alone, "Angular momentum operators", "The commutation relations", "The cross product" alone may stand as a
  standard name, but a heading that states what it does is better. Suggested headings: "Arrows and their parts", "A
  product of two vectors that is a vector", "The angular momentum of a moving point", "Three operators that do not
  commute", "What can be known at once", "Cones of allowed directions". "Space quantization" and "vector model" are
  standard terms: `\term` them in the text.
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch16_opener.tex` is the orchestrator's, do
  not edit it): "the microwave spectrum of a molecule in interstellar space, the ring currents of benzene and the
  shapes of atomic orbitals all follow from one quantity, angular momentum, and from the rule that it comes in fixed
  amounts." Your share is the rule itself in three dimensions: fixed amounts for its length and for one component,
  and no sharp value for the other two.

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

**The sections before and after yours, verbatim from the outline.** Before: 16.1, "Motion on a ring | 5 | Classical
rotation in a plane recalled: angle, angular velocity *ω*, moment of inertia *I* = *mr*<sup>2</sup>, angular momentum
*L* = *Iω*, rotational energy *E* = *L*<sup>2</sup>/2*I* (in analogy to *p*<sup>2</sup>/2*m*); the particle on a ring: cyclic
boundary condition, quantized angular momentum, the quantum number *m*<sub>*l*</sub>, two-fold degeneracy; π electrons of
a cyclic molecule as a particle on a ring | Radians and angular velocity (recalling *ω* from Section 13.1, now for
rotation); periodic functions and e<sup>i*mφ*</sup>". After: 16.3, "Motion on a sphere and the rigid rotor | 4 | The
particle on a sphere; spherical harmonics and the quantum numbers *l* and *m*<sub>*l*</sub>, with their shapes (the s, p and
d patterns that return in Section 17.2); the rigid rotor, its energies and the moment of inertia of a diatomic
molecule, as the model for molecular rotation (spectra in Chapter 22) | Spherical polar coordinates and the volume
element". Section 16.1 does not exist yet: it will establish the classical quantities (*φ*, *ω*, *I*, *L* = *Iω*,
*E* = *L*²/2*I*, all termed there), the operator *L̂*<sub>*z*</sub> = −i*ħ* d/d*φ*, *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* for any whole number
*m*<sub>*l*</sub>, and the twofold degeneracy of the ring.

**So in this section:** cite 16.1 for the classical quantities and for *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* on the ring (do not
`\term` angular momentum or moment of inertia again); 14.3 for the momentum operator −i*ħ* ∂/∂*x* and eigenvalue
equations; **14.4 for commutators and the uncertainty principle for two observables whose operators do not commute**
(your Derivation uses its definition [*Â*, *B̂*] = *ÂB̂* − *B̂Â* and its "expanding a commutator" Math note: cite, do
not re-teach); 14.4 also offers the dot product as the picture behind ⟨*φ*\|*ψ*⟩ (cite in your Math note on
components if you use the dot product). Never `\ref` their equations.

**Your one forward pointer (recommended, delivered).** 16.2 states the eigenvalues *L*² = *l*(*l* + 1)*ħ*² with
*l* = 0, 1, 2, … and *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* with *m*<sub>*l*</sub> = −*l*, …, +*l*, without deriving them; **Section 16.3 finds the
functions that carry them** (the spherical harmonics) and shows *l*(*l* + 1) for *l* = 1 by substitution. Say so in one
clause; 16.3's packet delivers it. Keep no other pointer (no Stern–Gerlach, which is 17.3's story; no spin; no
addition of angular momenta, 17.3; no NMR vector model, 24.3).

Number the cross product's components (`eq-ch16-ang-cross`), ***L*** = ***r*** × ***p*** (`eq-ch16-ang-L`), the three
operators (`eq-ch16-ang-ops`, one aligned display), the commutator (`eq-ch16-ang-comm`, [*L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>] =
i*ħL̂*<sub>*z*</sub>), the eigenvalues (`eq-ch16-ang-eig`) and the cone angle (`eq-ch16-ang-cone`, cos *θ* =
*m*<sub>*l*</sub>/[*l*(*l* + 1)]<sup>1/2</sup>); 16.3, 17.x and 24.3 cite them.

## 3. Prerequisites the reader brings

General physics: vectors as arrows, adding vectors, torque in words, the right-hand rule perhaps from
electromagnetism (do not assume it). Calculus: partial derivatives (0.2 first look, 2.5), the product rule, the
equality of mixed second derivatives (5.2's Math note). Chapter 1: components of a velocity, *v*<sub>*x*</sub> (1.2's pressure
derivation). Chapters 13–14 (parallel): complex numbers, the momentum operator, eigenvalues, commutators, the
uncertainty principle, the dot product as a picture. Section 16.1 (parallel): the classical rotation quantities and
*L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* on a ring.

## 4. Notation (`spec/notation.md`)

**Listed:** ***ħ*** (§2); ***ψ*, *Ĥ*, *l*, *m*<sub>*l*</sub>, *p*** (§5); vectors bold italic (***r***, ***p***, ***L***) and operators
with hats (§1).

**Not in notation.md; use these forms and list them in your note** (the outline's decision 9 names ***L*** and *L*; the
chapter reader collects one batch in `work/ch16/notation_proposals_ch16.md`):

- ***a***, ***b*** for general vectors in the cross-product teaching, with components *a*<sub>*x*</sub>, *a*<sub>*y*</sub>, *a*<sub>*z*</sub> and
  lengths *a* = \|***a***\|; ***r*** = (*x*, *y*, *z*) the position, ***p*** = (*p*<sub>*x*</sub>, *p*<sub>*y*</sub>, *p*<sub>*z*</sub>) the momentum,
  ***L*** = (*L*<sub>*x*</sub>, *L*<sub>*y*</sub>, *L*<sub>*z*</sub>) the angular momentum and *L* its length.
- **No unit-vector symbols.** The usual **i**, **j**, **k** collide with the imaginary unit i, the quantum number *j* and
  the wavenumber *k*; hats are operators. Write a vector as its component triple and say "a vector of length 1 along
  *z*" in words when you need one. The cross product's components are then one aligned display.
- ***θ***, the angle between two vectors, and in the vector model the angle between ***L*** and the *z* axis (the same
  meaning as 16.3's polar angle; say so once). Celsius *θ* does not appear in Part III.
- ***L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>, *L̂*<sub>*z*</sub>, *L̂*²** the operators; ***p̂*<sub>*x*</sub>** = −i*ħ* ∂/∂*x* (14.3's form with partial
  derivatives); [*Â*, *B̂*] the commutator (14.4's form).
- ***f*(*x*, *y*, *z*)**, a test function in the Derivation (the fugacity *f* is Part I's; any other letter is fine if 14.4
  used one: follow 14.4).

**Collisions:**

- ***L*:** angular momentum only. The liter (upright L) does not appear; Chapter 15's box length *L* never meets it;
  the total orbital quantum number *L* of 18.4 is another section.
- ***x*, *y*, *z*:** coordinates; *x*<sub>B</sub> and *y*<sub>B</sub> (mole fractions) always carry labels and do not appear.
- ***l*:** quantum number only (the random walk's step *l* is 12.2's, another part).
- ***p*:** momentum only (no pressure in Part III).
- ***v*:** no speed symbol (the vibrational quantum number of Part III and IV); a velocity, if needed, is d***r***/d*t*.
- **i upright** (`\mathrm{i}`).
- **No *g*:** "2*l* + 1 orientations", "2*l* + 1 states".
- **° only for standard states;** degrees of angle are fine, printed as `\SI{…}{\degree}` (0.3's form).

**Terms** (`\term` once each): vector (unless Chapter 14's merged text termed it first), cross product (with "vector product" named once as the alternative), right-hand
rule, vector model, space quantization. Do not `\term` angular momentum, moment of inertia, angular velocity (16.1),
commutator, uncertainty principle (14.4), operator, eigenvalue (14.3), and **not "component"**: 7.4 already terms
it in the phase-rule sense (`book/src/ch07_04.tex`, line 343), so a second `\term` would merge two meanings in the
index.

## 5. Registry values (`SB/registry/data.json`)

The registry agent stored nothing for this section ("No data values are needed: the cross product, the commutators
and the vector model are worked with symbols and with *ħ*", `work/ch15/registry_values.md`, "16.2"). Read that file
in full anyway (it covers Chapters 15 and 16, and the shared rules of §2 rest on it) and its numbers check
`work/ch15/flags_registry.json` (complete; **no finding touches 16.2**).

Your keys:

- **Constants:** `constants.h` (*ħ* = *h*/2π computed in the script, 1.0546 × 10⁻³⁴ J s); nothing else is required.
- **Computed numbers (orientation; your script decides):** for *l* = 1, *L* = 2<sup>1/2</sup>*ħ* ≈ 1.49 × 10⁻³⁴ J s and cone angles
  45°, 90°, 135°; for *l* = 2, *L* = 6<sup>1/2</sup>*ħ* and angles 35.3°, 65.9°, 90°, 114.1°, 144.7°; for a large *l* such as 100
  the smallest angle is about 5.7° (correspondence).
- **Numbers from the world** (optional): if you want the angular momentum of an everyday rotating object in units of
  *ħ*, you need a sourced mass, size and rotation rate; none is stored. Propose one with its source and add it to SB's
  registry, or leave it out. Do not borrow 16.3's CO numbers (its Worked example and In practice box use them), and do
  not compute a moment of inertia of a molecule (16.3's).

**Missing.** Everything empirical: there is no stored rotating object, no measured orientation experiment (the
Stern–Gerlach experiment is 17.3's, with spin), no magnetic splitting. A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s162-…}` from `compute/ch16/ch16_02.py`
(angles, lengths in units of *ħ*, *ħ* in J s, the components of the Quick example's cross product).

## 6. Math to explain at first use

1. **Components of a vector**, at the start: a vector in space is fixed by its three components along *x*, *y* and
   *z*; its length is (*a*<sub>*x*</sub>² + *a*<sub>*y*</sub>² + *a*<sub>*z*</sub>²)<sup>1/2</sup> (Pythagoras twice), and two vectors add component by
   component. 1.2 used the components of a velocity (cite `sec-ch01-speeds`). One to four sentences.
2. **The cross product is taught in the text, beyond a Math note** (outline, decision 3): its size *ab* sin *θ*, the area
   of the parallelogram the two vectors span; its direction perpendicular to both, by the right-hand rule; the
   components (*a*<sub>*y*</sub>*b*<sub>*z*</sub> − *a*<sub>*z*</sub>*b*<sub>*y*</sub>, *a*<sub>*z*</sub>*b*<sub>*x*</sub> − *a*<sub>*x*</sub>*b*<sub>*z*</sub>, *a*<sub>*x*</sub>*b*<sub>*y*</sub> − *a*<sub>*y*</sub>*b*<sub>*x*</sub>), with a way
   to remember the cyclic order *x* → *y* → *z* → *x*; the rules ***b*** × ***a*** = −***a*** × ***b*** and ***a*** × ***a*** = 0; a check that
   a vector along *x* crossed with a vector along *y* points along *z*. Several paragraphs, with the Quick example and
   Figure 1. The order of the factors matters, unlike in ordinary multiplication: say so where the minus sign appears.
3. **The equality of mixed partial derivatives**, in the Derivation: cite 5.2's Math note (`sec-ch05-maxwell`) in a
   clause; do not explain it again.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text.

## 7. References to imitate for form, not content

`book/src/ch05_02.tex` (a Math note on mixed second derivatives, and a Derivation built on partial derivatives),
`book/src/ch02_05.tex` (partial derivatives taught where they are needed), `book/src/ch01_02.tex` (velocity components
and a Derivation with assumptions first), `book/src/ch12_02.tex` (a Worked example with Your turn, Math notes in the
flow), their practice and solution files, and `book/compute/ch12/ch12_02.py`. The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch16_02.tex` | replace the placeholder; starts `\section{Angular momentum as a vector}\label{sec-ch16-angmom}` (numbers as 16.2) |
| `SB/src/ch16_02_practice.tex` | `\practicegroup{sec-ch16-angmom}`, then `\practiceitem{prc-ch16-ang-…}{…}` and `\challengeitem{chl-ch16-ang-…}{…}` |
| `SB/src/ch16_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch16/ch16_02.py` | every number; writes `SB/compute/out/ch16_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch16_02_*`; TikZ sources in `SB/figures/src/` |
| `work/ch16/16-02/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P16.n and C16.n; your numbers follow 16.1's);
the record of the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `ang-`: `eq-ch16-ang-…`, `fig-ch16-ang-…`, `tab-ch16-ang-…`,
`ex-ch16-ang-…`, `der-ch16-ang-…`, `prc-ch16-ang-…`, `chl-ch16-ang-…`. `\val` keys start with `s162-`. Cross-reference a
Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch16.tex`,
the placeholders for 16.1 and 16.3, the opener, Chapters 0–15, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new command, ask in your
note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code listings.
Name in your note where an interactive would go (candidates: two vectors the reader drags, with their cross product
drawn and its components updated; the cones of the vector model rotatable in three dimensions, with a slider for *l*;
static equivalents are Figures 1 and 2).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s162/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch16\.S2|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s162/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s162/src/ch16_02.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the three components of the cross product, the three operators *L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>, *L̂*<sub>*z*</sub>, every line
of the Derivation (products of operators acting on *f* run long: one term per line), the eigenvalue pair and any line
with numbers and units; set them as `align` lines and check the 320 px reflow. Bold italic vectors must survive in
MathML: Chapters 0–12 have no vector and no vector command (checked: no `\boldsymbol`, `\bm` or `\mathbf` in
`book/src` or the style files), so use amsmath's `\boldsymbol{L}` in the source, check that both editions render it
bold italic (print and LaTeXML), and say in your note that you introduced it; if it fails in either edition, ask in
your note rather than defining a command. Printed angles use `\SI{…}{\degree}`, as 0.3 does. Check that
MathML reads ×, the commutator brackets, *L̂*², *l*(*l* + 1)*ħ*² and the square root in the cone angle sensibly. A table
of cone angles, if you use one (*m*<sub>*l*</sub>, *L*<sub>*z*</sub>/*ħ*, *θ*/°), needs a marked header row and right-aligned numeric cells.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Arrows and their parts, as text with Math note 1.** Short: why a vector is needed (16.1's rotation had a fixed axis;
  a molecule or an electron in an atom can rotate about any axis, and the axis is a direction in space).
- **A product of two vectors that is a vector: the cross product, as text with a Quick example and Figure 1** (§6 item 2).
  A **Quick example** (3–5 lines): the cross product of two chosen vectors in component form (for example (1, 0, 0)
  × (0, 2, 0) and one general case), with the length checked against *ab* sin *θ* (script).
- **The angular momentum of a moving point, as text.** ***L*** = ***r*** × ***p*** (`eq-ch16-ang-L`), its components
  *L*<sub>*x*</sub> = *yp*<sub>*z*</sub> − *zp*<sub>*y*</sub> and so on; for a particle moving on a circle in the *xy* plane ***L*** points along
  the axis, with length *mr* × (speed) = *Iω* (16.1, cite), and turning the sense of motion reverses it: the sign of
  16.1's *m*<sub>*l*</sub> was the direction of ***L***. Torque in one clause if useful (a constant ***L*** without torque),
  no derivation.
- **Three operators that do not commute, as text with a Derivation.** Replace *p*<sub>*x*</sub> by −i*ħ* ∂/∂*x* (14.3) in each
  component (`eq-ch16-ang-ops`); written with the angle around *z*, *L̂*<sub>*z*</sub> becomes 16.1's −i*ħ* d/d*φ* (stated; a
  Challenge shows it). Then the **Derivation** (`der-ch16-ang-comm`, "Why two components cannot both be sharp"; may be
  skipped on a first reading): assumptions first (the operators act on any smooth function *f* of *x*, *y*, *z*); compute
  *L̂*<sub>*x*</sub>*L̂*<sub>*y*</sub>*f* and *L̂*<sub>*y*</sub>*L̂*<sub>*x*</sub>*f* term by term with the product rule (named), subtract; the mixed second
  derivatives cancel because their order does not matter (5.2, cite); what remains is i*ħ* times *L̂*<sub>*z*</sub>*f*
  (`eq-ch16-ang-comm`); units check at the end (J² s² on both sides). The other two follow by the cyclic order (stated).
- **What can be known at once, as text.** By 14.4's rule (cite), two observables whose operators do not commute cannot
  both have sharp values in one state (except in the special state with ***L*** = 0); so at most one component of ***L*** is
  sharp. The length *L*² commutes with every component (stated; a Challenge shows [*L̂*², *L̂*<sub>*z*</sub>] = 0 from
  `eq-ch16-ang-comm`), so *L*² and one component, by convention *L*<sub>*z*</sub>, can be sharp together. Their values, stated
  (`eq-ch16-ang-eig`): *L*² = *l*(*l* + 1)*ħ*², *l* = 0, 1, 2, …; *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*, *m*<sub>*l*</sub> = −*l*, …, +*l*, 2*l* + 1
  values; your one forward pointer to 16.3 here (§2). Note against 16.1: on a ring any whole *m*<sub>*l*</sub> was allowed; in
  space the length caps the component, \|*m*<sub>*l*</sub>\| ≤ *l*.
- **Cones of allowed directions: the vector model and space quantization, as text with a Worked example and Figure 2.**
  The vector model (term): ***L*** drawn with length [*l*(*l* + 1)]<sup>1/2</sup>*ħ* and height *m*<sub>*l*</sub>*ħ* on the *z* axis, lying
  somewhere on a cone about the axis because *L*<sub>*x*</sub> and *L*<sub>*y*</sub> have no sharp values; the angle `eq-ch16-ang-cone`.
  Space quantization (term): relative to a chosen axis only 2*l* + 1 orientations occur; the axis is set by the
  experiment, for example by the direction of a field (in words, no story). A **Worked example** (`ex-ch16-ang-cones`):
  "At what angles to the axis can the angular momentum of a d electron (*l* = 2) point?" Method: the length 6<sup>1/2</sup>*ħ*, the
  five values of *L*<sub>*z*</sub>, cos *θ* for each. Answer: 35.3°, 65.9°, 90°, 114.1°, 144.7° (script); never 0°. What the student
  would ask: why call it a d electron before Chapter 17? (General chemistry's s, p, d, f are *l* = 0, 1, 2, 3; 16.3 shows the
  shapes; one clause.) Your turn: *l* = 1 (answer in brackets: 45°, 90°, 135°). After the box, the correspondence: for
  *l* = 100 the smallest angle is about 5.7° (script), so a large angular momentum can point almost along the axis, as a
  classical one can (15.1's correspondence principle, cite).
- a **Common misconception**, worded as the wrong idea and opened with "Some students" (16.1 uses "It is tempting", 16.3
  "A common expectation"): "Some students picture the angular momentum of a state with *m*<sub>*l*</sub> = *l* as pointing straight
  along the *z* axis." Reply: its length [*l*(*l* + 1)]<sup>1/2</sup>*ħ* always exceeds its largest component *lħ* (for *l* = 1:
  1.41*ħ* against *ħ*, an angle of 45°); pointing straight along *z* would make *L*<sub>*x*</sub> = *L*<sub>*y*</sub> = 0 sharp together with
  *L*<sub>*z*</sub>, which the commutator forbids. This box ties the section's argument together: place it after the Worked
  example, not right after the Derivation.

Box count: Quick example, Derivation, Worked example, Common misconception, plus one Math note; no two of a type adjacent.
No In practice box: nothing stored carries a number, and the applications (atomic spectra in fields, NMR) are later
chapters'.

**History.** None, and no historical image. Do not tell the Stern–Gerlach experiment (17.3 tells it, with its image).

Figures (two):

1. **The cross product** (`fig-ch16-ang-cross`, TikZ schematic): two vectors ***a*** and ***b*** from one point with the angle
   *θ* between them, the parallelogram they span shaded (gold fill only, never gold lines or text: `spec/formatting.md`
   §11 contrast rule), and ***a*** × ***b*** perpendicular to it, with a curved arrow from ***a*** to ***b*** showing the sense of
   rotation that the right-hand rule turns into the direction. Draw no hand. Message: the product's length is the
   parallelogram's area and its direction is perpendicular to both. A schematic gets a human editor's review
   (`spec/figures_and_accessibility.md` §4): keep it simple, and say so in your note.
2. **Five orientations for *l* = 2** (`fig-ch16-ang-cones`, computed, matplotlib or TikZ from computed coordinates): a side
   view (the *xz* plane) of a circle of radius 6<sup>1/2</sup> (in units of *ħ*) about the origin, horizontal lines at
   *L*<sub>*z*</sub>/*ħ* = 2, 1, 0, −1, −2, and the vector drawn from the origin to each intersection, with the cones indicated by
   dashed outlines. Message: the angular momentum can lie only on 2*l* + 1 cones, never along the axis. Brand colors with
   distinct dash patterns; labels on the plot.

Each figure with caption (finding first), alt text and long description through `\val` (literal Unicode), and CSV of
the plotted data for the computed figure.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: the cross product of two given vectors and its length, checked against *ab* sin *θ* (Math skill: the
components); the angular momentum ***L*** of a particle at a chosen position with a chosen momentum (an electron 100 pm from
an axis, chosen, said to be illustrative), and its direction; show that ***r*** × ***p*** for uniform circular motion has the
length *Iω* (symbols); the number of orientations and the angles for *l* = 3 (an f electron); the smallest *l* for which
the smallest cone angle falls below 10° (Math skill: solving cos *θ* = *l*/[*l*(*l* + 1)]<sup>1/2</sup>, numerically in the script);
the length of ***L*** in J s for *l* = 2; show that ***a*** × ***b*** is perpendicular to ***a*** by computing the dot product (14.4's
picture, cite). Challenges 1–3, for example: show [*L̂*<sub>*y*</sub>, *L̂*<sub>*z*</sub>] = i*ħL̂*<sub>*x*</sub> in full, or by the cyclic substitution
with a sentence on why it is allowed; show that *L̂*<sub>*z*</sub> = −i*ħ*(*x* ∂/∂*y* − *y* ∂/∂*x*) becomes −i*ħ* ∂/∂*φ* with *x* = *r* cos *φ*,
*y* = *r* sin *φ* (Math skill: the chain rule for a function of several variables, cite 2.5); show [*L̂*², *L̂*<sub>*z*</sub>] = 0 from
the three commutators, using [*ÂB̂*, *Ĉ*] = *Â*[*B̂*, *Ĉ*] + [*Â*, *Ĉ*]*B̂* (given). Each with a full worked solution whose numbers come
from the compute script. Avoid the spherical harmonics and the rigid rotor (16.3), spin and the addition of angular momenta
(17.3).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification after it
rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** Why can a measurement fix the length of an angular momentum and one of its components, but never two
  components at once?
- **Answer:** Angular momentum is the cross product ***r*** × ***p***; once ***p*** becomes an operator, its three components no longer
  commute, [*L̂*<sub>*x*</sub>, *L̂*<sub>*y*</sub>] = i*ħL̂*<sub>*z*</sub>, so only *L*² = *l*(*l* + 1)*ħ*² and *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* are sharp together, and the
  vector lies somewhere on one of 2*l* + 1 cones about the chosen axis, never along it.
- **Steps** (one per planned subsection):
  1. Arrows and their parts, and a product of two vectors that is a vector (Math note 1, the cross product, Quick example,
     Figure 1).
  2. The angular momentum of a moving point (***L*** = ***r*** × ***p***, back to 16.1).
  3. Three operators that do not commute (the operators; the Derivation).
  4. What can be known at once (*L*² and *L*<sub>*z*</sub>; the eigenvalues stated; the pointer to 16.3).
  5. Cones of allowed directions (the vector model, space quantization, the Worked example, Figure 2, the misconception).
- **Entry (suggested): a puzzle.** A particle with one unit of angular momentum, *l* = 1, has an angular momentum of length
  2<sup>1/2</sup>*ħ*, yet a measurement of its component along any axis we choose returns only *ħ*, 0 or −*ħ* (script for 2<sup>1/2</sup>):
  the vector can never point along the axis on which it is measured. The lead says that the answer lies in how the
  three components of a vector product behave as operators, and that the section first builds that product. 16.1 opens
  with the result itself and 16.3 with the familiar orbital shapes; keep yours a puzzle, or choose another entry that
  differs from both. By the end of the first printed page the reader knows that the cross product comes first because
  the puzzle needs it.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **1.2** `sec-ch01-speeds`: Derivation 1.1 `der-ch01-spd-pressure` works with the component *v*<sub>*x*</sub> of a velocity and
  ⟨*v*<sub>*x*</sub>²⟩ (`book/src/ch01_02.tex`, lines 55–71): the book's first vector components. Cite it in Math note 1. Also the
  sphere of radius *v* in velocity space (line 203), not needed here.
- **0.2** `sec-ch00-calculus` ("A first look at partial derivatives") and **2.5** `sec-ch02-dependence`, Key idea verbatim:
  "In a real substance $U$ and $H$ depend on volume and pressure as well as on temperature, and a throttled real gas
  changes its temperature because its enthalpy depends on pressure." (Only for the partial derivative it taught: "the
  slope of a function of several variables with respect to one of them while all the others are held fixed".)
- **5.2** `sec-ch05-maxwell`: the Math note that the mixed second derivative does not depend on the order of
  differentiation (`book/src/ch05_02.tex`, lines 135–143). Your Derivation cites it.
- **0.3** `sec-ch00-estimates`: angles in radians; degrees for printed angles follow the book's existing form (check).
- **Taken examples:** no earlier section uses a cross product, an angular momentum vector or a commutator. Do not reuse an
  earlier worked example.
