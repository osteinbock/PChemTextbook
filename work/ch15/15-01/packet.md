# Section packet: 15.1 The particle in a box

Chapter 15 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). Part III
(Chapters 13–20) is being written now: Chapters 13 and 14 are packeted and written at the same time as
Chapters 15 and 16, and all three sections of Chapter 15 are written at once. You work only in your sandbox
`sandboxes/s151/` (called SB below), a short-book copy of `book/` prepared by the orchestrator (front matter
and Part III; §9). Your prompt carries the common block `work/prompts/writer_common_v4.md`; where this packet
and the rule files differ, the rule files win. Part III belongs to semester 2: students arrive with Parts I and
II but with no quantum mechanics beyond general chemistry, and classical physics is recalled, not assumed
(outline header). This section opens Chapter 15.

## 1. Assignment

- **Section:** 15.1 *The particle in a box*, Chapter 15 *Confinement, tunneling and vibration*, the first of
  three.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for
  the target itself: the outline asks the writers of Chapters 13–17 to write to the word target rather than stop
  early (outline, "From the first quanta to the hydrogen atom"). A writer who ends below it says why in the
  writer note. A fair split: about 300 words on the entry and lead; 500 on the free particle meeting two walls,
  with Math note 1; 450 on the energies and the Quick example; 550 on the wavefunctions, normalization (Math
  note 2), nodes and Figure 1; 350 on zero-point energy and its link to the uncertainty principle; 250 on the
  misconception; 400 on the correspondence principle with Figure 2 and the gas molecule in a flask; 500 on the
  cyanine dyes with the Worked example and Table 1; 300 on β-carotene, where the box fails.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 15.1 | The particle in a box | 5 | The free particle revisited; the one-dimensional box: boundary conditions, energies and wavefunctions; zero-point energy (misconception: all motion stops at absolute zero); nodes; the correspondence principle at large quantum number; conjugated polyenes and the colors of cyanine dyes | Boundary conditions fix the allowed solutions; integrating sin<sup>2</sup> for normalization |

  The title is the standard name, restored by the editor-in-chief under the title principle of 2026-11-12
  although Engel & Reid and Levine use near-identical headings (outline, decision 10). Avoid these subsection
  headings (Atkins 7D, Engel & Reid 4–5, Levine 2, McQuarrie & Simon 3, from memory, not from a checked contents
  page; the style checker checks): "The particle in a one-dimensional box", "Free motion in one dimension",
  "Confined motion in one dimension", "The acceptable solutions", "The properties of the solutions", "Properties
  of the wavefunctions", "The particle in the box and the real world", "The free-electron model" alone.
  Standard names ("The correspondence principle", "Zero-point energy") are acceptable; headings that state the
  physics are better ("Two walls, and a wave that must vanish at both", "Energies on an *n*² ladder", "Nodes and
  the shape of each state", "An energy that cooling cannot remove", "Large quantum numbers look classical",
  "Dyes whose color is set by their length").
