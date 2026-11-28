# Section packet: 17.1 The energy levels and spectrum of hydrogen

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s171/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 17.1 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src` (SB holds a full copy of the
sources too). All other Part III sections, including 17.2 and 17.3, are heading-only placeholders while they
are written in parallel: cite them only by their section labels, never their equations, figures or `\val` keys.
Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet and the rule files
differ, the rule files win. Part III belongs to semester 2. This section opens Chapter 17.

## 1. Assignment

- **Section:** 17.1 *The energy levels and spectrum of hydrogen*, Chapter 17 *The one-electron atom*, the first
  of three sections.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800),
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). The
  outline asks writers in Chapters 13–17 to write to the target rather than stop early (the stretch from the
  first quanta to the hydrogen atom is meant to be longer here than in Atkins). A fair split: about 550 words on
  the Coulomb potential and the Schrödinger equation in spherical coordinates (with the Math note on
  coordinates); 600 on the separation into radial and angular parts and the effective potential (Math note,
  Figure 1); 700 on the energies, with the Derivation of the ground state and the constants it produces
  (*a*<sub>0</sub>, *R*<sub>∞</sub>, *E*<sub>h</sub>); 300 on the ionization energy; 800 on the lines as differences of
  terms, the Lyman and Balmer series and Section 13.3's Balmer formula explained, with Figure 2 and the Worked
  example; 300 on the misconception; 750 on hydrogen-like ions, *Z*<sup>2</sup> scaling and the reduced mass.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 17.1 | The energy levels and spectrum of hydrogen | 5 | The Coulomb potential; separating the radial from the angular motion (angular part from Section 16.3); energies proportional to −1/*n*<sup>2</sup>; the Rydberg constant; the Lyman and Balmer series (the Balmer formula of Section 13.3 explained); ionization energy; hydrogen-like ions and the *Z*<sup>2</sup> scaling; the reduced-mass correction | Spherical polar coordinates (again, briefly); an effective potential as the sum of two terms |

  The section title passed the title check (draft 0.1; unchanged under its new number). The chapter title "The
  one-electron atom" replaced "The hydrogen atom", which is a chapter title word for word in Engel & Reid and
  McQuarrie & Simon; keep "The hydrogen atom" out of your subsection headings as well. Avoid these subsection
  headings (Atkins 8A, Engel & Reid 9, McQuarrie & Simon 6, from memory, not from a checked contents page; the
  style checker checks): "The structure of hydrogenic atoms", "Hydrogenic atoms", "The separation of internal
  motion", "Atomic orbitals and their energies", "The energy levels", "Spectroscopic transitions", "The
  Schrödinger Equation for the Hydrogen Atom". Standard names ("The Rydberg constant", "The Balmer series") are
  acceptable under the title principle (`spec/CHANGELOG.md`, 2026-11-12); headings that state the physics are
  better ("An electron held by Coulomb's law", "Energies that fall as one over *n* squared", "Every line is a
  difference of two levels", "Heavier nuclei and the reduced mass").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch17_opener.tex` is the
  orchestrator's, do not edit it): "the hydrogen atom is the only atom whose Schrödinger equation is solved
  exactly, and its orbitals are the alphabet in which all of chemistry's electronic structure is written." Your
  section is where "solved exactly" happens. Hydrogen-like ions (He<sup>+</sup>, Li<sup>2+</sup>) are solved exactly by
  the same equations with *Z* > 1, and you show that; where the distinction matters, write "one-electron atoms
  and ions".

## 2. Neighbors

