# Section packet: 14.3 Operators and what a measurement returns

Chapter 14 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s143/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1–13.4,
14.1, 14.2 and 14.4 are written at the same time in their own sandboxes; in SB they are heading-only
placeholders, and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section turns a wavefunction into numbers a laboratory can measure:
which values a measurement can return, how likely each is, and what their average is.

## 1. Assignment

- **Section:** 14.3 *Operators and what a measurement returns*, Chapter 14 *Wavefunctions, operators and
  measurement*, the third of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target). A fair split: 250 words on the entry and the
  lead; 450 on operators as instructions (Math note 1); 450 on the eigenvalue equation (Math note 2); 550 on the
  momentum and energy operators; 500 on Hermitian operators, with the Derivation; 350 on orthogonal
  eigenfunctions (Math note 3, Figure 1); 550 on superpositions and the probabilities of outcomes; 400 on the
  Worked example (Figure 2); 350 on expectation values; 250 on the misconception; 200 on what a measurement
  leaves behind.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 14.3 | Operators and what a measurement returns | 5 | Operators and eigenvalue equations; the momentum and energy operators; Hermitian operators and why observables are real; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of the possible outcomes; a measurement leaves the system in an eigenstate | An operator as an instruction; the eigenvalue equation; orthogonal functions (the integral of a product vanishes) |

  **Decision 3** (settled "yes", 2026-11-13): operators are taught inside this section, beyond a Math note,
  because they need more than four sentences and are not in Chapter 0. The three Math notes cover the three
  elementary steps; the rest is the section's own text.

  The title passed the title check (closest: Atkins 7C "Operators and observables"). Avoid subsection headings
  that copy commercial texts: "Operators and observables", "Operators", "Eigenvalue equations" (Atkins 7C.1(a)),
  "The construction of operators", "Hermitian operators" alone (a standard name, acceptable, but a heading that
  states the physics is better), "Superpositions and expectation values" (Atkins 7C.2). Suggestions: "An operator
  is an instruction", "Functions that come back unchanged", "Momentum and energy as operators", "Why every
  measured value is real", "Functions that do not overlap", "The odds of each outcome", "The average of many
  measurements", "What a measurement leaves behind".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch14_opener.tex` is the
  orchestrator's, do not edit it): "quantum mechanics predicts the lines of atomic spectra to as many digits as
  they can be measured, yet it tells only how probable each outcome of a single measurement is; its rules fit
  on one page, and this chapter states them, shows how to use them and says what they mean." **You deliver
  "shows how to use them"**: from a wavefunction to the possible outcomes, their probabilities and their mean.

## 2. Neighbors

**Who owns what in Chapter 14.** All four sections are written at the same time, and so is Chapter 13. In SB,
Sections 14.1, 14.2, 14.4 and 13.1–13.4 are placeholders holding only their heading and label, so refer to them
only by label (`sec-ch14-schrodinger`, `sec-ch14-born`, `sec-ch14-uncertainty`; `sec-ch13-waves`,
`sec-ch13-photons`, `sec-ch13-discrete`, `sec-ch13-matterwaves`), never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Derivatives, the product and chain rules; the integral as an area | 0.2 |
| **An average as a weighted integral, ⟨*v*⟩ = ∫*v f*(*v*) d*v* ("the mean score on an exam weights each score by the fraction of students who earned it"); ⟨*v*²⟩ and *v*<sub>rms</sub>** | 1.2 |
| The Gaussian; "the mean of *x*² over the bell is *w*²"; ⟨*x*²⟩ for a random walk | 12.2 |
| Superposition (term), standing waves as two opposite traveling waves | 13.1 |
| Energy levels; *hν* = Δ*E*; the sodium D lines | 13.3 |
| *p* = *ħk*; the single-electron pattern; complementarity | 13.4 |
| The Schrödinger equation, **the Hamiltonian *Ĥ* named** (term), the wavefunction (term), complex numbers, the free particle e<sup>±i*kx*</sup> with *E* = *ħ*²*k*²/2*m*, stationary states | 14.1 |
| The Born interpretation, probability densities, normalization, acceptable wavefunctions and plane waves as idealizations, the Copenhagen interpretation ("a measurement gives one outcome"), the shared Gaussian normalized | 14.2 |
| **Operators (term) as instructions; linear operators; the eigenvalue equation, eigenfunction, eigenvalue, eigenstate (terms); observables and their operators: position *x̂*, momentum *p̂* = −i*ħ* d/d*x*, energy *Ĥ* (cited from 14.1); e<sup>i*kx*</sup> as an eigenfunction of *p̂* with eigenvalue *ħk*, sin *kx* as an eigenfunction of *Ĥ* but not of *p̂*; Hermitian operators (term) and why their eigenvalues are real (Derivation); orthogonal eigenfunctions (term "orthogonal"); a superposition of eigenfunctions and the probabilities |*c*<sub>*n*</sub>|² of the outcomes; the expectation value (term) ⟨*A*⟩ = ∫*ψ*\**Âψ* d*x* = Σ|*c*<sub>*n*</sub>|²*a*<sub>*n*</sub>; the expectation value is not a likely single result (Common misconception); a measurement leaves the system in the eigenstate of the value found; a superposition of two momentum states (Worked example)** | **14.3** |
| Commutators (operators whose order matters), the uncertainty principle, the postulates in one table, Dirac notation (with the vector picture and the dot product behind ⟨*φ*\|*ψ*⟩) | 14.4 |

