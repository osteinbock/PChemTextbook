# Section packet: 14.1 The Schrödinger equation

Chapter 14 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s141/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1–13.4
and 14.2–14.4 are written at the same time in their own sandboxes; in SB they are heading-only placeholders,
and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. Chapter 13 gathered the evidence; this section writes down the equation that
the rest of Part III solves, and teaches complex numbers on the way.

## 1. Assignment

- **Section:** 14.1 *The Schrödinger equation*, Chapter 14 *Wavefunctions, operators and measurement*, the
  first of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target). A fair split: 250 words on the entry and the
  lead; 650 on the equation from a standing wave and the de Broglie relation (Math note 1); 850 on complex
  numbers, taught in the text with Figure 1 and a Quick example; 550 on the free particle (Math note 2); 400
  on the Worked example; 550 on the time-dependent equation (the Derivation, Math note 3); 500 on stationary
  states (Figure 2); 250 on the misconception.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 14.1 | The Schrödinger equation | 5 | The time-independent Schrödinger equation, motivated from a standing wave and the de Broglie relation (not derived); the free particle; the time-dependent Schrödinger equation, briefly: how a wavefunction evolves, and why a stationary state has a probability density that does not change in time | Complex numbers: real and imaginary parts, complex conjugate, modulus, Euler's formula (taught here, beyond a Math note); the second derivative of sin *kx* and e<sup>i*kx*</sup>; separating the time from the position variable |

  **Decision 3** (settled "yes", 2026-11-13): complex numbers are taught inside this section, beyond a Math
  note, because they need more than four sentences and are not in Chapter 0. Give them a subsection of
  their own, with a figure and numbers, in the flow of the argument (they enter where e<sup>i*kx*</sup> first
  appears), not as an appendix.

  The title is the standard name of an equation, kept under the title principle of 2026-11-12 although Atkins
  7B.1 and Engel & Reid 2 use it word for word. **Subsection headings must not copy theirs**: avoid "The
  Schrödinger equation" again as a subsection, "The time-independent Schrödinger equation" and "The
  time-dependent Schrödinger equation" as bare headings (Atkins 7B), "The free particle" alone (a standard name;
  acceptable, but a heading that states the physics is better), "Wavefunctions", "The wavefunction and its
  interpretation" (14.2's). Suggestions: "From a standing wave to an equation", "Numbers with two parts", "A
  particle with no forces on it", "How a wavefunction changes in time", "States whose density stands still".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch14_opener.tex` is the
  orchestrator's, do not edit it): "quantum mechanics predicts the lines of atomic spectra to as many digits as
  they can be measured, yet it tells only how probable each outcome of a single measurement is; its rules fit
  on one page, and this chapter states them, shows how to use them and says what they mean." This section
  states the first rule (the equation) and the time evolution; 14.2–14.4 give the meaning, the measurements and
  the one-page table.

## 2. Neighbors