**Who owns what in Chapter 17 and the chapters it builds on.** Chapters 13–16 and the other two sections of
Chapter 17 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch13-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency, *c* = *λν*, *ω*, the angular wavenumber *k*, the wavenumber *ν̃* in cm⁻¹ (`sec-ch13-waves`) | 13.1 |
| The photon, *E* = *hν* = *ħω*; *h* and *ħ* (`sec-ch13-photons`) | 13.2 |
| Fraunhofer's lines; emission line spectra; **the Balmer formula as data, "explained in Section 17.1"**; the Math note on a difference of two terms 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup> (`sec-ch13-discrete`) | 13.3 |
| The de Broglie relation (`sec-ch13-matterwaves`) | 13.4 |
| The Schrödinger equation, complex numbers, stationary states (`sec-ch14-schrodinger`) | 14.1 |
| The Born interpretation, normalization (`sec-ch14-born`) | 14.2 |
| Operators, eigenvalue equations, expectation values (`sec-ch14-operators`) | 14.3 |
| Uncertainty, with numbers for an electron confined to the size of an atom (*a*<sub>0</sub> as a length only); the postulates (`sec-ch14-uncertainty`) | 14.4 |
| Box, zero-point energy, nodes (`sec-ch15-box`); separation of variables, tunneling (`sec-ch15-tunneling`); the oscillator, even and odd functions (`sec-ch15-oscillator`) | 15.1–15.3 |
| The ring, *m*<sub>*l*</sub> and e<sup>i*m*<sub>*l*</sub>*φ*</sup> (`sec-ch16-ring`); the cross product, **L** = **r** × **p**, why only *L*<sup>2</sup> and *L*<sub>*z*</sub> are sharp together, the vector model (`sec-ch16-angmom`); **the particle on a sphere, the spherical harmonics, *l* and *m*<sub>*l*</sub>, the eigenvalues *l*(*l* + 1)*ħ*<sup>2</sup> of *L̂*<sup>2</sup>, spherical polar coordinates and the volume element**, the rigid rotor (`sec-ch16-rotor`) | 16.1–16.3 |
| **The Coulomb potential; the Schrödinger equation of a one-electron atom in spherical coordinates; separation into a radial part and the spherical harmonics of 16.3; the radial equation and the effective potential (Math note); the ground state by substitution, which yields *a*<sub>0</sub> and the lowest energy (Derivation); *E*<sub>*n*</sub> ∝ −1/*n*<sup>2</sup>; the Rydberg constant *R*<sub>∞</sub>, its hydrogen value *R*<sub>H</sub>, and the hartree *E*<sub>h</sub> (terms); the ionization energy; the Lyman and Balmer series; Section 13.3's Balmer formula explained; hydrogen-like ions and *Z*<sup>2</sup>; the reduced mass (H against D, He<sup>+</sup>)** | **17.1** |
| The quantum numbers *n*, *l*, *m*<sub>*l*</sub> and their allowed values, the degeneracy *n*<sup>2</sup>, the letters s, p, d, f; radial wavefunctions and radial nodes; the radial distribution function and the most probable radius; ⟨*r*⟩ ∝ *n*<sup>2</sup>; Rydberg atoms; real p and d orbitals; boundary surfaces; the term atomic orbital; the misconception of planetary orbits (`sec-ch17-orbitals`) | 17.2 |
| Stern–Gerlach, spin *s* and *m*<sub>*s*</sub>, the Bohr magneton, spin–orbit coupling and *j*, the fine structure of hydrogen and the sodium D lines, Δ*l* = ±1, one-electron term symbols (`sec-ch17-spin`) | 17.3 |

So in this section: cite 16.3 for the spherical harmonics, the eigenvalue *l*(*l* + 1)*ħ*<sup>2</sup> and the
coordinates (one clause each; your Math note recalls the coordinates briefly, as the outline asks); cite 14.1 for
the Schrödinger equation and 14.3 for an eigenvalue equation; cite 13.3 once for the Balmer formula and deliver
its pointer ("the formula of Section 13.3", then the explanation); cite 13.1 for *ν̃*. Write *n* and say that the
energy depends on *n* alone; leave the allowed values of *l* for each *n*, the degeneracy and the letters to 17.2
(you may say in a clause that several angular states share each *n*, which Section 17.2 counts: that is your one
forward pointer, delivered by 17.2). Write the radial function only as the solution you substitute in the
Derivation (the ground state, e<sup>−*r*/*a*</sup>); the table of radial functions, the nodes and all plots of
wavefunctions belong to 17.2. Fine structure, spin and the Lamb shift belong to 17.3: where the measured lines
differ from the Rydberg formula by a few parts in 10<sup>5</sup>, say so with the number and say that the remainder
comes from effects the Schrödinger equation of this section leaves out (one clause, no names beyond "the
electron's spin and relativity", no pointer needed).

Number these equations (suggested labels; later sections may cite them): the Coulomb potential
(`eq-ch17-hyd-coulomb`), the radial equation with the effective potential (`eq-ch17-hyd-radial`), the energies
*E*<sub>*n*</sub> = −*Z*<sup>2</sup>(*μ*/*m*<sub>e</sub>)*hcR*<sub>∞</sub>/*n*<sup>2</sup> (`eq-ch17-hyd-energy`), *R*<sub>∞</sub> in terms
of *m*<sub>e</sub>, *e*, *h*, *ε*<sub>0</sub>, *c* (`eq-ch17-hyd-rinf`), *a*<sub>0</sub> in terms of the constants
(`eq-ch17-hyd-a0`), the line formula 1/*λ* = *ν̃* = *Z*<sup>2</sup>*R*(1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>) with the
appropriate *R* (`eq-ch17-hyd-lines`) and the reduced mass (`eq-ch17-hyd-mu`). Sections 17.2, 17.3 and 18.1–18.2
will use *a*<sub>0</sub>, *E*<sub>h</sub> and *E*<sub>*n*</sub>; define them here as terms.

**One set of rules for Chapter 17** (all three packets carry them):

- **Energies** in eV for atomic levels and ionization energies (0.1 defines the electronvolt, `sec-ch00-units`),
  with cm⁻¹ beside them where spectroscopists' wavenumbers are the data (the registry stores levels in cm⁻¹ and
  ionization energies in eV; convert with *hc*/*e* in the script, never by a typed factor); *E*<sub>h</sub> where a
  calculation is clearer in atomic units (18.1 and 18.2 use it). Wavelengths in nm (the registry stores Å:
  convert), sizes in pm (*a*<sub>0</sub> = 52.9 pm) or µm for Rydberg atoms; no Å in the text.
- **Vacuum and air.** The Rydberg formula and level differences give vacuum wavenumbers and vacuum
  wavelengths. ASD prints wavelengths above 200 nm in standard air (Balmer lines, the sodium D lines). Compare
  like with like: compute vacuum wavelengths from the stored levels and compare them with the formula; quote an
  air wavelength only as "in air" and never compare it with a vacuum value. The registry holds no refractive
  index of air.
- **Measured against computed.** Levels, lines and ionization energies are measured (or, for the hydrogen and
  deuterium limits and the He II, Li III, Be IV ionization energies, evaluated theoretical values that NIST
  lists; flag N5); energies from the formula are computed. Captions and text say which.
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs.
  Agreement at the level of 10<sup>−5</sup> needs many digits inside the script; print only as many as the
  comparison needs, and print a difference or a ratio rather than two seven-figure numbers where you can. Numbers
  of 10,000 or more take thousands commas in prose (109,678 cm⁻¹), or scientific notation in math mode.
- **Atomic units:** *a*<sub>0</sub> and *E*<sub>h</sub> are introduced in 17.1; 17.2 uses *a*<sub>0</sub>; 18.1–18.2 use
  *E*<sub>h</sub>. Say once that *E*<sub>h</sub> = 2*hcR*<sub>∞</sub> = *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*a*<sub>0</sub>), the hartree, the
  natural unit of energy for electrons in atoms.

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **0.1** (`sec-ch00-units`): the electronvolt, the molar photon energy (`eq-ch00-uni-photon`), and Example 0.1
  (`ex-ch00-uni-photon`, "Can visible light break the bond in a hydrogen molecule?"). Do not build a Worked
  example on whether light of a given color can ionize or excite hydrogen: it is the same question shape.
