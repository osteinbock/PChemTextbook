# Writer note: Section 18.1 Variation and perturbation: two ways to approximate

Writer agent (claude-opus-5-5), 2026-11-14. Sandbox `sandboxes/s181`, prompt `work/prompts/writer_common_v4.md`.

## Storyline (written before drafting)

- **Question:** When the Schrödinger equation cannot be solved exactly, which is nearly always, how do we
  still get reliable energies?
- **Answer:** Two methods. The variation principle: any trial function gives an energy at or above the true
  ground-state energy, so the lowest energy a family of functions reaches, over one parameter or over the
  coefficients of a combination (the secular equations), is the best estimate that family allows. Perturbation
  theory: when the problem differs from a solved one by a small extra term, each level shifts, in first order,
  by the average of that term over its unperturbed function.
- **Entry (the result itself):** a parabola, the crudest guess that vanishes at both walls of a box, gives the
  box's ground-state energy within 1.3 percent, and no guess at all can come out too low. The second paragraph
  says why approximations are needed (exactly solvable problems separate; a second electron does not) and names
  the two methods, so the reader knows the plan by the end of the first page.
- **Steps (one subsection each):**
  1. *An energy that can only be too high.* The trial energy as an expectation value; the bound; Math note on an
     upper bound; the picture (a mixture of eigenstates cannot average below the lowest); the parabola's two
     integrals; Derivation of the bound from an expansion in eigenfunctions.
  2. *The best member of a family.* A parameter; Math note on minimizing; Worked example (a Gaussian for
     hydrogen, 15.1 percent high); Figure 1; the misconception that a good energy means a good function.
  3. *Mixing two functions.* Linear trial function of two orthonormal box functions; minimizing over both
     coefficients gives the secular equations; eliminating c2/c1 gives a quadratic; two limits; the sloped box
     with ΔV = 2E1 as the example, its lower root just above the exact energy.
  4. *A small change, averaged.* First-order energy as the average of the extra term (an energy of the
     unchanged function, hence a trial energy for the ground state); Math note on keeping the first-order term;
     the sloped box (every level up by ΔV/2, transitions unchanged), second order named and shown only by number,
     the error of first order shrinking as ΔV²; the oscillator's cubic term vanishing in first order.
  5. *Which method when.* One paragraph, a claim with its reason, ending on the one forward pointer (18.2).

## Files

- `sandboxes/s181/src/ch18_01.tex`, `ch18_01_practice.tex` (6 practice items, 3 challenges), `ch18_01_solutions.tex`
- `sandboxes/s181/compute/ch18/ch18_01.py` → `compute/out/ch18_01.tex`, `figures/ch18_01_energy.{pdf,svg,csv}`

## Length

`tools/prose_stats.py`: 3,019 words of running prose and boxes (it counts each inline formula as one word and
leaves out displays), against the target of 3,200 (range 2,560–3,840). The section covers the outline's whole
scope; I stopped there rather than pad. The packet's split was roughly kept (why approximate about 200 words;
variation principle with Derivation and parabola about 800; one parameter with Math note, Worked example,
Figure 1 and misconception about 900; linear trial functions about 650; perturbation about 650; which method
when about 130). Median sentence 20 words; short sentences 1.3 per 1,000; short paragraph openers 0; colons
2 (0.7 per 1,000).

## Paragraph first sentences, in order (final text; math abbreviated)

