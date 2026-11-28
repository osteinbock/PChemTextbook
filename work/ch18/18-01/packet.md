# Section packet: 18.1 Variation and perturbation: two ways to approximate

Chapters 17–18 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real book
source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You work only
in your sandbox `sandboxes/s181/` (called SB below), a short book prepared by the orchestrator with
`tools/make_sandbox.py 18.1 --short III` (`work/short_sandbox_2026-11-14.md`): it builds the front matter and
Part III only, in under a minute (print) and about two minutes (HTML). References into Chapters 0–12 print the
right numbers as plain text without links; read those chapters in `book/src`. All other Part III sections,
including 18.2–18.4, are heading-only placeholders while they are written in parallel: cite them only by their
section labels, never their equations, figures or `\val` keys. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win. Part III
belongs to semester 2. This section opens Chapter 18.

## 1. Assignment

- **Section:** 18.1 *Variation and perturbation: two ways to approximate*, Chapter 18 *Electron configurations
  and the periodic table*, the first of four sections.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840), including
  boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim for the target
  itself. A fair split: about 300 words on why approximations are needed; 650 on the variation principle with its
  Derivation and the box parabola; 650 on minimizing over one parameter, with Math notes 1 and 2, the Worked example
  and Figure 1; 550 on linear trial functions and the secular equations; 700 on first-order perturbation theory with
  Math note 3 and the second order named; 250 on the misconception; 100 on when to use which method.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 18.1 | Variation and perturbation: two ways to approximate | 4 | Why most quantum problems need approximations; the variation principle: any trial function gives an energy at or above the true ground-state energy, so the best parameter is the one that minimizes it (a trial function for a system the student already knows, such as the particle in a box or the harmonic oscillator, compared with the exact answer); linear trial functions lead to secular equations (used again in Section 19.2); first-order perturbation theory: the energy shift as the average of a small extra term, with an example from Chapters 15–16 (a box with a sloped floor, or a slightly anharmonic oscillator); second order named, not developed; when to use which method | Minimizing a function of one parameter; an upper bound; expanding in a small parameter and keeping the first-order term |

  The section is new in draft 1.0 (Decision 5) and its title passed the title check of 2026-11-13 ("Approximation
  Methods", McQuarrie & Simon 7; "The variation principle", Atkins 9D.2; "Both Perturbation Theory and the
  Variational Method Can Yield Excellent Results for Helium", McQuarrie & Simon 8-2). Avoid these subsection headings
  (from memory, not from a checked contents page; the style checker checks): "The variation principle" alone, "The
  Rayleigh ratio", "Perturbation theory" alone, "First-order perturbation theory", "The Variational Method",
  "Time-independent perturbation theory". Standard names are acceptable under the title principle (`spec/CHANGELOG.md`,
  2026-11-12) when joined with our own words; headings that state the physics are better ("An energy that can only be
  too high", "The best member of a family", "Mixing two functions", "A small change, averaged", "Which method when").
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch18_opener.tex` is the orchestrator's, do
  not edit it): "the periodic table, written down from chemical behavior decades before the electron was known,
  follows from two quantum rules: electrons repel each other, and no two can share a state." Your section supplies the
  tools that make "electrons repel each other" tractable; it treats no many-electron atom itself (helium is 18.2's). Do
  not repeat the opener's history: no `history` entry yet supports the dates of the periodic table or of the electron.

## 2. Neighbors

**Who owns what in Chapter 18 and the chapters it builds on.** Chapters 13–17 and the other three sections of
Chapter 18 are written at the same time. In SB they are placeholders, so cite them only as
`Section~\ref{sec-ch15-...}` and so on (labels below), never their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| The Schrödinger equation, complex numbers (`sec-ch14-schrodinger`); normalization (`sec-ch14-born`) | 14.1–14.2 |
| **Operators and eigenvalue equations; Hermitian operators; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of outcomes** (`sec-ch14-operators`); the postulates, Dirac notation as a nod (`sec-ch14-uncertainty`) | 14.3–14.4 |
| **The particle in a box: energies *n*<sup>2</sup>*h*<sup>2</sup>/8*mL*<sup>2</sup>, sine wavefunctions, normalization with ∫sin<sup>2</sup>, zero-point energy, nodes; the colors of cyanine dyes** (`sec-ch15-box`); separation of variables, tunneling (`sec-ch15-tunneling`); **the harmonic oscillator: force constant *k*<sub>f</sub>, *ω*, equally spaced energies with *ħω*/2, the Gaussian ground state, even and odd functions and their integrals** (`sec-ch15-oscillator`) | 15.1–15.3 |
| The ring, the vector model, the sphere and the rigid rotor (`sec-ch16-ring`, `sec-ch16-angmom`, `sec-ch16-rotor`) | 16.1–16.3 |
| **The hydrogen atom: *E*<sub>*n*</sub>, the ground state e<sup>−*r*/*a*<sub>0</sub></sup>, *a*<sub>0</sub> and the hartree *E*<sub>h</sub>** (`sec-ch17-hydrogen`); the radial distribution function (`sec-ch17-orbitals`); spin (`sec-ch17-spin`) | 17.1–17.3 |
| **Why approximations; the variation principle and its proof from an expansion in eigenfunctions (Derivation); the box with a parabola as trial function; a one-parameter trial function minimized (Worked example); linear trial functions and the secular equations for two orthonormal functions; first-order perturbation theory (the shift as an average); the sloped box; the cubic term of an oscillator vanishing in first order; second order named; when to use which** | **18.1** |
| Helium by both methods: the no-repulsion estimate, first-order perturbation with the electron repulsion, variation with *Z*<sub>eff</sub> (Worked example), the meaning of *Z*<sub>eff</sub>, shielding and penetration (`sec-ch18-helium`) | 18.2 |
| Antisymmetry, the Pauli principle, **the 2 × 2 determinant (Math note)**, the Slater determinant, filling, trends (`sec-ch18-pauli`) | 18.3 |
| Term symbols, Hund's rules, selection rules (`sec-ch18-terms`) | 18.4 |
| LCAO, overlap, Coulomb and resonance integrals, **the secular determinant with overlap** (Chapter 19, Section 19.2); Hartree–Fock, basis sets (Section 20.3) | Chapters 19–20 |

So in this section: cite 14.3 for eigenfunctions, orthogonality, expansions and expectation values (the Derivation
uses all four; you add only the inequality); cite 15.1 for the box and 15.3 for the oscillator (their energies and
functions as results, never re-derived); cite 17.1 for hydrogen's ground state and *E*<sub>h</sub> if you use the hydrogen
Worked example (§10). **Determinants are 18.3's** (Decision 3: "determinants (18.3, 19.2) are taught inside those
sections"), so write the condition for the secular equations by eliminating the ratio *c*<sub>2</sub>/*c*<sub>1</sub>, as a
quadratic in *E*, and do not use the word determinant or a determinant bar (at most a clause that the condition is
"the secular equation"). Use orthonormal functions only (two box functions), so that no overlap integral appears; the
overlap *S* and the secular determinant are 19.2's. Helium is 18.2's: you may end the section with one sentence that
the next section applies both methods to helium (your one forward pointer, delivered by 18.2), but compute nothing
for any atom with two electrons.

Number these equations (suggested labels; later sections cite them): the variational energy as a quotient of
integrals (`eq-ch18-app-trial`), the variation principle *E*<sub>trial</sub> ≥ *E*<sub>0</sub> (`eq-ch18-app-bound`), the secular
equations (`eq-ch18-app-secular`), the condition for a nonzero solution as a quadratic (`eq-ch18-app-quadratic`), and
the first-order energy *E*<sub>*n*</sub><sup>(1)</sup> = ∫*ψ*<sub>*n*</sub><sup>(0)\*</sup>*Ĥ*<sup>(1)</sup>*ψ*<sub>*n*</sub><sup>(0)</sup>d*τ*
(`eq-ch18-app-first`). Sections 18.2 and 19.2 will cite `eq-ch18-app-trial`, `eq-ch18-app-bound`, `eq-ch18-app-secular`
and `eq-ch18-app-first`.

**One set of rules for Chapter 18** (all four packets carry them):

- **Energies.** Model calculations in units of the model's natural energy (*E*<sub>1</sub> of a box, *ħω* of an oscillator,
  *E*<sub>h</sub> for atoms), with eV beside them where an atom is compared with experiment; ionization energies in eV as
  stored; atomic levels in cm⁻¹ and eV (18.4). Conversions with *hc*/*e* and *E*<sub>h</sub> in the script, never by a
  typed factor.
- **Model against experiment.** 18.1 compares approximate results with the exact solutions of the same model (no
  experiment). 18.2 compares with measured energies as a percent deviation (its Math note) and ignores the finite
  nuclear mass, saying so once. 18.3 and 18.4 use measured ionization energies and levels.
- **Configurations** typeset as 1s<sup>2</sup>2s<sup>1</sup> or [Ne]3s<sup>1</sup> with upright letters (the registry prints
  "1s2.2s" and "[Ar].3d5.4s"; convert in the script or by hand in the text, consistently, and decide once whether to
  write the superscript 1).
- **Rounding** with the shared `sig()` in `SB/compute/registry.py`; printed results follow from printed inputs; ratios
  such as 10/π<sup>2</sup> are computed, never typed.
- **Wavelengths** in nm (the registry stores Å); compare vacuum with vacuum (ASD prints air above 200 nm).

**Overlap with Chapters 0–12 to avoid.** Cite Chapters 0–12 with `\ref`; their labels are final.

- **0.3** (`sec-ch00-estimates`): **the linear approximation** f(*x*<sub>0</sub> + Δ*x*) ≈ f(*x*<sub>0</sub>) + f′(*x*<sub>0</sub>)Δ*x*
  (`eq-ch00-est-linear`) and **the Taylor series** (`eq-ch00-est-taylor`), with the Misconception "A common reading of an
  approximation is that it is an error". Your Math note 3 cites 0.3 for keeping the first-order term and adds only what
  "first order in a small extra term of the Hamiltonian" means. Do not restate the Taylor series. Choose a misconception
  different from 0.3's (§10).
- **1.2 and 1.4** (`sec-ch01-speeds`, `sec-ch01-vdw`): the derivative is zero at a peak or a minimum (Math notes); your
  Math note 1 cites them and adds the check that the stationary point is a minimum (the curve rises on both sides, or
  the second derivative is positive, 1.4).
- **0.2** (`sec-ch00-calculus`): derivatives, the chain rule, integrals as areas.
- **1.3** (`sec-ch01-real`): its Math note on a series expansion ("writes a function of a small quantity *x* as a sum of
  powers of *x* and keeps only the terms that matter"); cite alongside 0.3 if helpful.

**Key ideas you build on, verbatim:**

- 0.3 (`sec-ch00-estimates`): "An approximation stated with its condition is a result, and a few defensible round
  numbers often fix the size of an answer before any exact calculation." (Your section's attitude: say for each method
  when it holds.)
- 0.2 (`sec-ch00-calculus`): "An exponential describes an amount that falls by equal fractions in equal times, a
  derivative is the slope that gives a rate, and an integral is the area that adds up small contributions."
- Chapters 13–17 have no Key ideas yet. What they will establish, from the outline: 14.3, expectation values and
  expansions in orthogonal eigenfunctions; 15.1, the box energies and sine functions; 15.3, the oscillator with *ħω*/2 and
  the Gaussian ground state, even and odd integrals; 17.1, hydrogen's ground state and *E*<sub>h</sub>.

**After this section (forward links).** 18.2 applies both methods to helium; 19.2 uses the variation principle and
secular equations with overlap; 20.3 uses basis functions. You may point to 18.2 once (it delivers); do not point to
19.2 or 20.3 (the student cannot use them yet). You deliver nothing promised earlier.

## 3. Prerequisites the reader brings

General chemistry: none specific. Calculus: derivatives and minima, integrals of polynomials and of sin<sup>2</sup>,
the chain rule, the linear approximation (Chapter 0). Algebra: solving two linear equations, a quadratic equation.
Chapters 14–17 (parallel): operators, eigenfunctions and their orthogonality, expansions in eigenfunctions,
expectation values, the box (15.1), the oscillator (15.3), hydrogen (17.1).

## 4. Notation (`spec/notation.md`)

**Listed:** ***ψ*, *Ĥ*, *E*, *n*** (§5); ***ħ*, *h*, *m*<sub>e</sub>, *a*<sub>0</sub>** (§2); upright d, e, i; *ψ*\* for the complex
conjugate (§1).

**Not in notation.md; use these forms and list them in your note** (the Chapter 18 writers use the same forms where
they overlap; the chapter reader collects one batch for `spec/notation.md` §9):

- ***ψ*<sub>trial</sub>, *E*<sub>trial</sub>** (`\psi_\mathrm{trial}`, propose), a trial function and its energy; ***E*<sub>0</sub>** for the
  true lowest energy of the system in general statements (propose), with a clause that for the box it is 15.1's
  *E*<sub>1</sub> (the box counts from *n* = 1). 18.2 uses the same forms.
- **The box and the oscillator as 15.1 and 15.3 write them:** box length *L*, particle mass *m*, *E*<sub>*n*</sub> =
  *n*<sup>2</sup>*h*<sup>2</sup>/(8*mL*<sup>2</sup>), position *x*; force constant *k*<sub>f</sub> (Decision 9), angular frequency *ω*. 15.1 and 15.3
  are written in parallel and you may not read their work folders: use these forms (the outline's) and list them; the
  chapter reader reconciles them.
- **A variational parameter:** *α* for a Gaussian exponent (e<sup>−*αr*<sup>2</sup></sup> or e<sup>−*αx*<sup>2</sup></sup>; propose).
  **Collisions:** *α* is the fine-structure constant in 17.3, the spin function in 18.3, the Coulomb integral in 19.2 and
  the expansion coefficient in Part I; all in other sections. In 18.1 *α* is the exponent only.
- ***c*<sub>1</sub>, *c*<sub>2</sub>**, the coefficients of a linear trial function (propose; numeric subscripts, so never confused
  with a concentration *c*<sub>B</sub> or the speed of light *c*, which this section does not use), and ***H*<sub>11</sub>,
  *H*<sub>12</sub>, *H*<sub>22</sub>** (italic *H* with numeric subscripts, propose; *H*<sub>*ij*</sub> = ∫*ψ*<sub>*i*</sub>\**Ĥψ*<sub>*j*</sub>d*τ*). The
  enthalpy *H* is Part I.
- **Perturbation orders** as superscripts in parentheses: *Ĥ*<sup>(0)</sup>, *Ĥ*<sup>(1)</sup>, *E*<sub>*n*</sub><sup>(0)</sup>, *E*<sub>*n*</sub><sup>(1)</sup>,
  *ψ*<sub>*n*</sub><sup>(0)</sup> (propose). No bookkeeping parameter *λ* (wavelength).
- **The sloped floor:** the potential rises linearly by **Δ*V*** from one wall to the other, *Ĥ*<sup>(1)</sup> = Δ*V* *x*/*L*
  (propose; *V* is the potential energy of Part III, and volume does not appear here). Not *V*<sub>0</sub>, which 15.2 may use
  for a barrier height.
- **The volume element** d*τ* as 16.3 writes it (or d*x* in one dimension).
- **Atomic quantities** *a*<sub>0</sub>, *E*<sub>h</sub> as 17.1 defines them; *e*<sup>2</sup>/(4π*ε*<sub>0</sub>*a*<sub>0</sub>) = *E*<sub>h</sub>.

**Collisions:**

- ***H*:** *H*<sub>*ij*</sub> matrix elements only; never the enthalpy (Part I).
- ***L*:** the box length here; 18.4's total orbital angular momentum quantum number and 16.x's angular momentum
  magnitude never meet it in this section.
- ***c*:** coefficients *c*<sub>1</sub>, *c*<sub>2</sub> only; no speed of light needed.
- ***S*:** no overlap integral here (orthonormal functions only); *S* is 19.2's and 18.4's total spin.
- ***k*<sub>f</sub>** force constant, never bare *k* (rate constant, angular wavenumber).
- **° only for standard states;** none here.

**Terms** (`\term` once each): approximation methods need no term; trial function, variation principle (or
variational principle, named once), variational parameter (optional), upper bound (optional), linear variation (or
linear combination as a trial function; optional), secular equations, perturbation theory, perturbation (the small extra
term), first-order correction (or first-order energy), second-order correction (named). Do not `\term` expectation value,
eigenfunction, orthogonal (Chapter 14).

## 5. Registry values (`SB/registry/data.json`)

**No data are needed:** the registry agent added nothing for this section (`work/ch17/registry_values.md`, "18.1"),
because the outline's examples are model systems. Read **in full** `work/ch17/registry_values.md` (it covers Chapters
17 and 18) and its numbers check `work/ch17/flags_registry.json` (complete: 0 errors, 3 should-fix, 9 suggestions; every
finding concerns every section; none touches the model systems; say so in your note).

What your script still reads from the registry: the constants `h`, `m_e`, `a_0`, `E_h`, `e`, `epsilon_0` (for any
energy in eV or for a box length in nm, if you translate a model result into a physical one). Everything else (10/π<sup>2</sup>,
the matrix element ∫sin(π*x*/*L*)(*x*/*L*)sin(2π*x*/*L*)d*x* × 2/*L* = −16/(9π<sup>2</sup>), the minimum of a trial energy) is computed in
the script and printed through `\val`.

Script checks (orchestrator, 2026-11-14, from the formulas; your script must reproduce them):

- **Box with a parabola**, *ψ*<sub>trial</sub> = *x*(*L* − *x*): *E*<sub>trial</sub>/*E*<sub>1</sub> = 10/π<sup>2</sup> = 1.0132, 1.3 percent above the
  exact ground state.
- **Hydrogen with a Gaussian**, *ψ*<sub>trial</sub> = e<sup>−*αr*<sup>2</sup></sup>: *E*(*α*) = (3*ħ*<sup>2</sup>*α*/2*m*<sub>e</sub>) −
  (*e*<sup>2</sup>/4π*ε*<sub>0</sub>)·2(2*α*/π)<sup>1/2</sup>, in atomic form *E*/*E*<sub>h</sub> = (3/2)*αa*<sub>0</sub><sup>2</sup> − 2(2*αa*<sub>0</sub><sup>2</sup>/π)<sup>1/2</sup>; the
  minimum at *α* = 8/(9π*a*<sub>0</sub><sup>2</sup>) = 0.2829/*a*<sub>0</sub><sup>2</sup> gives *E* = −4/(3π)*E*<sub>h</sub> = −0.4244 *E*<sub>h</sub>, against
  the exact −0.5 *E*<sub>h</sub> (fixed nucleus): 15.1 percent too high, and the Gaussian's density at the nucleus is only
  0.24 of the exact 1s density there (script). (Compare with −*E*<sub>h</sub>/2, the fixed-nucleus value, not with the
  measured 13.598 eV.)
- **Oscillator with a Gaussian**, *ψ*<sub>trial</sub> = e<sup>−*αx*<sup>2</sup></sup>: *E*(*α*) = *ħ*<sup>2</sup>*α*/2*m* + *k*<sub>f</sub>/(8*α*), minimum
  exactly *ħω*/2 (the family contains the true function). Good for a Practice item.
- **Sloped box, first order:** *E*<sub>*n*</sub><sup>(1)</sup> = Δ*V*/2 for every *n*, because every |*ψ*<sub>*n*</sub>|<sup>2</sup> is symmetric
  about *L*/2. **Second order (named, shown only numerically):** for the ground state with *n* = 2 as the only other
  state, −(0.1801 Δ*V*)<sup>2</sup>/(*E*<sub>2</sub> − *E*<sub>1</sub>) = −(0.1801 Δ*V*)<sup>2</sup>/(3*E*<sub>1</sub>); the two-function linear
  variation with *ψ*<sub>1</sub> and *ψ*<sub>2</sub> (secular equations, *H*<sub>11</sub> = *E*<sub>1</sub> + Δ*V*/2, *H*<sub>22</sub> = 4*E*<sub>1</sub> +
  Δ*V*/2, *H*<sub>12</sub> = −0.1801 Δ*V*) gives a lower root just below *E*<sub>1</sub> + Δ*V*/2, by about that amount for small
  Δ*V*, and never below the exact energy (check against a many-function result in the script, which may diagonalize
  numerically without the text saying how).
- **Oscillator with a cubic term:** the first-order shift of a term proportional to *x*<sup>3</sup> is zero for every level,
  because *x*<sup>3</sup>|*ψ*<sub>*v*</sub>|<sup>2</sup> is odd (15.3's even and odd functions, cite); anharmonicity therefore enters at
  second order or through a quartic term (one sentence; no numbers needed, and no vibrational quantum number symbol
  unless 15.3's form is known: write "every level").

**Missing.** Nothing needed. If you want a real anharmonic molecule, the Chapter 15 registry stores ground-state
vibrational constants of eight diatomics (`species.{H2,D2,HF,HCl,CO,N2,O2,I2}.diatomic_constants_X_huber_herzberg`;
`work/ch15/registry_values.md`, 15.3), but the anharmonic constant there is a spectroscopic fit that first-order theory
of a cubic term cannot produce; leave real molecules out of this section. A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s181-…}` from `compute/ch18/ch18_01.py`.
Values other sections print (15.1's box energies, 17.1's *E*<sub>h</sub>) are recomputed from the registry or the formulas in
your own script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters, never
mathtext.

## 6. Math to explain at first use

1. **Minimizing a function of one parameter**, at the Worked example: write the energy as a function *E*(*α*), set
   d*E*/d*α* = 0 and solve for *α*; check that it is a minimum (the energy rises on both sides, or d<sup>2</sup>*E*/d*α*<sup>2</sup> > 0,
   cite 1.4). Cite 1.2's and 1.4's Math notes on stationary points in a clause. One to three sentences.
2. **An upper bound**, at the variation principle: "*E*<sub>trial</sub> ≥ *E*<sub>0</sub>" says that every trial energy lies on one
   side of the unknown true value, so of two trial functions the one with the lower energy is closer in energy, and a
   minimum over a family is the best that family can do; it does not say how far above the truth the bound lies. One to
   three sentences.
3. **Expanding in a small parameter and keeping the first-order term**, at perturbation theory: when the Hamiltonian is
   *Ĥ*<sup>(0)</sup> plus a small extra term, the energy can be written as *E*<sup>(0)</sup> plus a correction proportional to the
   small term plus a smaller one proportional to its square, and so on; keeping the first correction is the linear
   approximation of 0.3 (`eq-ch00-est-linear`, cite), with the size of the extra term in place of Δ*x*. One to four
   sentences; no formal series in a bookkeeping parameter.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the text
(`spec/voice_textbook.md` §6.5). The integrals of the Worked example (a Gaussian's kinetic and potential energies) are
stated as results with one sentence on where they come from (integrals of e<sup>−2*αr*<sup>2</sup></sup> times powers of *r*,
evaluated once and tabulated); do not derive them, and do not add a Math note for them.

## 7. References to imitate for form, not content

`book/src/ch00_03.tex` (approximations stated with their conditions; the linear approximation; a misconception about
approximations), `book/src/ch01_04.tex` (a minimum and a maximum found from derivatives, with a figure),
`book/src/ch04_03.tex` (a Derivation box with assumptions first), `book/src/ch01_03.tex` (a series expansion in a Math
note), their practice and solution files, and `book/compute/ch01/ch01_04.py` (compute script with a numerical
minimization, if present; otherwise `book/compute/ch01/ch01_02.py`). The voice comes from `spec/voice_textbook.md` (§5
samples, §6 what sounds wrong), not from Chapters 1–12. Do not borrow the voice sample's cooking story or the Everest
egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch18_01.tex` | replace the placeholder; starts `\section{Variation and perturbation: two ways to approximate}\label{sec-ch18-approx}` (numbers as 18.1) |
| `SB/src/ch18_01_practice.tex` | `\practicegroup{sec-ch18-approx}`, then `\practiceitem{prc-ch18-app-…}{…}` and `\challengeitem{chl-ch18-app-…}{…}` |
| `SB/src/ch18_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch18/ch18_01.py` | every number; writes `SB/compute/out/ch18_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch18_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch18/18-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P18.n and C18.n); the record of the
macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is authoritative). In your
prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `app-`: `eq-ch18-app-…`, `fig-ch18-app-…`, `tab-ch18-app-…`,
`ex-ch18-app-…`, `der-ch18-app-…`, `prc-ch18-app-…`, `chl-ch18-app-…`. `\val` keys start with `s181-`. Cross-reference a
Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file `SB/src/ch18.tex`, the
placeholders of other sections, the opener, Chapters 0–17, the style files (`opchem-print.sty`, `book_html.tex`,
`opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`), the build scripts or `src/short_refs.tex`; if you need a new
command, ask in your note. The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In
practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no
code listings (the script may minimize numerically; the text shows the calculus). Name in your note where an interactive
would go (a candidate: a slider for the variational parameter that redraws the trial function against the exact one and
moves a point along *E*(*α*); static equivalent: Figure 1).

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. The short book builds
in under a minute (print) and about two minutes (HTML). Then the axe audit: copy `tools/axe/axe.min.js` into `SB/html/`,
open `http://localhost:8770/sandboxes/s181/html/index.html` in the browser pane (your own tab, `tabs_create`, and pass
its tabId to every call; other agents use the pane at the same time), and run `tools/axe/audit_all.js` with its `FILTER`
line set to `/^(Ch18\.S1|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary and
practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove `axe.min.js`
afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`, port 8770) serves ROOT;
if nothing answers, start it, and never stop a server you did not start. Two front-matter pages (index.html, Chx1.html)
are known to be wider than 320 px; that is not yours. Run
`python -I tools/column_gaps.py sandboxes/s181/book_print.pdf --pages a-b` from ROOT with your section's printed pages and
fix any column that ends more than 10 percent of the text height short because of your content. Run
`python -X utf8 -I tools/prose_stats.py sandboxes/s181/src/ch18_01.tex` and meet `spec/voice_textbook.md` §6 (at most one
short paragraph opener, about 3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write
and Edit tools. Wide displays: the variational quotient of integrals, *E*(*α*) with its two terms, the two secular
equations (an `align` pair), the quadratic in *E* and its roots, and the first-order integral; set them as `align` lines
and check the 320 px reflow. Any table (for example the approximate energies against the exact ones: system, trial
function or method, *E*/(model unit), exact, percent above) needs a marked header row, at most five or six columns and
quantity-calculus headings; check that its numeric cells right-align in HTML. Check that MathML reads *E*<sub>trial</sub>,
*E*<sub>*n*</sub><sup>(1)</sup>, *H*<sub>12</sub>, ≥ and the integrals sensibly. Wait for every build to finish before reporting. Render every
figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example. Likely, in this order:

- **Why approximate, as text (short).** The exactly solvable problems of Chapters 15–17 (box, oscillator, rotor, one-electron
  atom) share one feature: each separates into one-dimensional problems; a second electron adds a repulsion that depends
  on the distance between the electrons and does not separate (one sentence; 18.2 shows it for helium). So nearly every
  real problem needs an approximation, and two kinds serve almost everywhere.
- **An energy that can only be too high: the variation principle, as text with Math note 2 and a Derivation.** The
  energy of any acceptable trial function, *E*<sub>trial</sub> = ∫*ψ*\**Ĥψ*d*τ*/∫*ψ*\**ψ*d*τ* (`eq-ch18-app-trial`, an expectation
  value, 14.3), is at or above *E*<sub>0</sub> (`eq-ch18-app-bound`). The first number: the box with the parabola *x*(*L* − *x*),
  which has the right nodes at the walls and no parameter, gives 10/π<sup>2</sup> times *E*<sub>1</sub>, 1.3 percent too high (script;
  the two integrals shown, polynomials only).
- a **Derivation** (`der-ch18-app-bound`, "Why a trial energy cannot fall below the ground state"; may be skipped on a
  first reading). Assumptions first: the eigenfunctions of *Ĥ* are orthonormal and any acceptable function can be written
  as a sum of them (14.3, cite); the energies are ordered *E*<sub>0</sub> ≤ *E*<sub>1</sub> ≤ …. Expand *ψ*<sub>trial</sub> = Σ*c*<sub>*n*</sub>*ψ*<sub>*n*</sub>
  (here *c*<sub>*n*</sub> with a letter index; say that these are expansion coefficients, like the *c*<sub>1</sub>, *c*<sub>2</sub> later);
  orthonormality turns the quotient into Σ|*c*<sub>*n*</sub>|<sup>2</sup>*E*<sub>*n*</sub>/Σ|*c*<sub>*n*</sub>|<sup>2</sup>; replacing every *E*<sub>*n*</sub> by
  *E*<sub>0</sub> can only lower the numerator. Name the rule at each step (orthogonality, the eigenvalue equation, |*c*|<sup>2</sup> ≥
  0). Equality only if the trial function is the ground state. Units check: an energy.
- **The best member of a family: one parameter minimized, as text with Math note 1, the Worked example and Figure 1.**
  A trial function with an adjustable parameter gives an energy that depends on it; the lowest value is the best estimate
  that family allows.
- a **Worked example** (`ex-ch18-app-gauss`): "How good is a Gaussian guess for the hydrogen atom?" Trial function
  e<sup>−*αr*<sup>2</sup></sup> (the shape that 15.3's oscillator has, cite, and the shape quantum chemistry programs build their
  functions from: say only "a shape that is easy to integrate"); the kinetic and potential energies stated as functions
  of *α* (§7: results with one sentence of origin); minimize (Math note 1); *α*, *E*<sub>trial</sub> in *E*<sub>h</sub> and eV, and
  the percent above the exact −*E*<sub>h</sub>/2 of a fixed nucleus (17.1, cite; script values in §5). What the student
  would ask: why is it so far off when the box parabola was within 1.3 percent? (The Gaussian is flat at the nucleus, where
  the true function has a cusp, and its tail falls too fast: Figure 1 or a sentence.) Your turn: the trial function
  e<sup>−*r*/*a*</sup> with *a* as the parameter (answer in brackets: the minimum lands exactly on *a* = *a*<sub>0</sub> and *E* =
  −*E*<sub>h</sub>/2, because the family contains the true ground state). **Alternative if the part editor prefers a system
  the outline names:** the oscillator with the trial function 1/(1 + *αx*<sup>2</sup>), whose minimum is 0.707 *ħω*, 41 percent
  above *ħω*/2 (check in the script before using it); say in your note which you chose and why. Do not use the
  oscillator Gaussian as the Worked example (it is exact: a Practice item).
- **Mixing two functions: linear trial functions and the secular equations, as text.** A trial function *c*<sub>1</sub>*ψ*<sub>1</sub> +
  *c*<sub>2</sub>*ψ*<sub>2</sub> with fixed, orthonormal *ψ*<sub>1</sub>, *ψ*<sub>2</sub> and adjustable *c*<sub>1</sub>, *c*<sub>2</sub>; minimizing the energy with
  respect to both coefficients gives two linear equations (`eq-ch18-app-secular`), the secular equations (term), which
  have a solution other than *c*<sub>1</sub> = *c*<sub>2</sub> = 0 only for the two energies that solve a quadratic
  (`eq-ch18-app-quadratic`, obtained by eliminating *c*<sub>2</sub>/*c*<sub>1</sub>; no determinant, §2). The lower root is an upper
  bound to the ground state, the higher one to the first excited state (state the second without proof, hedged as "it can
  be shown"). Example: the box with a sloped floor and *ψ*<sub>1</sub>, *ψ*<sub>2</sub> of 15.1 as the two functions (*H*<sub>11</sub>,
  *H*<sub>22</sub>, *H*<sub>12</sub> from §5; numbers for a chosen Δ*V* in units of *E*<sub>1</sub>, said to be chosen). Keep this to the
  minimum the step needs; the general method returns in Chapter 19 (no pointer).
- **A small change, averaged: first-order perturbation theory, as text with Math note 3.** When *Ĥ* = *Ĥ*<sup>(0)</sup> +
  *Ĥ*<sup>(1)</sup> with a small *Ĥ*<sup>(1)</sup> and known solutions of *Ĥ*<sup>(0)</sup>, the first correction to each level is the average of
  the extra term over that level's unperturbed function (`eq-ch18-app-first`), stated with a one-sentence reason (the
  energy of the unchanged function in the changed Hamiltonian, a trial energy in the sense above). The sloped box:
  *E*<sub>*n*</sub><sup>(1)</sup> = Δ*V*/2 for every *n*; meaning: in first order every level rises by the same amount, so the
  energy of a transition between two levels does not change; the change appears only in second order (named, not
  developed: it comes from the mixing of other levels and lowers the ground state, as the linear variation above showed
  numerically). The oscillator with a cubic term: zero in first order for every level (15.3's odd integrals). Limiting case:
  as Δ*V* → 0 the first order becomes exact in the limit, the second-order term shrinks as Δ*V*<sup>2</sup> (script ratio for two
  values of Δ*V*).
- a **Common misconception** worded as the wrong idea, with the opener assigned to this section ("It is tempting to think
  that …"; 18.2 uses "Some students …", 18.3 "A common reading of … is …", 18.4 a fourth form; 0.3 already used "A common
  reading of an approximation is that it is an error", so do not repeat that idea): "It is tempting to think that a trial
  function whose energy lies within a few percent of the true energy must be close to the true wavefunction everywhere."
  Reply with the Gaussian: its energy is 15 percent high, but its density at the nucleus is only about a quarter of the
  true value (script); the energy is far less sensitive to errors in the function than other properties are (hedged: the
  error in the energy is second order in the error of the function; state, do not prove). So a good energy does not
  guarantee a good density, dipole moment or size. "Not X but rather Y" if it reads naturally.
- **Which method when, as text (one paragraph, not a summary).** Variation: the ground state (and, with linear functions,
  low excited states), a guaranteed bound, any size of interaction, but no error bar; perturbation: any level, small extra
  terms only, no bound, and it says which level shifts how much; helium in 18.2 tests both (your one forward pointer).
  Write it as a claim with a reason, not as a list, and end on it without restating the section.

Box count: Derivation, Worked example, Common misconception, plus three Math notes; no two of a type adjacent. No In
practice and no A look back (no sourced history: names such as Rayleigh, Ritz, Schrödinger are used only as the names of
methods, and only if you name the method after them at all; "variation principle" and "perturbation theory" suffice).

Figures (one or two):

1. **The best Gaussian still lies above the true energy** (`fig-ch18-app-energy`): *E*(*α*)/*E*<sub>h</sub> for the hydrogen
   Gaussian against *αa*<sub>0</sub><sup>2</sup> (0 to about 1.5), with its minimum marked and labeled, and the exact −0.5 as a
   horizontal line labeled "exact ground state". Message: no value of the parameter reaches the exact energy, and the best
   one misses by 15 percent. (If you use the oscillator alternative, the same plot in units of *ħω*.) Brand colors with
   distinct dash patterns; labels on the plot; "computed from the trial function".
2. Optional, if the text needs it: **A Gaussian is flat where the true function is sharp** (`fig-ch18-app-shapes`): the
   radial distribution of the best Gaussian against the exact 1s distribution (17.2's quantity, cite) against *r*/*a*<sub>0</sub>.
   Message: the guess misplaces the electron near the nucleus and far out. Use it only if the misconception or the Worked
   example needs a picture; otherwise prefer a sentence. Alternatively, a level diagram of the sloped box (all levels
   rising by Δ*V*/2): prefer the sentence.

Each figure with caption (finding first; "computed from the trial function"), alt text and long description through
`\val`, and CSV of the plotted data.

Practice items 4–8, practicing the section's math inside chemical questions (a "(Math skill)" label only where it really
helps), for example: the oscillator with a Gaussian trial function, minimized, and the observation that the minimum is
exact (Math skill: minimizing *a*α + *b*/α); the box with the trial function *x*(*L* − *x*) for an electron in a stated
box length (said to be chosen) in eV against the exact *E*<sub>1</sub>; a sloped-box shift for an electron in a conjugated
chain of stated length with a stated voltage across it (chosen; Δ*V* = *e* times the voltage), and whether the first-order
shift changes the color (no); which of two trial energies for the same system is better, and what the comparison does not
tell you (Math skill: an upper bound); the first-order shift of the box levels for a small step of height Δ*V* in the floor
over the right half of the box (Δ*V* times the probability of finding the particle in that half, which is 1/2 for every
level by the symmetry of |*ψ*<sub>*n*</sub>|<sup>2</sup>; check in the script); the secular quadratic solved for a stated *H*<sub>11</sub>, *H*<sub>22</sub>, *H*<sub>12</sub> (Math skill: the
quadratic formula). Challenges 1–3, for example: show that the cubic term of an oscillator has zero first-order shift for
every level and say why a quartic term does not (Math skill: even and odd integrands); the box with the trial function
*x*(*L* − *x*) + *c x*<sup>2</sup>(*L* − *x*)<sup>2</sup>, minimized over *c* in the script, and how close it gets (state the result and the
method; the integrals of polynomials only); for the sloped box, compare first order, first plus second order (two-level
estimate) and the two-function secular result for Δ*V* = *E*<sub>1</sub> and Δ*V* = 4*E*<sub>1</sub> (chosen), and say where first
order stops being useful. Each with a full worked solution whose numbers come from the compute script. Vary contexts
(dyes in an electric field, a molecule's vibration, an atom) as far as model systems allow. Avoid helium and any two-electron
atom (18.2), determinants (18.3), overlap integrals and LCAO (19.2), and time-dependent perturbation theory (left out of
version 1, Decision 8).

**Orchestrator notes (2026-11-14).** Common misconception boxes open with "Some students …", never "Many students …", or
another opener ("It is tempting to think that …", "A common reading of … is …"), varied within the chapter
(`spec/style_guide.md` §9); the four Chapter 18 boxes are assigned different openers. Keep the main clause of a sentence
together: long insertions between subject and verb or verb and object go after the main clause (`spec/style_guide.md` §3,
2026-11-14), without overcorrecting into monotonous short sentences. Forward pointers: at most one per section, delivered by
its target.

## 11. Storyline (proposal; the writer may improve it)

- **Question:** When the Schrödinger equation cannot be solved exactly, which is nearly always, how do we still get
  reliable energies?
- **Answer:** Two methods. The variation principle: any trial function gives an energy at or above the true ground-state
  energy, so minimizing over a parameter, or over the coefficients of a combination (which leads to the secular equations),
  gives the best estimate a family allows. Perturbation theory: when the problem differs from a solved one by a small term,
  each level shifts in first order by the average of that term.
- **Steps** (one per subsection):
  1. An energy that can only be too high: why approximations, the variation principle, its proof, the box parabola.
  2. The best member of a family: one parameter minimized (Worked example, Figure 1, misconception).
  3. Mixing two functions: linear trial functions and the secular equations.
  4. A small change, averaged: first-order perturbation, the sloped box, the oscillator's cubic term, second order named,
     and which method when.
- **Entry (the result itself):** state the variation principle in the first paragraph, with its first number: a parabola,
  the crudest guess that vanishes at both walls, gets the energy of a particle in a box within 1.3 percent (script), and no
  guess at all can come out too low. By the end of the first page the reader should know that the section offers two
  methods and why both are needed. The other Chapter 18 entries are a striking number (18.2: ignoring the repulsion
  overestimates helium's binding by 38 percent), a puzzle (18.3: why lithium's third electron is held so weakly) and a
  laboratory observation (18.4: one configuration of carbon, five levels); do not open with any of them.

## 12. What the book already has (from `work/book_map.md`, Chapters 0–12)

Cite; do not re-teach; do not reuse an example.

- **Approximations as results** (`sec-ch00-estimates`): the linear approximation (`eq-ch00-est-linear`), e<sup>*x*</sup> ≈ 1 + *x*
  (`eq-ch00-est-exp`), the Taylor series (`eq-ch00-est-taylor`, Figure 0.4 `fig-ch00-est-pressure`), the misconception that
  an approximation is an error (taken), and Example 0.3 (the oil film on a pond, taken). Your Math note 3 cites
  `eq-ch00-est-linear`.
- **Series expansions** (`sec-ch01-real`, the virial expansion and its Math note): cite if helpful.
- **Stationary points** (`sec-ch01-speeds` and `sec-ch01-vdw` Math notes; Derivation 1.3 `der-ch01-vdw-critical` uses first
  and second derivatives at the critical point): cite for Math note 1.
- **Integrals of powers** (`sec-ch04-thirdlaw`'s Math note on the power rule ∫*x*<sup>*k*</sup>d*x* = *x*<sup>*k*+1</sup>/(*k* + 1)): cite for
  the parabola's integrals.
- **Derivatives and the chain rule** (`sec-ch00-calculus`, `eq-ch00-clc-chain`).
- **Molecules and data sets already used:** none relevant; this section uses model systems only. Chapter 15 (parallel)
  owns the cyanine dyes as boxes (do not compute a dye's color here), and 18.2 owns helium.
- Nothing in Chapters 0–12 teaches quantum ideas beyond the plain words of `spec/style_guide.md` §1.
