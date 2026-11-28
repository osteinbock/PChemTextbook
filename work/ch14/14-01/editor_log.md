# Editor log: Section 14.1 The Schrödinger equation

Editor agent, 2026-11-14. Sandbox `sandboxes/s141`; files edited: `src/ch14_01.tex`,
`src/ch14_01_practice.tex`, `src/ch14_01_solutions.tex`, `compute/ch14/ch14_01.py` (figures and
values regenerated). Rule files, packet, agents/README.md, editor.md, book map, the Chapter 13–14
registry notes and registry check read in full; the 13.4 draft read for the overlap and pointer
flags. No registry entry added; C14.2 now reads `species.H.balmer_lines_nist_handbook` (H-alpha).

## Root fixes (orchestrator's list), in one place each

- **Why complex numbers.** Key idea, lead and the opening of "Numbers with two parts" now say that
  waves traveling in one direction and every time-dependent wavefunction need i (no longer "the
  simplest solutions"). "Bookkeeping" is gone; the one reason is given in the time-dependent
  subsection (a real Ψ makes the left side imaginary and the right side real), followed by one
  sentence: optional shorthand for a sound wave, "not a convenience but rather a necessity" for a
  wavefunction.
- **Worked example replaced.** Example 14.1 is now "An electron wave in a region of higher potential
  energy": ħ²/2m_e converted from J m² to eV nm² step by step (unit step and the exact electronvolt
  of 0.1 shown), k and λ of a 1.00 eV electron outside and inside a 0.75 eV region (k halves, λ
  doubles), and the check by substitution into Eq. 14.1 with V₀. Your turn: the V₀ that triples
  the wavelength (0.889 eV). Nothing in it repeats 13.4. The old C14.3 (same physics) is merged into
  it and removed. P14.4 is now a 2.0 eV photoelectron in a field-free drift tube (Euler form of
  e^{−ikx}, k from Eq. 14.4, real and imaginary parts at a point); no wavelengths, protons or mass
  ratios.
- **Pointer to 13.4** ("k² of 26 nm⁻² … for slow electrons") dropped; the reason for a
  nanometer is now ħ²/2m_e of a few hundredths of an eV nm².
- **Steps for a weak student:** the angle of a complex number (tan θ = b/a, the calculator's
  arctangent, the quadrant correction, negative angles); the substituted series line and the sine's
  θ⁵ and cosine terms from the derivative patterns at zero; e^{−ikx} = cos kx − i sin kx with the
  even/odd reason and "the sine times the constant 2i"; "each multiplied by a constant" in the
  superposition sentence; the 0.0381 eV nm² conversion.

