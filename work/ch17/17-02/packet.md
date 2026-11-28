# Section packet: 17.2 Shapes and sizes of orbitals

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s172/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 17.2 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 17.1 and 17.3, are heading-only placeholders while they are written in parallel: cite them only by
their section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2.

## 1. Assignment

- **Section:** 17.2 *Shapes and sizes of orbitals*, Chapter 17 *The one-electron atom*, the second of three
  sections.
- **Length:** the outline gives 6 pages; word target 6 × 800 = 4,800 words ± 20 percent (3,840–5,760), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). The outline asks
  writers in Chapters 13–17 to write to the target rather than stop early. A fair split: about 650 words on the
  quantum numbers, their allowed values, the degeneracy and the letters; 750 on the radial wavefunctions and
  radial nodes (with a short table of *R*<sub>*nl*</sub> for *n* ≤ 3 and Figure 2); 900 on the radial distribution
  function and the most probable radius, the section's main result, with Math notes 1 and 2, Figure 1 and the
  Worked example; 500 on the mean radius and *n*<sup>2</sup> (Math note 3); 600 on Rydberg atoms with the In practice
  box; 900 on real p and d orbitals and boundary surfaces with Figure 3; 400 on the misconception; 100 to spare.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 17.2 | Shapes and sizes of orbitals | 6 | The quantum numbers *n*, *l*, *m*<sub>*l*</sub> and their allowed values; radial wavefunctions and radial nodes; the radial distribution function and the most probable radius; the mean radius grows as *n*<sup>2</sup>; Rydberg atoms: at *n* near 100 an atom is about a micrometer across, the size of a bacterium (numbers from the compute script), made in laboratories with lasers (*n* of several hundred) and detected in interstellar gas by radio astronomy (*n* near 1000); real p and d orbitals as combinations of the complex ones; boundary-surface plots (misconception: electrons move in orbits like planets) | The volume of a thin spherical shell, 4π*r*<sup>2</sup>d*r*; finding a maximum by setting the derivative to zero; scaling with a power (*n*<sup>2</sup>) |

  The title was renamed by the title check (it was "Atomic orbitals and their shapes", close to Atkins 8A.2
  "Atomic orbitals and their energies"). Avoid these subsection headings (Atkins 8A, Engel & Reid 9, McQuarrie &
  Simon 6, from memory, not from a checked contents page; the style checker checks): "Atomic orbitals and their
  energies", "Shells and subshells", "s orbitals", "p orbitals", "d orbitals", "Radial distribution functions"
  alone, "The Hydrogen Atom Wave Functions", "Hydrogen Atomic Orbitals". Standard names ("Rydberg atoms", "The
  radial distribution function" with a qualifier) are acceptable under the title principle (`spec/CHANGELOG.md`,
  2026-11-12); headings that state the physics are better ("Three labels for every state", "Where the radial
  function changes sign", "How far from the nucleus", "Size grows as *n* squared", "Atoms the size of bacteria",
  "The shapes chemists draw").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch17_opener.tex` is the
  orchestrator's, do not edit it): "the hydrogen atom is the only atom whose Schrödinger equation is solved
  exactly, and its orbitals are the alphabet in which all of chemistry's electronic structure is written." Your
  section is where the alphabet is written out: label, size and shape of each orbital.

## 2. Neighbors

**Who owns what in Chapter 17 and the chapters it builds on.** Chapters 13–16 and the other two sections of
Chapter 17 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch13-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency, *ν̃* in cm⁻¹ (`sec-ch13-waves`); photons (`sec-ch13-photons`); line spectra and the Balmer formula as data (`sec-ch13-discrete`); de Broglie (`sec-ch13-matterwaves`) | 13.1–13.4 |
| The Schrödinger equation and **complex numbers, the complex conjugate, Euler's formula** (`sec-ch14-schrodinger`) | 14.1 |
| **The Born interpretation, |*ψ*|<sup>2</sup> as a probability density, normalization, the probability of finding a particle in a region as an integral** (`sec-ch14-born`) | 14.2 |
| Operators, eigenvalue equations, **expectation values**, orthogonal functions, superpositions (`sec-ch14-operators`) | 14.3 |
| Uncertainty; the postulates (`sec-ch14-uncertainty`) | 14.4 |
| **Nodes** of box wavefunctions (`sec-ch15-box`); separation of variables (`sec-ch15-tunneling`); probability beyond the classical turning points, even and odd functions (`sec-ch15-oscillator`) | 15.1–15.3 |
| *m*<sub>*l*</sub> and e<sup>i*m*<sub>*l*</sub>*φ*</sup>, two-fold degeneracy of ±*m*<sub>*l*</sub> on a ring (`sec-ch16-ring`); **only *L*<sup>2</sup> and *L*<sub>*z*</sub> sharp together, the vector model** (`sec-ch16-angmom`); **the particle on a sphere, the spherical harmonics *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>, *l* and *m*<sub>*l*</sub> with |*m*<sub>*l*</sub>| ≤ *l*, their shapes ("the s, p and d patterns that return in Section 17.2"), spherical polar coordinates and the volume element** (`sec-ch16-rotor`) | 16.1–16.3 |
| The Coulomb potential; separation into *R*<sub>*nl*</sub>(*r*)*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>; the effective potential; **the ground state e<sup>−*r*/*a*<sub>0</sub></sup> by substitution; *a*<sub>0</sub>, *R*<sub>∞</sub>, *E*<sub>h</sub>; *E*<sub>*n*</sub> = −*Z*<sup>2</sup>(*μ*/*m*<sub>e</sub>)*hcR*<sub>∞</sub>/*n*<sup>2</sup> depending on *n* alone**; ionization energy; Lyman and Balmer; *Z*<sup>2</sup> and the reduced mass (`sec-ch17-hydrogen`) | 17.1 |
| **The quantum numbers *n*, *l*, *m*<sub>*l*</sub> and their allowed values (*l* ≤ *n* − 1); the degeneracy *n*<sup>2</sup>; the letters s, p, d, f and labels such as 2p; the term atomic orbital; radial wavefunctions (a table for *n* ≤ 3) and radial nodes (*n* − *l* − 1) and angular nodes (*l*); the radial distribution function *P*(*r*) and the most probable radius (Math notes 1 and 2, Worked example); ⟨*r*⟩ and its growth as *n*<sup>2</sup> (Math note 3); the 1/*Z* scaling of orbital sizes; Rydberg atoms (In practice); real p and d orbitals as combinations of the complex ones; boundary surfaces; the misconception of planetary orbits** | **17.2** |
| Stern–Gerlach, spin, the Bohr magneton, spin–orbit coupling and *j*, fine structure, Δ*l* = ±1, one-electron term symbols (`sec-ch17-spin`) | 17.3 |
| Shielding, penetration and the effective nuclear charge in many-electron atoms (`sec-ch18-helium`); the Pauli principle and filling (`sec-ch18-pauli`) | 18.2, 18.3 |

So in this section: cite 17.1 for the separation, the ground state and *E*<sub>*n*</sub> (one clause: you do not
re-derive the energies, and you take *a*<sub>0</sub> as 17.1 defines it); cite 16.3 for the spherical harmonics and the
volume element and deliver 16.3's pointer ("the s, p and d patterns of Section 16.3"), adding only what is new
here: that the full orbital is the product with a radial function, and what the real combinations look like; cite
14.2 for |*ψ*|<sup>2</sup> as a probability density, 14.3 for an expectation value, 14.1 for complex numbers and
Euler's formula. Use the word "orbital" for a one-electron wavefunction and `\term` it here (atomic orbital);
17.1 calls them wavefunctions. Spin is 17.3's: say "the three quantum numbers of this section"; at most one
clause that a fourth label, for spin, follows in Section 17.3 (your one forward pointer, delivered by 17.3).
Shielding and many-electron atoms are Chapter 18's: when you say that these orbitals are "the alphabet" of
chemistry, do not explain how other atoms use them.

Number these equations (suggested labels; later sections may cite them): the full orbital *ψ*<sub>*nlm*<sub>*l*</sub></sub> =
*R*<sub>*nl*</sub>*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup> (`eq-ch17-orb-product`, unless 17.1's form suffices: then cite 17.1 in words and
do not number it), the allowed values (`eq-ch17-orb-allowed`, as a display of three conditions, or in text), the
radial distribution function *P*(*r*) = *r*<sup>2</sup>*R*<sub>*nl*</sub><sup>2</sup> (`eq-ch17-orb-rdf`), the most probable radius of 1s
(`eq-ch17-orb-rmp`), the mean radius ⟨*r*⟩<sub>*nl*</sub> = (*a*<sub>0</sub>/2*Z*)[3*n*<sup>2</sup> − *l*(*l* + 1)] (`eq-ch17-orb-mean`,
stated as a result for the hydrogen-like functions; check one case, 1s, by integration in the text or a
Challenge), and the real combinations p<sub>*x*</sub>, p<sub>*y*</sub> (`eq-ch17-orb-real`). Sections 18.2 and 18.3 will use
the radial distribution function and the labels; Chapter 19 will use the real p orbitals.

**One set of rules for Chapter 17** (all three packets carry them):

- **Energies** in eV for atomic levels and ionization energies (0.1 defines the electronvolt, `sec-ch00-units`),
  with cm⁻¹ beside them where spectroscopists' wavenumbers are the data; *E*<sub>h</sub> where atomic units are clearer.
  Wavelengths in nm (the registry stores Å: convert), sizes in pm (*a*<sub>0</sub> = 52.9 pm) or µm for Rydberg atoms;
  no Å in the text.
- **Vacuum and air.** The Rydberg formula and level differences give vacuum wavenumbers. ASD prints wavelengths
  above 200 nm in standard air. Compare like with like; quote an air wavelength only as "in air". (Here this
  touches only a Rydberg-atom radio frequency, which has no such issue.)
- **Measured against computed.** Sizes and distributions of hydrogen orbitals are computed from the hydrogen-like
  functions; the principal quantum numbers of Rydberg atoms are what the sources report from measured spectra; the
  bacterium length is a measured value from a secondary compilation (use it as an order of magnitude). Captions and
  text say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs;
  numbers of 10,000 or more take thousands commas in prose or scientific notation in math mode.
- **Atomic units:** *a*<sub>0</sub> and *E*<sub>h</sub> come from 17.1; you use *a*<sub>0</sub> throughout (express radii as
  multiples of *a*<sub>0</sub>/*Z* and give pm or µm once where a size matters).

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **1.2** (`sec-ch01-speeds`): **the radial distribution has the same structure as the Maxwell–Boltzmann
  distribution** (`eq-ch01-spd-mb`): 1.2 explains the factor 4π*v*<sup>2</sup> as the area of a sphere of radius *v*
  ("lie on a sphere of radius *v*, whose area, 4π*v*<sup>2</sup>, grows with the square of the speed"), and the competition
  of a rising and a falling factor that gives one peak ("The two factors compete, and their product has a single
  peak"). Your Math note 1 cites this in one clause and adds only the thin shell of volume 4π*r*<sup>2</sup>d*r*; your
  Math note 2 cites 1.2's Math note on a peak (derivative zero, product rule) and adds nothing it already says. Do
  not explain the product rule again. This parallel is the best bridge the book offers; use it.
- **1.2** also has the Math note "A distribution function such as *f*(*v*) is a probability density, with units of
  inverse speed": *P*(*r*) has units of inverse length; cite in a clause.
- **0.2** (`sec-ch00-calculus`): derivatives, the product rule, exponentials, the integral as an area.

**Key ideas you build on, verbatim:**

- 1.2 (`sec-ch01-speeds`): "Temperature fixes the mean translational kinetic energy of gas molecules at
  $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number density set how
  far the molecules travel between collisions." (Only for the shape of the distribution.)
- 0.2 (`sec-ch00-calculus`): "An exponential describes an amount that falls by equal fractions in equal times, a
  derivative is the slope that gives a rate, and an integral is the area that adds up small contributions."
- Chapters 13–17.1 have no Key ideas yet. What they will establish, from the outline: 14.2, |*ψ*|<sup>2</sup> as a
  probability density and normalization; 14.3, expectation values; 15.1, nodes; 16.3, *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup> with
  their s, p, d patterns, the volume element; 17.1, *E*<sub>*n*</sub> depends on *n* alone, the ground state
  e<sup>−*r*/*a*<sub>0</sub></sup>, *a*<sub>0</sub> = 52.9 pm.

**After this section (forward links).** 17.3 adds spin; 18.2 uses the radial distribution for shielding and
penetration; 18.3 fills these orbitals. At most one forward pointer (see above). You **deliver** 16.3's pointer and
17.1's pointer (17.1 may say that Section 17.2 counts the states of each *n*: you do, *n*<sup>2</sup> without spin).

## 3. Prerequisites the reader brings

General chemistry: orbitals as labels (1s, 2p), the familiar pictures of s, p and d orbitals, often with the
belief that they are paths or containers; quantum numbers as rules. Physics: the volume and area of a sphere.
Calculus: derivatives and the product rule, integrals as areas, exponentials (Chapter 0). Chapters 13–16 and 17.1
(parallel): complex numbers and Euler's formula, probability density and normalization, expectation values, nodes,
spherical harmonics and their patterns, spherical polar coordinates and the volume element, *E*<sub>*n*</sub> and *a*<sub>0</sub>.

## 4. Notation (`spec/notation.md`)

**Listed:** ***a*<sub>0</sub>, *e*, *ε*<sub>0</sub>, *m*<sub>e</sub>, *h*, *ħ*, *c*** (§2); ***ψ*, *E*, *n*, *l*, *m*<sub>*l*</sub>, *Z*** (§5);
upright d, e, i; *ψ*\* for the complex conjugate (§1).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 17 writers use the same
forms; the chapter reader collects one batch for `spec/notation.md` §9; the outline's Decision 9 names
*R*<sub>*nl*</sub> and *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>):

- ***R*<sub>*nl*</sub>(*r*)**, the radial wavefunction (Decision 9, "with a note"): write it always with its subscripts
  and argument, say at first use that it is a function and neither the gas constant nor the Rydberg constant, and
  never write a bare *R*. (The proposal is *R*<sub>*nl*</sub>; with numbers write *R*<sub>10</sub>, *R*<sub>21</sub> or, more readably,
  *R*<sub>1s</sub>, *R*<sub>2p</sub>: choose one form and keep it; the subshell letter is upright.)
- ***Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*)**, *r*, *θ*, *φ* and the volume element as Section 16.3 writes them (16.3 is
  written in parallel and you may not read its work folder: write d*τ* for the volume element and list it; the chapter
  reader reconciles the forms).
- ***ψ*<sub>*nlm*<sub>*l*</sub></sub>** for an orbital, and labels in upright type: 1s, 2p<sub>*x*</sub>, 3d<sub>*z*<sup>2</sup></sub> (the
  coordinate subscripts italic, the letter upright).
- ***P*(*r*)** (propose), the radial distribution function, the probability per unit radius. (Pressure is lowercase
  *p*, absent from Part III; *P* is unused.)
- ***r*<sub>mp</sub>** (`r_\mathrm{mp}`, propose), the most probable radius, in the same form as 1.2's most probable speed
  *v*<sub>mp</sub> (`eq-ch01-spd-vmp`); **⟨*r*⟩** the mean radius, in 14.3's expectation-value notation.
- ***a*<sub>0</sub>/*Z*** for the size scale of a hydrogen-like ion; no new symbol.
- ***n*<sup>2</sup>** for the degeneracy (in words, "*n*<sup>2</sup> orbitals"); no degeneracy symbol (*g*<sub>*i*</sub> is Part V's,
  and *g* the *g*-factor of 17.3).

**Collisions:**

- ***R*:** never bare (gas constant, Rydberg constant *R*<sub>∞</sub> of 17.1, radial function *R*<sub>*nl*</sub>).
- **No volume symbol *V*:** the shell volume is written 4π*r*<sup>2</sup>d*r* directly, never d*V*, because *V*(*r*) is the
  potential energy in Part III (17.1) and *V* the volume in Part I. The volume element is 16.3's d*τ*.
- ***φ*** is the azimuthal angle only (the fugacity coefficient is Part I); never use *φ* for an orbital.
- ***p*** is momentum in Part III; the p orbital is an upright p (`\mathrm{p}`), the momentum an italic *p*; you do
  not need momentum.
- ***μ*:** not needed (if a hydrogen-like size needs the reduced mass, write it as 17.1 does; usually *a*<sub>0</sub>
  suffices; say once that the reduced mass changes sizes by less than 0.1 percent for hydrogen, script).
- **° only for standard states;** none here.

**Terms** (`\term` once each): atomic orbital, principal quantum number, orbital angular momentum quantum
number (or azimuthal quantum number, named once), magnetic quantum number (16.1 or 16.3, written in parallel, may
term *m*<sub>*l*</sub>'s name too: term it here and list the possible duplicate in your note), shell and subshell, degeneracy
(15.2 terms it in the outline's scope: use it without `\term`),
radial node, angular node (or nodal plane), radial distribution function, most probable radius, Rydberg atom, real
orbital (optional), boundary surface. Do not `\term` wavefunction, probability density, expectation value,
spherical harmonic, node (Chapters 14–16), or Bohr radius (17.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch17/registry_values.md` (it covers Chapters 17 and 18) and its numbers check
`work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9 suggestions; every finding concerns every
section; read it again before you finalize any number, decide in your script how to handle each finding that
touches you, and say so in your note). None of the twelve findings concerns your keys directly; N2 and N5 concern
hydrogen levels you do not need.

Your keys:

- **Constants:** `constants.a_0` (CODATA 2022), and the existing `h`, `c`, `e`, `epsilon_0`, `m_e`, `m_p` if you need
  *E*<sub>*n*</sub> or the reduced mass for a size; `constants.R_inf` for the Rydberg-atom binding energy and line
  frequency.
- **Rydberg atoms:** `materials.rydberg_atoms.interstellar_carbon_stepkin` (carbon radio recombination lines toward
  the supernova remnant Cassiopeia A, transitions with Δ*n* = 4 of *n* = 994–1009 near 26 MHz; Stepkin et al. 2007;
  the source calls the atoms "more than a million times larger" than in the ground state: 1009<sup>2</sup> = 1.02 ×
  10<sup>6</sup>, so the claim is about *n*<sup>2</sup>*a*<sub>0</sub>; do not quote the source) and
  `materials.rydberg_atoms.laboratory_strontium_ye` (strontium Rydberg atoms made by two-photon laser excitation, *n*
  300–500; Ye et al. 2013; not a record, so never write "the largest"; the same paper mentions alkali atoms near
  *n* = 300, not stored).
- **The bacterium:** `materials.escherichia_coli.cell_length_bionumbers` (*E. coli* cell length 1.94–2.72 µm;
  BioNumbers, a secondary compilation; use as an order of magnitude and say "about two micrometers long").
- Registry checks (registry note, confirmed by the numbers check): *n*<sup>2</sup>*a*<sub>0</sub> = 0.529 µm at *n* = 100
  (diameter 1.06 µm, about half the length of an *E. coli* cell), 4.76 µm at *n* = 300, 13.2 µm at *n* = 500, 53.9 µm
  at *n* = 1009; the mean radius of an s state, 1.5*n*<sup>2</sup>*a*<sub>0</sub>, is 0.794 µm at *n* = 100 (diameter 1.59
  µm); binding energy at *n* = 1009, *hcR*<sub>∞</sub>/*n*<sup>2</sup> = 1.34 × 10<sup>−5</sup> eV; the Δ*n* = 4 line frequency
  *R*<sub>∞</sub>*c*(1/*n*<sup>2</sup> − 1/(*n* + 4)<sup>2</sup>) is 26.6 MHz at *n* = 994 and 25.5 MHz at *n* = 1009, matching the
  observed band. **Say which measure of size you use** (*n*<sup>2</sup>*a*<sub>0</sub>, or the mean radius of a stated *l*:
  for the largest *l* = *n* − 1, ⟨*r*⟩ ≈ *n*<sup>2</sup>*a*<sub>0</sub>; for *l* = 0 it is 1.5 times larger), and keep "about a
  micrometer across" true with it. A carbon Rydberg atom behaves like hydrogen because its outer electron, far away,
  sees a core of net charge +1 (one clause, hedged; shielding is 18.2's); the line formula then uses *R*<sub>∞</sub>
  (heavy core) rather than *R*<sub>H</sub>.

**Missing.** No measured radius of the hydrogen atom (sizes are computed from the wavefunctions); no images of
orbitals (no photoionization-microscopy or STM image of an orbital is stored; do not claim that orbitals have been
"photographed"); no laboratory hydrogen Rydberg atom and no record *n*; no Rydberg-atom lifetime or polarizability;
no data on Rydberg atoms in quantum computing (leave applications other than radio astronomy and laser excitation
out). A value you need that is not there is proposed in your note with its source and added to SB's registry with
full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s172-…}` from
`compute/ch17/ch17_02.py`. Values other sections print (*a*<sub>0</sub> in pm, 17.1's energies) are recomputed from the
registry in your own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain
Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **The volume of a thin spherical shell, 4π*r*<sup>2</sup>d*r***, at the radial distribution function: a shell of
   radius *r* and thickness d*r* has the sphere's area 4π*r*<sup>2</sup> times its thickness, so the probability of
   finding the electron at a distance between *r* and *r* + d*r* is |*ψ*|<sup>2</sup>4π*r*<sup>2</sup>d*r* for an s orbital (for
   other orbitals, *r*<sup>2</sup>*R*<sub>*nl*</sub><sup>2</sup>d*r* after the angles are integrated, because the spherical harmonics
   are normalized: one clause, cite 16.3). Cite 1.2's sphere of radius *v* in a clause. One to four sentences.
2. **Finding a maximum by setting the derivative to zero**, at the most probable radius: d*P*/d*r* = 0, with the
   product rule for *r*<sup>2</sup>e<sup>−2*r*/*a*<sub>0</sub></sup> (cite 1.2's Math note on a peak and 0.2 for the product rule; add
   only the check that the stationary point is a maximum, from the sign of the slope on either side). One to three
   sentences.
3. **Scaling with a power (*n*<sup>2</sup>)**, at the mean radius: when a quantity grows as *n*<sup>2</sup>, multiplying *n* by
   10 multiplies it by 100, so a size at *n* = 100 is 10<sup>4</sup> times the size at *n* = 1 (numbers from the
   script); on a log–log plot such a law is a straight line of slope 2 (only if you plot it). One to three sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The complex-to-real combination of p orbitals uses Euler's formula (14.1, cite;
no Math note: 14.1 teaches complex numbers beyond a Math note, and the outline lists none here).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (the speed distribution: a factor 4π*v*<sup>2</sup>, a probability density, a peak found from the
derivative, a figure with alt text and long description through `\val`; your closest model in form),
`book/src/ch04_01.tex` (a table and a figure carrying one message each), `book/src/ch05_04.tex` (an In practice
box), their practice and solution files, and `book/compute/ch01/ch01_02.py` (compute script). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–12. Do not borrow the voice
sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch17_02.tex` | replace the placeholder; starts `\section{Shapes and sizes of orbitals}\label{sec-ch17-orbitals}` (numbers as 17.2) |
| `SB/src/ch17_02_practice.tex` | `\practicegroup{sec-ch17-orbitals}`, then `\practiceitem{prc-ch17-orb-…}{…}` and `\challengeitem{chl-ch17-orb-…}{…}` |
| `SB/src/ch17_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch17/ch17_02.py` | every number; writes `SB/compute/out/ch17_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch17_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch17/17-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P17.n and C17.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative).
In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `orb-`: `eq-ch17-orb-…`, `fig-ch17-orb-…`, `tab-ch17-orb-…`,
`ex-ch17-orb-…`, `der-ch17-orb-…`, `prc-ch17-orb-…`, `chl-ch17-orb-…`. `\val` keys start with `s172-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch17.tex`, the placeholders of other sections, the opener, Chapters 0–16, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`), the build scripts
or `src/short_refs.tex`; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would
go (the obvious candidate: a rotatable three-dimensional orbital viewer with a slider for the enclosed probability
of the boundary surface; static equivalent: Figure 3).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book
builds in under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js`
into `SB/html/`, open `http://localhost:8770/sandboxes/s172/html/index.html` in the browser pane (your own tab,
`tabs_create`, and pass its tabId to every call; other agents use the pane at the same time), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch17\.S2|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and
practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js`
afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves
ROOT; if nothing answers, start it, and never stop a server you did not start. Two front-matter pages (index.html,
Chx1.html) are known to be wider than 320 px; that is not yours. Run
`python -I tools/column_gaps.py sandboxes/s172/book_print.pdf --pages a-b` from ROOT with your section's printed
pages and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -X utf8 -I tools/prose_stats.py sandboxes/s172/src/ch17_02.tex` and meet `spec/voice_textbook.md` §6 (at
most one short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and
scripts with the Write and Edit tools. Wide displays: the table of radial functions (a table, not a display; if
the functions are long, give them in units of *a*<sub>0</sub> with *ρ* = *Zr*/*a*<sub>0</sub> only if you define and list *ρ*),
the mean-radius formula, the real combinations p<sub>*x*</sub> = (p<sub>+1</sub> − p<sub>−1</sub>)/√2 with the phase convention 16.3
uses (16.3's phase convention is not yet written: write the combinations so that the result is real and positive
along +*x*, and say in your note which convention you used, for the chapter reader), and any line with
numbers and units; set them as `align` lines and check the 320 px reflow. Any table (for example the radial
functions for *n* ≤ 3: label, *n*, *l*, *R*<sub>*nl*</sub>, radial nodes, *r*<sub>mp</sub>/*a*<sub>0</sub>) needs a marked header row,
at most five or six columns and quantity-calculus headings; check that its numeric cells right-align in HTML.
Check that MathML reads *R*<sub>*nl*</sub>, *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>, 4π*r*<sup>2</sup>d*r*, ⟨*r*⟩ and 2p<sub>*x*</sub> sensibly. Wait for every
build to finish before reporting. Render every figure and look at it; orbital renderings in particular must be
checked for legibility in gray scale and for alt text that says what the shape is.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Three labels for every state, as text.** Lead (after the entry) with the labels: *n* from 17.1, *l* and
  *m*<sub>*l*</sub> from 16.3, now tied together by the radial equation: for each *n*, *l* = 0, 1, …, *n* − 1, and for each
  *l*, *m*<sub>*l*</sub> = −*l*, …, *l* (`eq-ch17-orb-allowed`); the reason for *l* ≤ *n* − 1 in one sentence (the radial
  function must have *n* − *l* − 1 ≥ 0 nodes; a solution that stays finite needs it; no series). The count *n*<sup>2</sup>
  (degeneracy, without spin), shells and subshells, and the letters s, p, d, f (from the old spectroscopic names;
  no history claim without a source: "the letters are historical labels" is enough). A short table of the first
  three shells may carry this (*n*, allowed *l*, subshell labels, number of orbitals).
- **Where the radial function changes sign: radial wavefunctions and nodes, as text with a table and Figure 2.**
  The radial functions for *n* ≤ 3 (a table, normalized, in terms of *Z*, *r* and *a*<sub>0</sub>; the compute script
  checks their normalization numerically and the text says they are normalized); radial nodes *n* − *l* − 1 and
  angular nodes *l*, total *n* − 1, as in a box (15.1, cite: more nodes, higher energy); the position of the 2s node
  at 2*a*<sub>0</sub>/*Z* (script) as a number.
- **How far from the nucleus: the radial distribution function, as text with Math notes 1 and 2 and Figure 1.**
  The entry's puzzle resolved: |*ψ*<sub>1s</sub>|<sup>2</sup> is largest at the nucleus, but the shell volume 4π*r*<sup>2</sup>d*r* is
  zero there and grows outward, so the product *P*(*r*) = 4π*r*<sup>2</sup>|*ψ*<sub>1s</sub>|<sup>2</sup> (`eq-ch17-orb-rdf`) peaks
  at *r*<sub>mp</sub> = *a*<sub>0</sub>/*Z* (`eq-ch17-orb-rmp`). The parallel with 1.2's 4π*v*<sup>2</sup> in one sentence. Meaning:
  "most probable distance" and "most probable place" are different questions with different answers.
- a **Worked example** (`ex-ch17-orb-rmp`): "At what distance from the nucleus is a 2p electron most likely
  found?" From *R*<sub>21</sub> ∝ *r* e<sup>−*Zr*/2*a*<sub>0</sub></sup>, *P*(*r*) ∝ *r*<sup>4</sup>e<sup>−*Zr*/*a*<sub>0</sub></sup>, set d*P*/d*r* = 0 and find
  *r*<sub>mp</sub> = 4*a*<sub>0</sub>/*Z*, in pm for hydrogen and for He<sup>+</sup> (script). What the student would ask: why is the
  2p electron farther out than the 1s, when both are "close" to the nucleus? (Its angular momentum keeps it out:
  17.1's effective potential, cite in a clause.) Your turn: the most probable radius of a 3d electron in hydrogen
  (answer in brackets: 9*a*<sub>0</sub>, in pm), which shows the pattern *n*<sup>2</sup>*a*<sub>0</sub> for *l* = *n* − 1. The 1s case is in
  the text; do not repeat it here.
- **Size grows as *n* squared: the mean radius, as text with Math note 3.** ⟨*r*⟩ = ∫*r P*(*r*)d*r* (14.3's expectation
  value, cite), stated for all *n*, *l* (`eq-ch17-orb-mean`) and checked for 1s (1.5*a*<sub>0</sub>; the integral in a
  sentence or a Challenge). Meaning: size grows as *n*<sup>2</sup> and shrinks as 1/*Z*; within a shell, larger *l* means
  slightly smaller ⟨*r*⟩ (a number for 3s, 3p, 3d from the formula). Limiting case: large *n*, where the electron is
  far out and loosely bound (binding energy ∝ 1/*n*<sup>2</sup>, 17.1), leading into Rydberg atoms.
- **Atoms the size of bacteria: Rydberg atoms, as text and an In practice box.** At *n* = 100 a hydrogen-like atom is
  about a micrometer across (script, with the measure stated), roughly half the length of an *E. coli* cell (stored
  range, order of magnitude), 10<sup>4</sup> times its ground-state size, and bound by about 1 meV (script; compare with
  thermal energy at room temperature only if you compute *k*<sub>B</sub>*T* from the registry and cite 0.1's comparison
  with *RT*). Lasers make Rydberg atoms in laboratories with *n* of several hundred (strontium, *n* 300–500, said as
  what one experiment reached).
- an **In practice** box (`\begin{practice}{…}`, for example "Giant atoms between the stars"): radio telescopes
  detect carbon atoms with *n* near 1000 in cold interstellar gas toward Cassiopeia A, through lines near 26 MHz
  from jumps of Δ*n* = 4; the line frequency from *R*<sub>∞</sub>*c*(1/*n*<sup>2</sup> − 1/(*n* + 4)<sup>2</sup>) for *n* = 994 (script),
  the size (tens of micrometers, script) and the binding energy (about 10<sup>−5</sup> eV, script). Say in a clause why
  only very cold, very thin gas keeps such atoms intact (collisions and stray fields would ionize them; hedged, no
  number). No claim about who observed or when beyond the stored entry (no history entry: name no people).
- **The shapes chemists draw: real orbitals and boundary surfaces, as text with Figure 3.** The complex
  *m*<sub>*l*</sub> = ±1 functions of 16.3 carry e<sup>±i*φ*</sup>; their sum and difference (`eq-ch17-orb-real`, Euler's formula,
  14.1) give the real p<sub>*x*</sub> and p<sub>*y*</sub>, with the same energy (any combination of degenerate eigenfunctions is
  an eigenfunction with the same energy: one sentence, cite 14.3); p<sub>*z*</sub> is *m*<sub>*l*</sub> = 0. The five real d
  orbitals named, with their nodal planes (*l* angular nodes). The trade: real orbitals have sharp lobes and are what
  chemists draw for bonds, but only the complex ones have a sharp *L*<sub>*z*</sub> (16.2, cite). Boundary surfaces: a surface
  of constant |*ψ*| enclosing a chosen fraction of the probability (90 percent is the usual choice; say "chosen");
  the lobes' signs (phases) shown by shading and matter for bonding (one clause, no forward pointer to Chapter 19).
- a **Common misconception** worded as the wrong idea, with the opener assigned to this section ("It is tempting
  to picture …"; 17.1 uses "Some students …", 17.3 "A common reading of … is …"): "It is tempting to picture the
  electron in an atom moving along an orbit, like a planet around the Sun, with the orbital drawing its path."
  Reply: an orbital is a wavefunction; its square gives the probability of finding the electron in a region, not a
  path; a 1s electron has no orbital angular momentum at all (*l* = 0), which no planet can have and stay in orbit;
  the 2p electron's probability is zero on its nodal plane yet the electron is found on both sides (in words, without
  claiming it "passes through": the question of how it gets across has no meaning in this picture). This is a
  misconception the book must not reinforce (`spec/style_guide.md` §9): check that your own wording never says an
  electron "moves around" or "orbits". "Not X but rather Y" if it reads naturally.

Box count: Worked example, In practice, Common misconception, plus three Math notes; no two of a type adjacent
(the order above has In practice, then text, then the misconception: fine).

**History.** None needed, and no historical image. Names (Rydberg) only as the names of atoms and constants, or
with a checked `history` entry for any statement about what someone did.

Figures (three):

1. **The most likely place and the most likely distance differ** (`fig-ch17-orb-rdf1s`): two panels for hydrogen
   1s against *r*/*a*<sub>0</sub> (0 to 5): (a) the probability density |*ψ*|<sup>2</sup> (in units of 1/(π*a*<sub>0</sub><sup>3</sup>)),
   largest at the nucleus; (b) the radial distribution function *P*(*r*) (in units of 1/*a*<sub>0</sub>), zero at the
   nucleus with its peak at *a*<sub>0</sub>, and, faintly, the factor 4π*r*<sup>2</sup> that makes the difference. One message per
   panel; computed from the 1s function.
2. **Nodes and size grow with *n*** (`fig-ch17-orb-rdf`): *P*(*r*) for 1s, 2s, 2p, 3s, 3p, 3d against *r*/*a*<sub>0</sub>
   (0 to about 25), in one panel per shell or one panel with fixed dash patterns per *l* (at most six series, so prefer
   three small panels, one per *n*, each with its *l* curves). Message: each step in *n* pushes the distribution
   outward and adds a node, and for a given *n* the curve with the largest *l* has one peak. Brand colors with
   distinct dash patterns; labels on the curves; markers at *r*<sub>mp</sub> for the *l* = *n* − 1 curves.
3. **The shapes chemists draw** (`fig-ch17-orb-shapes`): boundary surfaces (or, if three-dimensional rendering is
   unclear in print, contour plots of the orbital in a plane through its lobes) of 2p<sub>*x*</sub>, 2p<sub>*z*</sub> and two d
   orbitals (3d<sub>*xy*</sub> and 3d<sub>*z*<sup>2</sup></sub>), computed from the real hydrogen orbitals, with the sign of each lobe
   shown by fill and pattern (not by color alone) and the nodal planes marked. Message: the angular part sets the
   lobes and their nodal planes. Rendered in Python from computed data (`spec/figures_and_accessibility.md` §1); show
   the figure as a test version first if you are unsure, and say in your note how you rendered it. The alt text names
   each shape; the long description gives the lobes, signs and nodal planes in words.

Each figure with caption (finding first; "computed from the hydrogen orbitals"), alt text and long description
through `\val` where numbers appear, and CSV of the plotted data (for Figure 3, the CSV of the contour data may be
replaced by a description of how it was computed; say so in your note).

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: list the orbitals of the *n* = 4 shell and count them (and check *n*<sup>2</sup>); the number
and positions of the radial nodes of 3s (Math skill: the roots of a quadratic in *Zr*/*a*<sub>0</sub>, from the table's 3s function; no registry data needed); the most
probable radius of the 1s electron of a hydrogen-like ion with *Z* = 26 in pm, said to be a one-electron ion
(Fe<sup>25+</sup>), and the comparison with *a*<sub>0</sub>; the probability that a 1s electron lies within *a*<sub>0</sub> of the
nucleus (Math skill: integrating *r*<sup>2</sup>e<sup>−2*r*/*a*<sub>0</sub></sup> by parts, or evaluated by the script with the result
stated; give the integral as a known result if by-parts is beyond a Math note); the *n* at which a hydrogen-like
atom reaches the stored length of an *E. coli* cell (Math skill: solving *n*<sup>2</sup>*a*<sub>0</sub> = *L* for *n*, with the
measure of size stated); the frequency of the Δ*n* = 1 radio line of a carbon Rydberg atom at *n* = 1000 (a stated
illustrative choice) against the stored Δ*n* = 4 band. Challenges 1–3, for example: show by integration that ⟨*r*⟩ =
1.5*a*<sub>0</sub> for 1s, and say why ⟨*r*⟩ > *r*<sub>mp</sub> (a long tail; Math skill: the integral of *x*<sup>*k*</sup>e<sup>−*x*</sup>, stated
as *k*!); show that (*ψ*<sub>2,1,+1</sub> + *ψ*<sub>2,1,−1</sub>) is real and lies along one axis, using Euler's formula; for which
*n* is the binding energy of a Rydberg atom equal to *k*<sub>B</sub>*T* at a stated interstellar temperature (illustrative,
said to be chosen), and what that implies. Each with a full worked solution whose numbers come from the compute
script. Vary contexts (astronomy, the laboratory, biology for scale). Avoid spin and fine structure (17.3), energies
and spectra beyond what 17.1 gives (cite), many-electron atoms (Chapter 18), bonding (Chapter 19).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students
…", or another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the three Chapter 17 boxes are assigned different openers. Keep the main clause of a
sentence together: long insertions between subject and verb or verb and object go after the main clause
(`spec/style_guide.md` §3, 2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers:
at most one per section, delivered by its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** Where is the electron in a hydrogen atom, how far out, and what do the familiar orbital shapes
  mean?
- **Answer:** Three quantum numbers label each orbital; the radial part sets its size and radial nodes, so the most
  probable distance (*a*<sub>0</sub> for 1s, *n*<sup>2</sup>*a*<sub>0</sub> for *l* = *n* − 1) and the mean radius grow as *n*<sup>2</sup>, up to
  atoms a micrometer across at *n* = 100; the angular part sets the shape, and the real p and d orbitals chemists draw
  are boundary surfaces of probability, not orbits.
- **Steps** (one per subsection):
  1. Three labels for every state: *n*, *l*, *m*<sub>*l*</sub>, their allowed values and the count *n*<sup>2</sup>.
  2. Where the radial function changes sign: the radial functions and their nodes.
  3. How far from the nucleus: the radial distribution and the most probable radius (the main result; the entry's
     puzzle resolved).
  4. Size grows as *n* squared, up to Rydberg atoms the size of bacteria, in the laboratory and between the stars.
  5. The shapes chemists draw: real p and d orbitals, boundary surfaces, and why they are not orbits.
- **Entry (a puzzle):** the probability density of hydrogen's 1s electron is highest at the nucleus itself, yet the
  most probable distance between electron and nucleus is 52.9 pm (script); both statements are true, and resolving
  them takes the first idea of this section. Bring the resolution early (the main result should not wait past the
  first third of the section; report the share in your note). The other Chapter 17 entries are a striking number
  (17.1: a formula of constants predicts hydrogen's red line to about 1 part in 10<sup>5</sup>) and an everyday observation
  (17.3: sodium's yellow light is two lines); do not open with either.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **The speed distribution** (`sec-ch01-speeds`, `eq-ch01-spd-mb`, Figure 1.3 `fig-ch01-spd-mb`): the factor 4π*v*<sup>2</sup>
  as the area of a sphere in speed space, two competing factors with one peak, a probability density with units, the
  most probable speed *v*<sub>mp</sub> (`eq-ch01-spd-vmp`) found by setting the derivative to zero (Math note with the
  product rule), the mean speed (`eq-ch01-spd-vmean`) larger than *v*<sub>mp</sub>. This is the template for the radial
  distribution: cite it, and keep the symbols parallel (*r*<sub>mp</sub> like *v*<sub>mp</sub>). Do not reuse its numbers or
  its nitrogen example.
- **Integrals as areas and probabilities** (1.2's Math note on ∫*f*(*v*)d*v*; `sec-ch00-calculus`, the integral as an
  area, `eq-ch00-clc-lnint`).
- **Derivatives, the product rule, exponentials** (`sec-ch00-calculus`, `eq-ch00-clc-exp`).
- **Comparing an energy with thermal energy** (`sec-ch00-units`, the subsection "Energy on the scale of *RT*",
  Figure 0.1 `fig-ch00-uni-energies`): cite if you compare a Rydberg atom's binding energy with *k*<sub>B</sub>*T*.
- **Orders of magnitude and powers of ten** (`sec-ch00-units`, Table 0.1 `tab-ch00-uni-prefixes`;
  `sec-ch00-estimates` for estimates): cite for µm and the factor 10<sup>4</sup>.
- **Molecules and data sets already used:** no earlier section uses orbitals, Rydberg atoms or *E. coli*. Chapter 14
  (parallel) uses *a*<sub>0</sub> as the size of an atom for the uncertainty principle; 17.1 (parallel) uses the hydrogen
  levels and lines; 18.2 will use radial distributions of lithium's 2s and 2p for penetration (do not plot lithium).
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