So in this section: cite 14.1 for *Ĥ* and the Schrödinger equation (one clause; **the time-independent equation
is your first example of an eigenvalue equation**: say so), 14.2 for |*ψ*|² and normalization, 13.4 for *p* =
*ħk*, 1.2 for averages as weighted integrals, 12.2 for the Gaussian's mean of *x*². **History**: the title of
Schrödinger's 1926 papers, "Quantisierung als Eigenwertproblem", quantization as an eigenvalue problem, is yours
to introduce the eigenvalue equation (14.1 names the year and the prize only). **Do not discuss operators whose
order matters** (commutators, 14.4) or the uncertainty principle beyond, at most, one clause without a pointer;
when you show that *x̂p̂* and *p̂x̂* act differently, stop at the observation. **Do not draw the vector or dot-product
picture of orthogonality** (14.4's Math note): keep orthogonality as "the integral of a product vanishes" with a
figure. You need no forward pointer.

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.2 | What the wavefunction tells us | 5 | The Born interpretation: \|*ψ*\|<sup>2</sup> as a probability density; normalization; conditions on acceptable wavefunctions; the Copenhagen interpretation in brief (probabilities are fundamental, a measurement gives one outcome, complementarity) and the Bohr–Einstein debate; other interpretations exist and predict the same measurements (one sentence); the 1927 Solvay conference, where the debate took place, in words (its photograph is not free to use until 2033; decision 2) | Probability density and the probability of finding a particle in a region (an integral); normalizing a wavefunction |

After:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.4 | Uncertainty, the postulates and Dirac notation | 4 | Commutators; the Heisenberg uncertainty principle, with numbers for an electron in an atom and a baseball; the postulates collected in one table; a short, accessible nod to Dirac notation and Hilbert space: a wavefunction as a vector in a space of functions, ⟨*φ*\|*ψ*⟩ as shorthand for the overlap integral, ⟨*ψ*\|*Â*\|*ψ*⟩ for an expectation value (the book keeps writing integrals) | Expanding a commutator; vectors and the dot product as the picture behind ⟨*φ*\|*ψ*⟩ |

14.1 will establish (cite by section label only): the time-independent Schrödinger equation with *Ĥ* written out as
−(*ħ*²/2*m*) d²/d*x*² + *V*(*x*); complex numbers (*z*\*, |*z*|, Euler's formula); the free particle e<sup>±i*kx*</sup>, *E* =
*ħ*²*k*²/2*m*; stationary states. 14.2: *P* = ∫|*ψ*|² d*x*, normalization ∫|*ψ*|² d*x* = 1, the normalization constant
*N*, the shared Gaussian, plane waves as idealizations of long wave packets. 14.4 collects your measurement rules in
its table and writes your expectation value as ⟨*ψ*|*Â*|*ψ*⟩.

**Chapter 14's shared conventions** (all four packets carry them):

- **One dimension** (*x*) throughout the chapter; three dimensions in a sentence at most.
- ***Ψ*(*x*, *t*)** for a time-dependent wavefunction and ***ψ*(*x*)** for a time-independent one (notation §5).
  Imaginary unit upright i, Euler's number upright e, complex conjugate *ψ*\*, |*ψ*|² = *ψ*\**ψ*; operators with a hat.
- **Integrals over all space** written ∫ from −∞ to ∞ … d*x*; the book keeps writing integrals (Dirac notation
  only as 14.4's short nod).
- **The shared Gaussian wavefunction** (14.2 normalizes it; you and 14.4 use it): *ψ*(*x*) = (2π*σ*²)<sup>−1/4</sup>
  exp(−*x*²/4*σ*²), so |*ψ*|² = (2π*σ*²)<sup>−1/2</sup> exp(−*x*²/2*σ*²), the bell of 12.2's Math note with *w* = *σ*. Its
  ⟨*x*⟩ = 0 by symmetry and ⟨*x*²⟩ = *σ*² (12.2: "the mean of *x*² over the bell is *w*²"); its ⟨*p*⟩ = 0 because it is
  real (a neat result for a Practice item: any real normalizable *ψ* has ⟨*p*⟩ = 0). Use exactly this form.
- **Energies** in eV and J, lengths in nm and pm, *k* in nm⁻¹, momenta in kg m s⁻¹ (or in units of *ħk*, said so).
- **Misconception openers vary across the chapter:** 14.1 "Some students expect …", 14.2 "It is tempting to read
  …", 14.3 "A common reading of … is …", 14.4 "One might suppose that …". Never "Many students".
- **One A look back in the chapter**, in 14.2. None here.
- **Forward pointers:** none needed here.

**Chapter 14's shared examples, so that no calculation is done twice.** Yours: a superposition of e<sup>i*kx*</sup> and
e<sup>−i*kx*</sup> with unequal weights (Worked example: outcomes, probabilities, ⟨*p*⟩, the sharp energy), the
orthogonality of sin *x* and sin 2*x* (Figure 1), the Gaussian's ⟨*x*⟩ and ⟨*x*²⟩ (a Practice item), a superposition
of two energy eigenstates of an atom (a Practice item, with a level spacing computed in your script). 14.1's: a
free electron of a chosen energy (do not reuse its energy for your Worked example), complex-number arithmetic. 14.2's:
the Gaussian's normalization and probabilities. 14.4's: an electron confined to the size of an atom, the baseball's
uncertainty, the Gaussian's Δ*x*Δ*p*.

## 3. Prerequisites the reader brings

General chemistry: nothing on operators; "observable" may be new as a noun. Mathematics: functions, derivatives,
integrals; **operators are new to nearly every student** (decision 3): the instruction picture must carry them.
From the book: 0.2 (derivatives, the product rule), 1.2 (averages as weighted integrals; ⟨*v*²⟩), 12.2 (⟨*x*²⟩ and
the Gaussian), and in parallel 13.4 (*p* = *ħk*), 14.1 (*Ĥ*, complex numbers, e<sup>±i*kx*</sup>), 14.2 (|*ψ*|²,
normalization).

## 4. Notation (`spec/notation.md`)

**Listed:** ***Ĥ***, ***E*** (§5); operators with a hat, *ψ*\* (§1); ***Ψ***, ***ψ*** (§5); ***p*** (§5); ***h***, ***ħ***,
***m*<sub>e</sub>** (§2); ⟨ ⟩ for an average as 1.2 (⟨*v*²⟩) and 12.2 (⟨*x*²⟩) write it.

**Not in notation.md; use these forms and list them in your note** (Chapter 14's writers use the same forms; the
chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***Â*, a general operator**, with eigenvalues ***a*<sub>*n*</sub>** and eigenfunctions ***ψ*<sub>*n*</sub>**, *Âψ*<sub>*n*</sub> =
  *a*<sub>*n*</sub>*ψ*<sub>*n*</sub> (propose; the Helmholtz energy *A* and absorbance *A* are other parts; plain *a* is the van der
  Waals constant of Part I). A second operator, if needed, ***B̂***.
- ***x̂*** position operator (multiply by *x*), ***p̂*** momentum operator (in one dimension; *p̂*<sub>*x*</sub> if you
  mention three dimensions), = −i*ħ* d/d*x* (propose).
- ***c*<sub>*n*</sub>, the coefficients** of a superposition *ψ* = Σ *c*<sub>*n*</sub>*ψ*<sub>*n*</sub> (propose; *c* is the speed of
  light and *c*<sub>B</sub> a concentration: **write no speed of light in this section**; if a level spacing comes from
  a wavenumber, convert it to eV in the script and print only the energy).
- ***δ*<sub>*mn*</sub>, the Kronecker delta** (1 if *m* = *n*, 0 otherwise), if you write orthonormality compactly
  (propose; otherwise state the two cases in words).
- **⟨*A*⟩, the expectation value of the observable *A*** (and ⟨*x*⟩, ⟨*p*⟩, ⟨*E*⟩); angle brackets as for averages in
  1.2 and 12.2: say once that it is the same idea, now computed from *ψ*.
- ***P*<sub>*n*</sub> = |*c*<sub>*n*</sub>|², the probability of the outcome *a*<sub>*n*</sub>** (14.2 proposes *P* for a probability).
- ***k***, ***ω*** as 13.1 writes them; ***m***, ***V*(*x*)** as 14.1 writes them.
- **Summation** Σ over *n* (3.1 explained Σ in a Math note for stoichiometric sums; cite in a clause if it helps).

**Collisions:**

- ***c*<sub>*n*</sub> against *c*** speed of light: above.
- ***a*<sub>*n*</sub>** against *a*<sub>0</sub> (the Bohr radius): do not use *a*<sub>0</sub> here.
- **i** against an index: write indices as *m* and *n*, never *i* or *j* next to the imaginary unit.
- ***n*** here counts eigenfunctions (an index); say so once (the principal quantum number is Chapter 17's).
- ***A*** against Helmholtz energy and absorbance: other parts; the hat makes it an operator.

**Terms** (`\term` once each): operator, linear operator (if used), eigenvalue equation, eigenfunction, eigenvalue,
eigenstate, observable, position operator, momentum operator, Hermitian (operator), orthogonal (and orthonormal if
used), expectation value. "Collapse" may appear as a borrowed label in quotation marks, once, if you use it; the
outline's wording "a measurement leaves the system in an eigenstate" is the book's. Do not `\term` Hamiltonian,
wavefunction, stationary state (14.1), superposition (13.1), probability density, normalized (14.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters; for 14.3 it says "No data needed (no numbers in the
scope); worked examples use constants.h and constants.m_e") and its numbers check `work/ch13/flags_registry.json`
(12 findings; every finding concerns every section; N1 applies if you use a sodium level spacing: take it from the
ASD levels, not from an air wavelength; say so in your note).

Your keys:

- **Constants:** `constants.h` (*ħ* = *h*/2π in the script), `constants.m_e`, `constants.e` (eV to J).
- **History:** `history.schroedinger-equation-1926` (the papers "Quantisierung als Eigenwertproblem", 1926). Use the
  title and its translation once, to introduce the eigenvalue equation.
- **For a Practice item on two energy levels** (optional): `species.Na.energy_levels_asd` (the 3s ground level and
  the 3p ²P<sub>3/2</sub> level at 16973.36619 cm⁻¹; the spacing in eV from the script). 13.3 uses the D-line photon energies
  from the same levels; your use (the probabilities of finding an atom in one level or the other, and the expectation
  value of its energy) is different, but cite 13.3 for the levels in a clause.

**Missing.** Nothing else is needed: the Worked example's electron energy and weights are chosen (say so). A value
you need that is not there is proposed in your note with its source and added to SB's registry with full source,
never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s143-…}` from
`compute/ch14/ch14_03.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **An operator as an instruction**, at its first appearance: an operator is a rule that turns one function into
   another, written with a hat in front of the function it acts on; d/d*x* says "take the slope", *x̂* says
   "multiply by *x*", and *Ĥ* of 14.1 says "take −*ħ*²/2*m* times the second derivative and add *V* times the
   function"; the order of writing matters, since the operator acts on everything to its right. One to four
   sentences, with one example on a chosen function (d/d*x* applied to *x*² gives 2*x*, and *x̂* applied to *x*² gives
   *x*³).
2. **The eigenvalue equation**, at *Âψ* = *aψ*: a function is an eigenfunction of an operator when the operator returns
   it unchanged except for a constant factor, the eigenvalue (eigen is German for "own"); e<sup>2*x*</sup> is an
   eigenfunction of d/d*x* with eigenvalue 2, while *x*² is not, since its slope 2*x* is not a constant times *x*².
   One to four sentences. (The Schrödinger equation is then the eigenvalue equation of *Ĥ*: say so in the text, not
   in the note.)
3. **Orthogonal functions**, at the Hermitian result: two functions are orthogonal when the integral of the product
   of one with the conjugate of the other vanishes over the whole range; for example, over one full turn, sin *x*
   and sin 2*x* have a product whose positive and negative areas cancel (Figure 1). One to three sentences; no
   vector analogy (14.4's).

Operators beyond these three steps (linearity, the momentum operator, Hermitian operators, expansion in eigenfunctions)
are taught in the text (decision 3). Each Math note is one to four sentences; a step explained in a Math note is not
explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (averages as weighted integrals, the Math note you cite; a quantity computed from a
distribution), `book/src/ch12_02.tex` (⟨*x*²⟩; a recent section in the current house style),
`book/src/ch00_02.tex` (how a mathematical idea is taught with a physical case), `book/src/ch04_03.tex` (a short
Derivation box), their practice and solution files, and `book/compute/ch12/ch12_02.py` (compute script). The
voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds wrong). Do not borrow the voice sample's
cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch14_03.tex` | replace the placeholder; starts `\section{Operators and what a measurement returns}\label{sec-ch14-operators}` (numbers as 14.3) |
| `SB/src/ch14_03_practice.tex` | `\practicegroup{sec-ch14-operators}`, then `\practiceitem{prc-ch14-ope-…}{…}` and `\challengeitem{chl-ch14-ope-…}{…}` |
| `SB/src/ch14_03_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch14/ch14_03.py` | every number; writes `SB/compute/out/ch14_03.tex`, figures, CSV |
| `SB/figures/` | figures named `ch14_03_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch14/14-03/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P14.n and C14.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `ope-`: `eq-ch14-ope-…`, `fig-ch14-ope-…`, `tab-ch14-ope-…`,
`ex-ch14-ope-…`, `der-ch14-ope-…`, `prc-ch14-ope-…`, `chl-ch14-ope-…`. `\val` keys start with `s143-`. Suggested
equation labels (14.4 and Chapters 15–20 will cite them): `eq-ch14-ope-eigen` (*Âψ*<sub>*n*</sub> = *a*<sub>*n*</sub>*ψ*<sub>*n*</sub>),
`eq-ch14-ope-p` (*p̂* = −i*ħ* d/d*x*), `eq-ch14-ope-herm` (the Hermitian condition), `eq-ch14-ope-orth` (∫*ψ*<sub>*m*</sub>\**ψ*<sub>*n*</sub>
d*x* = 0 for *m* ≠ *n*), `eq-ch14-ope-super` (*ψ* = Σ*c*<sub>*n*</sub>*ψ*<sub>*n*</sub>), `eq-ch14-ope-prob` (*P*<sub>*n*</sub> = |*c*<sub>*n*</sub>|²),
`eq-ch14-ope-expect` (⟨*A*⟩ = ∫*ψ*\**Âψ* d*x*); the Derivation `der-ch14-ope-real`; the Worked example `ex-ch14-ope-two`.
Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter
file `SB/src/ch14.tex`, the placeholders of other sections, the opener, Chapters 0–12, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`, `quick`,
`misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No interactive
elements: no `tryit`, no `\tryit`, no code listings; name in your note where an interactive would help (sliders for
the two weights of a superposition, with the outcome probabilities and the expectation value updating) and which
figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s143/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch14\.S3|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s143/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s143/src/ch14_03.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the Hermitian condition (two
integrals), the Derivation's lines, the expectation value written both as an integral and as a sum; set them as
`align` lines and check the 320 px reflow. **Check MathML carefully**: the hats (`\hat{A}`, `\hat{p}`, `\hat{x}`),
*ψ*<sub>*m*</sub>\*, ⟨*A*⟩ (`\langle A\rangle`), Σ with its index, *δ*<sub>*mn*</sub>, −i*ħ* d/d*x*. Any table (for example
operator, its instruction, an eigenfunction, its eigenvalue) needs a marked header row, at most five or six columns;
check that its numeric cells right-align in HTML. Wait for every build to finish before reporting. Render every
figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces quantitative relations: probabilities |*c*<sub>*n*</sub>|² and expectation values). Likely, in this order:

- **An operator is an instruction, as text with Math note 1.** The entry (§11). Every observable (position,
  momentum, energy) has an operator; the operator acting on *ψ* is how the theory "asks" about that observable.
  Linearity in one or two sentences (*Â*(*f* + *g*) = *Âf* + *Âg*, *Â*(*cf*) = *cÂf*), because superposition needs it.
- **Functions that come back unchanged: the eigenvalue equation, as text with Math note 2.** *Âψ*<sub>*n*</sub> =
  *a*<sub>*n*</sub>*ψ*<sub>*n*</sub> (`eq-ch14-ope-eigen`); the Schrödinger equation of 14.1 is the eigenvalue equation of *Ĥ*, its
  eigenvalues the allowed energies; Schrödinger's title (registry) in one clause. Eigenstate (term): a state
  described by an eigenfunction.
- **Momentum and energy as operators, as text.** *p̂* = −i*ħ* d/d*x* (`eq-ch14-ope-p`), motivated: on e<sup>i*kx*</sup> it
  returns *ħk* e<sup>i*kx*</sup>, de Broglie's momentum (13.4, cite), on e<sup>−i*kx*</sup> −*ħk*; so the traveling waves of
  14.1 are eigenfunctions of momentum, with sharp values. On sin *kx* it returns −i*ħk* cos *kx*, not a constant
  times sin *kx*: a standing wave has no sharp momentum, though it is an eigenfunction of the free *Ĥ* = *p̂*²/2*m*
  with a sharp energy (both from 14.1's *E* = *ħ*²*k*²/2*m*). *x̂* multiplies by *x*. Notice in one sentence that *x̂*
  and *p̂* applied in the two orders give different results (show on a chosen function only if it reads well), and
  leave the consequences unstated (14.4).
- **Why every measured value is real: Hermitian operators, as text with a Derivation.** A measured value is a real
  number, so the operator of an observable must have real eigenvalues; Hermitian operators (`eq-ch14-ope-herm`)
  guarantee it. The **Derivation** (`der-ch14-ope-real`, "Real eigenvalues and orthogonal eigenfunctions"; may be
  skipped on a first reading): assumptions first (*Â* Hermitian, *ψ*<sub>*m*</sub> and *ψ*<sub>*n*</sub> eigenfunctions,
  normalizable); write the Hermitian condition for the pair; for *m* = *n*, *a*<sub>*n*</sub> = *a*<sub>*n*</sub>\* (real); for
  *a*<sub>*m*</sub> ≠ *a*<sub>*n*</sub>, the integral of the product vanishes (orthogonal). State without proof that *x̂*, *p̂* and
  *Ĥ* are Hermitian (the proof for *p̂* needs integration by parts; leave it to a Challenge, which explains that
  step from the product rule of 0.2).
- **Functions that do not overlap: orthogonal eigenfunctions, as text with Math note 3 and Figure 1.** The result of
  the Derivation read as a property of the set (`eq-ch14-ope-orth`): eigenfunctions of one observable with different
  values do not overlap; normalized as well, they are orthonormal (term if used).
- **The odds of each outcome: superpositions, as text.** Any acceptable *ψ* can be written as a superposition of the
  eigenfunctions of an observable (`eq-ch14-ope-super`; stated for the observables of this book; superposition cited
  from 13.1); the coefficients follow from orthogonality, *c*<sub>*n*</sub> = ∫*ψ*<sub>*n*</sub>\**ψ* d*x*; a measurement returns one
  of the eigenvalues *a*<sub>*n*</sub>, never anything else, with probability |*c*<sub>*n*</sub>|² (`eq-ch14-ope-prob`); the
  probabilities add to 1 by normalization (14.2). This turns 14.2's "a measurement gives one outcome" into a rule.
- a **Worked example** (`ex-ch14-ope-two`): "What does a momentum measurement on a mixed wave return?" An electron
  described by *ψ* ∝ 3e<sup>i*kx*</sup> + 4e<sup>−i*kx*</sup> with *k* from a chosen kinetic energy (not 14.1's; say chosen).
  Method: the two terms are momentum eigenfunctions with eigenvalues ±*ħk*; their probabilities are in the ratio of
  |3|² to |4|², so 9/25 and 16/25 (one sentence on why the ratio suffices for two plane waves of equal weight per
  unit length, which cannot be normalized on their own; 14.2's idealization, cited); ⟨*p*⟩ = (9/25 − 16/25)*ħk* (script:
  −0.28*ħk*, and in kg m s⁻¹); the energy is sharp, *ħ*²*k*²/2*m*<sub>e</sub> in eV, because both terms have it. What the
  student would ask: is the electron moving left or right? (Each measurement finds one or the other; before it, the
  state contains both, and only the odds are fixed.) Your turn: the weights for which ⟨*p*⟩ = 0, and what a single
  measurement then returns (answer in brackets). Figure 2 shows the two outcomes and ⟨*p*⟩.
- **The average of many measurements: expectation values, as text.** ⟨*A*⟩ = ∫*ψ*\**Âψ* d*x* (`eq-ch14-ope-expect`) =
  Σ|*c*<sub>*n*</sub>|²*a*<sub>*n*</sub>, the average of the results of many measurements on identically prepared systems, in the
  same way as 1.2's average speed weights each speed by its fraction (cite); for position, ⟨*x*⟩ = ∫*x*|*ψ*|² d*x*. One
  example with the shared Gaussian: ⟨*x*⟩ = 0 by symmetry; ⟨*x*²⟩ = *σ*² (cite 12.2; the integral itself in a Practice
  item).
- a **Common misconception** worded as the wrong idea: "A common reading of an expectation value is that it is the
  most likely result of a single measurement, or at least a possible one." Reply with the Worked example's numbers:
  ⟨*p*⟩ = −0.28*ħk*, while every measurement returns +*ħk* or −*ħk*; the expectation value is the average over many
  measurements, and it need not be any of the eigenvalues. "Not X but rather Y" if it reads naturally.
- **What a measurement leaves behind, as text** (one or two paragraphs): after a measurement returns *a*<sub>*n*</sub>, the
  system is in the eigenstate *ψ*<sub>*n*</sub>, so an immediate repetition returns *a*<sub>*n*</sub> again (with the Worked
  example: after finding +*ħk*, the state is e<sup>i*kx*</sup>, and a second measurement at once gives +*ħk* with certainty).
  Hedge the reading of this step as the Copenhagen view's (14.2, cite) in one clause. Close on the section's own
  consequence: an observable's operator lists the possible results, and the wavefunction sets their odds.

Box count: Derivation, Worked example, Common misconception, plus three Math notes; no two of a type adjacent (the
Worked example and the misconception are separated by the expectation-value text).

**History.** Schrödinger's 1926 title, once. No historical image.

Figures (two):

1. **Orthogonal functions cancel in the integral of their product** (`fig-ch14-ope-orth`): sin *x*, sin 2*x* and their
   product over one full turn (0 to 2π), the product's positive and negative areas shaded with labels ("+", "−" in
   words in the alt text), the integral 0 printed (from the script, numerically). Brand colors with distinct dash
   patterns; computed. Message: the positive and negative areas of the product cancel. Shading must not be the only
   cue.
2. **A measurement returns one of two values, never their average** (`fig-ch14-ope-outcomes`): the Worked example's
   outcome probabilities as two bars at *p* = −*ħk* and +*ħk* (heights 0.64 and 0.36, from the script), with ⟨*p*⟩ marked
   as a vertical dashed line between them and labeled; axis in units of *ħk*. Message: the possible outcomes are the
   eigenvalues, and the expectation value lies between them. A bar chart is a data plot: CSV and a long description.

Each figure with caption (finding first; "computed" said), alt text and long description through `\val`, and CSV of
the plotted data.

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)" label only
where it really helps), for example: which of e<sup>3*x*</sup>, sin 2*x*, *x*² and e<sup>−*x*²</sup> are eigenfunctions of d/d*x* and
of d²/d*x*², with eigenvalues (Math skill: the eigenvalue equation); apply *p̂* and *Ĥ* (free particle) to cos *kx* and say
which observable is sharp; an electron in *ψ* ∝ e<sup>i*kx*</sup> + 2e<sup>−i*kx*</sup>: the probabilities of the two momentum
outcomes and ⟨*p*⟩ in units of *ħk*; a sodium atom prepared in 0.6*ψ*<sub>3s</sub> + 0.8*ψ*<sub>3p</sub> (normalized, chosen
weights; the level spacing from `species.Na.energy_levels_asd` in eV, citing 13.3): the possible energy outcomes, their
probabilities and ⟨*E*⟩ measured from the 3s level; show by integrating that sin *x* and cos *x* are orthogonal over one
full turn, and that sin *x* and sin *x* are not (Math skill: orthogonal functions); ⟨*x*²⟩ for the shared Gaussian by
substitution, given the area of the Gaussian from 14.2 (or 12.2's statement), and ⟨*x*⟩; show that for any real
normalizable *ψ*, ⟨*p*⟩ = 0 (Math skill: d(*ψ*²)/d*x* = 2*ψ* d*ψ*/d*x* and a vanishing boundary term). Challenges 1–3,
for example: show that *p̂* is Hermitian (Math skill: integration by parts, ∫*u* d*v* = *uv* − ∫*v* d*u*, from the product
rule of 0.2; the boundary terms vanish for normalizable functions), and that d/d*x* alone is not; show that if two
eigenfunctions of *Ĥ* share the same energy, every combination of them is also an eigenfunction with that energy, and
illustrate with e<sup>i*kx*</sup> and e<sup>−i*kx*</sup>; for *ψ* ∝ e<sup>i*kx*</sup> + e<sup>i2*kx*</sup> (two momenta), find the outcome
probabilities for momentum and energy, ⟨*p*⟩ and ⟨*E*⟩, and show that ⟨*E*⟩ ≠ ⟨*p*⟩²/2*m*, with the meaning. Each with a full
worked solution whose numbers come from the compute script. Vary contexts (electron beams, atoms in a lamp, the
laboratory). Avoid commutators and uncertainty (14.4), and the particle in a box (15.1).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** How does quantum mechanics get from a wavefunction to the result of a measurement: which values can
  come out, how likely is each, and what is their average?
- **Answer:** Each observable has an operator; the only values a measurement can return are its eigenvalues, real
  because the operator is Hermitian; its eigenfunctions are orthogonal, so any wavefunction is a superposition of them
  with coefficients *c*<sub>*n*</sub>, the outcome *a*<sub>*n*</sub> comes with probability |*c*<sub>*n*</sub>|², the average over many
  measurements is the expectation value ∫*ψ*\**Âψ* d*x*, and a measurement leaves the system in the eigenstate it found.
- **Steps (one per subsection):** (1) an operator is an instruction; (2) functions that come back unchanged: the
  eigenvalue equation; (3) momentum and energy as operators; (4) why every measured value is real, and why
  eigenfunctions do not overlap (Derivation); (5) the odds of each outcome (Worked example); (6) the average of many
  measurements, and what a measurement leaves behind (misconception).
- **Entry: an observation.** A sodium lamp shows two yellow lines and nothing between them (cite 13.3): whenever an
  atom's energy is measured, through the light it emits, the result is one of a fixed set of values, never something
  in between. Open with that observation and ask how the theory produces such a list and the odds of each entry. The
  other sections of the chapter open differently (14.1 with the result itself, 14.2 with a puzzle, 14.4 with a
  striking number). By the end of the first printed page the reader should know that operators supply the list of
  possible values and the wavefunction supplies the odds.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.2** `sec-ch00-calculus`: derivatives, the product rule (term) and chain rule, the integral as an area. Cite for
  Math note 1 and for the integration-by-parts Challenge.
- **1.2** `sec-ch01-speeds`: the Math note "An average weights each speed by the fraction of molecules that have it,
  ⟨*v*⟩ = ∫*vf*(*v*) d*v*, in the same way that the mean score on an exam weights each score by the fraction of students
  who earned it", and ⟨*v*²⟩ (Eq. 1.10–1.12). Cite for expectation values; do not repeat the exam analogy.
- **3.1** `sec-ch03-transitions`: the Math note on Σ (a sum with one term for each species). Cite in a clause if your
  Σ needs it.
- **12.2** `sec-ch12-liquids`: ⟨*x*²⟩ = 2*Dt* (Eq. 12.9 `eq-ch12-dif-msd`) and the Gaussian Math note ("the mean of *x*²
  over the bell is *w*²"). Cite for ⟨*x*²⟩ = *σ*² of the shared Gaussian; the random walk is a different average (over
  molecules), so say "an average of the same kind" at most.
- **Worked examples and data sets already used:** none with operators. 13.3 (parallel) uses the sodium D lines' photon
  energies; your Practice item uses the same levels for probabilities and ⟨*E*⟩, a different calculation.
- **Terms already defined** (do not `\term` again): product rule, derivative, definite integral (0.2),
  mean square displacement (12.2); and in parallel superposition (13.1), Hamiltonian, wavefunction, stationary state
  (14.1), probability density, Born interpretation, normalization (14.2).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