## One row per flag

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | constant V gives a sine only for E > V | "Where V is constant and smaller than E … a sine; where a constant V is larger than E, a real exponential takes its place (P14.3)" |
| S2 | accept | the continuum starts at V far away, not at min V | "the equation has solutions for a continuous range of energies" |
| S3 | accept | bookkeeping contradicted "necessity" | bookkeeping sentences cut; classical/quantum contrast moved to the time-dependent subsection |
| S4 | accept | Fick comparison implied packets do not spread | comparison now made for a sine-shaped profile (decays under Fick, turns under Schrödinger) |
| S5 | accept | turning rate depends on the zero of energy | turning sentence cut from the misconception box; one "Note that" sentence where 4.14 fs is given |
| S6 | accept | pointer to 13.4 not delivered | example rewritten; pointer dropped (see root fixes) |
| S7 | accept | text itself solves with sin kx | key idea, lead, subsection opener reworded |
| S8 | accept | 5 eV proton surface probe unbacked | P14.4 replaced (photoelectron in a drift tube) |
| S9 | accept | nonrelativistic condition never stated | one clause where E_k = p²/2m enters, citing 13.4 |
| S10 | accept | P14.4(c) repeated 13.4's proton comparison | P14.4 replaced |
| N1 | accept | 13.4 gives about 1400 nm⁻², not 26 | clause dropped |
| N2 | accept | 1836 vs printed masses | moot: item and key removed with the old P14.4 |
| N3 | accept | 2 × 1.2 ≠ 2.5 | long description: "spanning two wavelengths … to about 2.5 nanometers", wavelength 1.23 nm |
| N4 | accept | 0.40 eV precision, unit on one term | C14.3 merged into the Example; now 1.00 eV − 0.75 eV = 0.25 eV with units on all terms |
| N5 | accept | 1 eV is exact | "The electronvolt is exactly 1.602176634 × 10⁻¹⁹ J (Section 0.1); dividing by 1.602 × 10⁻¹⁹ J …, four figures being enough here" |
| N6 | accept | value typed in a title | new title has no number |
| T1 | accept | "simplest solutions contain i" | as S7 |
| T2 | accept | bookkeeping vs necessity | as S3 |
| T3 | accept | "previous subsection" wrong target | "complex numbers … not a convenience but rather a necessity" |
| T4 | accept | "last subsection" ambiguous forward pointer | sentence deleted |
| T5 | accept | surplus internal forward pointers | "the property that the last part needs" deleted; "found below" cut; "later in this section" gone with T1 |
| T6 | accept | "multiplying out brackets" is British | "expanding a product" (text), "Expanding the product/square" (solutions); "bracket" gone with the rewritten Euler passage |
| T7 | accept | German word order | "the larger k is, the more sharply it curves" |
| T8 | accept | appositive chain | split into two sentences |
| T9 | accept | an electron is not a process | "the motion of an electron happens in time" |
| T10 | accept | "this statement" had no antecedent | "shows both at once, a wavefunction that turns and a density that stands still" |
| T11 | accept | a family, not one number | "One kind of complex number" |
| T12 | accept | "easy", "simple" | "the turning traces a circle in the complex plane"; "one observation about functions of two variables" |
| T13 | accept | reason given twice | merged into one sentence with "linear in ψ" (also P3) |
| T14 | accept | Chapter 0 aside in the lead | cut (with T1) |
| T15 | reject | the term-by-term expansion is the step a weak student needs, and P14.1 no longer practices products | none |
| T16 | accept | fragment label, bare y label | "same at every time" (two lines); y axis "Density, \|Ψ\|²" |
| T17 | accept | k² not reported by 13.4 | resolved with S6 |
| T18 | accept | the recipe gets the name | "The recipe on the left-hand side … has a name" |
| T19 | accept | double "of" | "two waves running in opposite directions, as in Section 13.1" |
| P1 | accept | angle never taught | three sentences on tan θ = b/a, arctan and quadrants; the figure's 0.64 rad shown as arctan(1.2/1.6) |
| P2 | accept | substitution and series not shown | substituted series as a display; sine's next term and the cosine series from the derivative patterns at zero |
| P3 | accept | e^{−ikx} identity and constant multiples | identity with the even/odd reason; "the sine times the constant 2i"; "each multiplied by a constant" |
| P4 | accept | "last subsection" | as T4 |
| P5 | accept | 0.0381 conversion, "small", 13.4 pointer | conversion shown in the Example; reason restated; pointer dropped |
| P6 | accept | Example, Your turn and P14.4 repeat 13.4 | replaced (see root fixes) |
| P7 | accept | P14.1, P14.2 bare math | P14.1: values of a computed wavefunction at two grid points (conjugate, modulus, \|Ψ\|² ratio, angles); P14.2: the stationary-state factor at a quarter and half turn applied to those values |
| P8 | accept | negative-energy e^{kx} unexplained | P14.3(c) added with a solution sentence (grows without limit; appears only where V > E); text cites P14.3 at the S1 sentence |
| P9 | accept | trial function from nowhere | 1/i = −i shown; link to the decay equation of 0.2 (rate constant named in words, since k is the wavenumber here) |
| P10 | accept | quarter turn never stated | "Since i = e^{iπ/2}, multiplying by i is a quarter turn counterclockwise"; Fick sentence says "a quarter turn" |
| P11 | accept | J s step missing | the old k step is gone; the new unit step (J s)²/kg = J m² is written out |
| P12 | accept | no chemical substance in the items | C14.2(b) uses hydrogen's H-alpha line (656.3 nm, registry); density frequency equals c/λ; air–vacuum difference noted in words, asserted invisible at three figures |
| P13 | accept | e^{iθ} label on the dotted b line | label moved below the line to z, outside the circle, with its leader |
| B1 | accept | "\|" printed as em dash in HTML alt text | fixed book-wide by T1 font encoding in book_html.tex; rechecked after the rebuild (see below) |
| B2 | accept | 21 negative zeros in the CSV | formatter without negative zero; script asserts no "-0.0000" |
| B3 | accept | (a)/(b) near the tick; e^{iθ} label | panel labels at x = 0.035; e^{iθ} as P13 |

