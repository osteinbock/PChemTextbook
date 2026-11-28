# Writer note: Section 15.3 Quantized vibration

Writer agent (claude-opus-5-5), sandbox `sandboxes/s153`, 2026-11-14.

## Storyline (written before drafting)

- **Question.** How does a quantum spring vibrate, and why does a molecule keep vibrating even at
  absolute zero?
- **Answer.** A parabolic well allows only the energies (v + 1/2)hν: equal steps that start half a
  step above the bottom of the well, with bell-shaped wavefunctions that reach past the classical
  turning points. For a diatomic molecule the frequency follows from the force constant of the bond
  and the reduced mass of the pair, so every bond keeps a zero-point energy and a zero-point stretch,
  and H2 and D2, held by the same bond, keep different amounts of it.
- **Entry.** A puzzle (the packet's): H2 and D2 have the same electrons and equally stiff bonds,
  yet D2 vibrates more slowly by a factor close to 2^(1/2) and keeps less vibrational energy even at
  absolute zero. The lead says that the section goes from the classical spring to a quantum ladder
  and back to real molecules, where the puzzle is resolved. (15.1 opens with dye colors, 15.2 with
  history; this entry differs from both.)
- **Steps, one subsection each (six):**
  1. *A spring recalled*: Hooke's law, force constant, ω = (k_f/m)^(1/2) with Math note 1, energy
     and turning points; the parabola at the bottom of any smooth well (Taylor series, 0.3).
  2. *Two atoms move as one mass*: the reduced mass; ω = (k_f/μ)^(1/2); light atom on a heavy one.
  3. *A ladder of equal steps*: E_v = (v + 1/2)hν, Einstein's steps (13.3) plus the zero-point
     energy (15.1's term); Derivation "Checking the lowest state".
  4. *A bell that reaches past the turning points*: ψ0 normalized (Math note 3), ψ1, ψ2, Hermite
     polynomials, nodes, parity (Math note 2), ⟨x⟩ = 0; Figure 1; probability beyond the turning
     points (16 percent) in the classically forbidden region (15.2); the classical density and the
     correspondence at large v, Figure 2.
  5. *Molecules that never stop vibrating*: Worked example HCl (k_f, zero-point energy, zero-point
     stretch, period); Table 1 of eight molecules; hν against k_BT at 298 K; why N2's vibration
     takes up little energy (2.3).
  6. *Same spring, different masses*: H2 against D2 (the entry's puzzle resolved), and the Common
     misconception that D2's lower frequency means a weaker bond.

The packet's §10 plans seven subsections; I merged "A bell and its relatives" and "Beyond the
turning points" into step 4, as the packet's own storyline does, so that each subsection is one step.
Subsection headings: A spring recalled; Two atoms move as one mass; A ladder of equal steps; A bell
that reaches past the turning points; Molecules that never stop vibrating; Same spring, different
masses (none of the packet's titles to avoid).

## Paragraph first sentences, in order (boxes marked)

1. Hydrogen and deuterium molecules hold their atoms with the same two electrons, and their measured
   vibrations show that their bonds are equally stiff, to within 0.14%.
2. Both facts follow from one model, the quantum version of a mass on a spring.
3. *A spring recalled.* A weight on a spring, pulled a small distance from its position of rest and
   let go, feels a force back toward that position, and the force grows in proportion to the distance.
4. Newton's second law, mass times acceleration equals force, turns Hooke's law into an equation of
   motion for a weight of mass m.
5. [Math note] In cos ωt the angular frequency ω counts radians per second, while the frequency ν
   counts complete cycles per second.
6. The energy of the swinging weight is the sum of its kinetic energy and its potential energy.
7. At x = ±x_tp the weight stops and reverses, and all its energy is potential.
8. A chemical bond is not a spring, but near the bottom of its potential-energy curve it behaves like one.
9. To see how the well looks near its bottom, we expand the potential energy V(r) about the minimum
   with the Taylor series of Eq. 0.11.
10. *Two atoms move as one mass.* In a vibrating molecule both atoms move, not one weight against a
    fixed wall.
11. The limiting cases of Eq. 15.2 show which of the two atoms does most of the moving.
12. *A ladder of equal steps.* The quantum oscillator is a particle of mass μ in the potential energy
    of Eq. 15.1.
13. The levels form a ladder with rungs equally spaced by hν.
14. The lowest level, E_0 = ½hν, is the zero-point energy of the oscillator, and no oscillator can
    give it up.
15. Everyday springs show none of this, because their steps are far too small to notice.
16. [Derivation 15.1] We assume the parabolic potential and a particle of mass μ, and we test the
    trial function ψ = e^(−ax²).
17. *A bell that reaches past the turning points.* The wavefunctions are best written with the
    scaled displacement y = x(μω/ħ)^(1/2).
18. [Math note] The function e^(−y²) is a Gaussian, the bell of Section 12.2, centered at zero.
19. The constant in front of Eq. 15.5 makes the total probability 1.
20. Each wavefunction is a polynomial in y of degree v times the same Gaussian.
21. The polynomial and the Gaussian divide the work of shaping each wavefunction between them.
22. Figure 15.1 shows the wavefunctions up to v = 4 on their levels.
23. [Math note] A function with f(−y) = f(y) is even; a function with f(−y) = −f(y) is odd.
24. The parity of the wavefunctions gives two results about the oscillator without any calculation.
25. Each wavefunction in Figure 15.1 continues past the parabola, into the classically forbidden
    region of Section 15.2.
26. In the ground state the probability of finding the oscillator beyond its turning points is 16%.
27. A classical spring has a probability density too, set by how long it lingers in each stretch of
    its swing.
28. At high levels the quantum density comes to resemble the classical one, as Figure 15.2b shows
    for v = 15.
29. *Molecules that never stop vibrating.* Real molecules supply the numbers through the
    vibrational constants measured from their spectra.
30. [Example 15.1] How stiff is the bond in HCl, and how far does it stretch at absolute zero?
31. The same steps for eight diatomic molecules give Table 15.1.
32. The last column compares one vibrational step with the thermal energy k_BT.
33. Nitrogen, with a ratio of 11.4, is the case of Section 2.3, whose stiff bond hardly takes up
    energy as the gas is warmed.
34. *Same spring, different masses.* With the reduced mass and the ladder of levels in hand, we can
    resolve the puzzle of the two hydrogen molecules.
35. The reduced masses, by contrast, differ by a factor of 1.998.
36. [Misconception] A common reading of the lower vibrational frequency of D2 is that its bond is
    weaker than that of H2.

**Share of words before the main result.** The main result, Eq. 15.4 (E_v = (v + ½)hν), first
appears after 1,201 of 3,689 words, 33 percent (the entry, the classical spring and the reduced mass,
which the result needs). The lead states the result in words on the first printed page.

## Files

- `sandboxes/s153/src/ch15_03.tex` (section), `ch15_03_practice.tex` (6 practice items, 3
  challenges), `ch15_03_solutions.tex` (9 full solutions).
- `sandboxes/s153/compute/ch15/ch15_03.py` writes `compute/out/ch15_03.tex` (every `\val{s153-…}`),
  `figures/ch15_03_levels.{pdf,svg,csv}` and `figures/ch15_03_classical.{pdf,svg,csv}`.
- Labels: `sec-ch15-oscillator`; `eq-ch15-osc-potential` (15.1), `eq-ch15-osc-mu` (15.2),
  `eq-ch15-osc-omega` (15.3), `eq-ch15-osc-energy` (15.4), `eq-ch15-osc-psi0` (15.5);
  `der-ch15-osc-ground`; `ex-ch15-osc-hcl`; `fig-ch15-osc-levels`, `fig-ch15-osc-classical`;
  `tab-ch15-osc-molecules`; `prc-ch15-osc-{isotope,nitrogen,hf,iodine,co,parity}`,
  `chl-ch15-osc-{first,virial,classical}`. (In the short book 15.1 and 15.2 are placeholders, so
  these numbers will shift when their equations and figures arrive.)

## Length

3,689 words by `tools/prose_stats.py` (target 4,000; range 3,200–4,800), about 92 percent of the
target. In the short book the section runs from page 5 (below the chapter opener) to the middle of
page 9, plus the full-width Table 15.1 at the top of page 10: about 4.7 pages with two figures.
Prose statistics: median sentence 19 words, 3.3 short sentences per 1,000 words, 0 short paragraph
openers, 1 colon (0.3 per 1,000 words), no paragraph over six sentences, no sentence over 40 words
outside displays; "hence" twice, "accordingly" four times, no "notice", "very" or "really". I covered every item of the outline's scope
and the packet's §10 and added, where they serve a step, the curvature argument for why a
wavefunction cannot stop at a turning point, the laboratory spring (why everyday springs show no
steps), the share of the stretch carried by the hydrogen atom of HCl, and the zero-point stretches of
H2 and D2. Further additions would have been padding or would have taken content that belongs to
later chapters (anharmonicity, isotope shifts in spectra, bond dissociation energies), so I stopped
short of 4,000.

## Registry numbers check (`work/ch15/flags_registry.json`) and the registry note

- **N6 (D2's 3115.50 stored as 3115.5):** handled in the script. `WN_TEXT`/`WN_DIGITS` give every
  stored harmonic wavenumber its printed significant figures (D2 six), checked by an assertion against
  the stored float; the text prints "3115.50" (P15.1). Every derived value is printed to four
  figures, so nothing depends on the lost zero. H2's `B_e` (the other affected value) is not used.
- **N4** (nuclides group note): no effect on any number here; left to the editor.
- **N1, N2, N3, N5, N7, N8:** belong to 15.2 and 16.3 or to history entries I do not use.
- **WebBook "Z" flags (HF, N2, O2, I2):** every calculation in the running text and the Worked
  example uses HCl, CO, H2 and D2 only. The flagged four appear in Table 15.1 and in three practice
  items (HF, N2, I2), as the packet suggests; the registry check verified their stored values against
  the WebBook rows. The table carries no source note (formatting.md §8).
- **Harmonic against anharmonic:** ν from the harmonic wavenumber; the stored anharmonic constants
  appear once, as "the zero-point energy of the real well is 0.9% lower" for HCl (script: G(0) =
  1482.30 against 1495.47 cm⁻¹). The harmonic wavenumber is never called the observed frequency.

**Registry values added:** none. One chosen illustration, not data: a 100 g weight on a
10.0 N m⁻¹ spring pulled 1.0 cm (marked "chosen" in the script), to show why everyday springs show
no steps.

## Rounding notes

- Chains in the Example and the solutions use printed values: m_u is printed as 1.6605 × 10⁻²⁷ kg
  (five figures) so that 0.9796 u, 0.9571 u and 6.856 u convert consistently; h, ħ, hc, N_A at four
  figures; k_B as the exact 1.380649 × 10⁻²³ J K⁻¹ (k_BT at 298 K then prints 4.114 × 10⁻²¹ J both
  ways). Assertions check that each printed result equals the full-precision result at the printed
  figures.
- The H2–D2 zero-point difference is printed as 7.70 kJ mol⁻¹, the difference of the printed table
  entries 26.33 and 18.63 (the full-precision difference is 7.690; both give 7.7 at two figures,
  which is what the lead prints).
- Room temperature is 298 K (25 °C), as the packet asks; k_BT is computed at 298 K, not 298.15 K.

## Notation used that is not in spec/notation.md (for `work/ch15/notation_proposals_ch15.md`)

k_f (force constant), ω (angular frequency, rad s⁻¹), x (displacement, x = r − r_e), r and r_e,
x_tp (classical turning point), y = x(μω/ħ)^(1/2) (scaled displacement), F (restoring force, in
Hooke's law only), E_v and ψ_v, v (vibrational quantum number, Part IV's symbol used first here),
m_u (atomic mass constant), m_1, m_2 and x_1, x_2 (masses and positions of the two atoms in the
reduced-mass derivation), a (width constant inside the Derivation box only), ⟨x⟩, ⟨x²⟩, ⟨V⟩
(expectation values, 14.3's notation). No symbol for the Hermite polynomials (named in words only).
No bare k, no speed v (velocity written as dx/dt), no period symbol (written 1/ν), no θ_vib, no ω_e.

## Things I was unsure about

- **Einstein (13.3):** I wrote that the quantum oscillator has exactly Einstein's steps and adds a
  lowest level half a step up, "an offset that shifts every level alike and so leaves every step,
  and with it Einstein's account of how a solid takes up heat, unchanged." This is a statement about
  the model's physics, not about the 1907 paper, and no year is printed.
- **Zero-point energy and uncertainty:** one sentence gives the uncertainty-principle reason
  (Section 14.4). If 15.1 gives the same argument for the box, the chapter reader may want to shorten
  mine to a pointer.
- **"Classically forbidden region"** is cited to 15.2 and not termed; **zero-point energy**, **node**
  and **correspondence principle** are cited to 15.1 and not termed. Terms defined here: Hooke's law,
  force constant, turning points, harmonic oscillator, reduced mass (11.1 used it without the term),
  Hermite polynomials.
- **Born–Oppenheimer** is not named; the misconception's reply and the last subsection describe "the
  standard approximation, in which the electrons adjust at once to every position of the much
  heavier nuclei".
- **The figure 2 densities** are plotted per unit y (the y axis label is "Probability density"
  without units); the text quotes 0.56 against 0.32 "in units of y".
- **Section 4.4** is cited once (crystal atoms keep vibrating at absolute zero).
- **Forward pointers:** none. The packet's "spectra in Chapter 22" is not printed.

## Builds and checks (sandbox s153, 2026-11-14)

- `build_figures.ps1`: both figures rendered and inspected as PNG; labels moved twice to clear the
  curves (Figure 15.2 labels; "potential energy" placed inside the well in Figure 15.1).
- `build_print.ps1`: `PASS …\sandboxes\s153\book_print.pdf ua2`; no undefined references; no
  overfull box from this section (the two in the log are from the Chapter 19 and 20 opener stubs).
- `tools/column_gaps.py --pages 5-12`: 0 columns with a gap over 10 percent.
- `build_html.ps1`: "Conversion complete: No obvious problems" (after one fix: a display line that
  began with `\times\int` left LaTeXML's math parser unmatched; rewritten).
- axe (`audit_all.js`, FILTER `/^(Ch15\.S3|Ch15|Ch15\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages,
  76 runs, **0 violations**; at 320 px only `Chx1.html` (front matter, known) is wider than the
  screen. The first audit found `empty-table-header` (table row headers holding only math, and a
  math-only column header; now "H$_2$" and "Ratio hν/k_BT") and 320 px overflow from six wide
  displays in the section and solutions; all were split into aligned lines or separate math pieces.
  `axe.min.js` removed afterward.
- MathML checked in the HTML: k_f is msub(k, f), x_tp msub(x, tp), (v + ½)ħω and e^(−y²/2) as
  expected.

## Interactive (not built; no `\tryit`)

Candidate: a slider for v (0 to about 20) that redraws |ψ_v|² against the classical density
1/[π(y_tp² − y²)^(1/2)], marks the turning points ±(2v + 1)^(1/2), shades the forbidden region and
reports the probability beyond the turning points (16% at v = 0, 11% at v = 1, 5% at v = 15). Its
static equivalent is Figure 15.2.

## Boxes

Derivation 15.1 "Checking the lowest state", Example 15.1 (HCl, Your turn CO), Common misconception
(opened "A common reading of …", differing from 15.1's "Some students" and 15.2's "It is tempting"),
three Math notes (ω = 2πν; the Gaussian's area; even and odd functions). No In practice box, no
historical image.
