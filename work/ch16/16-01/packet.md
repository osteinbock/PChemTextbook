# Section packet: 16.1 Motion on a ring

Chapter 16 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 16 are written at once. You work only in your sandbox
`sandboxes/s161/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and **classical physics is recalled, not assumed**
(outline header, editor-in-chief 2026-11-13: where a quantum model rests on a classical quantity such as angular
velocity, moment of inertia, angular momentum or rotational energy, the section first recalls the classical
picture in a paragraph or two, with the symbols the quantum treatment then uses). This section opens Chapter 16.

## 1. Assignment

- **Section:** 16.1 *Motion on a ring*, Chapter 16 *Rotation and angular momentum*, the first of three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself: the outline asks the writers of Chapters 13–17 to write to the word target rather than stop
  early. A writer who ends below it says why in the writer note. A fair split: about 300 words on the entry and
  lead; 750 on classical rotation recalled (angle in radians with Math note 1, angular velocity, moment of inertia,
  angular momentum, rotational energy and the analogy with *p*²/2*m*), with the Quick example; 650 on the
  Schrödinger equation on a ring and the cyclic boundary condition (Math note 2); 550 on quantized angular
  momentum, the energies and the twofold degeneracy, with Figure 1; 350 on the ring without zero-point energy and
  the misconception; 400 on running and standing waves, the sense of circulation and Figure 2; 650 on benzene
  (the Worked example and the measured bands); 250 on what the ring leaves out and the ring current in words.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 16.1 | Motion on a ring | 5 | Classical rotation in a plane recalled: angle, angular velocity *ω*, moment of inertia *I* = *mr*<sup>2</sup>, angular momentum *L* = *Iω*, rotational energy *E* = *L*<sup>2</sup>/2*I* (in analogy to *p*<sup>2</sup>/2*m*); the particle on a ring: cyclic boundary condition, quantized angular momentum, the quantum number *m*<sub>*l*</sub>, two-fold degeneracy; π electrons of a cyclic molecule as a particle on a ring | Radians and angular velocity (recalling *ω* from Section 13.1, now for rotation); periodic functions and e<sup>i*mφ*</sup> |

  The title was renamed by the title check (draft 0.1 "Rotation in a plane", close to Atkins 7F.1 "Rotation in two
  dimensions" and Engel & Reid "… for Rotation in Two Dimensions"). Avoid these subsection headings (Atkins 7F.1,
  Engel & Reid 7, McQuarrie & Simon, from memory, not from a checked contents page; the style checker checks):
  "Rotation in two dimensions", "The particle on a ring" alone, "The qualitative origin of quantized rotation",
  "The solutions of the Schrödinger equation", "Quantization of angular momentum", "The rigid rotor in two
  dimensions", "Classical rotation". Write "two-fold" as **"twofold"** in your text (Merriam-Webster closes it; the
  outline's hyphen is not binding). Headings that state the physics are better ("Rotation recalled", "A wave that
  must join itself", "Angular momentum in whole units of *ħ*", "Two directions, one energy", "A ring with no
  zero-point energy", "Benzene as a ring of electrons").
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch16_opener.tex` is the orchestrator's, do
  not edit it): "the microwave spectrum of a molecule in interstellar space, the ring currents of benzene and the
  shapes of atomic orbitals all follow from one quantity, angular momentum, and from the rule that it comes in fixed
  amounts." The interstellar line and the orbital shapes belong to 16.3; **the ring currents of benzene are yours**,
  in words only: the two states ±*m*<sub>*l*</sub> circulate in opposite senses; in a magnetic field perpendicular to the
  ring they no longer have the same energy, and the π electrons as a whole circulate around the ring, a ring current
  (term). The registry holds no ring-current or NMR value (its evidence is Chapter 24's): no number, no pointer, one
  to three sentences, hedged where it interprets.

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

**The sections before and after yours, verbatim from the outline.** Before: 15.3, "Quantized vibration | 5 | The
classical oscillator recalled: Hooke's law, the force constant, angular frequency *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup> and
frequency, energy and turning points; reduced mass; the quantum oscillator: equally spaced energies with zero-point
energy, wavefunctions, probability beyond the classical turning points; molecular vibrations as the main
application (spectra in Chapter 22) | Frequency and angular frequency, *ω* = 2π*ν* (recalled briefly from Section
13.1); even and odd functions and their integrals; the Gaussian function". After: 16.2, "Angular momentum as a
vector | 5 | The cross product: its size, the right-hand rule and its components; classical angular momentum
**L** = **r** × **p**; the quantum operators for the components; why the components do not commute, so that only
*L*<sup>2</sup> and *L*<sub>*z*</sub> have sharp values together; the vector model and space quantization | The cross product
(taught here, beyond a Math note); components of a vector". No earlier section of Chapters 13–16 exists yet; none
has a Key idea to quote. Chapter 15 (parallel) will establish the box (15.1: *E*<sub>*n*</sub> = *n*²*h*²/8*mL*², zero-point
energy, nodes, the correspondence principle, the cyanine dyes), degeneracy (15.2) and the oscillator (15.3).

**So in this section:** cite 13.1 for *ω* in rad s⁻¹ and radians against cycles (your Math note 1 adds only rotation);
14.1 for the Schrödinger equation and for Euler's formula and complex numbers (taught there; do not teach them
again); 14.2 for normalization and **single-valuedness**, which is what the cyclic boundary condition expresses;
14.3 for the momentum operator, eigenvalue equations and superpositions; 14.4 for the uncertainty principle (the
ring's *m*<sub>*l*</sub> = 0 state); 15.1 for the box and the zero-point energy you contrast with; 15.2 for the term
degeneracy (do not `\term` it again). Never `\ref` their equations.

Number the ring energies (`eq-ch16-rin-energy`, *E* = *m*<sub>*l*</sub>²*ħ*²/2*I*), the ring wavefunctions
(`eq-ch16-rin-psi`, *ψ* = (2π)<sup>−1/2</sup>e<sup>i*m*<sub>*l*</sub>*φ*</sup>), the angular-momentum eigenvalue (`eq-ch16-rin-lz`,
*L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*) and the classical rotational energy (`eq-ch16-rin-classical`, *E* = *L*²/2*I*); 16.2 cites the
operator *L̂*<sub>*z*</sub> = −i*ħ* d/d*φ* and *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ* by your section, and 16.3 reuses your e<sup>i*m*<sub>*l*</sub>*φ*</sup> as the
*φ* part of the spherical harmonics.

**Delivering.** 16.2 and 16.3 build on your *L̂*<sub>*z*</sub> = −i*ħ* d/d*φ* and on *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*: write the operator
explicitly, as the angular partner of 14.3's −i*ħ* d/d*x* (the arc length *s* = *rφ* and the chain rule turn one into
the other, Section 0.2's Eq. 0.4, cite).

**After this section (forward links).** None needed; at most one pointer, only to the next few sections and
delivered there. If you keep one, the natural one is "Section 16.2 lets the axis of rotation point anywhere in space"
(delivered by 16.2). No pointer to Chapter 24 (NMR) or 20.2 (Hückel).

## 3. Prerequisites the reader brings

General physics: uniform circular motion, angular velocity, torque in words, the moment of inertia of a point mass,
kinetic energy. General chemistry: benzene's six π electrons and its delocalized ring; orbitals hold at most two
electrons. Calculus: sine and cosine, the chain rule (0.2), the second derivative. Chapters 13–14 (parallel): *ω* in
rad s⁻¹, complex numbers and Euler's formula, the Schrödinger equation, \|*ψ*\|², normalization, single-valued
wavefunctions, operators, eigenvalues, superpositions, the uncertainty principle. Chapter 15 (parallel): the box, its
zero-point energy, degeneracy.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *e*, *m*<sub>e</sub>** (§2); ***ψ*, *Ĥ*, *E*, *m*<sub>*l*</sub>** (quantum number), ***p*** (momentum),
***λ*** (wavelength) (§5); vectors bold italic and operators with hats (§1).

**Not in notation.md; use these forms and list them in your note** (the outline's decision 9 names *ω*, *I*, ***L***
and *L*; the three Chapter 16 writers use the same forms, and the chapter reader collects one batch in
`work/ch16/notation_proposals_ch16.md`):

- ***φ***, the angle around the ring in radians (the fugacity coefficient *φ* is Part I's).
- ***ω***, the angular velocity d*φ*/d*t* in rad s⁻¹; say once that it is the same kind of quantity as 13.1's angular
  frequency, measured in the same unit (in 15.3 it is the oscillator's angular frequency; different sections).
- ***I***, the moment of inertia, *I* = *mr*² for a point mass on a circle of radius *r*.
- ***L*** the angular momentum and ***L*<sub>*z*</sub>** its component along the axis of the ring; for motion in a plane the
  two coincide in size, and the *z* subscript prepares 16.2. Hat for the operator, ***L̂*<sub>*z*</sub>**.
- ***r***, the radius of the ring; ***s*** = *rφ*, the arc length (only if you show the change of variable).
- ***m*** a mass (the electron's is *m*<sub>e</sub>); ***m*<sub>*l*</sub>** the quantum number, always with its subscript, also
  in exponents: e<sup>i*m*<sub>*l*</sub>*φ*</sup> (the outline writes e<sup>i*mφ*</sup>; with a bare *m* the exponent would read as a mass).
- The ring current in words; HOMO and LUMO spelled out once (15.1 introduces them; say them again in words).

**Collisions:**

- ***ω*** angular velocity (here) and angular frequency (13.1, 15.3): one quantity in two settings, same unit; never
  a second meaning in this section.
- ***L*** angular momentum here; **never a box length** (Chapter 15's *L*): compare with the box by "a box whose length
  equals the ring's circumference, 2π*r*". The liter (upright L) does not appear.
- ***I*** moment of inertia; ionic strength (7.5) and intensity (Part IV) do not appear.
- ***r*** radius, **never *R*** (gas constant), never *a*<sub>0</sub> (Bohr radius).
- ***v*:** no speed symbol (*v* is the vibrational quantum number in Part III and IV); write the speed on the ring as
  *rω* or in words, and the linear momentum as *p*.
- **i and e upright** (`\mathrm{i}`, `\mathrm{e}`); the elementary charge *e* is italic (eV conversion only).
- **No *g***: "twofold degenerate", "two states of equal energy".
- **° only for standard states** (no temperatures are needed in this section).

**Terms** (`\term` once each): angular velocity, moment of inertia, angular momentum (classical, here first; 16.2 will
not term it again), particle on a ring, cyclic boundary condition, ring current. Do not `\term` degeneracy (15.2),
zero-point energy (15.1), quantum number (15.1), wavefunction, eigenvalue, normalization (Chapter 14), angular
frequency (13.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 15 and 16 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch15/registry_values.md` (it covers Chapters 15 and 16; your part is "16.1 Motion on a ring") and its numbers
check `work/ch15/flags_registry.json` (complete: 0 errors, 4 should-fix, 4 suggestions; every finding concerns every
section: read it before you finalize any number and say in your note how you handled those that touch you). For
orientation: N1 and N5 concern CO (16.3), N2, N3, N7, N8 the Chapter 15 enzyme, corral and STM, N4 and N6 the
nuclides and two trailing zeros (15.3). **None of them touches 16.1's data.**

Your keys:

- **Ring radius:** `species.C6H6.bond_length_CC_cccbdb` (1.397 Å = 139.7 pm; a regular hexagon's radius equals its
  side, so the carbon ring's radius equals the C–C bond length: say so in a clause). Placing the π electrons on a
  circle through the carbon nuclei is a model choice: say it is one.
- **Measured bands of benzene:** `species.C6H6.uv_bands_gas_james` (gas phase: the strong band with its maximum at
  178.0 nm, 6.97 eV; a weaker band whose **lowest vibronic peak** lies at 204.2 nm, 6.07 eV: say "a band that begins
  near 204 nm" or "whose first peak lies at", never "a maximum at 204.2 nm") and
  `species.C6H6.uv_absorption_cyclohexane_photochemcad` (a very weak band at 254.8 nm in cyclohexane solution, *ε* =
  210 L mol⁻¹ cm⁻¹; do not print *ε*, Part IV's symbol, unless you say "about a thousandth of a strong dye's
  absorption" with numbers from the script and the stored dye values of 15.1's key). The two entries come from
  different sources and phases (gas; solution): keep them in separate sentences, or say so in a table. Do not print
  the bands' symmetry labels (¹E<sub>1u</sub> …): they are group theory (Chapter 21); describe them as strong, weaker and
  very weak.
- **Constants:** `constants.h`, `constants.c`, `constants.e`, `constants.m_e`. Registry derive: with *r* = 139.7 pm the
  energy unit *ħ*²/2*m*<sub>e</sub>*r*² = 1.952 eV (my rough check); six π electrons fill *m*<sub>*l*</sub> = 0, ±1; the lowest
  transition, ±1 → ±2, needs Δ*E* = 3*ħ*²/2*m*<sub>e</sub>*r*² = 5.857 eV, *λ* = 211.7 nm, between the measured 204.2 nm
  (first peak of the weaker gas band) and the very weak 254.8 nm band, with the strong band at 178.0 nm. The model gives
  one transition; electron repulsion splits it into three bands (the registry note: hedge as the accepted
  explanation, with no numbers beyond the stored bands). *hc*/*λ* reproduces the table's eV values (6.965 and 6.072 eV).

**Missing.** No ring-current strength or NMR shift (Chapter 24); no other cyclic π system (no cyclooctatetraene,
porphyrin, cyclic polyene or annulene spectra): if you want a second ring for a Practice item, use a chosen radius
said to be illustrative, or propose a sourced molecule; no data on rotating everyday or molecular objects for the
classical recall (keep the classical paragraphs in symbols, or use the electron on the benzene ring as the one worked
scale, as the Quick example does). A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s161-…}` from
`compute/ch16/ch16_01.py`. Values that earlier chapters printed are recomputed from the registry in your own script,
never read from their `\val` keys.

## 6. Math to explain at first use

1. **Radians and angular velocity** (recalling *ω* from 13.1, now for rotation), at the classical recall: an angle in
   radians is the arc length divided by the radius, *φ* = *s*/*r*, so a full turn is 2π rad; the angular velocity
   *ω* = d*φ*/d*t* is in rad s⁻¹, and a body turning at *ω* makes *ω*/2π turns per second, just as 13.1's *ω* = 2π*ν*
   relates radians to cycles. One to four sentences; 0.3 already warned that small-angle formulas need radians (cite
   `sec-ch00-estimates` in a clause if useful).
2. **Periodic functions and e<sup>i*m*<sub>*l*</sub>*φ*</sup>**, at the cyclic boundary condition: a function of the angle must
   return to its value after a full turn, *ψ*(*φ* + 2π) = *ψ*(*φ*); by Euler's formula (14.1, cite) e<sup>i*m*<sub>*l*</sub>2π</sup> =
   cos 2π*m*<sub>*l*</sub> + i sin 2π*m*<sub>*l*</sub>, which equals 1 only when *m*<sub>*l*</sub> is a whole number, positive, negative or
   zero; and \|e<sup>i*m*<sub>*l*</sub>*φ*</sup>\|² = 1 at every angle, so these states spread the particle evenly around the ring.
   One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text.

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (Math notes in the flow, a Worked example with Your turn), `book/src/ch02_03.tex` (a quantity
recalled and then used, rotation adding to a heat capacity in words), `book/src/ch00_03.tex` (radians in the
small-angle formula), `book/src/ch11_02.tex` (a misconception opened with "It is tempting to think"), their practice
and solution files, and `book/compute/ch12/ch12_02.py`. The voice comes from `spec/voice_textbook.md` (§5 samples, §6
what sounds wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch16_01.tex` | replace the placeholder; starts `\section{Motion on a ring}\label{sec-ch16-ring}` (numbers as 16.1) |
| `SB/src/ch16_01_practice.tex` | `\practicegroup{sec-ch16-ring}`, then `\practiceitem{prc-ch16-rin-…}{…}` and `\challengeitem{chl-ch16-rin-…}{…}` |
| `SB/src/ch16_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch16/ch16_01.py` | every number; writes `SB/compute/out/ch16_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch16_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch16/16-01/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P16.n and C16.n); the record of the macros,
file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In your
prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `rin-`: `eq-ch16-rin-…`, `fig-ch16-rin-…`, `tab-ch16-rin-…`,
`ex-ch16-rin-…`, `der-ch16-rin-…`, `prc-ch16-rin-…`, `chl-ch16-rin-…`. `\val` keys start with `s161-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch16.tex`, the placeholders for 16.2 and 16.3, the opener, Chapters 0–15, the style files (`opchem-print.sty`,
`book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build scripts; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no
code listings. Name in your note where an interactive would go (candidate: a ring on which the real part of
e<sup>i*m*<sub>*l*</sub>*φ*</sup> turns in time, with a slider for *m*<sub>*l*</sub> and a choice between a running and a standing wave; its
static equivalent is Figure 1).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s161/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch16\.S1|Ch16|Ch16\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s161/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s161/src/ch16_01.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the Schrödinger equation on the ring with its second derivative in *φ*, the wavefunction with
(2π)<sup>−1/2</sup>, the chain from −(*ħ*²/2*m*) d²/d*s*² to −(*ħ*²/2*I*) d²/d*φ*², the benzene gap 3*ħ*²/2*m*<sub>e</sub>*r*² with
numbers, and any line with numbers and units; set them as `align` lines and check the 320 px reflow. A table of the
measured bands (if you use one: band, phase, *λ*/nm, *E*/eV) needs a marked header row and right-aligned numeric
cells. Check that MathML reads *m*<sub>*l*</sub> in exponents, e<sup>i*m*<sub>*l*</sub>*φ*</sup>, *L̂*<sub>*z*</sub>, −i*ħ* d/d*φ* and *ħ*²/2*I* sensibly.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Rotation recalled, as text with Math note 1 and a Quick example** (outline header: recalled, not assumed). A point
  mass *m* on a circle of radius *r*: the angle *φ* (Math note 1), the angular velocity *ω*, the speed *rω* (in words,
  no *v*), the linear momentum *p* = *mrω*; the angular momentum (term) *L* = *rp* = *Iω* with the moment of inertia
  (term) *I* = *mr*²; the energy ½*mr*²*ω*² = ½*Iω*² = *L*²/2*I* (`eq-ch16-rin-classical`), which has the same form as
  *p*²/2*m*, with *I* in place of *m* and *L* in place of *p*. Classically *L* can take any value. A **Quick example** (3–5
  lines): an electron on a ring of benzene's radius has *I* = *m*<sub>e</sub>*r*² of order 10⁻⁵⁰ kg m², so the natural energy
  unit *ħ*²/2*I* is about 1.95 eV (script), far above *k*<sub>B</sub>*T*: rotation of an electron on a molecular ring is
  quantum through and through. (Keep it to the energy scale; avoid giving the electron a speed around the ring, which
  invites the planetary picture of `spec/style_guide.md` §9.)
- **A wave that must join itself, as text with Math note 2.** On the ring the only coordinate is *φ*; the kinetic-energy
  operator −(*ħ*²/2*m*) d²/d*s*² with *s* = *rφ* becomes −(*ħ*²/2*I*) d²/d*φ*² (chain rule, cite 0.2), and *V* = 0 on the ring.
  The solutions are complex exponentials of the angle (14.1's free particle, bent into a circle; write no bare *k*
  here); single-valuedness (14.2)
  requires *ψ*(*φ* + 2π) = *ψ*(*φ*): the cyclic boundary condition (term, Math note 2). Picture: a whole number of
  wavelengths must fit around the circumference, 2π*r* = \|*m*<sub>*l*</sub>\|*λ*. `eq-ch16-rin-psi`, normalized over 0 to 2π.
- **Angular momentum in whole units of *ħ*, as text with Figure 1.** *L̂*<sub>*z*</sub> = −i*ħ* d/d*φ* (the angular partner of
  14.3's momentum operator) acting on e<sup>i*m*<sub>*l*</sub>*φ*</sup> gives `eq-ch16-rin-lz`, *L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*; with
  *E* = *L*<sub>*z*</sub>²/2*I*, `eq-ch16-rin-energy`. Meaning: angular momentum comes in whole multiples of *ħ*, positive for one
  sense of circulation and negative for the other, and the energy depends only on *m*<sub>*l*</sub>², so each level with
  *m*<sub>*l*</sub> ≠ 0 is twofold degenerate (15.2's term). Limiting case: a large ring or a heavy particle has finely spaced
  levels, the classical continuum of *L* (15.1's correspondence principle, cite). A one-sentence check against the box:
  the ring's levels equal those of a box whose length is the circumference, with *n* = 2\|*m*<sub>*l*</sub>\| (a Practice item
  shows it), except that the ring also allows *m*<sub>*l*</sub> = 0.
- **A ring with no zero-point energy, as text with a Common misconception.** *m*<sub>*l*</sub> = 0 is allowed: a constant
  wavefunction joins itself, and its energy is zero. The misconception, worded as the wrong idea and opened as "It is
  tempting to think" (16.2 uses "Some students", 16.3 "A common expectation"): "It is tempting to think that every
  confined particle keeps a zero-point energy, as the particle in a box of Section 15.1 does." Reply: in the box the
  walls force the wavefunction to vanish, which bends it and costs kinetic energy; the ring has no walls, and the
  *m*<sub>*l*</sub> = 0 state is flat; the uncertainty principle (14.4, cite) is satisfied because a particle with sharp
  *L*<sub>*z*</sub> = 0 has a completely uncertain angle (\|*ψ*\|² = 1/2π everywhere). The number: zero, against the box's
  *h*²/8*mL*² for a box of the same circumference (script, in eV for the benzene-sized ring).
- **Two directions, one energy: running and standing waves, as text with Figure 2.** e<sup>+i*m*<sub>*l*</sub>*φ*</sup> and
  e<sup>−i*m*<sub>*l*</sub>*φ*</sup> are waves running in opposite senses with opposite *L*<sub>*z*</sub>; their sum and difference, cos *m*<sub>*l*</sub>*φ*
  and sin *m*<sub>*l*</sub>*φ*, are standing waves with 2\|*m*<sub>*l*</sub>\| nodes around the ring and the same energy, but no sharp
  *L*<sub>*z*</sub> (a measurement would give +*m*<sub>*l*</sub>*ħ* or −*m*<sub>*l*</sub>*ħ* with equal probability, 14.3's superposition: exact here,
  and a Challenge). This sets up 16.3, where the same pairs reappear as the *φ* parts of the spherical harmonics, and
  17.2, where the real orbitals are such combinations (no pointer needed).
- a **Worked example** (`ex-ch16-rin-benzene`): "Where does the ring model put the first absorption of benzene?" Method:
  the ring radius from the C–C bond length (§5); six π electrons fill *m*<sub>*l*</sub> = 0 and ±1 (two per state, as orbitals
  hold two electrons in general chemistry); the lowest transition takes an electron from ±1 to ±2, Δ*E* = (4 − 1)*ħ*²/2*m*<sub>e</sub>*r*²;
  *λ* = *hc*/Δ*E* (cite 13.2's *E* = *hν* or 0.1's habit). Answer: about 5.86 eV, 212 nm (script). What the student would ask:
  why not use the box of 15.1? (Benzene's π electrons have no ends to stop at; the ring is the box without walls.)
  Your turn: the angular momentum of an electron in the LUMO, in J s and in units of *ħ* (answer in brackets).
- **Benzene as a ring of electrons, as text after the example:** the measured spectrum has three bands, a strong one
  with its maximum at 178.0 nm and a weaker one beginning near 204 nm in the gas, and a very weak one at 254.8 nm in
  cyclohexane (§5); the model's single 212 nm transition lies among them; repulsion between the π electrons, which the
  model leaves out, splits the one transition into three bands (hedged as the accepted explanation). Then the ring current
  in words (§1, Chapter idea). What the model leaves out, in one sentence: the ring is a hexagon of six atoms, not a
  smooth circle.

Box count: Quick example, Common misconception, Worked example, plus two Math notes; no two of a type adjacent. No In
practice box is needed (benzene is the application); none is stored that would carry a number.

**History.** None needed, and no historical image (nothing stored fits).

Figures (two):

1. **Only whole waves fit** (`fig-ch16-rin-waves`): for *m*<sub>*l*</sub> = 0, 1, 2 and 3, the real part of e<sup>i*m*<sub>*l*</sub>*φ*</sup>
   drawn as a wavy line around a circle (radius plus a small amplitude times cos *m*<sub>*l*</sub>*φ*), four small panels or one
   row, computed in the script. Message: around a ring only a whole number of wavelengths joins up, and each step in
   *m*<sub>*l*</sub> adds one wavelength. Brand colors with distinct dash patterns; labels on the plot. One message, shown four
   times; if a checker counts four messages, say why in your note.
2. **Benzene's levels** (`fig-ch16-rin-levels`): the ring levels *m*<sub>*l*</sub> = 0, ±1, ±2, ±3 at heights proportional to
   *m*<sub>*l*</sub>² (energies in eV for benzene's radius, script), pairs drawn side by side, six electrons as up and down
   half-arrows or dots (choose dots if arrows would suggest spin, which is 17.3's), and the HOMO → LUMO arrow labeled with
   the computed 212 nm. Message: six π electrons fill the single level and the first pair, and the lowest absorption
   lifts one into the next pair. A schematic computed from the model: TikZ or matplotlib.

Each figure with caption (finding first; "computed for an electron on a ring of radius …"), alt text and long
description through `\val` (literal Unicode), and CSV of the plotted data where it is a data plot.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the first four energies of an electron on a ring of a chosen radius (said to be
illustrative) and the wavelength of its lowest transition when it holds a stated number of π electrons; show that the
ring's levels are those of a box whose length is the circumference, with *n* = 2\|*m*<sub>*l*</sub>\| (Math skill: substituting
*L* = 2π*r* in words, since *L* is angular momentum here); the angular momentum of an electron with *m*<sub>*l*</sub> = 3 in J s;
the probability of finding an electron in the state cos *φ* (normalized) within 30° of *φ* = 0, against the uniform
state (Math skill: integrating cos²); how the benzene gap would change if the ring radius were 5 percent larger (chosen);
the number of nodes of cos 2*φ* and sin 2*φ* around the ring; the classical angular velocity of a point mass with a stated
*I* and *L* (symbols or chosen values, said to be illustrative). Challenges 1–3, for example: show that cos *m*<sub>*l*</sub>*φ* is an
eigenfunction of *Ĥ* but not of *L̂*<sub>*z*</sub>, write it as a superposition of e<sup>±i*m*<sub>*l*</sub>*φ*</sup> and find the probabilities of the
two outcomes of a measurement of *L*<sub>*z*</sub> (14.3, cite); derive *L̂*<sub>*z*</sub> = −i*ħ* d/d*φ* from −i*ħ* d/d*s* with *s* = *rφ*
(Math skill: the chain rule); for a ring holding 4*n* + 2 π electrons (benzene is *n* = 1), show that the highest occupied
level is always full and find the lowest transition energy in units of *ħ*²/2*m*<sub>e</sub>*r*² (no aromaticity claims beyond the
model; 20.2 owns the 4*n* + 2 rule). Each with a full worked solution whose numbers come from the compute script. Avoid
the cross product and three-dimensional angular momentum (16.2), the sphere and the rigid rotor (16.3), and Hückel theory
(20.2).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification after it
rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** What happens to the energy and the angular momentum of a particle that can move only around a circle?
- **Answer:** Its wavefunction must join itself after a full turn, so its angular momentum about the axis comes only in
  whole multiples of *ħ*, *m*<sub>*l*</sub>*ħ*, and its energy is *m*<sub>*l*</sub>²*ħ*²/2*I*: a lowest level at zero, every higher level
  twofold, one state for each sense of circulation; six π electrons on a ring of benzene's size then absorb near 212 nm,
  among the bands benzene shows.
- **Steps** (one per planned subsection):
  1. Rotation recalled (*φ*, *ω*, *I*, *L*, *E* = *L*²/2*I*; Quick example).
  2. A wave that must join itself (the Schrödinger equation on a ring; the cyclic boundary condition).
  3. Angular momentum in whole units of *ħ* (*L*<sub>*z*</sub> = *m*<sub>*l*</sub>*ħ*, the energies, the twofold degeneracy; Figure 1).
  4. A ring with no zero-point energy, and two directions with one energy (the misconception; running and standing
     waves).
  5. Benzene as a ring of electrons (the Worked example, Figure 2, the measured bands, the ring current in words).
- **Entry (suggested): the result itself.** "An electron that can move only around a ring can carry angular momentum
  about its axis only in whole multiples of *ħ*: one, two or three units, in either sense, or none at all." Then the
  lead says why (the wave must join itself) and what follows for benzene, and the classical recall begins. 16.2 opens
  with a puzzle (a vector that can never point along the axis it is measured on) and 16.3 with the familiar shapes of
  s, p and d orbitals; keep yours the result itself, or choose another entry that differs from both. By the end of the
  first printed page the reader knows that classical rotation is recalled only to be quantized, and that benzene is the
  test.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **0.2** `sec-ch00-calculus`: the chain rule, Eq. 0.4 `eq-ch00-clc-chain` (for d/d*s* → d/d*φ*), the derivative as a slope
  and a rate. Cite; do not re-teach.
- **0.3** `sec-ch00-estimates`: sin *θ* ≈ *θ* for small angles "in radians; in degrees the slope at zero is not 1"
  (`book/src/ch00_03.tex`, lines 183–190). Cite it in Math note 1 if useful.
- **1.2** `sec-ch01-speeds` and **2.3** `sec-ch02-heatcap`: molecules "can also rotate and vibrate" (1.2, line 123), and a
  linear molecule "stores energy by rotating about the two axes perpendicular to its bond, and this rotation adds *R* to
  *C*<sub>*V*,m</sub>" (2.3, lines 197–199). Classical rotation of molecules is in the book in words only; your recall gives
  the quantities. Molecular rotation (the rigid rotor) is 16.3's; heat capacities are Part V's.
- **Benzene in Parts I and II:** a familiar liquid (2.5 expansion coefficient, 3.1–3.2 enthalpies, 4.2 Trouton's rule, 6.x
  phase data, 7.x benzene–toluene): no earlier section uses its ultraviolet spectrum, its bond length or its π electrons.
  15.1 (parallel) uses benzene's C–C bond length only as a typical conjugated bond for its dye boxes; your ring is
  benzene itself.
- **11.3** `sec-ch11-oscillations` has a "rotating spiral wave" (a term there): unrelated, do not confuse.
- **Taken examples:** no earlier section uses a particle on a ring or a moment of inertia. Do not reuse an earlier worked
  example.