**Who owns what in Chapter 14.** All four sections are written at the same time, and so is Chapter 13. In SB,
Sections 14.2–14.4 and 13.1–13.4 are placeholders holding only their heading and label, so refer to them only
by label (`sec-ch14-born`, `sec-ch14-operators`, `sec-ch14-uncertainty`; `sec-ch13-waves`, `sec-ch13-photons`,
`sec-ch13-discrete`, `sec-ch13-matterwaves`), never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| Derivatives, the product and chain rules, the exponential and its derivative | 0.2 |
| The derivative of sin *θ* is cos *θ* (radians), sin *θ* ≈ *θ*, the Taylor series of e<sup>*x*</sup> and of the sine | 0.3 |
| A probability density *f*(*v*) with ∫*f* d*v* = 1; an average as a weighted integral | 1.2 |
| Partial derivatives | 2.5 (and 0.2's first look) |
| Fick's second law ∂*c*<sub>B</sub>/∂*t* = *D* ∂²*c*<sub>B</sub>/∂*x*², a partial differential equation read in words, the second derivative as curvature | 12.2 |
| Waves: *λ*, *ν*, *ω* = 2π*ν*, *k* = 2π/*λ*, sin(*kx* − *ωt*), superposition, standing waves on a string *λ* = 2*L*/*n* | 13.1 |
| The photon *E* = *hν* = *ħω*; *h* against *ħ* | 13.2 |
| Energy levels; *hν* = Δ*E* for a line | 13.3 |
| The de Broglie relation *λ* = *h*/*p* and *p* = *ħk*; electron wavelengths; the single-electron double slit | 13.4 |
| **The time-independent Schrödinger equation motivated from a standing wave and *p* = *ħk*, with a potential energy *V*(*x*); the Hamiltonian *Ĥ* named as the left-hand side's recipe (term); the wavefunction (term); complex numbers taught (real and imaginary parts, the conjugate, the modulus, the complex plane, Euler's formula); the free particle e<sup>±i*kx*</sup> with *E* = *ħ*²*k*²/2*m* for any *k*; the time-dependent equation i*ħ* ∂*Ψ*/∂*t* = *ĤΨ*, briefly; separating time from position (Derivation); stationary states *Ψ* = *ψ* e<sup>−i*Et*/*ħ*</sup> with a density |*Ψ*|² that does not change; a stationary state is not a particle at rest (Common misconception); a free electron of a chosen energy (Worked example)** | **14.1** |
| The Born interpretation (|*ψ*|² as a probability density), normalization, acceptable wavefunctions (plane waves as idealizations), the Copenhagen interpretation, Solvay 1927 (the chapter's A look back) | 14.2 |
| Operators in general, the eigenvalue equation, *p̂* = −i*ħ* d/d*x*, Hermitian operators, orthogonality, expectation values, superpositions and measurement probabilities; the title of Schrödinger's 1926 papers ("quantization as an eigenvalue problem") | 14.3 |
| Commutators, the uncertainty principle, the postulates in one table, Dirac notation | 14.4 |
| The particle in a box (boundary conditions, quantized energies, normalization by integrating sin²) | 15.1 |
| Separation of variables in two and three dimensions (a product of functions) | 15.2 |

So in this section: **motivate, do not derive** the equation (the outline's words), and say plainly that it is
a postulate whose test is experiment (one sentence; 14.4 collects it in the table). Name the Hamiltonian *Ĥ*
in one sentence as shorthand for "minus *ħ*²/2*m* times the second derivative, plus *V* times the function",
so that the equation reads *Ĥψ* = *Eψ*; **do not develop operators in general** (14.3: "operator", "eigenvalue"
and "eigenfunction" are its terms; you may say "the equation has solutions only for certain *E* when the particle
is confined" without the word eigenvalue, or use the word once in quotation marks and leave the definition to
14.3). **The probability reading of |*Ψ*|² is 14.2's**: you show that |*Ψ*|² of a stationary state does not change
in time, and say in one clause that Section 14.2 reads it as a probability density; **that is your one forward
pointer**, delivered by 14.2. Do not normalize anything (14.2) and do not confine the particle (15.1); the free
particle's continuous energies are the contrast that 15.1 will draw, so say only that nothing here restricts *k*.
The separation of time from position is yours (Derivation); 15.2's separation of *x*, *y*, *z* is a different
use, explained again there.

**Outline rows of the neighbors, verbatim.** Before (the last section of the previous chapter):

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 13.4 | Electrons as waves | 5 | The de Broglie relation, *p* = *h*/*λ* = *ħk*; electron diffraction (Davisson and Germer, G. P. Thomson); the double-slit experiment with single electrons, the pattern built up one dot at a time; wave–particle duality and complementarity; why a baseball shows no diffraction, with numbers | Orders of magnitude from *λ* = *h*/*p*; interference from a path difference (Section 13.1), with sin *θ* ≈ *θ* for small angles |

After:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.2 | What the wavefunction tells us | 5 | The Born interpretation: \|*ψ*\|<sup>2</sup> as a probability density; normalization; conditions on acceptable wavefunctions; the Copenhagen interpretation in brief (probabilities are fundamental, a measurement gives one outcome, complementarity) and the Bohr–Einstein debate; other interpretations exist and predict the same measurements (one sentence); the 1927 Solvay conference, where the debate took place, in words (its photograph is not free to use until 2033; decision 2) | Probability density and the probability of finding a particle in a region (an integral); normalizing a wavefunction |

13.1 will establish (cite by section label only): *k* = 2π/*λ*, *ω* = 2π*ν*, sin(*kx* − *ωt*), superposition, standing
waves as two opposite traveling waves added, *λ* = 2*L*/*n*. 13.2: *E* = *hν* = *ħω*, and the convention that the
book writes *ħ* with *ω* and *k*. 13.4: *λ* = *h*/*p*, *p* = *ħk*, electron wavelengths.

**Chapter 14's shared conventions** (all four packets carry them):

- **One dimension** (*x*) throughout the chapter; three dimensions in a sentence at most.
- ***Ψ*(*x*, *t*)** for a time-dependent wavefunction and ***ψ*(*x*)** for a time-independent one (notation §5).
  Imaginary unit upright i (`\mathrm{i}`), Euler's number upright e, complex conjugate *ψ*\* (§1), |*ψ*|² = *ψ*\**ψ*.
- **Integrals over all space** written ∫ from −∞ to ∞ … d*x*; the book keeps writing integrals (decision 4 of
  draft 0.1; Dirac notation only as 14.4's short nod).
- **The shared Gaussian wavefunction** (14.2 normalizes it; 14.3 and 14.4 use it): *ψ*(*x*) =
  (2π*σ*²)<sup>−1/4</sup> exp(−*x*²/4*σ*²), so |*ψ*|² = (2π*σ*²)<sup>−1/2</sup> exp(−*x*²/2*σ*²), the bell of 12.2's Math
  note with *w* = *σ*, and Δ*x* = *σ*. You do not need it; if you show a localized wave in Figure 2, use this form.
- **Energies** in eV and J, lengths in nm and pm, *k* in nm⁻¹ or m⁻¹, momenta in kg m s⁻¹.
- **Misconception openers vary across the chapter:** 14.1 "Some students expect …", 14.2 "It is tempting to read
  …", 14.3 "A common reading of … is …", 14.4 "One might suppose that …". Never "Many students".
- **One A look back in the chapter**, in 14.2 (Solvay 1927 and the Bohr–Einstein debate, no image).
- **Forward pointers:** 14.1's one clause to 14.2 (above); 14.2–14.4 need none.

**Chapter 14's shared examples, so that no calculation is done twice.** Yours: a free electron of a chosen
kinetic energy (for example 1.0 eV, chosen; not 54 eV or 600 eV, which are 13.4's experiments), complex-number
arithmetic on chosen numbers, a standing wave as a stationary state in Figure 2. 14.2's: the Gaussian's
normalization and the probability within ±*σ* (Worked example). 14.3's: a superposition of e<sup>i*kx*</sup> and
e<sup>−i*kx*</sup> with unequal weights (Worked example), the orthogonality of sin *x* and sin 2*x*. 14.4's: an
electron confined to the size of an atom (Worked example), the baseball's uncertainty, the Gaussian's Δ*x*Δ*p*.

## 3. Prerequisites the reader brings

General chemistry: "orbitals" and "wavefunctions" as words, perhaps the name of the equation. Calculus:
derivatives of sin, cos and e<sup>*x*</sup>, the chain rule, partial derivatives as a notation (2.5, 12.2).
**Complex numbers**: most students met *i*² = −1 in high school and have not used it since; assume nothing
beyond that. From the book: 0.2 (derivatives, chain rule), 0.3 (the derivative of the sine; Taylor series of
e<sup>*x*</sup> and the sine, which gives a one-paragraph justification of Euler's formula if you want one), 1.2 (a
probability density; averages), 2.5 and 12.2 (partial derivatives; a partial differential equation in words),
and in parallel 13.1 (*k*, *ω*, standing waves), 13.2 (*E* = *ħω*), 13.4 (*p* = *ħk*).

## 4. Notation (`spec/notation.md`)

**Listed:** ***Ψ***, ***ψ*** (§5); ***Ĥ***, ***E*** (§5: Hamiltonian, energy); ***p*** momentum (§5); ***h***, ***ħ***,
***m*<sub>e</sub>** (§2); typography of §1 (upright d, e, i; hats for operators; *ψ*\* for the conjugate); ∂ as 2.5 and
12.2 write it.

**Not in notation.md; use these forms and list them in your note** (Chapter 14's writers use the same forms; the
chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***k*** angular wavenumber and ***ω*** angular frequency as 13.1 writes them (decision 9 for *ω*); *E* = *ħω*.
- ***V*(*x*), the potential energy** of the particle (propose; the volume *V* of Part I does not appear in Part
  III; 13.4 uses *V* for an accelerating potential difference in another section). Say "potential energy", not
  "potential", to keep it apart from electric potential.
- ***m*, the mass of the particle**; *m*<sub>e</sub> for an electron. (*m*<sub>*l*</sub> begins in Chapter 16.)
- ***E*<sub>k</sub>, kinetic energy** (13.4's proposal), = *p*²/2*m*.
- **A complex number *z* = *a* + i*b*** with real *a* and *b* (propose; *a*, *b* are the van der Waals constants and
  *z* the collision frequency and charge number in Parts I–II, none of which appears here); **Re *z***, **Im *z***
  (upright Re, Im), ***z*\*** = *a* − i*b*, **|*z*|** = (*a*² + *b*²)<sup>1/2</sup> = (*z*\**z*)<sup>1/2</sup>; the angle in the complex
  plane ***θ*** with *z* = |*z*| e<sup>i*θ*</sup> (13.4 uses *θ* for a diffraction angle in another section).
- **Euler's formula** e<sup>i*θ*</sup> = cos *θ* + i sin *θ* (a named formula, no symbol).
- ***f*(*t*), the time factor** in the separation Derivation (propose for this section only; the fugacity *f* of
  Part I does not appear), found to be e<sup>−i*Et*/*ħ*</sup>.
- ***A*, *B*, constants** in a general solution *ψ* = *A* e<sup>i*kx*</sup> + *B* e<sup>−i*kx*</sup> (13.1 proposes *A* for an
  amplitude; *B* is the second virial coefficient of Part I). If you can avoid them, write the two solutions
  separately and say that any sum of them is a solution too (superposition, cite 13.1).

**Collisions:**

- ***k* angular wavenumber against *k* rate constant:** Part II; never in one section. *k*<sub>B</sub> does not appear.
- ***V* potential energy against *V* volume:** Part I. ***E*** energy against *E* cell potential: Part I.
- ***D*** of Fick's law appears only if you draw the comparison with 12.2 (below); write it as "the diffusion
  coefficient *D* of Section 12.2", once.
- **i against *i***: the imaginary unit is upright i; no italic *i* index anywhere in the section (use *n* or *j*
  for counting if needed).
- **e against *e***: Euler's number upright, the elementary charge italic (appears only if you convert eV to J).
- **The degree sign**: angles in radians.

**Terms** (`\term` once each): Schrödinger equation (time-independent; "time-independent Schrödinger equation"
as the full name once), wavefunction, potential energy (if not yet a term: check `work/book_map.md`; it is not
listed there), Hamiltonian, complex number, real part, imaginary part, imaginary unit, complex conjugate,
modulus (absolute value named once), complex plane, Euler's formula, free particle, time-dependent Schrödinger
equation, stationary state. Do not `\term` operator, eigenvalue, eigenfunction (14.3), probability density
(14.2; 1.2 used it in a Math note), superposition (13.1), partial derivative (0.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings; every finding concerns every
section, but none touches 14.1's keys directly: say so in your note after reading them).

Your keys:

- **Constants:** `constants.h` (exact; *ħ* = *h*/2π in the script, since ħ is not stored), `constants.m_e`
  (9.1093837139 × 10⁻³¹ kg), `constants.e` (for eV to J).
- **History:** `history.schroedinger-equation-1926` (Schrödinger introduced his wave equation in 1926 in a series
  of papers titled "Quantisierung als Eigenwertproblem"; Nobel Prize 1933, shared with Dirac, "for the discovery
  of new productive forms of atomic theory"). One or two sentences at most, in the text. **Leave the title's
  translation, "quantization as an eigenvalue problem", to 14.3**, which uses it to introduce the eigenvalue
  equation; you may name the year and the prize.

**Missing.** Nothing else is needed: the free electron's energy is chosen (say so). No real potential-energy
curve is needed (the equation is written for a general *V*(*x*)). A value you need that is not there is proposed
in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s141-…}` from
`compute/ch14/ch14_01.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **The second derivative of sin *kx***, at the standing-wave motivation: by the chain rule (0.2, cited) the
   derivative of sin *kx* is *k* cos *kx* (the derivative of the sine is the cosine, 0.3), and once more,
   −*k*² sin *kx*; so the second derivative returns the function itself times −*k*², which is why it can be tied
   to *p*² = *ħ*²*k*². One to four sentences. Cite 12.2's reading of a second derivative as curvature in a clause
   if it helps (a sine bends back toward the axis everywhere).
2. **The derivative of e<sup>i*kx*</sup>**, at the free particle: i*k* is a constant like any other, so the chain rule
   gives i*k* e<sup>i*kx*</sup> and, once more, (i*k*)² e<sup>i*kx*</sup> = −*k*² e<sup>i*kx*</sup>, the same factor as for the sine.
   One to three sentences.
3. **Separating the time from the position variable**, in the Derivation: if a function of *x* alone equals a
   function of *t* alone for every *x* and every *t*, both must equal the same constant, because changing *t*
   cannot change the first side and changing *x* cannot change the second; here the constant is the energy *E*.
   One to four sentences. (Different from the "separating the variables" of 2.4, 6.3 and 10.2, which split d*y*
   and d*x* in one equation; say so in a clause to avoid a misreading.)

**Complex numbers are taught in the text, not in a Math note** (decision 3): what i is (i² = −1); a complex number
as a pair of real numbers, *z* = *a* + i*b*, drawn as a point in the complex plane; adding and multiplying (one
Quick example with chosen numbers); the complex conjugate and why *z*\**z* is real and never negative; the
modulus as the distance from the origin; Euler's formula, e<sup>i*θ*</sup> = cos *θ* + i sin *θ*, as a point on the unit
circle at angle *θ*, so |e<sup>i*θ*</sup>| = 1 and multiplying by e<sup>i*θ*</sup> turns a number through *θ* without changing
its size (the fact the stationary-state argument needs); justify Euler's formula in one paragraph from the Taylor
series of 0.3 (e<sup>*x*</sup> with *x* = i*θ*, grouping real and imaginary terms; cite Eq. 0.11) or state it as a
result, said so. About 850 words with Figure 1. Each Math note is one to four sentences; a step explained in a
Math note is not explained again in the text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (a partial differential equation introduced in words, its Math notes, a Derivation
that may be skipped, a figure of a function of *x* at several times), `book/src/ch00_02.tex` and
`book/src/ch00_03.tex` (how Chapter 0 teaches a mathematical tool with a physical case: the model for the
complex-number subsection; the Taylor series), `book/src/ch02_05.tex` (the Math note on partial derivatives),
`book/src/ch04_03.tex` (a Derivation box), their practice and solution files, and `book/compute/ch12/ch12_02.py`
(compute script: figures and CSV). The voice comes from `spec/voice_textbook.md` (§5 samples, §6 what sounds
wrong). Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch14_01.tex` | replace the placeholder; starts `\section{The Schrödinger equation}\label{sec-ch14-schrodinger}` (numbers as 14.1; write the ö as the placeholder writes it, `Schr\"odinger` or UTF-8, and keep it consistent) |
| `SB/src/ch14_01_practice.tex` | `\practicegroup{sec-ch14-schrodinger}`, then `\practiceitem{prc-ch14-sch-…}{…}` and `\challengeitem{chl-ch14-sch-…}{…}` |
| `SB/src/ch14_01_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch14/ch14_01.py` | every number; writes `SB/compute/out/ch14_01.tex`, figures, CSV |
| `SB/figures/` | figures named `ch14_01_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch14/14-01/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P14.n and C14.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `sch-`: `eq-ch14-sch-…`, `fig-ch14-sch-…`, `tab-ch14-sch-…`,
`ex-ch14-sch-…`, `der-ch14-sch-…`, `prc-ch14-sch-…`, `chl-ch14-sch-…`. `\val` keys start with `s141-`. Suggested
equation labels (14.2–14.4 and Chapters 15–17 will cite them): `eq-ch14-sch-tise` (−(*ħ*²/2*m*) d²*ψ*/d*x*² + *Vψ* =
*Eψ*), `eq-ch14-sch-ham` (*Ĥψ* = *Eψ* with *Ĥ* written out), `eq-ch14-sch-euler` (Euler's formula),
`eq-ch14-sch-free` (*E* = *ħ*²*k*²/2*m*), `eq-ch14-sch-tdse` (i*ħ* ∂*Ψ*/∂*t* = *ĤΨ*), `eq-ch14-sch-stationary` (*Ψ* =
*ψ* e<sup>−i*Et*/*ħ*</sup>); the Derivation `der-ch14-sch-separate`; the Worked example `ex-ch14-sch-free`. Cross-reference
a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch14.tex`, the placeholders of other sections, the opener, Chapters 0–12, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements: no `tryit`, no `\tryit`, no code listings; name in your note where an interactive would
help (a stationary state's real and imaginary parts turning in time while |*Ψ*|² stands still; a point moving
round the unit circle) and which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s141/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch14\.S1|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s141/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content. Run `python -X utf8 -I tools/prose_stats.py sandboxes/s141/src/ch14_01.tex` and meet
`spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the Schrödinger equation with
its fraction and second derivative, the time-dependent equation, the Derivation's lines, Euler's formula with its
series; set them as `align` lines and check the 320 px reflow. **Check MathML carefully**: *ħ* (`\hbar`), the
upright i and e, *ψ*\* (asterisk as a superscript, `\psi^*`), |*z*| (use `\lvert z\rvert` or `|z|` consistently),
∂*Ψ*/∂*t*, the hat on *Ĥ* (`\hat{H}`), Re and Im (`\operatorname{Re}` or `\mathrm{Re}`). Any table needs a marked
header row and quantity-calculus headings; check that its numeric cells right-align in HTML. Wait for every build
to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces the quantitative relations of the Schrödinger equation and *E* = *ħ*²*k*²/2*m*). Likely, in this order:

- **From a standing wave to an equation, as text with Math note 1.** The entry (§11): the equation itself, then
  where it comes from. A standing wave sin *kx* (13.1); its second derivative is −*k*² times itself (Math note 1);
  the de Broglie relation *p* = *ħk* (13.4) turns *k*² into *p*²/*ħ*², and *p*²/2*m* is the kinetic energy, so
  −(*ħ*²/2*m*) d²*ψ*/d*x*² equals the kinetic energy times *ψ* for a wave of one wavelength; adding the potential
  energy *V*(*x*) times *ψ* and setting the sum equal to the total energy times *ψ* gives the time-independent
  Schrödinger equation (`eq-ch14-sch-tise`). Say plainly: this is motivation, not proof; the equation is a
  postulate, trusted because what it predicts agrees with experiment (the chapter idea's spectral lines, in a
  clause). Name *Ĥ* (`eq-ch14-sch-ham`); the wavefunction *ψ* (term) is the solution. Where *V* varies, the
  local wavelength changes (one sentence: the wave is shorter where the kinetic energy is larger), which is how
  the equation goes beyond a single sine. History: Schrödinger, 1926, one sentence.
- **Numbers with two parts: complex numbers, as text with Figure 1 and a Quick example** (decision 3; §6).
  Motivate: the free particle's traveling wave and the time-dependent equation both need i. Teach in order: i,
  real and imaginary parts, the complex plane, the conjugate and *z*\**z*, the modulus, Euler's formula
  (`eq-ch14-sch-euler`) and the unit circle. Quick example: two chosen complex numbers, their sum, product,
  conjugates and moduli (three to five lines). Keep it to what Chapters 14–16 use: no roots of unity, no
  polar-form division rules beyond one sentence.
- **A particle with no forces on it: the free particle, as text with Math note 2.** *V* = 0; solutions
  e<sup>i*kx*</sup> and e<sup>−i*kx*</sup> (and sin *kx*, cos *kx*, their sums, by superposition, cite 13.1); each gives
  *E* = *ħ*²*k*²/2*m* (`eq-ch14-sch-free`); *k* can take any value, so the energy of a free particle is not
  restricted (one clause; no pointer to the box). e<sup>i*kx*</sup> is a wave traveling toward +*x* with momentum *ħk*
  (cite 13.4), e<sup>−i*kx*</sup> toward −*x*; sin *kx* is their difference, a standing wave (13.1's picture). Notice
  that the real and imaginary parts of e<sup>i*kx*</sup> are a cosine and a sine, and its modulus is 1 everywhere
  (Euler, above).
- a **Worked example** (`ex-ch14-sch-free`): "A free electron of a chosen kinetic energy" (for example 1.0 eV,
  chosen and said so): find *k* from *E* = *ħ*²*k*²/2*m*<sub>e</sub>, the wavelength 2π/*k*, the momentum *ħk* and the
  speed *p*/*m*<sub>e</sub>; check by substituting e<sup>i*kx*</sup> back into the equation that *E* comes out (two
  lines). What the student would ask: why is the wavelength a nanometer or so? (Because *ħ*²/2*m*<sub>e</sub> is
  small; cite 13.4's orders of magnitude in a clause.) Your turn: the energy of an electron whose wavelength is
  0.30 nm (chosen; answer in brackets, in eV).
- **How a wavefunction changes in time, as text with a Derivation and Math note 3.** The time-dependent
  equation, i*ħ* ∂*Ψ*/∂*t* = *ĤΨ* (`eq-ch14-sch-tdse`), stated as the second postulate of this section; ∂/∂*t* is
  the rate of change at a fixed place (cite 12.2's Math note or 2.5). One sentence of comparison: in form it
  resembles Fick's second law of 12.2, a first derivative in time against a second in space, but the i turns
  the spreading and decay of a diffusing profile into oscillation (hedged as an analogy). Then the
  **Derivation** (`der-ch14-sch-separate`, "From the time-dependent to the time-independent equation"; may be
  skipped on a first reading): assumptions first (*V* depends on *x* only); try *Ψ*(*x*, *t*) = *ψ*(*x*) *f*(*t*);
  substitute, divide by *ψf*, separate (Math note 3), obtain *Ĥψ* = *Eψ* and i*ħ* d*f*/d*t* = *Ef*, solved by
  *f* = e<sup>−i*Et*/*ħ*</sup> (check by differentiating, chain rule); units check (*Et*/*ħ* is a pure number).
- **States whose density stands still: stationary states, as text with Figure 2.** *Ψ* = *ψ* e<sup>−i*Et*/*ħ*</sup>
  (`eq-ch14-sch-stationary`) with e<sup>−i*Et*/*ħ*</sup> = e<sup>−i*ωt*</sup>, *ω* = *E*/*ħ* (the photon's relation of 13.2,
  now for any state); |*Ψ*|² = *Ψ*\**Ψ* = |*ψ*|², because |e<sup>−i*ωt*</sup>| = 1: the wavefunction turns in the
  complex plane at every point, but its modulus, and so |*Ψ*|², does not change (the one pointer: Section 14.2
  reads |*Ψ*|² as a probability density). Stationary state (term). One sentence that a sum of two stationary
  states of different energies is not stationary: its |*Ψ*|² changes with the frequency (*E*<sub>2</sub> −
  *E*<sub>1</sub>)/*h* (stated; the frequency of 13.3's lines, cited in a clause; the algebra in a Challenge).
- a **Common misconception** worded as the wrong idea: "Some students expect a particle in a stationary state to
  be at rest, since nothing about the state changes in time." Reply: "stationary" refers to |*Ψ*|², not to the
  particle's motion; the free electron of the Worked example is in a stationary state with momentum *ħk* and a
  speed of hundreds of kilometers per second (the number from the script). "Not X but rather Y" if it reads
  naturally.

Box count: Quick example, Worked example, Derivation, Common misconception, plus three Math notes; no two of a type
adjacent (keep the Derivation and the misconception apart by the stationary-state text).

**History.** Schrödinger, 1926, and the 1933 prize, from the registry, in one or two sentences. No historical
image (none is free and none is needed).

Figures (two):

1. **A complex number is a point in a plane** (`fig-ch14-sch-plane`): the complex plane with the real and
   imaginary axes, a chosen number *z* = *a* + i*b* and its conjugate *z*\* (reflected in the real axis), the modulus
   |*z*| as the distance from the origin, and the unit circle with e<sup>i*θ*</sup> at a chosen angle and its
   projections cos *θ* and sin *θ*. TikZ or matplotlib; coordinates from the script. Message: a complex number has
   two parts, and e<sup>i*θ*</sup> always lies on the unit circle. Every schematic gets an editor's review.
2. **The wavefunction turns, the density stands still** (`fig-ch14-sch-stationary`): for a standing wave *ψ* = sin
   *kx* as a stationary state (chosen *k*, or the Worked example's electron), the real part of *Ψ*(*x*, *t*) at three
   or four chosen times within one period 2π/*ω* (it oscillates in place) and |*Ψ*|² (one curve, the same at every
   time). Two panels or one panel with a separate line style for |*Ψ*|²; brand colors with distinct dash patterns;
   computed. Message: the real part of a stationary state oscillates in time, while its density does not change.
   Long description in words.

Each figure with caption (finding first; "computed" said), alt text and long description through `\val`, and CSV of
the plotted data (Figure 2; Figure 1 is a schematic).

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)" label
only where it really helps), for example: the sum, product, conjugate and modulus of two complex numbers (Math
skill: complex arithmetic) and the angle of each in the complex plane; show that e<sup>i*θ*</sup> e<sup>−i*θ*</sup> = 1 and
that e<sup>iπ</sup> = −1, and say what this means on the unit circle; verify that sin *kx*, cos *kx* and e<sup>−i*kx*</sup>
each solve the free-particle equation and find *E* for each (Math skill: second derivatives); the wavelength and
speed of a free electron of a chosen energy, and of a free proton (`constants.m_p`) of the same energy; the angular
frequency *ω* = *E*/*ħ* of the stationary state of that electron, and the time for its wavefunction to turn once
round the complex plane; whether *Ψ* = sin *kx* cos *ωt* is a solution of the time-dependent equation for a free
particle (no: show why, and contrast with sin *kx* e<sup>−i*ωt*</sup>); the kinetic energy in eV of an electron whose
de Broglie wavelength equals a chosen bond length (cite 13.4 for the relation). Challenges 1–3, for example: derive
Euler's formula from the Taylor series of 0.3 and use it to show cos *θ* = (e<sup>i*θ*</sup> + e<sup>−i*θ*</sup>)/2; for *Ψ* =
(*ψ*<sub>1</sub>e<sup>−i*E*<sub>1</sub>*t*/*ħ*</sup> + *ψ*<sub>2</sub>e<sup>−i*E*<sub>2</sub>*t*/*ħ*</sup>)/√2 with real *ψ*<sub>1</sub>, *ψ*<sub>2</sub>,
show that |*Ψ*|² contains a term that oscillates at (*E*<sub>2</sub> − *E*<sub>1</sub>)/*h*, and evaluate that frequency for
two levels a chosen energy apart; show that if *V* is a constant *V*<sub>0</sub>, the solutions are still e<sup>±i*kx*</sup>
with *ħ*²*k*²/2*m* = *E* − *V*<sub>0</sub>, and say what happens to *k* when *E* < *V*<sub>0</sub> (a decaying exponential, in
one sentence; tunneling is 15.2's). Each with a full worked solution whose numbers come from the compute script.
Vary contexts (electrons in the laboratory, molecular beams, electronics). Avoid normalization and probabilities
(14.2), operators in general (14.3), uncertainty (14.4) and confinement in a box (15.1).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** What equation do the waves of matter obey, and how does a wavefunction change in time?
- **Answer:** For a particle of mass *m* with potential energy *V*(*x*), −(*ħ*²/2*m*) d²*ψ*/d*x*² + *Vψ* = *Eψ*, built
  from a standing wave and *p* = *ħk*; a free particle has the solutions e<sup>±i*kx*</sup> with *E* = *ħ*²*k*²/2*m* for any
  *k*, written with complex numbers; in time, i*ħ* ∂*Ψ*/∂*t* = *ĤΨ* turns each solution into *ψ* e<sup>−i*Et*/*ħ*</sup>, a
  stationary state whose |*Ψ*|² never changes although the particle moves.
- **Steps (one per subsection):** (1) from a standing wave to an equation; (2) numbers with two parts: complex
  numbers; (3) a particle with no forces on it (Worked example); (4) how a wavefunction changes in time
  (Derivation); (5) states whose density stands still (misconception).
- **Entry: the result itself.** Open with the equation in one display and one sentence of what each term is,
  then say that the section shows where it comes from, what its simplest solution looks like and how it carries
  a wavefunction forward in time. The other sections of the chapter open differently (14.2 with a puzzle, 14.3
  with an observation, 14.4 with a striking number). By the end of the first printed page the reader should know
  that the equation is motivated, not derived, and that its solutions need complex numbers, which the section
  teaches.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.2** `sec-ch00-calculus`: exponentials (Eq. 0.2), derivatives, the power, product and chain rules (terms; Eq.
  0.4 `eq-ch00-clc-chain`), integrals, a first look at partial derivatives. Cite for Math notes 1–3.
- **0.3** `sec-ch00-estimates`: the derivative of sin *θ* is cos *θ* for an angle in radians; the Taylor series
  (Eq. 0.11 `eq-ch00-est-taylor`) with the series of e<sup>*x*</sup> and of the sine written out; cite for Euler's formula.
- **1.2** `sec-ch01-speeds`: *f*(*v*) as a probability density with ∫*f* d*v* = 1 and averages as weighted integrals
  (Math notes); 14.2 uses it; you need it only if you anticipate |*Ψ*|² (do not: leave it to 14.2).
- **2.5** `sec-ch02-dependence`: the partial derivative (Math note, term in 0.2). Cite for ∂/∂*t*.
- **12.2** `sec-ch12-liquids`: Fick's second law (Eq. 12.7 `eq-ch12-dif-fick2`), "change in time equals curvature in
  space", the Math notes on ∂/∂*t* at a fixed place and on the second derivative as curvature, the Gaussian (Eq.
  12.8). Cite for the comparison with the time-dependent equation and for Math note 1's curvature clause; do not
  repeat its Math notes.
- **Worked examples and data sets already used:** none involving complex numbers, wavefunctions or free electrons.
  13.4 (parallel) uses electrons of 54 V, 65 V and 600 eV: choose a different energy.
- **Terms already defined** (do not `\term` again): exponential function, derivative, chain rule, product rule,
  partial derivative, Taylor series (0.2, 0.3); and in parallel superposition, standing wave (13.1), photon (13.2),
  de Broglie relation (13.4).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
