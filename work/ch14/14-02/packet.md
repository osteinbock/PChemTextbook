# Section packet: 14.2 What the wavefunction tells us

Chapter 14 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s142/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1–13.4,
14.1, 14.3 and 14.4 are written at the same time in their own sandboxes; in SB they are heading-only
placeholders, and so is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section answers the question Chapter 13 left open: what the wave of an
electron is a wave of.

## 1. Assignment

- **Section:** 14.2 *What the wavefunction tells us*, Chapter 14 *Wavefunctions, operators and measurement*,
  the second of four.
- **Length:** the outline gives 5 pages; word target 5 × 800 = 4,000 words ± 20 percent (3,200–4,800)
  including boxes, not counting Practice items, Challenges and solutions (`spec/style_guide.md` §13). Aim
  for the target itself; a writer who ends below it says why in the writer note (the outline asks the
  writers of Chapters 13–17 explicitly to write to the target; this section is one the editor-in-chief
  enlarged). A fair split: 300 words on the entry and the lead; 650 on the Born interpretation and the
  probability in a region (Math note 1, Figure 1); 300 on the misconception; 450 on normalization (Math note 2);
  450 on the Worked example; 500 on acceptable wavefunctions and plane waves as idealizations (Figure 2); 650
  on the Copenhagen interpretation (probabilities, one outcome, complementarity); 550 on the A look back box
  (Solvay 1927, Bohr and Einstein); 150 on other interpretations.
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 14.2 | What the wavefunction tells us | 5 | The Born interpretation: \|*ψ*\|<sup>2</sup> as a probability density; normalization; conditions on acceptable wavefunctions; the Copenhagen interpretation in brief (probabilities are fundamental, a measurement gives one outcome, complementarity) and the Bohr–Einstein debate; other interpretations exist and predict the same measurements (one sentence); the 1927 Solvay conference, where the debate took place, in words (its photograph is not free to use until 2033; decision 2) | Probability density and the probability of finding a particle in a region (an integral); normalizing a wavefunction |

  **Decision 2 (image): the Solvay photograph is not usable now.** It is in the public domain in the US
  (published 1927), but the photographer, Benjamin Couprie, died in 1962 (one source), so it is protected in
  Belgium until January 1, 2033; all Commons copies are tagged public domain for a wrong reason and are under an
  open deletion request since August 2026. **Name the conference in words; no photograph, no other image of it.**

  The title passed the title check (closest: Engel & Reid "The Physical Meaning Associated with the Wave
  Function"; Atkins "The wavefunctions"). Avoid subsection headings that copy commercial texts: "The Born
  interpretation" alone (a standard name, acceptable, but a heading that states the physics is better),
  "Normalization" alone, "The interpretation of the wavefunction", "The physical meaning of the wavefunction",
  "Acceptable wavefunctions" (close to "The acceptability of wavefunctions"). Suggestions: "Where the particle
  will be found", "The odds add up to one", "Which functions qualify", "What a measurement means", "Brussels,
  1927" (for the box).
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch14_opener.tex` is the
  orchestrator's, do not edit it): "quantum mechanics predicts the lines of atomic spectra to as many digits as
  they can be measured, yet it tells only how probable each outcome of a single measurement is; its rules fit
  on one page, and this chapter states them, shows how to use them and says what they mean." **You deliver the
  second half of the first sentence** (only probabilities) and "says what they mean".

## 2. Neighbors

**Who owns what in Chapter 14.** All four sections are written at the same time, and so is Chapter 13. In SB,
Sections 14.1, 14.3, 14.4 and 13.1–13.4 are placeholders holding only their heading and label, so refer to them
only by label (`sec-ch14-schrodinger`, `sec-ch14-operators`, `sec-ch14-uncertainty`; `sec-ch13-waves`,
`sec-ch13-photons`, `sec-ch13-discrete`, `sec-ch13-matterwaves`), never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| The integral as an area; ∫d*x*/*x* | 0.2 |
| **A probability density *f*(*v*) with units of inverse speed; only *f* times a width is a fraction; ∫*f* d*v* = 1; an average as a weighted integral** (Math notes) | 1.2 |
| The Gaussian exp(−*x*²/2*w*²), its width and its falls to 61 and 14 percent at *w* and 2*w*; mean of *x*² is *w*² (Math note) | 12.2 |
| Superposition, interference from a path difference | 13.1 |
| The photon; Einstein's light quanta | 13.2 |
| The de Broglie relation; the single-electron double slit, built one dot at a time; wave–particle duality and complementarity (terms) | 13.4 |
| The Schrödinger equation, the wavefunction (term), complex numbers (conjugate, modulus), the free particle e<sup>±i*kx*</sup>, stationary states whose |*Ψ*|² does not change in time | 14.1 |
| **The Born interpretation: |*ψ*|² as a probability density, *P* = ∫|*ψ*|² d*x* over a region; ψ itself is not a probability (Common misconception); normalization and the normalization constant; the Gaussian wavefunction normalized and read (Worked example); the conditions on acceptable wavefunctions; plane waves as idealizations; the Copenhagen interpretation in brief; the Bohr–Einstein debate and the Solvay conference of 1927 (A look back, the chapter's one); other interpretations, one sentence** | **14.2** |
| Operators, eigenvalues, expectation values, superpositions and measurement probabilities |*c*<sub>*n*</sub>|², "a measurement leaves the system in an eigenstate" | 14.3 |
| Commutators, the uncertainty principle, the postulates in one table, Dirac notation | 14.4 |
| The particle in a box, with normalization by integrating sin² | 15.1 |

So in this section: **deliver two pointers made to you.** 14.1 says in a clause that you read |*Ψ*|² as a
probability density (cite 14.1's stationary states: "the density that Section 14.1 found constant in time");
13.4 says that the wave fixes where electrons are likely to land and that you make that reading exact (cite 13.4's
single-electron pattern). Cite 1.2's Math notes for "probability density" (one clause: the same idea, now per unit
length; do not repeat its explanation) and 12.2 for the shape of the Gaussian. **Do not define expectation values**
(⟨*x*⟩ = ∫*x*|*ψ*|² d*x* is 14.3's; you may say in words that the density also gives averages, without the formula)
and **do not state the measurement postulate in operator form** (14.3: outcomes are eigenvalues with probabilities
|*c*<sub>*n*</sub>|²). In the Copenhagen paragraph "a measurement gives one outcome" is yours as a statement about
experiments; which outcomes and with what probabilities, in general, is 14.3's. **Do not normalize sin *kx* on an
interval** (15.1's Math note). Complementarity: cite 13.4 for the term and the experiment; add only its place in the
Copenhagen view. The uncertainty principle is 14.4's: in the A look back you may say that Einstein devised
experiments to measure position and momentum together more precisely than quantum mechanics allows, with at most
one clause pointing to Section 14.4 (that would be your one forward pointer; 14.4 delivers it by stating the
principle). Otherwise you need no forward pointer.

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.1 | The Schrödinger equation | 5 | The time-independent Schrödinger equation, motivated from a standing wave and the de Broglie relation (not derived); the free particle; the time-dependent Schrödinger equation, briefly: how a wavefunction evolves, and why a stationary state has a probability density that does not change in time | Complex numbers: real and imaginary parts, complex conjugate, modulus, Euler's formula (taught here, beyond a Math note); the second derivative of sin *kx* and e<sup>i*kx*</sup>; separating the time from the position variable |

After:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.3 | Operators and what a measurement returns | 5 | Operators and eigenvalue equations; the momentum and energy operators; Hermitian operators and why observables are real; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of the possible outcomes; a measurement leaves the system in an eigenstate | An operator as an instruction; the eigenvalue equation; orthogonal functions (the integral of a product vanishes) |

14.1 will establish (cite by section label only): the time-independent and time-dependent Schrödinger equations;
the wavefunction (term); complex numbers with *z*\* and |*z*|; the free particle e<sup>±i*kx*</sup> with *E* = *ħ*²*k*²/2*m*;
stationary states *Ψ* = *ψ* e<sup>−i*Et*/*ħ*</sup> with |*Ψ*|² = |*ψ*|² constant. 13.4: *λ* = *h*/*p*, single electrons building
two-slit fringes at about one per second, with one slit closed no fringes; duality and complementarity.

**Chapter 14's shared conventions** (all four packets carry them):

- **One dimension** (*x*) throughout the chapter; three dimensions in a sentence at most (here: |*ψ*|² d*V* in a
  volume element, one clause, if you want it).
- ***Ψ*(*x*, *t*)** for a time-dependent wavefunction and ***ψ*(*x*)** for a time-independent one (notation §5).
  Imaginary unit upright i, Euler's number upright e, complex conjugate *ψ*\*, |*ψ*|² = *ψ*\**ψ*.
- **Integrals over all space** written ∫ from −∞ to ∞ … d*x*; the book keeps writing integrals (Dirac notation
  only as 14.4's short nod).
- **The shared Gaussian wavefunction (you normalize it; 14.3 and 14.4 use it):** *ψ*(*x*) =
  (2π*σ*²)<sup>−1/4</sup> exp(−*x*²/4*σ*²), so |*ψ*|² = (2π*σ*²)<sup>−1/2</sup> exp(−*x*²/2*σ*²), the bell of 12.2's Math
  note with *w* = *σ*. In 14.4, Δ*x* = *σ*. Use exactly this form, so that the three sections agree.
- **Energies** in eV and J, lengths in nm and pm; *ψ* in one dimension has the unit m<sup>−1/2</sup> (or nm<sup>−1/2</sup>), and
  |*ψ*|² the unit m⁻¹: say so once, it is the most useful units check of the section.
- **Misconception openers vary across the chapter:** 14.1 "Some students expect …", 14.2 "It is tempting to read
  …", 14.3 "A common reading of … is …", 14.4 "One might suppose that …". Never "Many students".
- **One A look back in the chapter: yours** (Solvay 1927 and the Bohr–Einstein debate, no image).
- **Forward pointers:** 14.1 points to you; you need none (the optional clause to 14.4 above is the only one
  allowed).

**Chapter 14's shared examples, so that no calculation is done twice.** Yours: the Gaussian's normalization and
the probabilities within ±*σ* and beyond 2*σ* (Worked example), a wave packet's real part against its density
(Figure 2), two equal amplitudes in and out of step (the misconception). 14.1's: a free electron of a chosen
energy, complex-number arithmetic, a stationary standing wave. 14.3's: a superposition of e<sup>i*kx*</sup> and
e<sup>−i*kx*</sup> with unequal weights, the orthogonality of sin *x* and sin 2*x*, and the Gaussian's ⟨*x*⟩ (which you
must not compute). 14.4's: an electron confined to the size of an atom, the baseball's uncertainty, the Gaussian's
Δ*x*Δ*p*.

## 3. Prerequisites the reader brings

General chemistry: an orbital as "the region where the electron is likely to be found", electron density, the
90 percent boundary surface; perhaps "electron cloud". Calculus: the integral as an area (0.2). From the book:
1.2 (a probability density per unit speed, its normalization to 1, averages; the closest earlier idea in the
book), 12.2 (the Gaussian's shape), and in parallel 13.4 (the single-electron pattern; duality; complementarity),
14.1 (the wavefunction, complex conjugate and modulus, stationary states).

## 4. Notation (`spec/notation.md`)

**Listed:** ***Ψ***, ***ψ*** (§5); ***ψ*\*** complex conjugate (§1); ***E***, ***p*** (§5); ***h***, ***ħ***, ***m*<sub>e</sub>**,
***a*<sub>0</sub>** (§2; *a*<sub>0</sub> only if you choose an atomic width in words).

**Not in notation.md; use these forms and list them in your note** (Chapter 14's writers use the same forms; the
chapter reader collects one batch in the format of `spec/notation.md` §9):

- ***P*, a probability** (propose; *P* is the steric factor of 11.1, a different part), as *P*(*a* ≤ *x* ≤ *b*) or *P*
  with words.
- ***N*, the normalization constant** (propose; *N* counts molecules in Part I and steps in 12.2, other parts).
- ***σ*, the width of the Gaussian wavefunction** (propose; the collision cross-section *σ* belongs to Chapters 1,
  11 and 12 and the σ bonds of Chapter 19 are a label, not a symbol). 12.2 wrote the same bell with *w* inside a
  Math note: cite it as "the bell of Section 12.2, with *w* = *σ*".
- ***k***, ***ω*** as 13.1 writes them; ***k*<sub>0</sub>** for the central wavenumber of a wave packet in Figure 2
  (propose; subscript zero).
- Integrals: ∫ from *a* to *b* |*ψ*|² d*x* for a region; ∫ from −∞ to ∞ for all space.

**Collisions:**

- ***P*** against the steric factor (Part II) and *p* momentum: capital italic *P* for probability only.
- ***N*** against counts of molecules: other parts.
- ***σ***: above.
- **i, e**: upright, as 14.1 (no italic *i* index).
- ***T***: no temperature or period in this section.

**Terms** (`\term` once each): Born interpretation, probability density (its first `\term`: 1.2 used the phrase in a
Math note without bolding it; check `book/src/ch01_02.tex` and, if it is a term there, do not term it again),
normalized (normalization, normalization constant), square-integrable (if used; or "normalizable"), wave packet,
Copenhagen interpretation. Do not `\term` wavefunction (14.1), complementarity, wave–particle duality (13.4),
superposition (13.1).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings; every finding concerns every
section, but none touches 14.2's keys: say so in your note after reading them). The registry note on Solvay
says: Britannica is a secondary source without page numbers, and the open translation of the proceedings
(Bacciagaluppi and Valentini, arXiv:quant-ph/0609184) could not be text-extracted. Keep the box to what the
entries state.

Your keys:

- **Born:** `history.born-probability-1926` (Born proposed in 1926, in his papers on collisions, that the square of
  the wavefunction gives the probability density of finding the particle, "an idea he took over from Einstein's
  reading of light waves as probability for photons"; Nobel Prize 1954 "for his fundamental research in quantum
  mechanics, especially for his statistical interpretation of the wavefunction"; Z. Phys. 37, 863 (1926), Born's
  Nobel lecture p. 262).
- **Solvay:** `history.solvay-conference-1927` (the fifth Solvay physics conference, chaired by Hendrik Lorentz in
  Brussels from October 24 to 29, 1927, devoted to "electrons and photons" but dominated by disputes about the
  meaning of quantum mechanics: Bohr, Heisenberg and Born defended the view that came to be called the Copenhagen
  interpretation, that only the probability of a result can be predicted and that this indeterminacy is
  fundamental; Einstein, who held that quantum mechanics was not yet complete, was not won over).
- **The debate:** `history.bohr-einstein-debate` (Bohr developed a theory of measurement to meet Einstein's
  repeated attempts to devise experiments that would measure position and momentum together more precisely than
  the uncertainty principle allows; the debate began at the 1927 Solvay conference; Born's Nobel lecture p. 265;
  Britannica).
- **Constants** (Worked example): `constants.h` (*ħ* = *h*/2π if needed), `constants.m_e`, `constants.a_0` (only
  if you choose the Gaussian's width on the atomic scale and say so: the Bohr radius as a length, without atomic
  structure).

**Missing.** No quotation from Einstein or Bohr is stored ("God does not play dice" and similar lines are not
sourced: do not quote them or paraphrase them as quotations). No source names the other interpretations: write the
one sentence without names of people or schools (a phrase such as "other interpretations, some of them with hidden
variables or with branching worlds" names ideas, not people; keep even that general if unsure). No experimental
electron-density map is stored (an X-ray map of electron density would be a good In practice box: add a sourced
entry first, or leave it out). A value you need that is not there is proposed in your note with its source and
added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s142-…}` from
`compute/ch14/ch14_02.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **Probability density and the probability of finding a particle in a region**, at the Born interpretation:
   |*ψ*(*x*)|² d*x* is the probability of finding the particle in a narrow strip between *x* and *x* + d*x*, so the
   probability for a region is the area under |*ψ*|² between its ends, *P* = ∫ from *a* to *b* |*ψ*|² d*x* (cite
   1.2's Math note on *f*(*v*) in a clause: the same idea per unit length instead of per unit speed, with the unit
   m⁻¹). Where the integral has no formula, the script adds strips (as 1.2's Quick example did). One to four
   sentences.
2. **Normalizing a wavefunction**, at normalization: if a solution has ∫|*ψ*|² d*x* = *I* over all space, then
   *N* = *I*<sup>−1/2</sup> times it has total probability 1, because the constant comes out of the integral squared;
   the Schrödinger equation is unchanged by the constant (one clause). For the Gaussian, the area under
   exp(−*x*²/2*σ*²) is *σ*(2π)<sup>1/2</sup>, a result of calculus stated without proof (check it numerically in the
   script). One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch01_02.tex` (the Math notes on a probability density and on averages; a distribution figure with
shaded area through `\val`), `book/src/ch12_02.tex` (the Gaussian Math note and figure; a recent section in the
current house style), `book/src/ch00_03.tex` and `book/src/ch04_03.tex` (A look back boxes: how much history, in
what tone, with which facts), their practice and solution files, and `book/compute/ch01/ch01_02.py` and
`book/compute/ch12/ch12_02.py` (compute scripts). The voice comes from `spec/voice_textbook.md` (§5 samples, §6
what sounds wrong; §1.10 calibrated hedging is central here: interpretations are hedged, measurements are not).
Do not borrow the voice sample's cooking story or the Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch14_02.tex` | replace the placeholder; starts `\section{What the wavefunction tells us}\label{sec-ch14-born}` (numbers as 14.2) |
| `SB/src/ch14_02_practice.tex` | `\practicegroup{sec-ch14-born}`, then `\practiceitem{prc-ch14-bor-…}{…}` and `\challengeitem{chl-ch14-bor-…}{…}` |
| `SB/src/ch14_02_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch14/ch14_02.py` | every number; writes `SB/compute/out/ch14_02.tex`, figures, CSV |
| `SB/figures/` | figures named `ch14_02_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch14/14-02/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P14.n and C14.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `bor-`: `eq-ch14-bor-…`, `fig-ch14-bor-…`, `tab-ch14-bor-…`,
`ex-ch14-bor-…`, `der-ch14-bor-…`, `prc-ch14-bor-…`, `chl-ch14-bor-…`. `\val` keys start with `s142-`. Suggested
equation labels (14.3, 14.4 and Chapters 15–17 will cite them): `eq-ch14-bor-prob` (*P* = ∫|*ψ*|² d*x* over a
region), `eq-ch14-bor-norm` (∫|*ψ*|² d*x* = 1 over all space), `eq-ch14-bor-gauss` (the normalized Gaussian); the
Worked example `ex-ch14-bor-gauss`; figures `fig-ch14-bor-density`, `fig-ch14-bor-packet`. Cross-reference a
Practice item or Challenge with `\ref{…}`; it works in both editions. Do not edit the chapter file
`SB/src/ch14.tex`, the placeholders of other sections, the opener, Chapters 0–12, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note. The box environments are `derivation`, `example`,
`quick`, `misconception`, `practice` (In practice, `\begin{practice}{title}`), `lookback` and `mathnote`. No
interactive elements: no `tryit`, no `\tryit`, no code listings; name in your note where an interactive would
help (a Gaussian density with draggable region limits showing the probability) and which figure is its static
equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s142/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch14\.S2|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s142/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content (the A look back box is the likely cause). Run `python -X utf8 -I tools/prose_stats.py
sandboxes/s142/src/ch14_02.tex` and meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about
3 colons per 1,000 words). Run Python as `python -I`; write LaTeX and scripts with the Write and Edit tools. Wide
displays: the normalized Gaussian with its prefactor and exponent, the normalization integral with numbers; set
them as `align` lines and check the 320 px reflow. Check that MathML reads |*ψ*|² (`\lvert\psi\rvert^2`), *ψ*\*,
the limits of the integrals and m<sup>−1/2</sup> sensibly. Any table needs a marked header row and quantity-calculus
headings; check that its numeric cells right-align in HTML. Wait for every build to finish before reporting.
Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section
introduces the quantitative relations *P* = ∫|*ψ*|² d*x* and normalization). Likely, in this order:

- **Where the particle will be found: the Born interpretation, as text with Math note 1 and Figure 1.** The
  entry (§11). Born's reading (1926, registry): |*ψ*|² is a probability density; |*ψ*|² d*x* the probability of
  finding the particle in a strip; *P* over a region (`eq-ch14-bor-prob`; Math note 1). Deliver both pointers: the
  dot pattern of 13.4 is |*ψ*|² sampled one electron at a time; 14.1's stationary states keep these probabilities
  fixed in time. One sentence that Born took the idea from Einstein's reading of light waves for photons (registry),
  tying to 13.2. Units: |*ψ*|² in m⁻¹, *ψ* in m<sup>−1/2</sup>.
- a **Common misconception** worded as the wrong idea: "It is tempting to read the wavefunction itself as the
  probability, so that a negative or complex value of *ψ* would make no sense." Reply: only |*ψ*|² is a probability
  density; *ψ* may be negative or complex, and its sign matters because contributions add before squaring: two equal
  contributions in step give four times the density of one, out of step none (script numbers trivially 4 and 0;
  the dark fringes of 13.4 are such cancellations). Figure 2 shows a wave packet whose *ψ* swings between positive and
  negative values while |*ψ*|² stays positive. "Not X but rather Y" if it reads naturally.
- **The odds add up to one: normalization, as text with Math note 2.** The particle is somewhere, so ∫|*ψ*|² d*x* = 1
  over all space (`eq-ch14-bor-norm`); multiplying a solution by a constant gives another solution (14.1's equation is
  linear, cite), so we choose the constant *N* (Math note 2).
- a **Worked example** (`ex-ch14-bor-gauss`): "Where will a localized electron be found?" An electron described by the
  shared Gaussian with a chosen width (for example *σ* = 0.10 nm, chosen, said so; or *a*<sub>0</sub>, said to be chosen
  as an atomic length). Method: normalize (Math note 2), then the probability between −*σ* and +*σ* as an area
  (script: 68.3 percent), and beyond ±2*σ* (4.6 percent). Answer with units of *N*. What the student would ask: why
  is the electron not certainly within the bell? (The density never reaches zero; the tails always hold a little
  probability, as 12.2's profile has no sharp edge, cited in a clause.) Your turn: the probability between 0 and *σ*
  (answer in brackets).
- **Which functions qualify: acceptable wavefunctions, as text with Figure 2.** The conditions, each with its
  reason: single-valued (one probability density at each place), finite and normalizable (total probability 1),
  continuous (a jump would leave d²*ψ*/d*x*² undefined in 14.1's equation), with a continuous slope wherever *V* is
  finite. Plane waves: 14.1's e<sup>i*kx*</sup> has |*ψ*|² = 1 everywhere and cannot be normalized; it is the idealization
  of a long wave packet (term), a wave of nearly one wavelength that fills a region much longer than that
  wavelength (hedged; Figure 2 shows a short one). Notice that a beam of electrons of nearly one energy is well
  described by such packets (hedge).
- **What a measurement means: the Copenhagen interpretation, as text.** In order: probabilities are fundamental,
  not a cover for missing information (in the Copenhagen view: hedged); a measurement gives one definite outcome,
  one dot on the screen, with odds set by |*ψ*|²; complementarity (cite 13.4 for the term and the experiment) as the
  reason the theory need not say which slit the electron passed when the fringes are recorded. What this means for
  a chemist, in one or two sentences: an orbital picture is a map of probability, not a smeared-out electron (avoid
  "electron cloud" as a physical claim; if you use the phrase, say what it means). The phrase "a measurement leaves
  the system in an eigenstate" is 14.3's; do not pre-empt it.
- an **A look back** box ("Brussels, 1927", or a title of your own): the fifth Solvay conference (dates, chair,
  topic, from the entry), Bohr, Heisenberg and Born for the view later called the Copenhagen interpretation,
  Einstein's objection that quantum mechanics was not yet complete, the debate that began there (Bohr answering
  Einstein's thought experiments, from `history.bohr-einstein-debate`), all hedged where the source is secondary
  (Britannica): state the facts the entries hold, no anecdotes, no quotations. One sentence that the famous
  photograph of the participants cannot be reproduced here until 2033 is optional (it explains the missing image;
  keep it neutral).
- **Other interpretations, one sentence** (after the box or closing the Copenhagen subsection): other
  interpretations exist, and every one of them predicts the same measured probabilities, so experiments as now
  performed cannot choose between them (hedged in the voice's calibrated way). Close the section on its own
  consequence: the wavefunction gives probabilities, and the probabilities are all quantum mechanics claims.

Box count: Common misconception, Worked example, A look back, plus two Math notes; no two of a type adjacent.

**History.** Born (1926; Nobel 1954) in the text; Solvay and the debate in the A look back. At most one Nobel
motivation quoted. **No historical image** (decision 2).

Figures (two):

1. **Probability is an area under |*ψ*|²** (`fig-ch14-bor-density`): the normalized Gaussian density against *x* in
   nm (or in units of *σ*, said so) with the region −*σ* to +*σ* shaded and its probability printed on the plot
   (through `\val`); computed. Message: the probability of finding the particle in a region is the area under the
   density there. Shading must not be the only cue: label the shaded region in words.
2. **The wavefunction swings in sign; its density does not** (`fig-ch14-bor-packet`): a wave packet *ψ* = (the shared
   Gaussian) × e<sup>i*k*<sub>0</sub>*x*</sup>, with a chosen *k*<sub>0</sub> giving several wavelengths inside the bell: its real
   part (oscillating, positive and negative) and |*ψ*|² (the smooth bell, the same as Figure 1's). Two line styles,
   brand colors; computed. Message: *ψ* can be negative (or complex); only |*ψ*|² is a density, and a long packet
   looks locally like a plane wave. Long description in words.

Each figure with caption (finding first; "computed" said), alt text and long description through `\val`, and CSV of
the plotted data.

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)" label
only where it really helps), for example: the probability of finding the Worked example's electron within ±2*σ* and
within ±3*σ*, and the width of the region that holds 90 percent (Math skill: reading a probability as an area,
numerically); normalize *ψ* = e<sup>−|*x*|/*b*</sup> (propose *b* for this item only, or reuse *σ*'s role in words) and
find the probability beyond *b* on either side, then say which acceptability condition it fails at *x* = 0 and why
that matters only where *V* is finite; the units of *ψ* and of *N* in one dimension and what they would be in three;
whether e<sup>i*kx*</sup>, *x* e<sup>−*x*²</sup>, 1/*x* and tan *x* qualify as wavefunctions on the whole line, with reasons;
two equal contributions to the amplitude at a point on a screen, in step and half a wavelength out of step: the
density relative to one contribution (cite 13.4's fringes); for the wave packet of Figure 2, the number of
wavelengths within ±*σ* for the chosen *k*<sub>0</sub>. Challenges 1–3, for example: show that if *ψ*<sub>1</sub> and *ψ*<sub>2</sub>
are normalized and their product integrates to zero, then (*ψ*<sub>1</sub> + *ψ*<sub>2</sub>)/√2 is normalized, and explain the
√2 (a preparation for 14.3, without its terms); for a Gaussian density, show by substitution that the probability
within ±*σ* is the same for every *σ*, and explain why a narrower wavefunction is not "more likely" to be found near
the center in that sense; a stationary state's density does not change in time (14.1): show that the probability
in any region is then constant too, and that for the sum of two stationary states it is not (qualitatively, citing
14.1). Each with a full worked solution whose numbers come from the compute script. Vary contexts (electrons in
atoms and beams, molecules, the laboratory). Avoid expectation values and operators (14.3), the uncertainty principle
(14.4) and the particle in a box (15.1).

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** What does a wavefunction tell us about where a particle will be found, and what does quantum
  mechanics claim about the outcome of a single measurement?
- **Answer:** |*ψ*|² is a probability density, so the probability of finding the particle in a region is the area
  under |*ψ*|² there, and the whole area is 1 (normalization); acceptable wavefunctions are single-valued,
  continuous and normalizable; in the Copenhagen view these probabilities are all that can be predicted, a
  measurement gives one outcome, and complementarity says which questions an arrangement can answer; Einstein
  disagreed in 1927, and other interpretations predict the same measurements.
- **Steps (one per subsection):** (1) where the particle will be found: the Born interpretation (misconception);
  (2) the odds add up to one: normalization (Worked example); (3) which functions qualify; (4) what a measurement
  means: the Copenhagen interpretation, with the A look back on Brussels 1927 and the sentence on other
  interpretations.
- **Entry: a puzzle.** Chapter 13 left one: in the double slit, each electron arrives as a single dot at one place,
  yet after two hours the dots form fringes that only a wave could make (cite 13.4). What, then, does the wave say
  about one electron? State the puzzle in the first paragraph and give Born's answer in the second. The other
  sections of the chapter open differently (14.1 with the result itself, 14.3 with an observation, 14.4 with a
  striking number). By the end of the first printed page the reader should know that the section's answer is
  "probability", how it is computed, and that its meaning was argued over.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.2** `sec-ch00-calculus`: the integral as an area (term "definite integral"), Figure 0.3 `fig-ch00-clc-area`.
- **1.2** `sec-ch01-speeds`: the Math notes "The integral ∫*f*(*v*) d*v* adds up strips of width d*v* … the fraction of
  molecules with speeds between *v*<sub>1</sub> and *v*<sub>2</sub>" and "A distribution function such as *f*(*v*) is a
  probability density, with units of inverse speed … ∫*f* d*v* = 1. An average weights each speed by the fraction
  of molecules that have it", the Maxwell–Boltzmann distribution (Eq. 1.13 `eq-ch01-spd-mb`), Figure 1.3
  `fig-ch01-spd-mb`, a Quick example that adds up strips. **Your Math note 1 cites these in a clause and adds only
  the change from speed to position**; do not re-explain the strips.
- **12.2** `sec-ch12-liquids`: the Gaussian Math note (exp(−*x*²/2*w*²), 61 and 14 percent at *w* and 2*w*, mean of *x*²
  equal to *w*²), Eq. 12.8, Figure 12.3, and "the profile never has a sharp edge". Cite for the bell's shape and
  for the tails.
- **Worked examples and data sets already used:** 1.2's nitrogen speeds; 12.2's oxygen and synapse diffusion
  profiles (Gaussian concentration profiles, not wavefunctions: do not reuse their numbers).
- **Terms already defined** (do not `\term` again): definite integral (0.2), Maxwell–Boltzmann distribution (1.2),
  random walk, mean square displacement (12.2); and in parallel wavefunction, stationary state, complex conjugate,
  modulus (14.1), complementarity, wave–particle duality (13.4).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
