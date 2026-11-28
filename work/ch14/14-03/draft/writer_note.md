# Writer note: Section 14.3 Operators and what a measurement returns

Writer, 2026-11-14. Sandbox `sandboxes/s143`. Prompt `work/prompts/writer_common_v4.md`.
Files: `src/ch14_03.tex`, `src/ch14_03_practice.tex`, `src/ch14_03_solutions.tex`,
`compute/ch14/ch14_03.py` (writes `compute/out/ch14_03.tex`), `figures/ch14_03_orth.{pdf,svg,csv}`,
`figures/ch14_03_outcomes.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question.** How does quantum mechanics get from a wavefunction to the result of a measurement:
  which values can come out, how likely is each, and what is their average?
- **Answer.** Each observable has an operator. The only values a measurement can return are the
  operator's eigenvalues, which are real because the operator is Hermitian. Its eigenfunctions with
  different eigenvalues are orthogonal, so any wavefunction can be written as a superposition of them
  with coefficients c_n; the outcome a_n comes with probability |c_n|^2, the average over many
  measurements on identically prepared systems is the expectation value, the integral of psi* A psi,
  and a measurement leaves the system in the eigenstate of the value it found.
- **Entry.** An observation: a sodium lamp's light carries photons of two energies only, nothing in
  between (cite 13.3); every measurement of an atom's energy returns one entry of a fixed list. By the
  end of the lead (first column of the first page) the reader knows that the operator supplies the
  list and the wavefunction the odds. (14.1 opens with the result, 14.2 with a puzzle, 14.4 with a
  number.)
- **Steps, one subsection each.**
  1. *An operator is an instruction*: |psi|^2 cannot tell e^{ikx} from e^{-ikx}; observables and
     operators (Math note 1); linearity.
  2. *Functions that come back unchanged*: the eigenvalue equation (Math note 2); the Schrodinger
     equation of 14.1 as the eigenvalue equation of H; continuous range or list; Schrodinger's 1926
     title; eigenstates and the first half of the measurement rule (sharp values).
  3. *Momentum and energy as operators*: p = -i hbar d/dx from p = hbar k; e^{ikx} sharp in momentum;
     sin kx sharp in energy only; x p and p x differ (observation only, no commutator).
  4. *Why every measured value is real*: Hermitian operators, the Derivation (real eigenvalues,
     vanishing overlap), orthogonality (Math note 3, Figure 1), orthonormal sets, plane waves.
  5. *The odds of each outcome*: superposition in eigenfunctions, c_n from orthogonality, P_n =
     |c_n|^2 as a postulate, normalization, the Born rule as the position case; Worked example
     (Figure 2); sin kx as an equal superposition of +hbar k and -hbar k.
  6. *The average of many measurements*: the expectation value as integral and sum; the integral
     checked on the Example; the Gaussian's <x> and <x^2>; the misconception; what a measurement
     leaves behind, which is why the average is over many systems prepared alike, not repeats on one;
     state preparation as the closing consequence.

The packet's step 6 combined averages with what a measurement leaves behind; I kept that and tied
the two together (the first measurement changes the state, so repeats on one system only return the
first result again). Six subsections, as the packet proposed; step 4 holds both the Hermitian result
and orthogonality, because one Derivation proves both.

## First sentences of the paragraphs, in order

(Boxes marked; Math notes and box paragraphs included.)

1. The yellow light of a sodium lamp holds photons of two energies, 2.1044 eV and 2.1023 eV, and nothing in between (Section 13.3).
2. We now show how the theory produces both the list and the odds.
3. The probability density |psi|^2 of Section 14.2 tells us where a particle is likely to be found, but it cannot tell us how the particle moves.
4. [Math note 1] An operator is an instruction for what to do with the function written to its right, and it carries a hat to set it apart from an ordinary quantity.
5. We write a general operator as A-hat and the observable it belongs to as A.
6. All operators of quantum mechanics share a property that the rest of this section relies on.
7. Most functions come out of an operator changed in shape, as x^2 turned into 2x under d/dx.
8. [Math note 2] The word "eigen" is German for "own," so an eigenvalue is a value that belongs to the operator itself.
9. We have in fact met an eigenvalue equation before, because the time-independent Schrodinger equation of Section 14.1, H psi = E psi, is the eigenvalue equation of the Hamiltonian.
10. A system whose wavefunction is an eigenfunction of A-hat is in an eigenstate of the observable A; a stationary state is accordingly an eigenstate of energy.
11. The operator of momentum follows from de Broglie's relation for a free particle moving toward positive x, which is described by e^{ikx} and has the momentum p = hbar k (Section 13.4).
12. This argument motivates the momentum operator rather than deriving it from anything more basic.
13. A standing wave such as sin kx, by contrast, is not an eigenfunction of the momentum operator, which turns it into ... a function that is not a constant times sin kx.
14. The order in which two operators act can matter as well.
15. A measured position, momentum or energy is a real number.
16. In words, the operator may act on either function in the integral, provided that we take the complex conjugate of its result when it acts on the left one.
17. [Derivation] We assume that A-hat is Hermitian, ... / On the left of Eq. 14.3, ... / A product vanishes only if one of its factors does. / Next take two eigenfunctions with different eigenvalues, ... both of which are now known to be real.
18. The first result of the Derivation answers the question of this subsection: a measured value is real because the operator of the observable is Hermitian, and the eigenvalues of a Hermitian operator are real.
19. [Math note 3] Two functions are orthogonal when the integral of the product of one with the complex conjugate of the other vanishes over the whole range.
20. A function is never orthogonal to itself, since the integral of |psi_n|^2 is positive.
21. Orthogonality lets us split a wavefunction into parts that each have a sharp value.
22. The coefficients of the superposition follow from orthogonality, because multiplying both sides of Eq. 14.5 by psi_m* and integrating over all x removes each term with n != m, ...
23. The rule that connects these coefficients to measurement is the core of the section.
24. If psi is itself one of the eigenfunctions, its own coefficient is 1 and all others vanish, and the measurement returns that eigenvalue with certainty, the sharp value of the earlier subsections.
25. The Born interpretation of Section 14.2 is the same rule applied to position.
26. [Example 14.1] An electron with a kinetic energy of 15.0 eV, a value chosen for this example, moves along x in the state psi ~ 3 e^{ikx} + 4 e^{-ikx}. / Method: The two terms are eigenfunctions of p-hat ... / Answer: The probabilities are 9/25 = 0.36 ... / Both terms have the same energy ... / Your turn: The weight of the second term is changed from 4 to 4i.
27. The same reasoning settles the momentum of the standing wave sin kx, which we found to have no sharp value.
28. Repeating a measurement of A on many systems prepared in the same state psi gives results that scatter over the eigenvalues, each turning up with the frequency P_n.
29. The integral gives the same number without first finding the coefficients.
30. The electron of Example 14.1 shows that the integral and the sum agree.
31. For position the integral takes a simple form, because x-hat only multiplies by x and the integrand becomes psi* x psi = x|psi|^2, ...
32. The expectation value of x^2, whose operator multiplies by x twice, is not zero.
33. [Misconception] A common reading of an expectation value is that it is the most likely result of a single measurement, or at least a possible one.
34. The average is taken over many systems prepared alike, not over repeated measurements on one system, because a measurement changes the state that it measures.
35. The same rule tells the laboratory how to prepare a state with a sharp value.

**Share of words before the main result.** The main result is the measurement rule, P_n = |c_n|^2
(Eq. 14.6), with the statement "a measurement of A returns one of the eigenvalues a_n". Its first
half (only eigenvalues come out; an eigenstate gives its eigenvalue every time) appears at the end of
step 2, after about 26 percent of the words (about 900 of 3,530 by `prose_stats.py`'s count); the
full rule with the probabilities after about 64 percent (about 2,260 words), because the
probabilities need orthogonality and the superposition first. The lead states both halves in words
in its second paragraph (first 5 percent).

## Words against the target

`tools/prose_stats.py`: **3,533 words** (running text and boxes, displays and captions excluded),
target 4,000 (5 pages x 800), range 3,200–4,800. Median sentence 20 words, 2.6 short sentences per
1,000 words, 0 short paragraph openers, 0.6 colons per 1,000 words, no short pairs, no paragraph of
more than six sentences outside the Derivation's display-separated steps, "hence" once, "Notice"
once, no "very" or "really". Numbers of 10,000 or more: none.

**Why below 4,000.** The section prints on about 4.7 pages of the 5 budgeted (printed pages 4–8 of
the short book, ending just under halfway down the right column of page 8), because it carries
about 20 displays, set as aligned lines for the 320 px reflow, and two figures; the packet's split lists every scope item and all are covered. The words
I added in revision (the continuous-versus-list remark, the Born rule as the position case, the
standing wave as an equal superposition, the integral check of <p>, plane-wave orthogonality, why
<A> is real) each answer a question the text raised; more words would have meant padding.

## Packet items and how I handled them

- **Entry**: the sodium lamp's two photon energies, from the ASD levels (flag N1, below), cited to
  13.3 in a clause. 13.3 computes the same two energies in parallel; my script recomputes them from
  the registry, as the prompt requires.
- **Math notes**: three, at the places the packet names. Math note 2 does not restate the definition
  that the text has just given (voice §6.5); it gives the etymology and a test (divide by the
  function, a constant remains). Math note 1 owns "x-hat says multiply by x"; the text then refers to
  "the position operator of the Math note" rather than saying it again.
- **x-hat p-hat versus p-hat x-hat**: shown on x^2 (-2i hbar x^2 against -3i hbar x^2) and left as an
  observation; no commutator, no uncertainty principle, no pointer.
- **Hermitian**: defined with "any two acceptable wavefunctions psi_m and psi_n; the subscripts only
  tell two functions apart", so no new symbol is needed for generic functions. x-hat Hermitian in a
  clause, p-hat in C14.1 (integration by parts from the product rule of 0.2, written with 0.2's u and
  w), H-hat "inherits the property" (p-hat squared and real V).
- **Degenerate eigenvalues**: one clause in the text, with C14.2 showing that e^{ikx} and cos kx
  share an energy but overlap (pi/k over one wavelength), and that orthogonal partners can be chosen.
- **Kronecker delta**: not used; orthonormality is stated in words ("1 for m = n and 0 for any two
  different members"). No proposal needed.
- **Worked example**: the packet's state, 3 e^{ikx} + 4 e^{-ikx}, with a chosen kinetic energy of
  15.0 eV (said so in the text). I did not see 14.1's chosen energy (parallel section); if 14.1 also
  chose 15.0 eV, the chapter reader should change one of them (the script has one input, `EX_E`).
  The packet's Your turn (weights giving <p> = 0) moved into the text, as the momentum of the
  standing wave sin kx (equal superposition, each outcome 0.5, <p> = 0), because it answers the
  question the momentum subsection left open; the Your turn now asks what happens when the weight 4
  becomes 4i (probabilities unchanged, because |4i|^2 = 16), which practices |c_n|^2 with a complex
  coefficient.
- **Expectation value**: the sum form cites 1.2 (the exam analogy is not repeated) and 12.2's angle
  brackets; the integral form is derived from the sum in two lines and checked on the Example
  (cross terms 12 e^{±2ikx} vanish over whole wavelengths). The Gaussian: <x> = 0 by symmetry,
  <x^2> = sigma^2 from 12.2's Math note with w = sigma; P14.6 does the integral by parts.
- **"Collapse"**: once, in quotation marks, as a borrowed label inside the Copenhagen clause.
- **History**: Schrodinger's 1926 title and its translation, once (`history.schroedinger-equation-1926`).
  No image.
- **Misconception opener**: "A common reading of ... is ...", as assigned.
- **Forward pointers**: none.
- **Closing**: on a consequence (state preparation by selecting the systems that returned a_n),
  not a summary.

## Notation (for the chapter batch, spec/notation.md §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *Â*, *B̂* | a general operator (and a second one); *A*, *B* the observable | 14.3 | proposed (packet) |
| *a*<sub>*n*</sub>, *ψ*<sub>*n*</sub> | eigenvalues and eigenfunctions of *Â*, *Âψ*<sub>*n*</sub> = *a*<sub>*n*</sub>*ψ*<sub>*n*</sub>; *n* an index, not a quantum number | 14.3 | proposed (packet) |
| *x̂*, *p̂* | position operator (multiply by *x*), momentum operator −i*ħ* d/d*x*; *p̂*<sub>*x*</sub> in three dimensions (one sentence) | 14.3 | proposed (packet) |
| *c*<sub>*n*</sub> | coefficients of a superposition *ψ* = Σ*c*<sub>*n*</sub>*ψ*<sub>*n*</sub>; no speed of light appears in the section | 14.3 | proposed (packet) |
| *P*<sub>*n*</sub> | probability of the outcome *a*<sub>*n*</sub>, = \|*c*<sub>*n*</sub>\|² | 14.3 | proposed (packet; 14.2 proposes *P*) |
| ⟨*A*⟩, ⟨*x*⟩, ⟨*p*⟩, ⟨*E*⟩ | expectation value; same brackets as 1.2 and 12.2 | 14.3 | proposed (packet) |
| *L* | length of a stretch holding whole wavelengths, for plane-wave normalization (Example 14.1 and its integral check) | 14.3 | proposed (new; *L* is not used elsewhere in Part III as far as I can see; 15.1 may use *L* for a box length, which is a compatible meaning) |
| *N* | normalization constant, as 14.2 writes it | 14.2 | (14.2's) |
| *E*<sub>1</sub>, *E*<sub>2</sub> | the two energies in C14.3 only | 14.3 | local labels in one solution |
| *u*, *w* | the two functions of the product rule, as 0.2 writes them (P14.6, C14.1) | 0.2 | existing |

Not used: *δ*<sub>*mn*</sub> (stated in words), the index *i* or *j* (only *m*, *n*).

## Registry and the numbers check (work/ch13/flags_registry.json)

No registry value added. Keys used: `constants.h` (hbar = h/2 pi in the script), `constants.m_e`,
`constants.e`, `constants.c` (only for the sodium level energies hc nu-tilde; no speed of light is
printed), `species.Na.energy_levels_asd` (3s, 3p 2P1/2, 3p 2P3/2), `history.schroedinger-equation-1926`.

How each finding is handled in `compute/ch14/ch14_03.py`:
- **N1** (air wavelengths in E = hc/lambda): the sodium energies (lead: 2.1044 and 2.1023 eV; P14.4:
  the 3p J = 3/2 spacing 2.1044 eV) come from the ASD level wavenumbers, never from the D-line air
  wavelengths. They agree with the flag's vacuum values (2.1044 eV, 2.1023 eV).
- **N8** (trailing zeros of floats): no level or wavelength is printed; the levels are used only to
  compute energies.
- **N2–N7, N9–N12**: concern data this section does not use (Bach et al., FIRAS, Millikan, Wien
  constants, Betelgeuse, Kirchhoff–Bunsen, Einstein, spectrum boundaries). No action.

Chosen values (said so where they print): 15.0 eV and weights 3 and 4 (Example); k = 4.00 nm^-1
(P14.2); weights 1 and 2 (P14.3); 0.6 and 0.8 (P14.4); sigma = 20 nm (P14.6); k = 10.0 nm^-1
(C14.3). Printed constants in worked steps: e = 1.602e-19, m_e = 9.109e-31 kg, hbar = 1.0546e-34 J s
(five figures, because four figures, 1.055, moved the P14.2 energy across a rounding edge). Every
printed result is computed from the printed inputs, with asserts that it equals the unrounded result
at the printed precision. Symbolic results (eigenvalues in P14.1, the integrals in P14.5–P14.7 and
C14.2, the Figure 1 lobe areas of 2/3) are checked with sympy in the script.

## Figures

1. `fig-ch14-ope-orth` (two panels): (a) sin x, sin 2x; (b) their product with four shaded lobes,
   each labeled with its signed area (+0.667, −0.667, −0.667, +0.667, computed numerically) and the
   total 0.000. Shading is not the only cue (signed labels). CSV, alt text, long description.
2. `fig-ch14-ope-outcomes`: two bars (0.64 at −hbar k, 0.36 at +hbar k) and a dashed line at the
   expectation value −0.28 hbar k, labeled in words ("expectation value"), because Arial has no
   angle brackets (U+27E8/27E9 are missing; checked with fontTools). CSV, alt text, long description.

Both rendered and inspected; labels clear of the curves after one round of fixes.

**Interactive that would help (not built):** sliders for the magnitudes (and a phase) of the two
weights of c+ e^{ikx} + c− e^{−ikx}, with the bar heights |c±|^2/(|c+|^2 + |c−|^2) and the
expectation value updating; the phase slider would show that the odds do not depend on it. Static
equivalent: Figure 14.2 (the Example's setting), plus the Your turn (phase) and the text's sin kx
case (equal weights).

## Practice items and challenges

P14.1 eigenfunctions of d/dx and d²/dx² (Math skill; adds which function is an acceptable
free-particle state); P14.2 cos kx, p-hat and H-hat, energy in J and eV; P14.3 e^{ikx} + 2e^{−ikx}:
probabilities, <p>, and the repeated measurement; P14.4 sodium 0.6 psi_3s + 0.8 psi_3p: outcomes,
probabilities, <E> = 1.347 eV, not a level; P14.5 sin x and cos x orthogonal over a full turn, sin^2
integrates to pi (Math skill); P14.6 Gaussian <x> and <x^2> by integration by parts (Math skill);
P14.7 <p> = 0 for a real psi (Math skill). C14.1 p-hat Hermitian, d/dx not (Math skill: integration
by parts); C14.2 shared eigenvalues, cos kx and sin kx, e^{ikx} and cos kx overlap; C14.3 e^{ikx} +
e^{2ikx}: <E> = 9.53 eV against <p>^2/2m = 8.57 eV, average of squares against square of average
(cites 1.2's v_rms > v_mean). Commutators, uncertainty and the particle in a box avoided.

P14.6 does the integral by parts, while the packet suggested "by substitution, given the area of the
Gaussian". By parts is the honest route from the area to <x^2>; integration by parts is explained in
the item itself from the product rule (0.2), and C14.1 uses it again.

## Things I was unsure about

- **"For the observables of this book, every acceptable wavefunction can be written as a
  superposition"** is stated without proof, with that scope. Fine for the level, I think.
- **The Hermitian condition for H-hat** is asserted ("inherits the property"), not shown.
- **Plane-wave normalization** over a stretch L holding whole wavelengths: I say this in the Method
  and use it again in the integral check of <p>. It is the standard box-normalization argument,
  stated in words.
- **sin kx as "not a particle at rest but rather an equal superposition of motion in both
  directions"**: I avoided "mixture" throughout, because a mixed state is a different thing.
- **14.1's chosen free-electron energy** is unknown to me (see the Example item above).
- **J = 3/2** and "3p", "3s" are typed level labels in P14.4 (not numbers in the sense of rule 1).
- In Math notes and in the operator examples I typed the small integers of formulas (x^2 -> 2x,
  e^{2x} -> 2, 2/x, -2i hbar x^2, -3i hbar x^2, 9 - 16 + 12 e^{2ikx} uses `\val`). Practice items
  route their chosen parameters and results through `\val`; pure algebra (3/2, 5/2, 9/4 in C14.3) is
  typed.

## Builds and checks (final state, 2026-11-14)

- `build_figures.ps1`: both figures (PDF, SVG, CSV); rendered and inspected.
- `build_print.ps1`: no undefined references; veraPDF
  `PASS ...\sandboxes\s143\book_print.pdf ua2`. The two overfull boxes in the log belong to the
  stub openers of Chapters 19 and 20, not to this section.
- `column_gaps.py --pages 4-10`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems". An earlier run had MathParser
  warnings where an `align*` line broke inside parentheses or began with `\times`; those displays
  were rewritten (the Example now prints 2m_eE = 4.378e-48 kg^2 m^2 s^-2 as its own aligned step,
  key `s143-ex-2mE`), and the warnings are gone.
- Reflow at 320 px: the first audit found the linearity display, the Hermitian condition, two
  Derivation displays, the double sum, the orthogonality condition's "(a_m != a_n)" tag and three
  inline chains in the solutions wider than 320 px. All were split into aligned lines or separate
  math pieces at relation signs; the condition a_m != a_n moved into the sentence before Eq. 14.4.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch14\.S3|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`,
  own tab, closed afterward; `axe.min.js` removed): **19 pages, 76 runs, 0 violations**; only
  `Chx1.html` (front matter, a known overflow) is wider than 320 px.
- MathML checked in `Ch14.S3.html`: hats as `<mover accent="true">` (A, p, x), psi_m* as
  `<msubsup>` with U+2217, angle brackets U+27E8/27E9, sums as `<munder>` with the index n,
  upright i, hbar.
