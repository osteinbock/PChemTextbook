# Section packet: 14.4 Uncertainty, the postulates and Dirac notation

Chapter 14 wave, built 2026-11-14 by the orchestrator, following `agents/context_packet.md` (all twelve
headings). Paths are relative to the project folder `Documents/OpenPChemTextbook2026/` (ROOT). The real
book source is `book/`, where Chapters 0–12 are merged and edited (semester 1 is complete in draft). You
work only in your sandbox `sandboxes/s144/` (called SB below), a short book prepared by the orchestrator
(`work/short_sandbox_2026-11-14.md`): it builds the front matter and Part III only, in under a minute for
print and about two minutes for HTML. References into Chapters 0–12 print the right numbers, without links.
Read Chapters 0–12 in `book/src` (every chapter's source is also in SB/src for reading). Sections 13.1–13.4 and
14.1–14.3 are written at the same time in their own sandboxes; in SB they are heading-only placeholders, and so
is any other Part III section that SB contains. Your prompt carries the common block
`work/prompts/writer_common_v4.md`; where this packet and the rule files differ, the rule files win.
Part III belongs to semester 2. This section closes Chapter 14 and with it the foundations of quantum
mechanics: one consequence (uncertainty), the rules on one page, and a glimpse of the notation the wider
literature uses.

## 1. Assignment

- **Section:** 14.4 *Uncertainty, the postulates and Dirac notation*, Chapter 14 *Wavefunctions, operators and
  measurement*, the last of four.
- **Length:** the outline gives 4 pages; word target 4 × 800 = 3,200 words ± 20 percent (2,560–3,840)
  including boxes and the table, not counting Practice items, Challenges and solutions (`spec/style_guide.md`
  §13). Aim for the target itself; a writer who ends below it says why in the writer note. A fair split: 250
  words on the entry and the lead; 450 on commutators (Math note 1); 600 on the uncertainty principle with the
  Gaussian and Figure 1; 400 on the Worked example (an electron in an atom); 200 on the baseball; 250 on the
  misconception; 450 on the postulates and their table; 600 on Dirac notation and Hilbert space (Math note 2,
  optional Figure 2).
- **Outline row, verbatim** (`outline/part3_quantum.md`, approved draft 1.2):

  | No. | Section | Pages | Scope | Math notes |
  | --- | --- | --- | --- | --- |
  | 14.4 | Uncertainty, the postulates and Dirac notation | 4 | Commutators; the Heisenberg uncertainty principle, with numbers for an electron in an atom and a baseball; the postulates collected in one table; a short, accessible nod to Dirac notation and Hilbert space: a wavefunction as a vector in a space of functions, ⟨*φ*\|*ψ*⟩ as shorthand for the overlap integral, ⟨*ψ*\|*Â*\|*ψ*⟩ for an expectation value (the book keeps writing integrals) | Expanding a commutator; vectors and the dot product as the picture behind ⟨*φ*\|*ψ*⟩ |

  **Old decision 4 of draft 0.1, settled by the editor-in-chief:** Dirac notation gets "a short, accessible nod"
  here; **the book keeps writing integrals** everywhere else. Say so to the reader in one sentence: the notation is
  introduced so that students recognize it in other books and papers, not because later chapters depend on it.

  The title passed the title check: "clear; standard names joined in our own order" (Atkins 7C.3 "The uncertainty
  principle", 7C.4 "The postulates of quantum mechanics"). **Subsection headings must not copy those two**: avoid
  "The uncertainty principle" and "The postulates of quantum mechanics" as bare headings, "Complementary
  observables" (Atkins 7C.3(b)), "Commutators" alone, "Dirac notation" alone. Suggestions: "When the order of two
  operations matters", "Why position and momentum cannot both be sharp", "The rules on one page", "Wavefunctions as
  vectors".
- **Chapter idea** (the outline's "Why it matters"; the opener stub `SB/src/ch14_opener.tex` is the
  orchestrator's, do not edit it): "quantum mechanics predicts the lines of atomic spectra to as many digits as
  they can be measured, yet it tells only how probable each outcome of a single measurement is; its rules fit on
  one page, and this chapter states them, shows how to use them and says what they mean." **You deliver "its rules
  fit on one page"**: the table is that page.

## 2. Neighbors

**Who owns what in Chapter 14.** All four sections are written at the same time, and so is Chapter 13. In SB,
Sections 14.1–14.3 and 13.1–13.4 are placeholders holding only their heading and label, so refer to them only by
label (`sec-ch14-schrodinger`, `sec-ch14-born`, `sec-ch14-operators`; `sec-ch13-waves`, `sec-ch13-photons`,
`sec-ch13-discrete`, `sec-ch13-matterwaves`), never to their equations, figures or boxes.

| Topic | Owner |
| --- | --- |
| The product rule; derivatives | 0.2 |
| Energies on the scale of *RT* and of chemical bonds (Figure 0.1), the electronvolt | 0.1 |
| ⟨*v*²⟩, *v*<sub>rms</sub>; averages as weighted integrals | 1.2 |
| The Gaussian (Math note: "the mean of *x*² over the bell is *w*²"); *x*<sub>rms</sub> as the width | 12.2 |
| The de Broglie relation, *p* = *ħk*; the baseball's wavelength; complementarity (term) | 13.4 |
| The Schrödinger equations (time-independent and time-dependent), *Ĥ*, complex numbers, stationary states | 14.1 |
| The Born interpretation, *P* = ∫|*ψ*|² d*x*, normalization, acceptable wavefunctions, the Copenhagen interpretation; **the Bohr–Einstein debate and Solvay 1927 (A look back), where 14.2 may point to you for the uncertainty principle** | 14.2 |
| Operators, the eigenvalue equation, *x̂* and *p̂* = −i*ħ* d/d*x*, Hermitian operators, orthogonal eigenfunctions, superpositions with probabilities |*c*<sub>*n*</sub>|², expectation values ⟨*A*⟩ = ∫*ψ*\**Âψ* d*x*, a measurement leaves the system in an eigenstate; the observation that *x̂p̂* and *p̂x̂* act differently, left unexplained | 14.3 |
| **Commutators (term) and their expansion; [*x̂*, *p̂*] = i*ħ*; commuting operators and sharp values together; the spread Δ*A* of an observable; the Heisenberg uncertainty principle Δ*x*Δ*p* ≥ *ħ*/2 (term), the general relation stated; the Gaussian at the bound (Figure 1); an electron confined to the size of an atom (Worked example); the baseball's uncertainty; uncertainty is not instrument clumsiness (Common misconception); the postulates in one table; Dirac notation (bra, ket, bracket), ⟨*φ*\|*ψ*⟩ and ⟨*ψ*\|*Â*\|*ψ*⟩, Hilbert space (terms), a wavefunction as a vector** | **14.4** |
| The angular-momentum components that do not commute (only *L*² and *L*<sub>*z*</sub> sharp together) | 16.2 |
| Zero-point energy as a consequence of confinement | 15.1, 15.3 |

So in this section: **cite, do not restate, Sections 14.1–14.3**, except in the postulates table, whose purpose is to
collect them (each row names the section that introduced the rule). Deliver 14.3's open observation (*x̂* and *p̂* in
the two orders) by computing the commutator, and 14.2's optional pointer by stating the principle Einstein tried to
beat (cite 14.2's A look back in a clause; do not retell the debate). The baseball's **wavelength is 13.4's**: cite it,
and compute only its uncertainty. **Do not discuss the energy–time relation** (not in the scope; a sentence would
need care the section has no room for) and do not explain zero-point energy (15.1 and 15.3); you may say in one
clause that confinement and a nonzero spread of momentum go together, without "zero-point". Angular momentum is
16.2's: no *L*. You need no forward pointer (this section closes the chapter on its own consequence).

**Outline rows of the neighbors, verbatim.** Before:

| No. | Section | Pages | Scope | Math notes |
| --- | --- | --- | --- | --- |
| 14.3 | Operators and what a measurement returns | 5 | Operators and eigenvalue equations; the momentum and energy operators; Hermitian operators and why observables are real; orthogonal eigenfunctions; expectation values; superpositions and the probabilities of the possible outcomes; a measurement leaves the system in an eigenstate | An operator as an instruction; the eigenvalue equation; orthogonal functions (the integral of a product vanishes) |

No section follows 14.4 in the chapter (Chapter 15 opens with the particle in a box).

14.1 will establish (cite by section label only): both Schrödinger equations, *Ĥ*, complex numbers, the free particle,
stationary states. 14.2: |*ψ*|² as a probability density, normalization, acceptable wavefunctions, the Copenhagen
interpretation, Solvay 1927. 14.3: operators (term), eigenvalue equation, eigenfunction and eigenvalue (terms),
*p̂* = −i*ħ* d/d*x*, Hermitian (term), orthogonal, *ψ* = Σ*c*<sub>*n*</sub>*ψ*<sub>*n*</sub>, *P*<sub>*n*</sub> = |*c*<sub>*n*</sub>|², expectation
value (term) ⟨*A*⟩, the eigenstate after a measurement.

**Chapter 14's shared conventions** (all four packets carry them):

- **One dimension** (*x*) throughout the chapter; three dimensions in a sentence at most.
- ***Ψ*(*x*, *t*)** and ***ψ*(*x*)** (notation §5); upright i and e; *ψ*\*; hats on operators.
- **Integrals over all space** written ∫ from −∞ to ∞ … d*x*; **Dirac notation is yours and appears nowhere else**.
- **The shared Gaussian wavefunction** (14.2 normalizes it; 14.3 and you use it): *ψ*(*x*) = (2π*σ*²)<sup>−1/4</sup>
  exp(−*x*²/4*σ*²), |*ψ*|² = (2π*σ*²)<sup>−1/2</sup> exp(−*x*²/2*σ*²), the bell of 12.2's Math note with *w* = *σ*; ⟨*x*⟩ = 0,
  ⟨*x*²⟩ = *σ*², so **Δ*x* = *σ***; ⟨*p*⟩ = 0 (real *ψ*) and ⟨*p*²⟩ = *ħ*²/4*σ*², so **Δ*p* = *ħ*/2*σ*** and Δ*x*Δ*p* = *ħ*/2
  exactly. Use exactly this form.
- **Energies** in eV and J, lengths in nm and pm, speeds in m s⁻¹, momenta in kg m s⁻¹.
- **Misconception openers vary across the chapter:** 14.1 "Some students expect …", 14.2 "It is tempting to read
  …", 14.3 "A common reading of … is …", 14.4 "One might suppose that …". Never "Many students".
- **One A look back in the chapter**, in 14.2. None here.
- **Forward pointers:** none needed here.

**Chapter 14's shared examples, so that no calculation is done twice.** Yours: an electron confined to the size of an
atom (Worked example, with the Bohr radius as the length), the baseball's uncertainty (with a chosen position
spread), the Gaussian at the bound and its momentum spread (Figure 1). 14.1's: a free electron of a chosen energy.
14.2's: the Gaussian's normalization and probabilities. 14.3's: a superposition of e<sup>±i*kx*</sup> with unequal weights,
sin *x* against sin 2*x*, the Gaussian's ⟨*x*⟩ and ⟨*x*²⟩.

## 3. Prerequisites the reader brings

General chemistry: "the uncertainty principle" as a slogan, often stated as "you cannot know where an electron is";
perhaps the belief that measuring disturbs (the misconception below). Mathematics: vectors with components and the dot
product from physics (unevenly retained; Math note 2 recalls it); the product rule (0.2). From the book: 0.1 (energy
scales, the eV), 1.2 (rms quantities), 12.2 (the Gaussian's width), and in parallel 13.4 (*p* = *ħk*, the baseball's
wavelength), 14.1–14.3 (everything in the table).

## 4. Notation (`spec/notation.md`)

**Listed:** ***Ψ***, ***ψ***, ***Ĥ***, ***E***, ***p*** (§5); ***h***, ***ħ***, ***m*<sub>e</sub>**, ***a*<sub>0</sub>** (§2; *a*<sub>0</sub>, the
Bohr radius, here only as "the size of an atom"); vectors bold italic (§1: **r**); hats and *ψ*\* (§1).

**Not in notation.md; use these forms and list them in your note** (Chapter 14's writers use the same forms; the
chapter reader collects one batch in the format of `spec/notation.md` §9; outline decision 9 asks for "Dirac
brackets" to be proposed):

- **[*Â*, *B̂*] = *ÂB̂* − *B̂Â*, the commutator** (propose).
- ***Â***, ***B̂***, ***x̂***, ***p̂***, ***c*<sub>*n*</sub>**, ***ψ*<sub>*n*</sub>**, ⟨*A*⟩ as 14.3 writes them (14.3 proposes them).
  Because the table uses *c*<sub>*n*</sub>, **write no speed of light *c* in this section**: if you compare a speed with
  light, write "the speed of light" in words with the number from the script.
- **Δ*A* = (⟨*A*²⟩ − ⟨*A*⟩²)<sup>1/2</sup>, the spread (standard deviation) of an observable** (propose; Δ is a change
  everywhere else in the book, Δ*U*, Δ<sub>r</sub>*H*: say once, plainly, that here Δ*x* is a spread, not a change). Δ*x* =
  *x*<sub>rms</sub> when ⟨*x*⟩ = 0 (cite 12.2's *x*<sub>rms</sub>).
- ***σ***, the width of the shared Gaussian (14.2 proposes it); Δ*x* = *σ*.
- ***v*** speed and **Δ*v*** its spread (1.2's speed; no rate in this section); ***m*** the mass of the baseball.
- **Dirac notation** (propose, as decision 9 asks): the ket |*ψ*⟩, the bra ⟨*φ*|, the bracket ⟨*φ*|*ψ*⟩ = ∫*φ*\**ψ* d*x*
  (the overlap integral), and ⟨*ψ*|*Â*|*ψ*⟩ = ∫*ψ*\**Âψ* d*x*. LaTeX: `\langle\phi|\psi\rangle` with `\vert` or `\mid`
  spacing consistent; check MathML. ***φ*** for a second wavefunction (propose for this section; it is the fugacity
  coefficient of Part I, written `\varphi`, and the azimuthal angle of Chapter 16: use `\phi` or `\varphi`
  consistently and say which in your note).
- **Vectors for Math note 2**: bold italic ***a***, ***b*** with components *a*<sub>1</sub>, *a*<sub>2</sub>, *a*<sub>3</sub> (propose for the
  note; *a*, *b* are the van der Waals constants of Part I, not in this section). No index *i* (the imaginary unit).

**Collisions:**

- ***c*<sub>*n*</sub> against *c***: above.
- **Δ as a spread against Δ as a change**: above.
- ***a*<sub>0</sub>** against ***a*** (vector components) and *a*<sub>*n*</sub> (14.3's eigenvalues): keep *a*<sub>0</sub> only in the Worked
  example and the vector components only in Math note 2.
- ***φ***: above. **i**: no italic index *i* anywhere.
- **The degree sign**: not needed.

**Terms** (`\term` once each): commutator, commute (if it reads well), uncertainty principle (Heisenberg uncertainty
principle once), spread or standard deviation (if used as a term), postulate (if used), Dirac notation, bra, ket,
bracket (or bra–ket), Hilbert space. Do not `\term` operator, eigenvalue, expectation value, Hermitian (14.3),
complementarity (13.4), Copenhagen interpretation (14.2).

## 5. Registry values (`SB/registry/data.json`)

The Chapter 13 and 14 values are in the registry (merged 2026-11-14). Read **in full**
`work/ch13/registry_values.md` (it covers both chapters: the keys and the derivations the registry agent
checked) and its numbers check `work/ch13/flags_registry.json` (12 findings; every finding concerns every
section, but none touches 14.4's keys: say so in your note after reading them).

Your keys:

- **Constants:** `constants.h` (*ħ* = *h*/2π in the script), `constants.m_e`, `constants.a_0` (5.29177210544 × 10⁻¹¹ m,
  CODATA 2022, "the size of an atom for Δ*x*"), `constants.e` (eV), `constants.c` (only to express a speed as a
  fraction of the speed of light, printed in words).
- **The atom:** registry derive: an electron confined to Δ*x* = *a*<sub>0</sub> has Δ*v* ≥ *ħ*/(2*m*<sub>e</sub>*a*<sub>0</sub>) = 1.09 × 10⁶ m s⁻¹.
  The kinetic energy ½*m*<sub>e</sub>(Δ*v*)² of that spread, in eV (script), a few electronvolts, the energy scale of
  chemical bonds (cite 0.1's Figure 0.1 in a clause; do not repeat Example 0.1). Hedge: Δ*x* = *a*<sub>0</sub> is a choice
  for "the size of an atom", and the bound gives an order of magnitude, not an orbital speed (no Bohr orbits: the
  book must never imply electrons move in orbits like planets, `spec/style_guide.md` §9).
- **The baseball:** `materials.baseball.mass_circumference_obr2025` and `standards.ounce_avoirdupois` (5 to 5¼ oz;
  141.7–148.8 g; 13.4 uses the same entry for the wavelength: take the same mass choice if you can tell it from 13.4's
  packet, which suggests the middle of the range or 0.145 kg, said so). Position spread chosen (for example 1 µm, "a
  position measured to a micrometer", chosen and said so); Δ*v* ≥ *ħ*/(2*m*Δ*x*) from the script (about 10⁻²⁸ m s⁻¹).
- **History:** `history.heisenberg-uncertainty-1927` (Heisenberg published the uncertainty relations in 1927; Nobel
  1932 "for the creation of quantum mechanics", awarded in 1933). One sentence.

**Missing.** No measured momentum distribution of a real electron or atom is needed; Figure 1 is computed. No source
for Robertson's general relation: state it as the general form without a name. A value you need that is not there is
proposed in your note with its source and added to SB's registry with full source, never typed into the text.

Every number, including alt text and solutions, reaches the text through `\val{s144-…}` from
`compute/ch14/ch14_04.py`. Values earlier chapters printed are recomputed from the registry in your own
script, never read from their `\val` keys. In matplotlib labels write ° and * as plain Unicode characters,
never mathtext.

## 6. Math to explain at first use

1. **Expanding a commutator**, at [*x̂*, *p̂*]: an operator expression is evaluated by letting it act on an arbitrary
   function *f*; *x̂p̂f* = −i*ħx* d*f*/d*x*, while *p̂x̂f* = −i*ħ* d(*xf*)/d*x* = −i*ħ*(*f* + *x* d*f*/d*x*) by the product rule
   (0.2, cited); the difference leaves i*ħf* for every *f*, so [*x̂*, *p̂*] = i*ħ*. One to four sentences; the result is
   `eq-ch14-unc-xp`.
2. **Vectors and the dot product as the picture behind ⟨*φ*|*ψ*⟩**, at Dirac notation: a vector in space is a list
   of components along perpendicular axes, and the dot product ***a***·***b*** = *a*<sub>1</sub>*b*<sub>1</sub> + *a*<sub>2</sub>*b*<sub>2</sub> +
   *a*<sub>3</sub>*b*<sub>3</sub> is zero for perpendicular vectors and gives the squared length for ***a***·***a***; a function is a
   list of values, one for each *x*, and ∫*φ*\**ψ* d*x* is the same sum with the index *x* running over a continuum (and
   a complex conjugate, so that ⟨*ψ*|*ψ*⟩ is real and positive). One to four sentences.

Each Math note is one to four sentences; a step explained in a Math note is not explained again in the
text (`spec/voice_textbook.md` §6.5).

## 7. References to imitate for form, not content

`book/src/ch12_02.tex` (*x*<sub>rms</sub> and the Gaussian; a computed figure of two curves; the misconception box; a recent
section in the current house style), `book/src/ch01_02.tex` (rms quantities, Table 1.2 with mixed text and numbers),
`book/src/ch05_01.tex` (Table 5.1, a table of rules in words with a header row: the model for the postulates table),
their practice and solution files, and `book/compute/ch12/ch12_02.py` (compute script). The voice comes from
`spec/voice_textbook.md` (§5 samples, §6 what sounds wrong). Do not borrow the voice sample's cooking story or the
Everest egg.

## 8. Files and labels

| File | Contents |
| --- | --- |
| `SB/src/ch14_04.tex` | replace the placeholder; starts `\section{Uncertainty, the postulates and Dirac notation}\label{sec-ch14-uncertainty}` (numbers as 14.4) |
| `SB/src/ch14_04_practice.tex` | `\practicegroup{sec-ch14-uncertainty}`, then `\practiceitem{prc-ch14-unc-…}{…}` and `\challengeitem{chl-ch14-unc-…}{…}` |
| `SB/src/ch14_04_solutions.tex` | `\solution{…}{…}` entries |
| `SB/compute/ch14/ch14_04.py` | every number; writes `SB/compute/out/ch14_04.tex`, figures, CSV |
| `SB/figures/` | figures named `ch14_04_*`; TikZ sources (if any) in `SB/figures/src/` |
| `work/ch14/14-04/draft/writer_note.md` | your note (storyline at the top) |

The end-of-chapter sets are **Practice items** and **Challenges** (printed P14.n and C14.n); the record of
the macros, file names and label prefixes is `work/practice_challenges_conversion.md` (read it; it is
authoritative). In your prose call them Practice items and Challenges, never exercises or problems.

Labels, hyphens only, free part starting with `unc-`: `eq-ch14-unc-…`, `fig-ch14-unc-…`, `tab-ch14-unc-…`,
`ex-ch14-unc-…`, `der-ch14-unc-…`, `prc-ch14-unc-…`, `chl-ch14-unc-…`. `\val` keys start with `s144-`. Suggested
labels (Chapters 15–16 will cite the first four): `eq-ch14-unc-comm` (the commutator's definition), `eq-ch14-unc-xp`
([*x̂*, *p̂*] = i*ħ*), `eq-ch14-unc-spread` (Δ*A*), `eq-ch14-unc-heis` (Δ*x*Δ*p* ≥ *ħ*/2), `eq-ch14-unc-general` (Δ*A*Δ*B* ≥
½|⟨[*Â*, *B̂*]⟩|), `eq-ch14-unc-bracket` (⟨*φ*|*ψ*⟩ = ∫*φ*\**ψ* d*x*); `tab-ch14-unc-postulates`; `ex-ch14-unc-atom`;
`fig-ch14-unc-packets`. Cross-reference a Practice item or Challenge with `\ref{…}`; it works in both editions. Do not
edit the chapter file `SB/src/ch14.tex`, the placeholders of other sections, the opener, Chapters 0–12, the style files
(`opchem-print.sty`, `book_html.tex`, `opchemhtml.sty.ltxml`, `opchem.css`, `postprocess_html.py`) or the build
scripts; if you need a new command, ask in your note (a `\bra`, `\ket` or `\braket` macro is not defined in the style
files: write the brackets out with `\langle`, `\vert` and `\rangle`, and ask in your note if you think a macro is
worth adding). The box environments are `derivation`, `example`, `quick`, `misconception`, `practice` (In practice,
`\begin{practice}{title}`), `lookback` and `mathnote`. No interactive elements: no `tryit`, no `\tryit`, no code
listings; name in your note where an interactive would help (a slider for the Gaussian's width showing the position
and momentum distributions trading off) and which figure is its static equivalent.

## 9. Build and check (PowerShell, from SB)

`.\build_figures.ps1`; `.\build_print.ps1` (PDF/UA-2 must PASS in veraPDF); `.\build_html.ps1`. Then the axe
audit: copy `tools/axe/axe.min.js` into `SB/html/`, open `http://localhost:8770/sandboxes/s144/html/index.html`
in the browser pane (your own tab), and run `tools/axe/audit_all.js` with its `FILTER` line set to
`/^(Ch14\.S4|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/` (your section, the chapter page, the summary
and practice pages, the solutions and the index); read `window.__axeResult` when it is done, and remove
`axe.min.js` afterward (`tools/axe/HOW_TO_AUDIT.md`). The `static` preview server (`ROOT/.claude/launch.json`,
port 8770) serves ROOT; if nothing answers, start it, and never stop a server you did not start. Run
`python -I tools/column_gaps.py sandboxes/s144/book_print.pdf --pages a-b` from ROOT with your section's
printed pages and fix any column that ends more than 10 percent of the text height short because of your
content (the postulates table is the likely cause: a table spanning both columns, `table*`, may sit better; check
how other chapters place wide tables). Run `python -X utf8 -I tools/prose_stats.py sandboxes/s144/src/ch14_04.tex` and
meet `spec/voice_textbook.md` §6 (at most one short paragraph opener, about 3 colons per 1,000 words). Run Python as
`python -I`; write LaTeX and scripts with the Write and Edit tools. Wide displays: the commutator expansion, the
general relation; set them as `align` lines and check the 320 px reflow. **The postulates table** needs a marked
header row, at most four columns (for example: Rule; In words; In symbols; Introduced in), no merged cells, math that
LaTeXML renders inside cells, and a caption above it whose first sentence states the point; check its reflow at 320 px
(a table that scrolls sideways is acceptable in HTML only if the page body does not; check with the axe run and by
eye). **Check MathML carefully**: [*x̂*, *p̂*], ⟨*φ*|*ψ*⟩ and ⟨*ψ*|*Â*|*ψ*⟩ (the vertical bars must not read as absolute
values: compare `\vert`, `\mid` and `|`, and choose the one whose MathML reads best), Δ*x*Δ*p* ≥ *ħ*/2. Wait for every
build to finish before reporting. Render every figure and look at it.

## 10. Boxes, figures, Practice items and Challenges

At most about four boxes; never two of the same type back to back; at least one Worked example (the section introduces
the quantitative relation Δ*x*Δ*p* ≥ *ħ*/2). Likely, in this order:

- **When the order of two operations matters: commutators, as text with Math note 1.** The entry (§11). Two
  instructions applied in the two orders (14.3's observation, cited) can give different results; the commutator
  (`eq-ch14-unc-comm`) measures the difference; [*x̂*, *p̂*] = i*ħ* (`eq-ch14-unc-xp`; Math note 1). Meaning, stated: two
  observables whose operators commute can have sharp values together (they share eigenfunctions; stated, not proved);
  two whose operators do not commute cannot (a preview of the next subsection in the same paragraph, not a pointer).
- **Why position and momentum cannot both be sharp: the uncertainty principle, as text with Figure 1.** The spread
  Δ*A* (`eq-ch14-unc-spread`), with the warning that Δ here is not a change; the Heisenberg uncertainty principle,
  Δ*x*Δ*p* ≥ *ħ*/2 (`eq-ch14-unc-heis`; history: Heisenberg, 1927, one sentence), and the general form for any two
  observables (`eq-ch14-unc-general`, stated). The shared Gaussian reaches the bound: Δ*x* = *σ* and Δ*p* = *ħ*/2*σ* (the
  momentum spread stated, or the integral in a Challenge), so squeezing the position spreads the momentum in exact
  proportion (Figure 1). Connect to 13.4 in one sentence: a sharp momentum is a single wavelength (a plane wave), which
  fills all space; a short packet needs many wavelengths, hence many momenta (hedged as a picture). Limiting cases: a
  plane wave (Δ*p* = 0, Δ*x* infinite; cite 14.2's idealization), a very narrow packet (Δ*x* → 0, Δ*p* very large).
- a **Worked example** (`ex-ch14-unc-atom`): "How fast must an electron in an atom be moving?" With Δ*x* = *a*<sub>0</sub> (a
  choice for the size of an atom, said so), the smallest spread of momentum and of speed (1.09 × 10⁶ m s⁻¹, script),
  that speed as a fraction of the speed of light (in words), and the kinetic energy of that spread in eV, compared in a
  clause with bond energies (0.1, Figure 0.1). What the student would ask: does this mean the electron moves at that
  speed? (It means its speed cannot be pinned down more closely than that; the bound sets the scale of electronic
  energies, not an orbit, hedged.) Your turn: the same for a proton (`constants.m_p`) confined to the same distance, in
  m s⁻¹ and meV (answer in brackets; the mass ratio does the work).
- **The baseball, as text** (one paragraph): with a position known to a chosen 1 µm, the smallest speed spread is about
  10⁻²⁸ m s⁻¹ (script), immeasurably small; cite 13.4's wavelength in a clause. Meaning: the principle holds for every
  object, and only for small masses does it matter.
- a **Common misconception** worded as the wrong idea: "One might suppose that the uncertainty principle reflects
  clumsy instruments, so that a gentle enough measurement could find an electron's position and momentum exactly."
  Reply: the bound follows from the state itself (the Gaussian already has Δ*x*Δ*p* = *ħ*/2 before any measurement, and no
  state has less), so it limits what can be prepared, not only what can be measured; a measurement can disturb the
  system, but that is a separate matter (hedged). One clause citing 14.2's A look back: Einstein's attempts to beat the
  limit failed. "Not X but rather Y" if it reads naturally.
- **The rules on one page: the postulates, as text with Table 1** (`tab-ch14-unc-postulates`). One lead sentence (the
  chapter idea's "fit on one page"), then the table: (1) the state of a system is described by a normalizable
  wavefunction (14.1, 14.2); (2) each observable corresponds to a Hermitian operator (14.3); (3) a measurement returns
  one of the operator's eigenvalues, *a*<sub>*n*</sub>, with probability |*c*<sub>*n*</sub>|², and |*ψ*|² d*x* is the probability of
  finding the particle in d*x* (14.2, 14.3); (4) after the measurement the system is in the corresponding eigenstate
  (14.3); (5) between measurements the wavefunction evolves by the time-dependent Schrödinger equation (14.1). The
  uncertainty principle is a consequence, not a postulate: say so after the table. One sentence that these rules are
  the ones every later chapter uses, and that their meaning is the subject of 14.2's interpretations, cited.
- **Wavefunctions as vectors: Dirac notation and Hilbert space, as text with Math note 2.** The picture (Math note 2):
  a wavefunction as a vector in a space of functions, Hilbert space (term; in words: the collection of all acceptable
  wavefunctions of a system, in which overlaps and lengths are defined by integrals); orthonormal eigenfunctions as
  perpendicular unit vectors, the coefficients *c*<sub>*n*</sub> as components along them, |*c*<sub>*n*</sub>|² as squared
  components that add to 1 (14.3, cited). The notation: the ket |*ψ*⟩, the bra ⟨*φ*|, the bracket ⟨*φ*|*ψ*⟩ =
  ∫*φ*\**ψ* d*x* (`eq-ch14-unc-bracket`), ⟨*ψ*|*Â*|*ψ*⟩ = ⟨*A*⟩, and the coefficient *c*<sub>*n*</sub> = ⟨*ψ*<sub>*n*</sub>|*ψ*⟩. Say plainly
  that the book keeps writing integrals and that the notation is here so that the student can read other texts.
  Optional Figure 2 (`fig-ch14-unc-vectors`, TikZ): a state vector with components *c*<sub>1</sub> and *c*<sub>2</sub> along two
  perpendicular unit vectors *ψ*<sub>1</sub>, *ψ*<sub>2</sub>, drawn only if it carries the picture better than the words (every
  schematic gets an editor's review). Close the section, and the chapter, on its own consequence: one table of rules
  and one inequality are enough to start solving problems, which is what Chapter 15 does (no pointer; leave the
  chapter's next step unnamed, or name it in a clause without a section number).

Box count: Worked example, Common misconception, plus two Math notes and the table; no two of a type adjacent.

**History.** Heisenberg, 1927 (and the 1932 prize), one sentence, from the registry. No historical image.

Figures (one or two):

1. **Squeezing the position spreads the momentum** (`fig-ch14-unc-packets`): two Gaussian wavefunctions of widths *σ*
   and 2*σ* (chosen *σ*, for example 0.1 nm): in one panel their position densities |*ψ*(*x*)|² against *x* in nm, in the
   other their momentum distributions (Gaussians of widths *ħ*/2*σ* and *ħ*/4*σ*, computed from the formula or by a
   numerical Fourier transform, said so) against *p* in units of *ħ*/nm or in kg m s⁻¹. Same line style for the same
   state in both panels; brand colors with distinct dash patterns; computed. Message: the narrower packet in position is
   the wider one in momentum, and the product of the widths stays *ħ*/2. Long description in words.
2. Optional **A wavefunction as a vector** (`fig-ch14-unc-vectors`): above.

Table 1: the postulates (above). Each figure and the table with caption (finding first; "computed" said for Figure 1),
alt text and long description through `\val` where they carry information, and CSV for Figure 1.

Practice items 4–8, practicing the section's math inside physical and chemical questions (a "(Math skill)" label only
where it really helps), for example: expand [*x̂*², *p̂*] by letting it act on a test function (Math skill: expanding a
commutator), and [*x̂*, *x̂*²]; show that the free-particle *Ĥ* commutes with *p̂* and say what that means for the plane
waves of 14.1; the smallest speed spread of a hydrogen molecule confined to a chosen 1 nm (with its mass from the
registry), compared with the mean speed of H<sub>2</sub> at 298 K (computed from 1.2's formula in your script, citing 1.2);
the smallest momentum spread of an electron in a chosen 1 nm region and the kinetic energy it implies, compared with
*k*<sub>B</sub>*T* at 298 K; Δ*x* and Δ*p* for the shared Gaussian with a chosen *σ*, and the check that their product is *ħ*/2;
write ∫*ψ*<sub>1</sub>\**ψ*<sub>2</sub> d*x*, ∫*ψ*\**Ĥψ* d*x* and the normalization condition in Dirac notation, and translate
⟨*ψ*<sub>*m*</sub>|*ψ*<sub>*n*</sub>⟩ = 0 back into an integral and into words; for 14.3's state *ψ* ∝ 3e<sup>i*kx*</sup> + 4e<sup>−i*kx*</sup>,
compute Δ*p* in units of *ħk* from its two outcomes (Math skill: a spread from probabilities). Challenges 1–3, for
example: compute ⟨*p*²⟩ for the shared Gaussian (Math skill: the second derivative of a Gaussian and the Gaussian
integrals ∫e<sup>−*u*²</sup> d*u* = π<sup>1/2</sup> and ∫*u*²e<sup>−*u*²</sup> d*u* = π<sup>1/2</sup>/2, stated) and show Δ*x*Δ*p* = *ħ*/2; for
two-component vectors, show that the components of a unit vector along two perpendicular unit vectors have squares
adding to 1, and connect it to Σ|*c*<sub>*n*</sub>|² = 1; estimate the smallest kinetic energy of an electron confined to a
nucleus-sized region (a chosen length of a few femtometers, said so) with the nonrelativistic formula, and explain in
words why the result means the formula fails there (it exceeds *m*<sub>e</sub> times the speed of light squared, from the
script), without relativistic formulas (relativistic effects stay out of the book except in 18.3). Each with a full
worked solution whose numbers come from the compute script. Vary contexts (atoms, molecules, nuclei, sports). Avoid
angular momentum (Chapter 16), zero-point energy (15.1, 15.3) and the energy–time relation.

## 11. Storyline (a proposal; improve it if you find a better one)

- **Question:** Why can the position and the momentum of a particle not both be sharp, and what, collected in one
  place, are the rules of quantum mechanics?
- **Answer:** The operators of position and momentum do not commute, [*x̂*, *p̂*] = i*ħ*, so no state has
  Δ*x*Δ*p* < *ħ*/2: an electron confined to an atom has a speed spread of about 10⁶ m s⁻¹, while a baseball's is
  immeasurably small; the rules fit in a five-line table; and Dirac notation writes the same integrals as overlaps of
  vectors in Hilbert space.
- **Steps (one per subsection):** (1) when the order of two operations matters: commutators; (2) why position and
  momentum cannot both be sharp (Worked example, baseball, misconception); (3) the rules on one page (table); (4)
  wavefunctions as vectors: Dirac notation and Hilbert space.
- **Entry: a striking number.** An electron held within the size of an atom, a twentieth of a nanometer, must have a
  speed uncertain by at least a million meters per second (script), whatever we do to it; the same reasoning applied to
  a baseball gives a number too small to mean anything. Open with the electron's number and say that the section shows
  where it comes from. The other sections of the chapter open differently (14.1 with the result itself, 14.2 with a
  puzzle, 14.3 with an observation). By the end of the first printed page the reader should know that the section
  derives the uncertainty principle from non-commuting operators and then collects all of the chapter's rules.

## 12. What the book already has (`work/book_map.md`; open the sections in `book/src`)

- **0.1** `sec-ch00-units`: energies on the scale of *RT* and of bonds (Figure 0.1 `fig-ch00-uni-energies`), the eV. Cite
  for the Worked example's comparison; do not repeat Example 0.1.
- **0.2** `sec-ch00-calculus`: the product rule (term). Cite in Math note 1.
- **1.2** `sec-ch01-speeds`: ⟨*v*²⟩ and *v*<sub>rms</sub> (Eq. 1.12 `eq-ch01-spd-vrms`), *v*<sub>mean</sub> (Eq. 1.15), averages as weighted
  integrals; cite for the spread as an rms quantity and for the hydrogen Practice item.
- **12.2** `sec-ch12-liquids`: *x*<sub>rms</sub> = ⟨*x*²⟩<sup>1/2</sup> as the width of a Gaussian (the Math note: "the mean of *x*² over the
  bell is *w*², so *w* is also the root-mean-square distance from the center"); cite for Δ*x* = *σ*.
- **5.1** `sec-ch05-gibbs`: Table 5.1 `tab-ch05-gib-signs`, a table of rules in words (form only).
- **Worked examples and data sets already used:** 0.1's photons and bond energies; 1.2's nitrogen speeds; 12.2's
  diffusion profiles; in parallel, 13.4's baseball wavelength and electrons at 54 V and 600 eV.
- **Terms already defined** (do not `\term` again): root-mean-square speed (1.2), mean square displacement (12.2); and in
  parallel complementarity (13.4), operator, eigenvalue, expectation value, Hermitian (14.3), Copenhagen interpretation
  (14.2).

**Orchestrator note (2026-11-14).** Keep the main clause together (`spec/style_guide.md` §3): long insertions
between subject and verb or verb and object go after the main clause; short fronted phrases ("While …",
"Accordingly, …") and varied sentence shapes are welcome. This is a gentle drafting rule, not a reason to
chop sentences. Misconception boxes open with the opener assigned above, never "Many students".