1. A parabola that vanishes at both walls is about the crudest guess we can make for the ground state of a particle in a box.
2. Approximations are needed because the problems solved exactly so far are special.
2a. Nearly every problem in chemistry is of this kind, and two approximations serve almost everywhere.
3. Any function that is continuous, obeys the boundary conditions of the problem and can be normalized is an acceptable trial function, whether or not it solves the Schrödinger equation.
4. (Math note) An inequality such as Eq. 18.2 makes every trial energy an upper bound to E0, so all trial energies lie on one side of the unknown true value.
5. The reason for the bound is easy to state in words.
6. The parabola of the opening paragraph shows the principle at work on a problem whose answer we know.
7. (Derivation 18.1) We assume two results of Section 14.3 for the Hamiltonian, a Hermitian operator.
8. A single guess gives a single bound, whereas a family of guesses gives a whole set of them.
9. (Math note) To find the minimum of a function E(α), we set dE/dα = 0 and solve for α, …
10. (Example 18.1) The ground-state wavefunction of the hydrogen atom is proportional to e^{−r/a0}. / Method: the kinetic and potential energies of the Gaussian are integrals … / Answer: by the power rule … / Your turn.
11. The whole family of Gaussians appears in Figure 18.1, where the energy falls and rises again as α grows.
12. (Misconception) It is tempting to think that a trial function whose energy comes close to the true energy must also be close to the true wavefunction everywhere.
13. A second way to build a family keeps the shapes fixed and varies how much of each enters.
14. The energy now depends on two variables, and at its minimum the slope against each of them, with the other held fixed, is zero.
15. Two limits show what the roots mean, both for the energies and for the mixture.
16. A box whose floor slopes puts the method to work.
16a. The second function is not an arbitrary choice, because the tilt mixes ψ1 only with functions of the opposite symmetry about the center.
17. For a tilt chosen as ΔV = 2E1, the matrix elements are … and the roots are E− = 1.9574E1 and E+ = 5.0426E1.
18. The sloped box is also a problem that differs from a solved one by a small extra term.
19. (Math note) Writing an energy as E_n^(0) plus a correction proportional to the size of the perturbation, … is an expansion in a small quantity.
20. For the sloped box Ĥ^(1) = ΔV x/L, and Eq. 18.5 is the average already found for the diagonal elements, E_n^(1) = ΔV/2 for every n.
20a. The change appears only in the second-order correction, which we name here but do not develop.
21. As the perturbation shrinks, the first-order result approaches the exact one.
22. Symmetry can make a first-order correction vanish altogether, as an oscillator with a small cubic term shows.
22a. Every oscillator wavefunction is even or odd, so its square is even, while x³ is odd.
23. The two methods answer different questions, and the choice follows from what we know about the problem.
23a. Perturbation theory needs a solved problem and a small extra term, and it gives no bound.

