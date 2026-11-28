# Writer note: Section 14.1 The Schrödinger equation

Writer agent, 2026-11-14. Sandbox `sandboxes/s141` (short book, Part III). Files: `src/ch14_01.tex`,
`src/ch14_01_practice.tex`, `src/ch14_01_solutions.tex`, `compute/ch14/ch14_01.py` (writes
`compute/out/ch14_01.tex`, `figures/ch14_01_plane.{pdf,svg}`, `figures/ch14_01_stationary.{pdf,svg,csv}`).

## Storyline (written before drafting)

- **Question:** What equation do the waves of matter obey, and how does a wavefunction change in time?
- **Answer:** For a particle of mass *m* with potential energy *V*(*x*), −(*ħ*²/2*m*) d²*ψ*/d*x*² + *Vψ* = *Eψ*,
  built (not derived) from a standing wave and *p* = *ħk*. A free particle has the solutions e^{±i*kx*} with
  *E* = *ħ*²*k*²/2*m* for any *k*, written with complex numbers. In time, i*ħ* ∂*Ψ*/∂*t* = *ĤΨ* turns each
  solution into *ψ* e^{−i*Et*/*ħ*}, a stationary state whose |*Ψ*|² never changes although the particle moves.
- **Steps (one subsection each):**
  1. From a standing wave to an equation (Math note 1: second derivative of sin *kx*; the equation as a
     postulate; *Ĥ* named; the history sentence).
  2. Numbers with two parts (complex numbers taught in the text: i, Re and Im, the complex plane, conjugate,
     modulus, Euler's formula from the Taylor series, the unit circle, amplitude and phase; Figure 1; Quick
     example).
  3. A particle with no forces on it (Math note 2: derivative of e^{i*kx*}; *E* = *ħ*²*k*²/2*m*; traveling and
     standing waves; Worked example: a free electron of 1.0 eV, chosen).
  4. How a wavefunction changes in time (the time-dependent equation; why *Ψ* must be complex; one hedged
     comparison with Fick's second law; Math note 3 and the Derivation: separating time from position).
  5. States whose density stands still (*Ψ* = *ψ* e^{−i*Et*/*ħ*}, |*Ψ*|² constant; the one forward pointer to
     14.2; Figure 2; Common misconception; a sum of two stationary states is not stationary).
- **Entry:** the result itself. The lead displays the equation (labeled there, `eq-ch14-sch-tise`), says what
  each term is, that it is motivated and not derived, and that its solutions need complex numbers, which
  the section teaches. The first subsection then arrives back at that display. Kept as planned.

## Length

**3,422 words** by `tools/prose_stats.py` (inline math counted as one word, displays not counted) against the
target of 4,000 (5 pages × 800); within the ±20 percent band (3,200–4,800) but 14 percent below the target.
Why below: the scope is covered in full, and the section is display-heavy (16 displays, four of them
multi-line derivation steps, plus a Derivation box), which the word count ignores but the page count does
not. In print the section runs from page 4 (below the chapter opener) to the top of page 8 of the short
book, about 4.3 pages, close to the 5-page budget. More words would have been padding.
Prose stats: median sentence 20 words; 13 sentences under 10 words (3.8 per 1,000); 1 short paragraph
opener ("Converted to joules, the kinetic energy is X X.", an artifact of the tool: it is the first line
after `\step{Answer}` and has 13 real words); colons 1 (0.3 per 1,000); 1 short pair, also an artifact
(two display-split sentences in the Worked example). "hence" 2, "accordingly" 3, "Note that" 1, no
"notice", "very" or "really". No paragraph of running prose over six sentences (the Derivation's long
paragraph is counted as one by the tool because displays join it).

**Share of words before the main result:** the time-independent equation appears after 40 words (1 percent;
the entry is the result). The free-particle energy, Eq. 14.4, after 49 percent; the time-dependent
equation, Eq. 14.5, after 65 percent; the stationary state, Eq. 14.6, after 83 percent.