- **Chapter idea** (the outline's "Why it matters"; the opener `SB/src/ch15_opener.tex` is the
  orchestrator's, do not edit it): "confining electrons to a few nanometers sets the color of a quantum dot,
  letting them leak through a barrier lets a microscope image single atoms, and a quantum spring explains why
  no molecule ever stops vibrating." The quantum dot and the microscope belong to 15.2 and the spring to 15.3;
  this section supplies the law they all start from, that confinement to a length *L* makes the energy come in
  steps that grow as 1/*L*², and the first case of an energy that cannot be removed.

## 2. Neighbors

**Who owns what in Chapters 13–15.** Chapters 13 and 14 and the other two sections of Chapter 15 are
written at the same time as yours. In SB they are heading-only placeholders, so cite them only as
`Section~\ref{…}`, never their equations, figures, boxes or `\val` keys. What each will establish comes
from the approved outline; if a merged section later differs, the chapter reader reconciles.

| Topic | Owner |
| --- | --- |
| Wavelength, frequency *ν* = 1/period, speed *λν*; angular frequency *ω* = 2π*ν* and angular wavenumber *k* = 2π/*λ*; the wavenumber *ν̃* = 1/*λ* in cm⁻¹; superposition, interference, **standing waves** (named there as needed in 15.1); the sine in radians | 13.1 `sec-ch13-waves` |
| Blackbody radiation, Planck, Wien; the photon, *E* = *hν* = *ħω*; *h* and *ħ* = *h*/2π and why the book writes each where it does | 13.2 `sec-ch13-photons` |
| Line spectra as evidence of discrete levels; the Balmer formula as data; **Einstein's model of a solid in outline** (oscillators that take up energy in steps *hν*; exponential suppression when *hν* ≫ *k*<sub>B</sub>*T*, a Math note there) | 13.3 `sec-ch13-discrete` |
| The de Broglie relation *p* = *h*/*λ* = *ħk*; electron diffraction; the double slit; why a baseball shows no diffraction | 13.4 `sec-ch13-matterwaves` |
| The time-independent Schrödinger equation (motivated, not derived); **the free particle** (e<sup>i*kx*</sup>, sin *kx*); complex numbers and Euler's formula (taught there); the second derivative of sin *kx* and e<sup>i*kx*</sup>; the time-dependent equation and stationary states | 14.1 `sec-ch14-schrodinger` |
| The Born interpretation, \|*ψ*\|² as a probability density; normalization; **conditions on acceptable wavefunctions** (continuous, single-valued, finite); the probability of finding a particle in a region as an integral; Copenhagen in brief | 14.2 `sec-ch14-born` |
| Operators and eigenvalue equations; the momentum operator −i*ħ* d/d*x* and the Hamiltonian; Hermitian operators; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of outcomes | 14.3 `sec-ch14-operators` |
| Commutators; the uncertainty principle with numbers for an electron in an atom and a baseball; the postulates in one table; a nod to Dirac notation | 14.4 `sec-ch14-uncertainty` |
| **The free particle revisited; the one-dimensional box with infinite walls: boundary conditions, *E*<sub>*n*</sub> = *n*²*h*²/8*mL*², normalized sine wavefunctions, nodes; zero-point energy (term) and the misconception "all motion stops at absolute zero"; the correspondence principle (term); cyanine dyes and the polyene β-carotene as boxes of π electrons; Math notes on boundary conditions and on ∫sin²** | **15.1** `sec-ch15-box` |
| **Two- and three-dimensional boxes by separation of variables; degeneracy (term) and its lifting; quantum dots; a finite barrier, the decaying exponential, penetration into the classically forbidden region (term) and tunneling (term); the scanning tunneling microscope; hydrogen tunneling in an enzyme; the quantum corral (In practice), with the circular box and Bessel functions named** | **15.2** `sec-ch15-tunneling` |
| **The classical oscillator recalled (Hooke's law, force constant, *ω* = (*k*<sub>f</sub>/*m*)<sup>1/2</sup>, turning points); reduced mass for a vibrating pair; the quantum oscillator: *E*<sub>*v*</sub> = (*v* + ½)*hν*, its zero-point energy, wavefunctions (Hermite polynomials named) and the probability beyond the turning points; molecular vibrations of diatomic molecules (force constants, zero-point energies, isotopes)** | **15.3** `sec-ch15-oscillator` |
| Rotation: the particle on a ring (no zero-point energy, a point 16.1 makes against 15.1), angular momentum as a vector, the particle on a sphere and the rigid rotor (moments of inertia of diatomics, using 15.3's reduced mass) | Chapter 16, written in parallel |
| Variation and perturbation methods tried on the box and the oscillator; Hückel theory and the colors of polyenes compared with the box of 15.1; vibrational spectra, force constants in wavenumbers and anharmonicity; the statistical treatment of vibrational and translational states; kinetic isotope effects and tunneling corrections in rate theory | 18.1, 20.2, 22.3, 25.3–25.4, 27.2 (later; no pointers to them) |

**Chapter 15's shared examples, so that no calculation is done twice.** 15.1: an electron in a box of
molecular size, cyanine dyes and β-carotene, a gas molecule in a box of laboratory size. 15.2: square
and cubic boxes, CdSe quantum dots, the STM gap, H against D through a barrier, soybean lipoxygenase,
the Cu(111) and Ag(111) corrals. 15.3: every diatomic molecule (H<sub>2</sub>, D<sub>2</sub>, HF, HCl, CO,
N<sub>2</sub>, O<sub>2</sub>, I<sub>2</sub>), nuclide masses, reduced masses, force constants and vibrational
zero-point energies.

**One set of rules for the whole chapter** (all three packets carry them):

- **Units.** Bond lengths in pm (as Chapter 0 prints the ethane bond), boxes, dots, gaps and corrals in nm;
  the registry stores Å: convert in the script and never print Å. Energies of electrons in eV (meV for
  surface states), with J where a derivation is in SI; energies of molecular motion per molecule in J (or zJ)
  and per mole in kJ mol⁻¹; frequencies in Hz with prefixes; masses in kg in derivations and nuclide masses
  in u (the unified atomic mass unit, *m*<sub>u</sub>, named once). The registry stores vibrational constants
  in cm⁻¹ (wavenumbers, 13.1's *ν̃*): convert in the script with *ν* = *cν̃* and print cm⁻¹ at most once per
  quantity, beside the frequency; wavenumber spectroscopy belongs to Chapter 22.
- **Temperatures as stored.** Room-temperature comparisons with *k*<sub>B</sub>*T* at 298 K (25 °C; write
  298.15 K only where the standard temperature is meant, `spec/formatting.md` §7); the corrals at 4 K
  (Cu(111)) and about 4.7 K (Ag(111)); lipoxygenase at 30 °C (303 K). Never print a temperature the
  registry does not hold.
- **Constants.** *h*, *c*, *e*, *k*<sub>B</sub>, *N*<sub>A</sub>, *m*<sub>e</sub>, *m*<sub>p</sub>, *m*<sub>u</sub>
  from `constants`; *ħ* = *h*/2π computed (no stored *ħ*); *R* = *k*<sub>B</sub>*N*<sub>A</sub> where needed.
  A shared intermediate the registry agent checked: *ħ*²/2*m*<sub>e</sub> = 3.80998 eV Å² (convert to nm²).
- **Measured against computed.** Absorption maxima, band gaps, barrier heights, corral radii, surface-state
  energies, vibrational constants and kinetic isotope effects are measured; box energies, model wavelengths,
  decay constants, force constants and zero-point energies are computed. Captions and text say which, and
  a computed curve says what it was computed for ("computed for a box of length …").
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed
  inputs; large and small values go into scientific notation in math mode with mantissa and exponent as two
  keys. In matplotlib labels write °, * and ħ as plain Unicode characters, never mathtext.
- **Symbols shared by the chapter** (details in each packet's §4): *L* is the box length in Chapter 15 only
  (Chapter 16 uses *L* for angular momentum, so the two never meet in a section); *V*(*x*) is the potential
  energy (no volume appears in Chapter 15; write "the volume of the box" in words if needed); a degeneracy is
  written in words ("twofold degenerate"), because the symbol *g* is reserved for Part V and the *g*-factor
  of Part IV (`spec/notation.md` §8); *m* is the particle's mass, *m*<sub>e</sub> the electron's, *μ* the reduced
  mass; an effective mass is *m*<sub>eff</sub>, never *m*\* (the asterisk is the complex conjugate).
- **Words.** "Tunneling", "tunneled" (US spelling, one *l*); "hydrogen tunneling" for the enzyme (the stored
  example moves a hydrogen atom, not a bare proton; registry flag N8); "zero-point energy" with a hyphen.

**The sections before and after yours, verbatim from the outline.** Before: 14.4 (the last section of
Chapter 14), "Uncertainty, the postulates and Dirac notation | 4 | Commutators; the Heisenberg uncertainty
principle, with numbers for an electron in an atom and a baseball; the postulates collected in one table; a
short, accessible nod to Dirac notation and Hilbert space: a wavefunction as a vector in a space of functions,
⟨*φ*\|*ψ*⟩ as shorthand for the overlap integral, ⟨*ψ*\|*Â*\|*ψ*⟩ for an expectation value (the book keeps writing
integrals) | Expanding a commutator; vectors and the dot product as the picture behind ⟨*φ*\|*ψ*⟩". After: 15.2,
"Boxes in more dimensions, and tunneling | 6 | Two- and three-dimensional boxes by separation of variables;
degeneracy and how breaking the symmetry lifts it; quantum dots; a finite barrier: penetration into the
forbidden region and tunneling; the scanning tunneling microscope and proton tunneling; the quantum corral as
an In practice box […] | Separation of variables (a product of functions); decaying exponentials; standing
waves in a circle described in words (Bessel functions named, evaluated by the compute script as it evaluates
sines)". No earlier section of Chapters 13–15 exists yet; none has a Key idea to quote.

**So in this section:** cite 14.1 for the Schrödinger equation and the free particle (display the equation
inside the box once, unnumbered, with a clause citing 14.1; do not motivate it again); 13.1 for standing waves
(the guitar string); 13.4 for *p* = *h*/*λ*; 14.2 for normalization and the conditions on acceptable
wavefunctions (continuity is what forces *ψ* to vanish at the walls); 14.3 for the Hamiltonian, eigenvalues
and orthogonality; 14.4 for the uncertainty principle (use its inequality, not its numbers). Number the box
energies (`eq-ch15-box-energy`, *E*<sub>*n*</sub> = *n*²*h*²/8*mL*²), the normalized wavefunctions
(`eq-ch15-box-psi`) and the transition energy of the free-electron model (`eq-ch15-box-gap`,
Δ*E* = (*N* + 1)*h*²/8*m*<sub>e</sub>*L*²); later chapters may cite them (18.1 tries the variation method on the box;
20.2 compares Hückel's polyene gaps with your model).

**After this section (forward links).** None needed; at most one pointer, only to the next few sections,
delivered there (`spec/voice_textbook.md` §6 item 4). If you keep one, the natural one is "Section 15.2 lets
the box grow into two and three dimensions" in a clause near the end; 15.2 delivers it. Do not point to 16.1
(the ring), 18.1 or 20.2.

## 3. Prerequisites the reader brings

General chemistry: orbitals hold at most two electrons; conjugated double bonds; the visible spectrum and
that a dye's color comes from the light it absorbs; the electron volt as a unit (Chapter 0 used it; check
`sec-ch00-units`). Calculus: derivatives of sin and cos, the chain rule (Section 0.2), definite integrals as
areas. Physics: kinetic energy *p*²/2*m*. Chapter 1: the mean translational energy (3/2)*k*<sub>B</sub>*T* and the
kinetic model (1.2). Chapter 4: atoms of a crystal keep vibrating at absolute zero (4.4, said without a
reason). Chapters 13–14 (parallel): standing waves, *E* = *hν*, *p* = *h*/*λ*, the Schrödinger equation and the
free particle, \|*ψ*\|², normalization, operators, expectation values, the uncertainty principle.

## 4. Notation (`spec/notation.md`)

**Listed:** ***h*, *ħ*, *c*, *e*, *k*<sub>B</sub>, *m*<sub>e</sub>, *N*<sub>A</sub>** (§2); ***ψ*, *Ĥ*, *E*, *n*** (quantum
number), ***p*** (momentum), ***λ*, *ν*** (§5); ***ψ*\*** for the complex conjugate (§1).

**Not in notation.md; use these forms and list them in your note** (the three Chapter 15 writers use the same
forms; the chapter reader collects one batch in `work/ch15/notation_proposals_ch15.md`, in the format of
`spec/notation.md` §9):

- ***L***, the length of the box (italic). Chapter 16 uses *L* for angular momentum; the two never meet in a
  section (`spec/notation.md` §8 rule). The liter is the upright unit L and does not appear here.
- ***V*(*x*)**, the potential energy: 0 inside the box and infinite outside. Use the form Chapter 14 introduces;
  if its merged text differs, the chapter reader aligns.
- ***E*<sub>*n*</sub>**, the energy of the state with quantum number *n*; ***ψ*<sub>*n*</sub>(*x*)** its wavefunction;
  ***k*** the angular wavenumber of 13.1 and 14.1 inside the box (no rate constant appears in this section);
  Δ*E* a transition energy.
- ***N***, the number of π electrons in the free-electron model; say once that *N* counts electrons here.
- The bond length of the model in words with its value, or as `d_\mathrm{CC}` if a symbol is needed (not *l*,
  which is a quantum number in Part III, and not *a*, *b*, which are van der Waals constants).
- HOMO and LUMO (highest occupied and lowest unoccupied level), spelled out once.

**Collisions:**

- ***p* momentum against pressure:** no pressure appears in Part III.
- ***k*:** angular wavenumber here; *k*<sub>B</sub> always with its subscript.
- ***n*:** a quantum number in Part III, never an amount of substance; convert per molecule to per mole with
  *N*<sub>A</sub> written out.
- ***T*:** temperature only (13.1 used *T* for a period; write a period as 1/*ν* if one appears).
- ***λ*:** wavelength only (it was the mean free path in 1.2).
- **No *g*:** a degeneracy, if mentioned, is said in words (none arises in one dimension).
- **° only for standard states;** °C for room temperature with kelvin alongside (25 °C, 298 K).

**Terms** (`\term` once each): particle in a box (or "box" as the model's name), boundary condition, quantum
number (unless the chapter reader finds it termed in Chapter 13 or 14; term it here, the first place a
quantum number labels a solution), zero-point energy, node, correspondence principle, free-electron model
(name it, as the standard name of the model of the dyes), HOMO and LUMO. Do not `\term` wavefunction,
probability density, normalization, eigenvalue, Hamiltonian, standing wave, free particle or uncertainty
principle (Chapters 13–14).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 15 and 16 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch15/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch15/flags_registry.json` (complete: 0 errors, 4 should-fix, 4 suggestions;
every finding concerns every section: read it before you finalize any number, decide in your script how to
handle any that touch you, and say so in your note). For orientation: N1 the 1970 CO record (16.3); N2 the
lipoxygenase temperatures and N8 "hydrogen tunneling" (15.2); N3 the corral's laboratory (15.2); N4 the
nuclides note; N5 the CO wavelength; N6 trailing zeros of H<sub>2</sub> and D<sub>2</sub> constants (15.3); N7 a page
locator. **None of them touches 15.1's data.**

Your keys:

- **Constants:** `constants.h`, `constants.c`, `constants.e` (for eV), `constants.k_B`, `constants.m_e`,
  `constants.N_A`. Registry derive: *ħ*²/2*m*<sub>e</sub> = 3.80998 eV Å² (convert: 0.0380998 eV nm²).
- **Cyanine dyes:** `materials.cyanine_dyes.oxacarbocyanine_series_photochemcad`, a list of three rows, each with
  `dye` ("Oxacarbocyanine (C3)", "Oxadicarbocyanine (C5)", "Oxatricarbocyanine (C7)"), `chain_carbons` (3, 5, 7,
  the methine carbons of the chain), `lambda_max` (485.0, 582.0, 687.5 nm, in ethanol) and `epsilon_max`.
  Registry derive: *hc*/*λ* = 2.556, 2.130 and 1.803 eV; the maximum moves 97.0 and 105.5 nm per added CH=CH.
  The OMLC pages do not give the N-alkyl groups or counterions: **give no full chemical name**, call them "three
  oxacarbocyanine dyes whose chains carry three, five and seven CH groups" (trimethine, pentamethine,
  heptamethine), and print no solution temperature (none is stated).
- **Polyene:** `species.C40H56.uv_vis_absorption_hexane_photochemcad` (β-carotene in hexane, 451.0 nm; the entry
  says 11 conjugated C=C).
- **Bond length for the box:** `species.C6H6.bond_length_CC_cccbdb` (1.397 Å = 139.7 pm, the C–C bond of
  benzene), used as a typical bond length of a conjugated chain: a model choice, said so.
- **Gas in a flask (correspondence):** `species.N2.molar_mass` (28.0134 g mol⁻¹), with a chosen flask size (1 cm,
  said to be chosen) and *k*<sub>B</sub>*T* at 298 K.
- **Visible light:** `materials.visible_light.wavelength_range_nasa` (380–700 nm), if you say that a wavelength
  lies in the visible.

**The free-electron model, proposed** (the box length and the electron count are the writer's model choices;
the registry stores nothing about them). The conjugated path of an oxacarbocyanine runs from one nitrogen to
the other: N, the ring carbon bonded to it, the methine carbons, the second ring carbon, N. For the trimethine
dye that is 7 atoms (5 carbons and 2 nitrogens), carrying 8 π electrons (one from each carbon and three from
the two nitrogens, which share the positive charge); each added CH=CH adds two atoms and two electrons (10 and 12). Take the box as
the path plus one bond length beyond each nitrogen, so that *L* = *N* × 139.7 pm; the *N*/2 lowest levels are
filled, and the lowest transition is from *n* = *N*/2 to *N*/2 + 1, Δ*E* = (*N* + 1)*h*²/8*m*<sub>e</sub>*L*².
Orientation from my rough check (your script decides): 458, 585 and 713 nm against the measured 485.0, 582.0 and
687.5 nm, and a model step of about 127 nm per CH=CH against the measured 97.0 and 105.5 nm. State the choices
as choices (no fitted parameter); hedge that the close agreement for the pentamethine dye owes something to the
end correction chosen. Check the atom count against a skeletal formula of an oxacarbocyanine (benzoxazole end
groups) before you rely on it, and say in your note how you checked.

**β-carotene with the same model:** 22 carbon atoms in the conjugated chain, 22 π electrons, *L* = 22 bond lengths
gives about 1,350 nm against 451.0 nm measured (rough check). The model fails by a factor of about three; the
accepted reason, hedged: in a polyene the bonds alternate between short double and long single bonds, which
opens a gap that a box with a flat floor leaves out, while in a cyanine the charge shared by the two ends makes
the bonds of the chain nearly equal. Say this in two or three sentences, without numbers the registry lacks (no
bond lengths of β-carotene or of the dyes are stored).

**Missing.** No bond lengths of the dyes or of β-carotene (benzene's is the model's choice); no structures or
full names of the dyes; no solution temperatures; no other polyenes (no butadiene or hexatriene spectra); no
liquid-helium example for the zero-point misconception (the registry agent did not source it: leave it out or
add a sourced value). A value you need that is not there is proposed in your note with its source and added
to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s151-…}` from
`compute/ch15/ch15_01.py`. Values that earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys.

## 6. Math to explain at first use

1. **Boundary conditions fix the allowed solutions**, where the walls first act on the free particle's wave:
   inside the box the general solution is a sum of sin *kx* and cos *kx* (14.1, cite); *ψ*(0) = 0 removes the
   cosine, and *ψ*(*L*) = 0 allows only *kL* = *nπ*; *n* = 0 would leave no particle at all, and a negative *n*
   gives the same state with the opposite sign, so *n* = 1, 2, 3, …. A guitar string fixed at both ends (13.1's
   standing wave) obeys the same condition. One to four sentences.
2. **Integrating sin² for normalization**, at the normalized wavefunction: sin²*θ* = ½(1 − cos 2*θ*); between 0
   and *L* the cosine term completes whole periods and integrates to zero, so ∫<sub>0</sub><sup>*L*</sup> sin²(*nπx*/*L*) d*x*
   = *L*/2 and the normalization constant is (2/*L*)<sup>1/2</sup> (14.2's condition, cite). One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (the latest merged section: Math notes in the flow, a Worked example with Your turn, an
In practice box, figures with alt text and long descriptions through `\val`), `book/src/ch04_04.tex` (the zero
point remark you deliver, and a Worked example built on data), `book/src/ch01_02.tex` (a kinetic-theory
calculation and a computed figure), `book/src/ch11_02.tex` (a misconception opened with "It is tempting to
think"), their practice and solution files, and `book/compute/ch12/ch12_02.py` (compute script). The voice comes
from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong), not from Chapters 0–12.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch15_01.tex` | replace the placeholder; starts `\section{The particle in a box}\label{sec-ch15-box}` (numbers as 15.1) |
| `SB/src/ch15_01_practice.tex` | `\practicegroup{sec-ch15-box}`, then `\practiceitem{prc-ch15-box-…}{…}` and `\challengeitem{chl-ch15-box-…}{…}` |
| `SB/src/ch15_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch15/ch15_01.py` | every number; writes `SB/compute/out/ch15_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch15_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch15/15-01/draft/writer_note.md` | your note (storyline first) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P15.n and C15.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `box-`: `eq-ch15-box-…`, `fig-ch15-box-…`, `tab-ch15-box-…`,
`ex-ch15-box-…`, `der-ch15-box-…`, `prc-ch15-box-…`, `chl-ch15-box-…`. `\val` keys start with `s151-`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter
file `SB/src/ch15.tex`, the placeholders for 15.2 and 15.3, the opener, Chapters 0–14, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the
build scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements: no `tryit`, no `\tryit`, no code listings. Name in your note where an interactive would
go (candidate: a slider for *n* and *L* that redraws *ψ*<sub>*n*</sub> and \|*ψ*<sub>*n*</sub>\|² beside the classical
uniform density; its static equivalent is Figures 1 and 2).

## 9. Build and check (PowerShell, from SB)

SB is a short book (`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, the
print edition in under a minute and the HTML edition in about two. References into Chapters 0–12 print the
right numbers as plain text without links; that is expected, not an error. Read Chapters 0–12 in
`ROOT/book/src` (the sandbox holds their sources too, but does not build them).

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `ROOT/tools/axe/axe.min.js` into `SB/html/`, open
`http://localhost:8770/sandboxes/s151/html/index.html` in the browser pane (your own tab, created with
`tabs_create`, its tabId passed to every call), and run `ROOT/tools/axe/audit_all.js` with its `FILTER` line set
to `/^(Ch15\.S1|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the
summary and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and
remove `axe.min.js` afterward (`ROOT/tools/axe/HOW_TO_AUDIT.md`). The `static` preview server
(`ROOT/.claude/launch.json`, port 8770) serves ROOT; if nothing answers, start it, and never stop a server you
did not start. Run `python -I tools/column_gaps.py sandboxes/s151/book_print.pdf --pages a-b` from ROOT with
your section's printed pages and fix any column that ends more than 10 percent of the text height short
because of your content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s151/src/ch15_01.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words, never two colon
sentences in a row). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools (Bash
heredocs and `python -c` lose backslashes).

Wide displays: the Schrödinger equation inside the box, the normalized wavefunction with its constant, the
energy with *h*²/8*mL*², the chain from *λ* = 2*L*/*n* through *p* = *h*/*λ* to *E* = *p*²/2*m*, and any line with
numbers and units; set them as `align` lines and check the 320 px reflow. Table 1 (dyes) needs a marked header
row, at most five or six columns (dye, *N*, *L*/nm, *λ*<sub>calc</sub>/nm, *λ*<sub>max</sub>/nm measured) with
quantity-calculus headings, and right-aligned numeric cells in HTML (if you print λ subscripts, list them in
your note as proposed forms). Check that MathML reads *ħ*, *E*<sub>*n*</sub>, *n*², the fraction *h*²/8*mL*² and
(2/*L*)<sup>1/2</sup> sensibly.

Wait for every build to finish before reporting. Render every figure and look at it; fix overlaps before
going on.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this
order:

- **Two walls, and a wave that must vanish at both, as text with Math note 1.** Start from 14.1's free particle
  (any energy, a wave of any wavelength, cite) and put it between two walls: *V* = 0 for 0 < *x* < *L*, infinite
  outside, so *ψ* = 0 outside and, by continuity (14.2), at the walls. Math note 1 here. Physical picture: only
  standing waves with a whole number of half-wavelengths fit, *λ* = 2*L*/*n* (13.1's string).
- **Energies on an *n*² ladder, as text with a Quick example.** *p* = *h*/*λ* = *nh*/2*L* (13.4) and *E* = *p*²/2*m*
  give `eq-ch15-box-energy`; check by substitution into the Schrödinger equation in one line (the second
  derivative of sin *kx*, 14.1). Meaning: the gaps grow with *n* (*E*<sub>*n*+1</sub> − *E*<sub>*n*</sub> = (2*n* + 1)*h*²/8*mL*²),
  shrink as 1/*L*² and as 1/*m*. Limiting cases: *L* → ∞ closes the gaps (the free particle again); a heavy
  particle has finely spaced levels. A **Quick example** (3–5 lines): an electron in a box 1 nm long, the size of
  a small molecule, has *E*<sub>1</sub> ≈ 0.38 eV, about 15 times *k*<sub>B</sub>*T* at 298 K (script; rough check), so
  electrons in molecules sit in their lowest states at room temperature.
- **Nodes and the shape of each state, as text with Math note 2 and Figure 1.** `eq-ch15-box-psi`,
  *ψ*<sub>*n*</sub> = (2/*L*)<sup>1/2</sup> sin(*nπx*/*L*), normalized (Math note 2). *ψ*<sub>*n*</sub> has *n* − 1 nodes (term);
  more nodes mean a more sharply curved wave and more kinetic energy. \|*ψ*<sub>1</sub>\|² peaks at the center; the
  states are orthogonal (14.3, one clause; the proof is a Challenge). On momentum, be exact: ⟨*p*⟩ = 0 and
  ⟨*p*²⟩ = (*nh*/2*L*)² (so *E* = ⟨*p*²⟩/2*m*). Do **not** say that a momentum measurement returns exactly ±*nh*/2*L*:
  the sine exists only inside the box, so its momentum distribution is peaked near those values but broadened
  (a checker will flag it). You may say that the standing wave combines waves running in both directions (14.1's
  e<sup>±i*kx*</sup>).
- **An energy that cooling cannot remove, as text.** *E*<sub>1</sub> = *h*²/8*mL*² is the zero-point energy (term). Its
  reason in one or two sentences: a particle known to be inside a length *L* has an uncertain momentum (14.4's
  inequality, cite) and so a kinetic energy that cannot be zero; the estimate has the same 1/*mL*² form. Deliver
  4.4's remark (cite `sec-ch04-thirdlaw`) that the atoms of a crystal keep vibrating at absolute zero: this is the
  first reason the book gives (15.3 gives the oscillator's own).
- a **Common misconception** (the style guide's §9 list: "All motion stops at absolute zero"), worded as the wrong
  idea, for example "Some students expect that at absolute zero every particle comes to rest, so that cooling
  could remove all of a system's energy." Reply: cooling empties the higher levels, but the lowest level keeps
  *E*<sub>1</sub>; for the electron of the Quick example the energy left at 0 K is the same 0.38 eV (script), and
  ⟨*p*²⟩ is not zero. Use "Some students" here; 15.2 and 15.3 open their boxes differently.
- **Large quantum numbers look classical, as text with Figure 2.** \|*ψ*<sub>*n*</sub>\|² for a large *n* oscillates so fast
  that, averaged over any small interval, it approaches 1/*L*, the classical uniform density, and the relative gap
  (2*n* + 1)/*n*² vanishes: the correspondence principle (term). Number: a nitrogen molecule in a flask 1 cm wide
  (chosen) at 298 K has *k*<sub>B</sub>*T* only at *n* of about 6 × 10⁸ (script; rough check), so its levels form a
  continuum for every practical purpose and 1.2's classical kinetic theory works (cite `sec-ch01-speeds`). One
  or two sentences only: counting translational states is Part V's.
- a **Worked example** (`ex-ch15-box-cyanine`): "Where does a pentamethine cyanine absorb?" Method: count the
  π electrons along the path from nitrogen to nitrogen (10), set *L* = 10 × 139.7 pm (§5, model choices said),
  fill five levels, Δ*E* from *n* = 5 to 6 with `eq-ch15-box-gap`, *λ* = *hc*/Δ*E* (13.2's *E* = *hν*, or 0.1's Eq. 0.1
  for the conversion habit). Answer: about 585 nm against the measured 582.0 nm. What the student would ask: why
  does the box run past the nitrogens? (The π cloud extends beyond the end atoms; one bond length on each side is
  the usual choice, and it is a choice.) Your turn: the heptamethine dye (answer in brackets: about 713 nm,
  against 687.5 nm measured).
- **Dyes whose color is set by their length, as text with Table 1** (`tab-ch15-box-dyes`; may merge with the Worked
  example's neighborhood): the three dyes, computed against measured. Message: each CH=CH lengthens the box by two
  bond lengths and adds two electrons, and the gap falls nearly in proportion to 1/*L* (because *N* + 1 grows with
  *L*), so the absorption moves toward the red; the model overestimates the step (about 127 nm against 97.0 and
  105.5 nm). This delivers the outline's "colors of cyanine dyes".
- **Where the box fails: β-carotene, as text** (two or three sentences and one number pair, §5): the same model
  puts the absorption near 1,350 nm against 451.0 nm measured; alternating bonds open a gap that the flat-floored
  box leaves out (hedged). Do not explain the alternation with orbitals (Chapter 20).

Box count: Quick example, Common misconception, Worked example, plus two Math notes; no two of a type adjacent.
No In practice box is needed (the dyes are the application, in the text); if you find a sourced application
(cyanines as fluorescent labels, for example) and room, add one with a number and its registry entry.

**History.** None needed, and no historical image (nothing in the registry fits; the free-electron model's
origin would need a checked `history` entry, and the dyes' story is not stored). Names only as the names of
equations or models.

Figures (two, plus the table):

1. **Levels and wavefunctions** (`fig-ch15-box-levels`): the walls at 0 and *L*, the levels *n* = 1–4 drawn at
   heights proportional to *n*², and each *ψ*<sub>*n*</sub> drawn on its own level as a baseline (computed in the
   script, energies in units of *h*²/8*mL*²). Message: each step up adds one node, and the energy grows as *n*².
   Brand colors with distinct dash patterns; labels on the plot ("*n* = 1" …), not in a legend.
2. **The classical limit** (`fig-ch15-box-classical`): \|*ψ*<sub>*n*</sub>\|² for *n* = 20 (chosen) across the box with the
   classical uniform density 1/*L* as a horizontal line; optionally \|*ψ*<sub>1</sub>\|² in a second panel (one message per
   panel: "low *n*: the particle prefers the center; high *n*: it is found evenly"). Message: at large quantum
   numbers the probability averages to the classical uniform value.

Each figure with caption (finding first; "computed for a particle in a box of length *L*"), alt text and long
description through `\val` (literal Unicode), and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it
really helps), for example: the first three energies of an electron in a box 0.50 nm long (chosen) in eV and the
wavelength of the 1 → 2 transition, and in which region of the spectrum it lies; the probability that the
particle is found in the middle third of the box for *n* = 1 and for *n* = 2 (Math skill: ∫sin² over part of the
box); where \|*ψ*<sub>3</sub>\|² is largest and where it vanishes; the trimethine dye with the model, against 485.0 nm;
the box length that β-carotene's measured 451.0 nm would require in the model, compared with its 22-atom chain;
how many times longer a box must be to lower *E*<sub>1</sub> by a factor of 10; the zero-point energy of an H<sub>2</sub>
molecule (from its stored molar mass) in a pore 1.0 nm wide (chosen, said to be illustrative) compared with
*k*<sub>B</sub>*T* at 298 K and at a low temperature the registry holds or that you choose and state. Challenges 1–3, for
example: show that *ψ*<sub>1</sub> and *ψ*<sub>2</sub> are orthogonal and that ⟨*x*⟩ = *L*/2 for every *n* (Math skill: the
product-to-sum identity and the symmetry of the box); compute Δ*x* and Δ*p* for *n* = 1 and show that their product
exceeds *ħ*/2 (14.4's inequality, cite; numbers from the script); derive *λ* = 8*m*<sub>e</sub>*cL*²/*h*(*N* + 1) for the
dye series with *L* = *N* × (bond length) and show that the model's step per CH=CH grows slowly with *N*. Each with a
full worked solution whose numbers come from the compute script. Vary contexts (dyes, gases, materials). Avoid
two- and three-dimensional boxes and tunneling (15.2), the oscillator (15.3) and the ring (16.1).

The sentence rule of `spec/style_guide.md` §3 applies (keep the main clause together; put a long qualification
after it rather than between subject and verb or verb and object), gently, without making the prose monotonous.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** Why does confining a particle make its energy come in steps, and what sets their size?
- **Answer:** Between two walls only standing waves that vanish at both walls survive, so the wavelength is 2*L*/*n*
  and the energy *n*²*h*²/8*mL*²: steps that widen as the box shrinks or the particle gets lighter, a lowest
  energy that never reaches zero, steps far too fine to notice for a gas molecule in a flask, and, for π electrons
  in a dye a nanometer long, a gap that puts the absorption in the visible.
- **Steps** (one per planned subsection):
  1. A free particle meets two walls: the boundary conditions and the standing waves that fit (Math note 1).
  2. Energies on an *n*² ladder (`eq-ch15-box-energy`; Quick example).
  3. Nodes and the shape of each state (`eq-ch15-box-psi`, Math note 2, Figure 1).
  4. An energy that cooling cannot remove (zero-point energy, uncertainty, the misconception).
  5. Large quantum numbers look classical (correspondence; Figure 2; nitrogen in a flask).
  6. Dyes whose color is set by their length, and where the box fails (Worked example, Table 1, β-carotene).
- **Entry (suggested): an observation.** Three oxacarbocyanine dyes whose chains differ only by one CH=CH unit
  absorb at 485.0, 582.0 and 687.5 nm: two more carbon atoms, and the absorbed light moves about 100 nm toward the
  red (registry values, through `\val`). The lead then says that the simplest confined system explains this
  trend and predicts a lowest energy that cannot be removed, and the text returns to the dyes in the last
  subsection. 15.2 opens with a historical episode (the first tunneling current, 1981) and 15.3 with a puzzle (H<sub>2</sub>
  and D<sub>2</sub>); keep yours an observation, or choose another entry that differs from both. By the end of the first
  printed page the reader knows that the section builds a box, finds its energy ladder and comes back to the dyes.

## 12. What the book already has (from `work/book_map.md`; open the sources in `ROOT/book/src`)

- **0.1** `sec-ch00-units`: Eq. 0.1 `eq-ch00-uni-photon`, *E*<sub>m</sub> = *N*<sub>A</sub>*hc*/*λ*, and the habit of comparing an
  energy with *RT* ("Energy on the scale of *RT*"); Figure 0.1 `fig-ch00-uni-energies` ranks thermal energy, a
  hydrogen bond and a covalent bond. Example 0.1 (`ex-ch00-uni-photon`, can visible light break the bond in
  H<sub>2</sub>?) is taken: do not reuse it. Cite 0.1 for the photon-energy conversion if you use it.
- **0.2** `sec-ch00-calculus`: derivatives, the chain rule (Eq. 0.4 `eq-ch00-clc-chain`), the integral as an area
  (Figure 0.3), a first look at partial derivatives. Math note 2 may cite it for the definite integral.
- **1.2** `sec-ch01-speeds`, Key idea verbatim: "Temperature fixes the mean translational kinetic energy of gas
  molecules at $\frac{3}{2}k_\mathrm{B}T$ and with it a broad distribution of speeds; molecular size and number
  density set how far the molecules travel between collisions." Cite it for the classical limit (the gas in a
  flask); do not derive anything of kinetic theory again.
- **4.4** `sec-ch04-thirdlaw`, Key idea verbatim: "A perfect crystal has zero entropy at absolute zero, so heat
  capacities measured from a few kelvin upward give absolute entropies, and a table of these gives every
  reaction's standard entropy change." Its text says that *W* = 1 "does not mean that the atoms stand still at
  absolute zero. They keep vibrating about their places even in the lowest state" (`book/src/ch04_04.tex`, lines
  33–36). You give the first reason: cite it in a clause. Its misconception ("Many students expect every
  substance to have zero entropy at absolute zero") is a different one; do not repeat it.
- **2.3** `sec-ch02-heatcap` and **2.4**: molecules store energy in rotation and vibration, and vibrations take up
  energy only above some temperature (Figure 2.7). Not yours (15.3 and Part V); do not explain heat capacities.
- **12.2** `sec-ch12-liquids` has a Math note on the Gaussian; not needed here.
- **Taken examples and data:** no earlier section uses a particle in a box, a dye spectrum, β-carotene or the
  benzene bond length as a box. Nitrogen appears throughout Parts I and II (1.2, 12.1) as a gas; your
  nitrogen-in-a-flask number is new (its molar mass is stored). Do not reuse an earlier worked example.