(The misconception box is now two paragraphs; its second opens "The best Gaussian misses the energy by 15.1%, yet
the probability density it puts at the nucleus is only 0.24 of the true value.") Paragraphs over six sentences
remain only where display equations sit inside one paragraph (the parabola, the secular equations, the
Derivation and the Answer of Example 18.1).

**Share of words before the main result:** the variation principle (Eq. 18.2) appears after 332 of 2,987 words
(11 percent); its first number (the parabola, 1.3 percent) is in the first paragraph. The second main result,
the first-order energy (Eq. 18.5), appears at about 72 percent, after the linear trial functions, as the
storyline orders it.

## Choices and things I was unsure about

- **Worked example:** the hydrogen Gaussian (packet's first choice), not the oscillator with 1/(1 + αx²). It
  gives the more instructive gap (15.1 percent, against 1.3 percent for the box parabola) and a clear physical
  reason (cusp and tail), and it feeds the misconception. The oscillator Gaussian is P18.1 (exact minimum).
- **Misconception (opener "It is tempting to think that …", as assigned):** besides the packet's density at the
  nucleus (0.24 of the true value) and the parabola's 6.3 percent shortfall of density at the center of the box,
  I added that the best Gaussian's mean distance from the nucleus is exactly 1.5 a0, the exact 1s value (checked
  analytically and numerically in the script). It shows that some properties come out right and others badly,
  and that the energy does not reveal which. The packet's "so a good energy does not guarantee a good … size"
  stays true as a general statement; the editor may cut the mean-distance sentence if it seems to muddy the box.
- **Sloped-box numbers:** the text example uses ΔV = 2E1 (chosen); C18.3 uses ΔV = E1 and 10E1 (the packet
  suggested E1 and 4E1; at 4E1 first order is still within 6 percent, while 10E1 shows second order overshooting
  below the exact energy and the secular root staying above it, which is the challenge's point). The limiting-case
  sentence compares the first-order error at ΔV = E1 and 2E1 (ratio 3.98).
- **"Exact" sloped-box energies** come from diagonalizing 60 box functions in the script (checked against 120);
  the text says only "a calculation with many box functions" and adds one sentence that adding functions can only
  lower the lowest root and converges to the true energy.
- **Second order:** named as a term, with the two-level number −(0.1801ΔV)²/(E2 − E1) shown only numerically,
  as the packet asks; one sentence says it is always negative for the ground state (levels pushed apart).
- **First order as a bound for the ground state:** I added one sentence that E0(0) + E0(1) is a trial energy, so
  first order can only overestimate the ground-state energy. This links the two methods and is exact.
- **Determinants:** none; the condition is obtained by eliminating c2/c1 (Decision 3). The word "secular equation"
  appears once for the quadratic, as the packet allows. No overlap integral (orthonormal functions only).
- **"Which method when"** is its own short subsection (one paragraph), as the packet's suggested headings list it;
  it could equally be the last paragraph of "A small change, averaged". It names one application of each method
  (a molecule's ground-state energy; the shift of levels in an applied field) without numbers.
- **Forward pointers:** one, to Section 18.2 (helium), delivered there. The pointer to C18.3 inside the text is a
  pointer to a challenge, not to a later section.
- **Symbols (Chapter 18 batch for notation.md §9):** ψ_trial, E_trial, E_0 (with the clause that for the box it is
  15.1's E_1); α as the Gaussian exponent (also e^{−αx²} in P18.1); c_1, c_2 and c_n (expansion coefficients in the
  Derivation); H_11, H_12, H_22, H_ij; Ĥ^(0), Ĥ^(1), E_n^(0), E_n^(1), ψ_n^(0); ΔV for the rise of the sloped floor
  and for the step height in P18.5; E_± for the two roots of the quadratic (new, propose); in C18.2, f_1, f_2,
  T_ij, S_ij and c for that challenge only (S_ij is an overlap integral of two non-orthogonal polynomials there;
  notation.md lists S as the overlap integral in Part III, so this agrees; the text itself has no overlap).
  The box and oscillator forms are the outline's (L, m, E_n = n²h²/(8mL²), k_f, ω); the chapter reader reconciles
  them with 15.1 and 15.3.
- **Terms (\term):** trial function, variation principle, upper bound, variational parameter, linear trial
  function, secular equations, perturbation, perturbation theory, first-order correction, second-order
  correction.
- **Assumed from parallel sections (not yet written):** 14.3 gives Hermitian operators, orthonormal
  eigenfunctions, expansions, expectation values as averages of measurements; 15.1 writes E1 = h²/(8mL²) and
  sine functions with |ψ_n|² symmetric about the center; 15.3 gives the Gaussian ground state and says every
  oscillator function is even or odd; 17.1 gives e^{−r/a0}, a0 and E_h with ħ²/(m_e a0²) = e²/(4πε0 a0) = E_h.
  The chapter reader should check these against the drafts.
- **Interactive (not added):** a slider for α that redraws e^{−αr²} against the exact 1s function and moves a
  point along E(α); static equivalent Figure 18.1.
- No In practice, no A look back, no historical image (no sourced history; methods are not named after people).

## Registry

No values added. The script reads constants h, m_e, e, a_0, E_h from the sandbox registry. **Registry numbers
check (`work/ch17/flags_registry.json`, N1–N12):** all twelve findings concern entries this section does not read
(μ_B/g_e sign convention, H and D Balmer shells, Li I sources, Lyman A values, HDEL, He I and Hg I conditions,
Stern–Gerlach history, the atomic_data group and bond lengths); the constants read here were verified by that
check without a finding. Nothing to handle; the script's docstring says so.

## Builds and checks (2026-11-14, final)

- `build_print.ps1`: no undefined references; veraPDF
  `PASS ...\sandboxes\s181\book_print.pdf ua2`. The only overfull boxes are in the Chapter 19 opener stub (not
  mine). Section on PDF pages 14–17 (printed 8–11), practice and challenges pages 17–18, solutions page 21.
- `tools/column_gaps.py --pages 14-18`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch18\.S1|Ch18|Ch18\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages,
  76 runs, **0 violations**; at 320 px only Chx1.html (known front-matter page) is wider than the screen. The first
  audit found Ch18.S1 and the Chapter 18 solutions wider than 320 px; fixed by setting the Derivation's first
  align with the integral on its own line, writing Eq. 18.4 as (H11 − E)(H22 − E) = H12², and splitting long
  inline chains at relation signs (two in the text, four in the solutions).
- MathML alt text reads E_trial, E_n^(1), H_12, \geq and the integrals as intended. The figure SVG loads; the
  figure was rendered and inspected (labels moved twice to keep them off the curve).
- prose_stats: 3,019 words, median sentence 20 words, 4 short sentences (1.3 per 1,000), 0 short paragraph
  openers, 2 colons (0.7 per 1,000). "hence" once, "accordingly" four times, no "notice", "very" or "really",
  no paragraph over six sentences, no sentence opening with a cross-reference, no number of 10,000 or more.
- Every printed number comes through `\val{s181-…}`; no unused or missing keys. Printed results follow from
  printed inputs (marked "from printed" in the script).