## First sentences of the paragraphs, in order

1. The matter waves of Section 13.4 obey one equation, and most of the rest of Part III solves it for one case after another.
2. The first term on the left stands for the kinetic energy, which it reads from how sharply the wavefunction bends, and the second term adds the potential energy.
3. We start from the simplest matter wave, a standing wave sin *kx*, where *k* = 2π/*λ* is the angular wavenumber (Section 13.1).
4. (Math note 1) By the chain rule (Eq. 0.4), the derivative of sin *kx* is *k* cos *kx* …
5. The rule d²*ψ*/d*x*² = −*k*²*ψ* links the shape of the wave to the momentum, because the de Broglie relation turns *k*² into *p*²/*ħ*².
6. The second derivative is also the right choice for a reason of symmetry.
7. A particle that feels a force also has a potential energy *V*(*x*), and its total energy is *E* = *E*_k + *V*.
8. Where *V* changes with position, the kinetic energy *E* − *V*(*x*) changes with it, and so does the curvature that the equation demands of *ψ*.
9. This argument makes the equation plausible, but it does not prove it.
10. The left-hand side of Eq. 14.1 appears so often that it has a name.
11. The simplest solutions of the Schrödinger equation, and every solution of the time-dependent equation later in this section, contain the number i, defined by i² = −1.
12. Because a complex number is a pair of real numbers, it can be drawn as a point in a plane … (Figure 14.1).
13. Reflecting the point in the real axis gives the complex conjugate, *z*\* = *a* − i*b*, …
14. (Quick example) For the chosen numbers *z*₁ = 3 + 4i and *z*₂ = 1 − 2i, the sum is 4 + 2i.
15. One complex number matters more than any other in quantum mechanics, the exponential of an imaginary number.
16. In the complex plane, the point e^{i*θ*} has the real part cos *θ* and the imaginary part sin *θ*.
17. Exponentials of imaginary numbers obey the same rule for exponents as real ones (Section 0.2).
18. The modulus and the angle are also the natural way to describe a wave at one point.
19. The simplest case of Eq. 14.1 is a free particle, one on which no force acts.
20. (Math note 2) The chain rule treats i*k* in e^{i*kx*} as a constant like any other …
21. Each of the four solutions gives the same energy, *E* = *ħ*²*k*²/2*m*, which is the kinetic energy *p*²/2*m* with *p* = *ħk*.
22. The complex solutions differ from the sine and the cosine in having a direction.
23. The sine we started from hence describes a particle whose momentum has the size *ħk* but no single direction.
24–28. (Example 14.1, A free electron of one electronvolt: problem, Method, Answer, check, Your turn.)
29. The time-independent equation says nothing about time, yet a moving electron is a process in time.
30. The factor i on the left means that *Ψ* cannot be a real function.
31. In form, Eq. 14.5 resembles Fick's second law of Section 12.2, a first derivative in time set against a second derivative in space.
32. A particularly useful kind of solution has its dependence on position and its dependence on time in separate factors, *Ψ* = *ψ*(*x*) *f*(*t*).
33. (Math note 3) If a function of *t* alone equals a function of *x* alone for every *x* and every *t*, both must equal one and the same constant.
34–35. (Derivation 14.1 From the time-dependent to the time-independent equation.)
36. Putting the two factors together, every solution of the time-independent equation becomes a solution of the time-dependent one, *Ψ* = *ψ* e^{−i*ωt*}.
37. The turning changes the real and imaginary parts of *Ψ* at every point, but not its modulus.
38. Followed at a single point, the turning is easy to picture.
39. A standing wave shows both halves of this statement at once (Figure 14.2).
40. For a traveling solution of the free particle, the turning has a visible result.
41. (Common misconception) Some students expect a particle in a stationary state to be at rest, since nothing about the state changes in time.
42. A sum of two stationary states with different energies *E*₁ and *E*₂ also solves the time-dependent equation, by superposition, but it is not itself stationary, because its two parts turn at different rates.

## Boxes, figures, practice

- Boxes (4): Quick example (complex arithmetic), Example 14.1 (`ex-ch14-sch-free`), Derivation 14.1
  (`der-ch14-sch-separate`), Common misconception (opener "Some students expect …"). No two of a type
  adjacent; the Derivation and the misconception are a subsection apart. Three Math notes.
- **Math note 3 sits in the text just before the Derivation box, not inside it.** No Derivation in the book
  nests a Math note, and a breakable `mathnote` tcolorbox inside the breakable `derivation` box is untested
  in both editions. The Derivation cites it ("by the Math note before this box"). Math notes are not
  numbered in print, so the text never says "Math note 2".
- Figure 14.1 `fig-ch14-sch-plane` (schematic, matplotlib, coordinates from the script; no CSV): *z* = 1.6 +
  1.2i chosen so that |*z*| = 2.0 and e^{i*θ*} = 0.80 + 0.60i sit on the same ray, which shows *z* =
  |*z*| e^{i*θ*} at a glance. Needs the editor's schematic review.
- Figure 14.2 `fig-ch14-sch-stationary` (computed, CSV): real part of sin *kx* e^{−i*ωt*} at *ωt* = 0, π/4,
  π/2, 3π/4 for the 1.0 eV electron, and |*Ψ*|² in a second panel. Labels outside the right edge; times as
  *ωt*, not as fractions of a period, because *T* is temperature in the book.
- Equation labels as suggested: `eq-ch14-sch-tise` (14.1), `-ham` (14.2), `-euler` (14.3), `-free` (14.4),
  `-tdse` (14.5), `-stationary` (14.6).
- Practice items P14.1–P14.6: `prc-ch14-sch-arith` (Math skill: complex arithmetic and angles),
  `-circle` (e^{i*θ*}e^{−i*θ*} = 1, e^{iπ}, multiplying by i), `-solutions` (Math skill: second derivatives;
  e^{*kx*} needs a negative energy), `-beams` (5.0 eV electron and proton), `-turn` (*ω* and turning time),
  `-realpart` (sin *kx* cos *ωt* is not a solution). Challenges C14.1–C14.3: `chl-ch14-sch-euler`
  (cos and sin from exponentials, double-angle formulas), `-beat` (two-state density oscillates at
  (*E*₂ − *E*₁)/*h*; 2.0 eV chosen, about 620 nm), `-step` (constant *V*₀ = 0.60 eV under the 1.0 eV
  electron). The packet's item on a bond-length wavelength was left out: it needs a bond length that is
  not in the registry, and six items already cover the section.
- Interactive that would help (not added, no `\tryit`): a slider for *ωt* moving the real and imaginary
  parts of a stationary state while |*Ψ*|² stands still (static equivalent: Figure 14.2), and a point
  moving round the unit circle with its cos *θ*, sin *θ* projections (static equivalent: Figure 14.1).

## Registry

- Used: `constants.h`, `e`, `m_e`, `m_p`, `c`; `history.schroedinger-equation-1926` (year 1926 from the
  `year` field, 1933 parsed from the statement and asserted). ħ = h/2π in the script. No value added.
- Chosen values, said so in the text: 1.0 eV (Example), 0.30 nm (Your turn), the complex numbers of the
  Quick example, of Figure 1 and of P14.1, 5.0 eV (P14.4–P14.5), 2.0 eV (C14.2), 0.60 eV (C14.3).
- **Registry numbers check (`work/ch13/flags_registry.json`, N1–N12), read before finalizing:** none
  touches the keys used here. N1 and N8 concern stored spectral-line wavelengths (air against vacuum,
  dropped trailing zeros), which this section does not use; N2–N7 and N9–N12 concern other entries.
  Recorded in the script's docstring; nothing to handle.
- Every printed result is computed from the printed (rounded) inputs, and the script asserts that each
  chain gives the same rounded result as full precision (Example, Your turn, P14.1, P14.4, P14.5, C14.2,
  C14.3). C14.3 computes λ directly from 0.0381 eV nm² rather than from a rounded *k*, because 2π/3.2 nm⁻¹
  would print 2.0 nm against the exact 1.94 nm.

## Notation (for the chapter batch, `spec/notation.md` §9 format)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *k* | angular wavenumber, 2π/*λ* | as 13.1; rate constant *k* is Part II only |
| *ω* | angular frequency, *E* = *ħω* | as 13.1/13.2 |
| *V*(*x*) | potential energy of the particle | volume *V* is Part I only; text says "potential energy" |
| *m* | mass of the particle; *m*_e electron, *m*_p proton | |
| *E*_k | kinetic energy, *p*²/2*m* | 13.4's proposal |
| *z* = *a* + i*b*; Re *z*, Im *z*; *z*\*; \|*z*\| | complex number, parts, conjugate, modulus | *a*, *b* (van der Waals) and *z* (collision frequency) are Parts I–II |
| *θ* | angle of a point in the complex plane, *z* = \|*z*\| e^{i*θ*} | radians |
| *θ*₁, *θ*₂ | two such angles (multiplication rule) | |
| *z*₁, *z*₂ | the two numbers of the Quick example | |
| *f*(*t*) | time factor in the Derivation | this section only; fugacity *f* is Part I |
| *E*₁, *E*₂ | energies of two stationary states | |
| *V*₀ | a constant potential energy (C14.3) | |

## Unsure, or for the editor

- "Reproduce the Balmer lines of Section 13.3" for the hydrogen levels of the Schrödinger equation is
  stated without a number (no registry value compares them); it is the chapter idea's claim in a clause.
- The comparison with Fick's second law ("the factor i turns the same curvature into a change at right
  angles in the complex plane, so that the wavefunction turns instead of decaying") is hedged as a
  resemblance not to be pushed far.
- "Potential energy" is defined with `\term` here (not a term in Chapters 0–12; 11.1 has
  "potential-energy surface"). If a 13.x writer also terms it, one should drop it.
- The one forward pointer is to Section 14.2 (|*Ψ*|² read as a probability density), as the packet asks.
  Back references to 13.1–13.4 are by section label only.
- Overfull boxes in the print log come from the stub openers of Chapters 19 and 20, not this section.

## Builds and checks (final, 2026-11-14)

- `build_figures.ps1` and the compute script run cleanly; every assert passes. Both figures rendered and
  inspected at 150–400 dpi; label collisions fixed (the e^{iθ} label got a leader line, the time labels
  of Figure 14.2 moved outside the right edge, and the corner tick label beside the 0 of |Ψ|² was
  dropped).
- Print: no undefined references; veraPDF `PASS ...\sandboxes\s141\book_print.pdf ua2`.
  `tools/column_gaps.py` on pages 10–14: 0 columns with a gap over 10 percent.
- HTML: "Conversion complete: No obvious problems"; the section page has 4 box titles and no leftovers.
  MathML checked in `Ch14.S1.html`: ħ as ℏ (40), upright i (94) and e (56) with no italic i or e, Re and
  Im, the hat on *Ĥ* as an accent `mover`, *ψ*\* asterisks present, no `ltx_ERROR`.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch14\.S1|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  19 pages, 76 runs, **0 violations**. Only `Chx1.html` (front matter, the known overflow) is wider than
  320 px. The first run found the practice and solutions pages too wide because of six long inline
  chains; they are now split at relation and operation signs, with balanced brackets in every math
  piece (an unbalanced split gave LaTeXML parse warnings, since removed).
- The browser pane was at its tab cap for about 20 minutes (other agents' tabs); I waited and used my own
  tab, closed afterward. `axe.min.js` was removed from `html/`.