- **0.2** (`sec-ch00-calculus`): the product rule and the chain rule (`eq-ch00-clc-chain`) for the Derivation; cite,
  do not re-teach.
- **3.2** (`sec-ch03-formation`): the H atom appears in Table 3.2 as a free atom with its formation enthalpy;
  not needed here.

**Key ideas you build on, verbatim:**

- 0.1 (`sec-ch00-units`): "A physical quantity is a number times a unit; carrying the units through every step
  checks a result, and comparing an energy with $RT$ shows whether thermal motion can supply it."
- 0.2 (`sec-ch00-calculus`): "An exponential describes an amount that falls by equal fractions in equal times, a
  derivative is the slope that gives a rate, and an integral is the area that adds up small contributions."
- Chapters 13–16 have no Key ideas yet. What they will establish, from the outline: 13.3, the Balmer formula
  as data and line spectra as evidence of discrete levels; 14.1, the time-independent Schrödinger equation and
  stationary states; 14.3, eigenvalue equations; 16.3, spherical harmonics with *l*(*l* + 1)*ħ*<sup>2</sup> and *m*<sub>*l*</sub>*ħ*,
  spherical polar coordinates and their volume element, and the s, p and d patterns.

**After this section (forward links).** 17.2 (`sec-ch17-orbitals`) counts the states of each *n*, draws the radial
functions and sizes the orbitals; 17.3 (`sec-ch17-spin`) explains the small departures of the measured lines from
your formula. At most one forward pointer (see above). You **deliver** 13.3's pointer.

## 3. Prerequisites the reader brings

General chemistry: the Bohr picture of hydrogen as a historical model (the student may have met it; do not
teach it, and do not rely on it: if you mention it, one clause, without dates or names beyond "the planetary
model of 1913" — no `history` entry exists, so leave even that out unless you add a sourced one), line spectra,
the idea of orbitals and quantum numbers as labels. Physics: Coulomb's law. Calculus: derivatives, the product
and chain rules, exponentials (Chapter 0). Chapters 13–16 (parallel): photons, the Balmer formula as data,
the Schrödinger equation, operators and eigenvalues, spherical harmonics and *l*(*l* + 1)*ħ*<sup>2</sup>, spherical
polar coordinates, the volume element, the reduced mass as 15.3 introduces it for a vibrating diatomic (cite
`sec-ch15-oscillator` for the idea; you apply it to an electron and a nucleus).

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *e*, *ε*<sub>0</sub>, *m*<sub>e</sub>, *a*<sub>0</sub>** (§2); ***ψ*, *Ĥ*, *E*, *n*, *l*, *m*<sub>*l*</sub>,
*μ* (reduced mass), *p* (momentum), *λ*, *ν*, *Z*** (§5); ***ν̃*** (§6, introduced in 13.1); upright d, e, i (§1).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 17 writers use the same
forms; the chapter reader collects one batch for `spec/notation.md` §9; the outline's Decision 9 names
*R*<sub>∞</sub> and *R*<sub>*nl*</sub> and *Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>):

- ***R*<sub>∞</sub>** (`R_\infty`), the Rydberg constant (Decision 9: never a bare *R*, the gas constant), and
  ***R*<sub>H</sub>** = *R*<sub>∞</sub>*μ*/*m*<sub>e</sub> for hydrogen (propose). For other nuclei write *R*<sub>∞</sub>*μ*/*m*<sub>e</sub>
  in full rather than inventing *R*<sub>D</sub> or *R*<sub>He</sub>.
- ***E*<sub>h</sub>** (`E_\mathrm{h}`), the hartree (CODATA's symbol; propose).
- ***V*(*r*)**, the potential energy (Part III's form; propose it unless Chapter 15 already has; volume *V*
  does not appear in this section), and ***V*<sub>eff</sub>(*r*)** (`V_\mathrm{eff}`), the effective potential of the
  radial equation (propose).
- ***r*, *θ*, *φ*** and the volume element as Section 16.3 will write them (16.3 is written in parallel and
  you may not read its work folder: write d*τ* for the volume element and list it; the chapter reader reconciles the forms). *φ* is the azimuthal angle;
  the fugacity coefficient *φ* is Part I.
- ***Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*)**, as 16.3 writes them (Decision 9), and ***R*<sub>*nl*</sub>(*r*)**, the
  radial wavefunction (Decision 9, "with a note": in this section it appears at most once, in the product
  *ψ* = *R*<sub>*nl*</sub>(*r*)*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*); say in that sentence that *R*<sub>*nl*</sub> is a function, not
  the gas constant or the Rydberg constant). In the Derivation, the ground-state radial function is written
  e<sup>−*r*/*a*</sup> with a trial length *a* that turns out to be *a*<sub>0</sub>.
- ***m*<sub>N</sub>** (`m_\mathrm{N}`), the mass of the nucleus, in the reduced mass *μ* = *m*<sub>e</sub>*m*<sub>N</sub>/(*m*<sub>e</sub> +
  *m*<sub>N</sub>) (propose); *m*<sub>p</sub>, *m*<sub>d</sub> for the proton and the deuteron as the registry names them, and
  the mass of the helium-4 nucleus written *m*<sub>N</sub> with words ("the helium-4 nucleus, the alpha particle"),
  not *m*<sub>α</sub> (*α* is the fine-structure constant in 17.3).
- ***L̂*<sup>2</sup>** and its eigenvalue *l*(*l* + 1)*ħ*<sup>2</sup>, as 16.2–16.3 write them.
- ***n*<sub>1</sub>, *n*<sub>2</sub>** for the lower and upper levels of a line, as 13.3 writes the Balmer difference
  (13.3's Math note uses 1/*n*<sub>1</sub><sup>2</sup> − 1/*n*<sub>2</sub><sup>2</sup>); keep that form.

**Collisions:**

- ***R*:** never bare; *R*<sub>∞</sub>, *R*<sub>H</sub>, *R*<sub>*nl*</sub>(*r*) only. The gas constant does not appear here (a molar
  energy, if any, is written with *N*<sub>A</sub>, as `eq-ch00-uni-photon` does).
- ***μ*:** plain *μ* is the reduced mass only (notation §8). Section 17.3 uses *μ*<sub>B</sub> for the Bohr magneton;
  you do not.
- ***k*:** not used (13.1's angular wavenumber, Part II's rate constant); *k*<sub>B</sub> is not needed.
- ***e* charge, e Euler's number:** e<sup>−*r*/*a*</sup> upright e; *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*r*) italic *e*.
- ***E*** is an energy (the cell potential *E* is Part I); ***L*** is not needed except in *L̂*<sup>2</sup>.
- **° only for standard states;** none here.