Counts: science 10 accepted; numbers 6 accepted; style 18 accepted, 1 rejected (T15); pedagogy 13
accepted; build 3 accepted. Deferred: none.

## Other changes and notes

- Chosen values now: 1.00 eV and 0.75 eV (Example; three figures so that E − V₀ = 0.25 eV keeps two),
  2.0 eV and 0.10 nm (P14.4–P14.5); C14.2 uses registry data. Three-figure results follow the
  printed inputs: ħ²/2m_e prints as 6.11 × 10⁻³⁹ J m² from the printed ħ = 1.055 × 10⁻³⁴ J s and
  m_e = 9.109 × 10⁻³¹ kg (full precision gives 6.10; the eV nm² value is 0.0381 either way), and
  the P14.2 angle difference prints 3.86 rad from the printed angles (full precision 3.854).
- The turning time is now 4.14 fs, the speed 593 km s⁻¹, the wavelength 1.23 nm (three figures,
  following the 1.00 eV input); Figure 2 and its caption follow.
- Forward pointers: the one sanctioned pointer to 14.2 stays; "the Quick example below" and "As
  Derivation 14.1 shows" point to the next box; all others are cut.
- Labels kept (`ex-ch14-sch-free`); `prc-ch14-sch-beams` became `prc-ch14-sch-drift`;
  `chl-ch14-sch-step` removed. No other draft cites either (checked 14.2–14.4 drafts).
- Notation: V₀ (constant potential energy) is the writer's proposal, now used in the Example.

## Builds and checks (final, 2026-11-15)

- `compute/ch14/ch14_01.py` runs cleanly; every assert passes (printed chains, no "-0.0000" in the CSV).
  Both figures rendered and inspected (PDF at 300 dpi; Figure 14.1 SVG in the browser: the e^{iθ}
  label sits clear of the dotted line at height b).
- `tools/si_comma_check.py`: 0 hits. Print: no undefined references; veraPDF
  `PASS ...\sandboxes\s141\book_print.pdf ua2`; `column_gaps.py` pages 10–15: 0 columns with a gap.
  Section 14.1 runs from page 4 to page 8 of the short book.
- HTML: "Conversion complete: No obvious problems". B1 rechecked: the alt texts and long descriptions
  print "|Ψ|²" and "|z|" (no em dashes). MathML: upright i (122) and e, no italic i or e.
- axe (FILTER `/^(Ch14\.S1|Ch14|Ch14\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`): 19 pages, 76 runs,
  0 violations; only `Chx1.html` (front matter, known) wider than 320 px. Two earlier runs found the
  Example's check display and three inline chains in the solutions too wide; they are now split.
  `axe.min.js` removed; own tab closed.
- prose_stats: 3,711 words (target 4,000; band 3,200–4,800), median sentence 21 words, 14 sentences
  under 10 words (3.8 per 1,000), 1 short paragraph opener (an artifact: "With X and X, EQ since …"
  after \step{Answer}), colons 0.3 per 1,000, no short pairs.