**Terms** (`\term` once each): Coulomb potential, effective potential (or centrifugal term, if you name it),
radial equation (optional), Bohr radius, Rydberg constant, hartree, ionization energy (check that Chapters 0–12
have not `\term`ed it: they have not; 18.3 will not re-term it), Lyman series, Balmer series, series limit,
hydrogen-like ion (or hydrogenic), reduced mass (15.3, written in parallel, may also term it for a diatomic; term it
here and list the possible duplicate in your note for the chapter reader). Do not `\term` wavefunction, eigenvalue,
spherical harmonic, quantum number (Chapters 14–16), or atomic orbital (17.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 17 and 18 values are in the registry (merged 2026-11-14, commit be206e7). Read **in full**
`work/ch17/registry_values.md` (it covers Chapters 17 and 18: the keys and the derivations the registry agent
checked) and its numbers check `work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9 suggestions;
every finding concerns every section; read it again before you finalize any number, decide in your script how to
handle each finding that touches you, and say so in your note). **Yours:**

- **N2 (should-fix): the H–D isotope shift.** The stored pair Hα (H shell row, Ritz) and Dα (Ritz) gives
  0.1807 nm against 0.1785 nm from the masses, but the mismatch is an artifact: ASD's bare-*n* rows of H I and
  D I are defined differently (the H rows come from solar-corona series). Computed consistently the shift equals
  the reduced-mass prediction. **Do not compare `species.D.balmer_alpha_asd` with an H shell row.** For the
  reduced-mass correction use the ionization limits: IE(D)/IE(H) = 1.0002721, equal to (1 + *m*<sub>e</sub>/*m*<sub>p</sub>)/
  (1 + *m*<sub>e</sub>/*m*<sub>d</sub>) to the printed digits; the Hα–Dα shift may be printed only as the computed value
  from the masses (about 0.18 nm), said to be computed.
- **N4 (suggestion):** the A values of the shell-row lines are averages over the upper sublevels (for *n* = 2
  including the metastable 2s). Do not compute a lifetime from them; you need no A values.
- **N5 (suggestion):** the hydrogen and deuterium ionization limits (and the He II, Li III, Be IV ionization
  energies) are evaluated values from the NIST database of hydrogen and deuterium levels (theory), not direct
  measurements; say "the evaluated ionization energy" or "NIST's value" once if you discuss where they come from,
  and never call them "measured to twelve figures".
- **N11 (suggestion):** use `atomic_data.ionization_energies_asd` (eV) for ionization energies; the cm⁻¹ table
  `ionization_energies_hydrogenlike_asd_cm` repeats three rows; convert with *hc*/*e* in the script if you need
  cm⁻¹.

Your keys:

- **Constants:** `constants.R_inf` (CODATA 2022), `a_0`, `E_h`, `m_e`, `m_p`, `m_d`, `m_alpha`, `alpha` (only if you
  need it; 17.3 owns it), and the existing `h`, `c`, `e`, `epsilon_0`. Registry check: *R*<sub>∞</sub> from
  *m*<sub>e</sub>*e*<sup>4</sup>/(8*ε*<sub>0</sub><sup>2</sup>*h*<sup>3</sup>*c*) reproduces the stored value; *a*<sub>0</sub> = *ε*<sub>0</sub>*h*<sup>2</sup>/(π*m*<sub>e</sub>*e*<sup>2</sup>)
  = 52.9 pm; *E*<sub>h</sub> = 2*hcR*<sub>∞</sub> = 27.211 eV; *hcR*<sub>∞</sub> = 13.6057 eV; *R*<sub>H</sub> = 109,677.58 cm⁻¹;
  *μ*/*m*<sub>e</sub> = 0.999456 for hydrogen. Say once, and hedge it, that the CODATA values of these constants are
  fixed together by a joint adjustment that includes hydrogen spectroscopy, so writing *R*<sub>∞</sub> in terms of
  *m*<sub>e</sub>, *e*, *h* and *ε*<sub>0</sub> (`eq-ch17-hyd-rinf`) shows what sets it, not an independent test; the test is
  that one constant fits every line.
- **Hydrogen levels:** `species.H.energy_levels_asd` (1s; 2s, 2p<sub>1/2</sub>, 2p<sub>3/2</sub>; 3s, 3p, 3d with fine
  structure; shell rows *n* = 2–12; limit 109,678.77 cm⁻¹). Registry check: the shell rows agree with
  IE(1 − 1/*n*<sup>2</sup>) within 0.08 cm⁻¹ (*n* = 2) to 0.007 cm⁻¹ (*n* = 12) (N2 notes that 0.08 is partly the row's
  definition); the ionization energy exceeds *R*<sub>H</sub> by 1.188 cm⁻¹, about 1 part in 10<sup>5</sup> (relativity
  and the effects 17.3 treats; one clause).
- **Lines:** `species.H.lyman_lines_asd` (vacuum; Lyman *n* = 2–5 → 1; Lyman α 121.56701 nm) and
  `species.H.balmer_lines_asd` (standard air; *n* = 3–8 → 2; Hα 656.2819 nm in air, Ritz). Registry check:
  Lyman α from the levels 121.567 nm, from the formula with *R*<sub>H</sub> 121.568 nm; Hα in vacuum from the levels
  656.463 nm, from the formula 656.470 nm; Balmer limit 364.70 nm and Lyman limit 91.18 nm (vacuum). The
  Chapter 13 key `species.H.balmer_lines_nist_handbook` (air, fine-structure components, 13.3's data set) is 13.3's:
  do not use it, and do not reprint 13.3's fitted Balmer constant; if you show that Balmer's constant equals
  4/*R*<sub>H</sub>, compute 4/*R*<sub>H</sub> = 364.70 nm (vacuum) yourself and say in a clause that a fit to wavelengths
  measured in air gives a value smaller by about three parts in 10<sup>4</sup> (from the stored air and vacuum
  wavelengths, script), which is the refractive index of air at work.
- **Hydrogen-like ions:** `atomic_data.ionization_energies_asd`, rows H I, He II, Li III, Be IV (13.598, 54.418,
  122.454, 217.719 eV). Registry check: IE(He<sup>+</sup>)/IE(H) = 4.0018 against 4(1 + *m*<sub>e</sub>/*m*<sub>p</sub>)/(1 +
  *m*<sub>e</sub>/*m*<sub>α</sub>) = 4.0016 with the reduced masses; Li<sup>2+</sup> 9.0050, Be<sup>3+</sup> 16.0106. The lithium and
  beryllium nuclear masses are not stored: compare those two with *Z*<sup>2</sup> only and say that the remaining
  departures (a few parts in 10<sup>4</sup>, growing with *Z*) come from relativity, which grows with *Z* (one clause,
  hedged; 18.3 has the one place where relativity is discussed).
- **Deuterium:** `species.D.energy_levels_asd` (limit 109,708.61 cm⁻¹); `constants.m_d`. See N2 above.

**Missing.** No history entries for Bohr's model, for Rydberg, for the discovery of deuterium or for
spectroscopic series names (Lyman, Balmer are names of series only; `history.balmer-hydrogen-lines-1885` is
bibliographic, enough for "Balmer's formula of 1885" if you want the year); no astronomical hydrogen data (Hα in
nebulae, Lyman α in quasars): leave astronomy out or propose a sourced value first; no refractive index of air
(see Vacuum and air); no Paschen or other series beyond Lyman and Balmer lines (the levels allow you to compute
any series; you may name the infrared series in a clause as computed). A value you need that is not there is
proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s171-…}` from
`compute/ch17/ch17_01.py`. Values other sections print are recomputed from the registry in your own script, never
read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters, never mathtext.

## 6. Math to explain at first use

1. **Spherical polar coordinates, again, briefly**, at the Schrödinger equation: a point is fixed by its distance
   *r* from the nucleus, the angle *θ* from the *z* axis and the angle *φ* around it; the Coulomb potential depends
   on *r* alone, which is why these coordinates suit the atom (16.3 introduced them with the volume element: cite in
   a clause). One to three sentences; no Jacobian derivation.
2. **An effective potential as the sum of two terms**, at the radial equation: *V*<sub>eff</sub>(*r*) =
   −*Ze*<sup>2</sup>/(4π*ε*<sub>0</sub>*r*) + *l*(*l* + 1)*ħ*<sup>2</sup>/(2*μr*<sup>2</sup>); the first falls as 1/*r* and pulls the electron in, the
   second rises as 1/*r*<sup>2</sup> and wins at small *r* whenever *l* > 0, so the sum has a minimum; adding two curves
   point by point gives the shape (Figure 1). Say what the second term is physically: the rotational energy
   *L*<sup>2</sup>/2*I* of 16.1 with *I* = *μr*<sup>2</sup> (cite `sec-ch16-ring` in a clause). One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The Derivation uses the product rule and the chain rule: cite 0.2
(`sec-ch00-calculus`, `eq-ch00-clc-chain`) where you use them, and name the rule at each step, but do not add a
Math note for them (Chapter 0 owns them, and the outline lists only the two notes above).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (a model built from a physical picture, with a Derivation, Math notes and a figure with alt
text and long description through `\val`), `book/src/ch02_04.tex` (a derivation with every step named),
`book/src/ch04_03.tex` (a Derivation box), `book/src/ch00_01.tex` (energies in eV, conversion by multiplying by
one), their practice and solution files, and `book/compute/ch01/ch01_02.py` (compute script). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 1–12. Do not borrow the voice
sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch17_01.tex` | replace the placeholder; starts `\section{The energy levels and spectrum of hydrogen}\label{sec-ch17-hydrogen}` (numbers as 17.1) |
| `SB/src/ch17_01_practice.tex` | `\practicegroup{sec-ch17-hydrogen}`, then `\practiceitem{prc-ch17-hyd-…}{…}` and `\challengeitem{chl-ch17-hyd-…}{…}` |
| `SB/src/ch17_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch17/ch17_01.py` | every number; writes `SB/compute/out/ch17_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch17_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch17/17-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P17.n and C17.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative).
In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `hyd-`: `eq-ch17-hyd-…`, `fig-ch17-hyd-…`, `tab-ch17-hyd-…`,
`ex-ch17-hyd-…`, `der-ch17-hyd-…`, `prc-ch17-hyd-…`, `chl-ch17-hyd-…`. `\val` keys start with `s171-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch17.tex`, the placeholders of other sections, the opener, Chapters 0–16, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`), the build scripts
or `src/short_refs.tex`; if you need a new command, ask in your note. The box environments are `derivation`,
`example`, `quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`.
No interactive elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would
go (a candidate: a slider for the upper level *n*<sub>2</sub> that moves a line along a computed spectrum and shows
the two levels on the diagram).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book
builds in under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js`
into `SB/html/`, open `http://localhost:8770/sandboxes/s171/html/index.html` in the browser pane (your own tab,
`tabs_create`, and pass its tabId to every call; other agents use the pane at the same time), and run
`tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch17\.S1|Ch17|Ch17\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and
practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js`
afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves
ROOT; if nothing answers, start it, and never stop a server you did not start. Two front-matter pages (index.html,
Chx1.html) are known to be wider than 320 px (`work/short_sandbox_2026-11-14.md`); that is not yours. Run
`python -I tools/column_gaps.py sandboxes/s171/book_print.pdf --pages a-b` from ROOT with your section's printed
pages and fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -X utf8 -I tools/prose_stats.py sandboxes/s171/src/ch17_01.tex` and meet `spec/voice_textbook.md` §6 (at
most one short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and
scripts with the Write and Edit tools. Wide displays: the Schrödinger equation in spherical coordinates (split it:
write the kinetic part as −(*ħ*<sup>2</sup>/2*μ*)∇<sup>2</sup> with ∇<sup>2</sup> given in a second aligned line, or write the
separated radial equation only), the radial equation with *V*<sub>eff</sub>, *R*<sub>∞</sub> in terms of the constants, and any
line with numbers and units; set them as `align` lines and check the 320 px reflow. Any table (for example
computed against measured lines: series, *n*<sub>2</sub> → *n*<sub>1</sub>, *λ*<sub>calc</sub>/nm, *λ*<sub>meas</sub>/nm in vacuum,
difference) needs a marked header row, at most five or six columns and quantity-calculus headings; check that its
numeric cells right-align in HTML. Check that MathML reads *R*<sub>∞</sub>, *E*<sub>h</sub>, ∇<sup>2</sup>, *l*(*l* + 1)*ħ*<sup>2</sup> and the
fraction 1/*n*<sup>2</sup> sensibly. Wait for every build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **An electron held by Coulomb's law, as text with Math note 1.** The Coulomb potential energy of an electron at
  distance *r* from a nucleus of charge *Ze* (`eq-ch17-hyd-coulomb`), with a number (at *r* = *a*<sub>0</sub> for *Z* = 1 it
  is −*E*<sub>h</sub>, −27.2 eV, script; or give it later, once *a*<sub>0</sub> is defined). Treat the nucleus as fixed for
  now, and say that the reduced mass removes that assumption at the end (one clause). The Schrödinger equation for
  the electron (14.1), with the kinetic-energy operator written in spherical coordinates and its angular part
  identified as *L̂*<sup>2</sup>/(2*μr*<sup>2</sup>) (16.3, cite: no derivation of ∇<sup>2</sup>).
- **The centrifugal term: separating radial from angular motion, as text with Math note 2 and Figure 1.** Because
  *V* depends on *r* only, *ψ* = *R*<sub>*nl*</sub>(*r*)*Y*<sub>*l*</sub><sup>*m*<sub>*l*</sub></sup>(*θ*, *φ*), and the spherical harmonics of 16.3
  carry the whole angular dependence for any central potential; inserting *L̂*<sup>2</sup>*Y* = *l*(*l* + 1)*ħ*<sup>2</sup>*Y* leaves
  one equation in *r* alone (`eq-ch17-hyd-radial`; write it for *u*(*r*) = *rR*(*r*) only if that makes the
  effective potential cleaner, and if so define *u* once and list it). Meaning: the radial motion is a
  one-dimensional problem in the effective potential, the kind of problem Chapter 15 solved.
- a **Derivation** (`der-ch17-hyd-ground`, "The ground state by substitution"; may be skipped on a first reading).
  Assumptions first: a nucleus fixed in place (or *μ* in place of *m*<sub>e</sub>, say which), *l* = 0, a trial radial
  function e<sup>−*r*/*a*</sup> with an unknown length *a*. Take the first and second derivatives (chain rule, then the
  product rule, cite 0.2), insert them in the radial equation, collect the terms in 1/*r* and the constant terms;
  the 1/*r* terms cancel only if *a* = 4π*ε*<sub>0</sub>*ħ*<sup>2</sup>/(*μZe*<sup>2</sup>), which for *Z* = 1 and an infinitely heavy
  nucleus is *a*<sub>0</sub> (`eq-ch17-hyd-a0`); the constant terms then give *E* = −*Ze*<sup>2</sup>/(8π*ε*<sub>0</sub>*a*), −*E*<sub>h</sub>/2 for
  hydrogen with a fixed nucleus. Units check at the end (J). State the general result without derivation
  (`eq-ch17-hyd-energy`): the radial equation has acceptable solutions only for *E*<sub>*n*</sub> =
  −*Z*<sup>2</sup>(*μ*/*m*<sub>e</sub>)*hcR*<sub>∞</sub>/*n*<sup>2</sup>, *n* = 1, 2, 3, …, with *R*<sub>∞</sub> = *m*<sub>e</sub>*e*<sup>4</sup>/(8*ε*<sub>0</sub><sup>2</sup>*h*<sup>3</sup>*c*)
  (`eq-ch17-hyd-rinf`), and the condition that makes *n* an integer is the same as in a box: a solution that does not
  blow up at large *r* (14.2's acceptable wavefunctions; one sentence, no series method).
- **Energies that fall as 1/*n*<sup>2</sup>, as text.** The ladder of levels crowding toward zero; zero is the electron at
  rest far from the nucleus, and the negative energies mean bound. The constants *a*<sub>0</sub> (52.9 pm), *R*<sub>∞</sub> and
  the hartree (terms, script values). The **ionization energy** of hydrogen from its ground state, *hcR*<sub>H</sub>,
  13.6 eV, against the evaluated value (agreement to about 1 part in 10<sup>5</sup>, script; the remainder is left to
  relativity and the effects of Section 17.3 in a clause, without a pointer if you have already used yours).
- a **Common misconception** worded as the wrong idea, with an opener that the other two Chapter 17 boxes do not
  use (17.2 is assigned "It is tempting to picture…", 17.3 "A common reading of… is…"; take "Some students …"):
  "Some students read the negative energy of a bound electron as a sign error, or as a negative kinetic energy."
  Reply: the zero is a choice (an electron at rest far away), a bound electron has less energy than that, and its
  kinetic energy is positive; for the Coulomb potential the mean kinetic energy equals −*E* and the mean
  potential energy 2*E* (state as a result, hedged as "for this potential", no virial theorem by name unless
  explained in a clause), so in the ground state the electron has 13.6 eV of kinetic energy on average (script).
  "Not X but rather Y" if it reads naturally. (If you find a more common misconception at this level, use it and
  say why in your note.)
- **Every line is a difference of two levels: the Lyman and Balmer series, as text with Figure 2.** A photon
  carries away *E*<sub>*n*2</sub> − *E*<sub>*n*1</sub> (13.2's *E* = *hν*, cite), so 1/*λ* = *R*<sub>H</sub>(1/*n*<sub>1</sub><sup>2</sup> −
  1/*n*<sub>2</sub><sup>2</sup>) (`eq-ch17-hyd-lines`): the formula of Section 13.3 with its constant now explained (deliver the
  pointer). The Lyman series (*n*<sub>1</sub> = 1) in the ultraviolet, the Balmer series (*n*<sub>1</sub> = 2) in the visible,
  each crowding toward a series limit (terms). Computed against measured: Lyman α and Hα in vacuum (script; see
  Vacuum and air in §2), with the agreement as a number. Name the infrared series in a clause if you like
  (computed only).
- a **Worked example** (`ex-ch17-hyd-line`): "Which transition gives hydrogen's blue-green line?" From the measured
  vacuum wavelength of the line computed from the stored levels for *n* = 4 → 2 (about 486 nm; or start from the
  air value 486.1 nm printed by ASD and say that you use the vacuum value from the levels), find *n*<sub>2</sub> by
  solving the line formula with *n*<sub>1</sub> = 2: the result comes out close to an integer, 4.00 (script), which
  identifies the line. What the student would ask: how do we know *n*<sub>1</sub> = 2? (A visible line cannot end on
  *n* = 1: the smallest Lyman energy, 10.2 eV, is ultraviolet; and *n*<sub>1</sub> = 3 lines are infrared; numbers from
  the script.) Your turn: the same for the stored violet Balmer line *n* = 5 → 2 (about 434 nm; answer in brackets:
  *n*<sub>2</sub> = 5). Not 13.3's data set and not 0.1's question shape.
- **Heavier nuclei and the reduced mass, as text** (no box needed; a Quick example is possible if the box count
  allows). Hydrogen-like ions: the same equations with *Z*; *E*<sub>*n*</sub> ∝ *Z*<sup>2</sup>, so the ionization energies of
  He<sup>+</sup>, Li<sup>2+</sup> and Be<sup>3+</sup> are close to 4, 9 and 16 times hydrogen's (a short table or a sentence of
  ratios, script), and the orbitals shrink as 1/*Z* (one clause; 17.2 sizes them). Then the reduced mass
  (`eq-ch17-hyd-mu`): electron and nucleus both move about their common center of mass, and the relative motion
  behaves like one particle of mass *μ* (cite 15.3 for the same idea in a vibrating molecule); for hydrogen *μ*/*m*<sub>e</sub>
  = 0.99946, which lowers every hydrogen energy by about 0.05 percent against an infinitely heavy nucleus.
  Evidence: deuterium's ionization energy is larger than hydrogen's by the ratio the masses predict (N2: use the
  limits), and its Balmer α line lies about 0.18 nm to the blue of hydrogen's (computed from the masses, said to be
  computed); helium's 4.0018 against 4.0016 with the reduced masses. Limiting case: *m*<sub>N</sub> → ∞ gives *μ* =
  *m*<sub>e</sub> and *R*<sub>∞</sub>, which is why the constant carries the subscript.

Box count: Derivation, Common misconception, Worked example, plus two Math notes; no two of a type adjacent. An In
practice box is not needed in this section (none of the stored data gives a real application with a number that
17.2 and 17.3 do not use better); if you add one (for example, deuterium detected by its shifted line), it needs a
sourced application in the registry first.

**History.** None needed, and no historical image. Names (Coulomb, Rydberg, Balmer, Lyman, Bohr) only as the names
of laws, constants, series and units, or with a checked `history` entry for any statement about what they did. No
history of the Bohr model.

Figures (two; a table may replace the second if it carries the message better):

1. **The effective potential** (`fig-ch17-hyd-veff`): *V*<sub>eff</sub>(*r*) for hydrogen with *l* = 0, 1 and 2 against
   *r*/*a*<sub>0</sub> (0 to about 15), in units of *E*<sub>h</sub> or eV, with the Coulomb term alone as the *l* = 0 curve.
   Message: for *l* > 0 the centrifugal term keeps the electron away from the nucleus and the well becomes
   shallower and moves outward. Brand colors with distinct dash patterns; labels on the curves; "computed from Eq.
   …". Mark the energies of the *n* = 2 and 3 levels as thin horizontal lines only if they do not crowd the plot.
2. **Every line is a difference of two levels** (`fig-ch17-hyd-levels`): the levels *n* = 1 to 6 (and the limit) on
   a vertical energy axis in eV, from the formula, with arrows for the first Lyman lines and the first four Balmer
   lines, each labeled with its computed vacuum wavelength in nm, and a short horizontal strip showing where the
   Balmer lines fall on a wavelength axis, bunching toward the limit at 364.7 nm. Message: the Lyman lines are
   ultraviolet and the Balmer lines visible because the levels crowd together toward zero. TikZ or matplotlib;
   keep it simple (one message; `spec/figures_and_accessibility.md` §2). The long description gives the level
   energies and the wavelengths in words.

Each figure with caption (finding first; "computed from the formula" or "measured"), alt text and long description
through `\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the wavelength of the Lyman limit and why hydrogen gas in space absorbs all
ultraviolet light shorter than it (state the physics only, no astronomy numbers); the energy, in eV and kJ mol⁻¹,
needed to ionize hydrogen from *n* = 2 (cite `eq-ch00-uni-photon` for the molar step); the ionization energy of
Li<sup>2+</sup> predicted from *Z*<sup>2</sup> and compared with the stored value as a percent difference; the wavelength of
the first Lyman line of He<sup>+</sup> and the observation that it falls in a different region from hydrogen's;
which He<sup>+</sup> lines nearly coincide with hydrogen's Balmer lines (He<sup>+</sup> transitions with even *n*, *n*<sub>1</sub> = 4: the
Pickering-type coincidence, computed, with the small reduced-mass difference as a number; do not name Pickering
without a history entry); the value of *V*<sub>eff</sub> at its minimum for *l* = 1, by setting its derivative to zero
(Math skill: a minimum; cite 1.2's Math note on a peak); the reduced-mass factor for a muon in place of the
electron only if a muon mass is added to the registry with its source (otherwise skip). Challenges 1–3, for
example: show by substitution that *r* e<sup>−*r*/2*a*<sub>0</sub></sup> solves the radial equation for *n* = 2, *l* = 1, and
recover *E*<sub>2</sub> (Math skill: product rule twice); derive the series limit of any series and show that the Balmer
limit equals 4/*R*<sub>H</sub> (vacuum); from the stored ionization energies of H and D, extract *m*<sub>e</sub>/*m*<sub>p</sub>
assuming *m*<sub>d</sub> = 2*m*<sub>p</sub>, and say why the result is off (the deuteron's binding energy, one clause, number only
if computed from stored masses). Each with a full worked solution whose numbers come from the compute script. Vary
contexts (the laboratory discharge lamp, astronomy in words only, isotopes). Avoid fine structure and spin (17.3),
orbital shapes and sizes (17.2), many-electron atoms (Chapter 18), and photon physics already done in Chapter 13.

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students
…", or another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the three Chapter 17 boxes are assigned different openers above. Keep the main clause
of a sentence together: long insertions between subject and verb or verb and object go after the main clause
(`spec/style_guide.md` §3, 2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers:
at most one per section, delivered by its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** Why do hydrogen's lines obey a formula with one constant, and what sets that constant?
- **Answer:** The Coulomb attraction makes the energy of a one-electron atom depend on one integer, *E*<sub>*n*</sub> =
  −*Z*<sup>2</sup>(*μ*/*m*<sub>e</sub>)*hcR*<sub>∞</sub>/*n*<sup>2</sup>; every line is a difference of two such levels, and *R*<sub>∞</sub> is built from
  the electron's mass and charge, *h*, *ε*<sub>0</sub> and *c*.
- **Steps** (one per subsection):
  1. An electron held by Coulomb's law: the potential and the Schrödinger equation in spherical coordinates.
  2. The centrifugal term: the angular part is 16.3's, and what is left is a radial problem in an effective
     potential.
  3. Energies that fall as 1/*n*<sup>2</sup>: the ground state by substitution, the general result, *a*<sub>0</sub>, *R*<sub>∞</sub>,
     the hartree and the ionization energy.
  4. Every line is a difference of two levels: Lyman and Balmer, Section 13.3's formula explained, computed against
     measured.
  5. Heavier nuclei and the reduced mass: *Z*<sup>2</sup> for ions, *μ* for a nucleus that moves, H against D.
- **Entry (a striking number):** a formula with nothing in it but constants of nature puts hydrogen's red line at
  656.47 nm in vacuum, and the line measured in the laboratory lies within 0.01 nm of it (script values; about one
  part in 10<sup>5</sup>), the formula that Section 13.3 could only fit. The first page should say that the section derives
  that formula. The other Chapter 17 entries are a puzzle (17.2: the probability density is highest at the
  nucleus, yet the most probable distance is *a*<sub>0</sub>) and an everyday observation (17.3: sodium's yellow light
  is two lines); do not open with either.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **The electronvolt** and the molar photon energy *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ* (`sec-ch00-units`,
  `eq-ch00-uni-photon`); **Example 0.1** (`ex-ch00-uni-photon`), whether visible light can break the H<sub>2</sub>
  bond (taken; do not build a Worked example on whether light can ionize or excite H).
- **The product rule and chain rule** (`sec-ch00-calculus`, `eq-ch00-clc-chain`) and the exponential
  (`eq-ch00-clc-exp`) for the Derivation.
- **A peak or minimum where the derivative is zero:** 1.2's Math note and 1.4's (`sec-ch01-speeds`,
  `sec-ch01-vdw`); cite if a Practice item asks for the minimum of *V*<sub>eff</sub>.
- **Proportionality** (1.1's Math note on ∝, `sec-ch01-ideal`), if you write *E*<sub>*n*</sub> ∝ −1/*n*<sup>2</sup>.
- **A series expansion** (1.3's Math note, `sec-ch01-real`) and **e<sup>*x*</sup> ≈ 1 + *x*, ln(1 + *x*) ≈ *x***
  (`sec-ch00-estimates`, `eq-ch00-est-exp`, `eq-ch00-est-ln`): useful for 1/(1 + *m*<sub>e</sub>/*m*<sub>N</sub>) ≈ 1 −
  *m*<sub>e</sub>/*m*<sub>N</sub>; cite instead of explaining.
- **Molecules and data sets already used:** H<sub>2</sub> (0.1, 1.x, 3.x thermodynamics); the free H atom in Table 3.2
  (`tab-ch03-frm-table`, formation enthalpy, not spectroscopy). No earlier section uses atomic spectra; Chapter 13
  (parallel) uses the sodium D lines (13.1, 13.3), Millikan's mercury lines (13.2) and the NIST Handbook Balmer lines
  (13.3); 14.4 uses *a*<sub>0</sub> as the size of an atom. Use the ASD keys above, not 13.3's.
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
