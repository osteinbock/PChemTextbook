# Writer note: Section 0.3 Estimates and approximations

Writer, 2026-11-13, sandbox `sandboxes/s03`. Prompt: `work/prompts/writer_common_v4.md`; packet
`work/ch00/00-03/packet.md` with the orchestrator note (4–6 Practice items, 1–2 Challenges).

## Files

- `src/ch00_03.tex` (section), `src/ch00_03_practice.tex` (5 Practice items, 2 Challenges),
  `src/ch00_03_solutions.tex` (7 full solutions).
- `compute/ch00/ch00_03.py` writes `compute/out/ch00_03.tex` (all `\val{s03-…}`) and
  `figures/ch00_03_pressure.{pdf,svg,csv}`.
- No registry values added; no new image (see "Historical image" below).

## Length

2,160 words (prose_stats, boxes included, practice items and solutions not counted) against the target
of 3 × 800 = 2,400 (band 1,920–2,880), 10 percent below. Why: the outline's scope is covered, and the
packet's split assumed 250 words on Fermi problems and 550 on the Worked example, whereas the packet also
asked that Fermi's calculation not be reconstructed (the memo does not give it) and that no oil-molecule
length be printed without a source, so those two parts end shorter (about 170 and 480 words). I did not
pad them. The last additions (the next Taylor term in a Quick example, the growth of the error with the
square of the step, the slope of the straight-line pressure) each teach something a student sent back
from a later Math note needs. prose_stats: median sentence 19 words, 1 short paragraph opener (the
section's first sentence), 1 colon (0.5 per 1,000 words), no short pairs; "hence" once, "accordingly"
once, no "notice", "very" or "really".

## Structure and boxes

Lead; "Approximations made on purpose" (ideal gas with one number, dilute solutions, steady state in
one plain sentence, no equation, no `\term`, no forward pointer); Common misconception; "A molecule from
a pond" (order-of-magnitude estimates, Worked example on Franklin's pond with Your turn, A look back
on Rayleigh and Pockels, Fermi problems); "Straight lines near a point" (air pressure against altitude,
the linear approximation, e^x ≈ 1 + x, ln(1 + x) ≈ x on the barometer, sin θ ≈ θ on the pendulum, the
Taylor series, a Quick example with the next term at 1600 m, the 1 percent limits, the figure). Four
boxes, no two of a type adjacent: misconception, example, look back, quick. Forward pointers: none.
Numbered equations: `eq-ch00-est-baro`, `-linear`, `-exp`, `-ln`, `-taylor` (Taylor and baro are
cited by the practice items and solutions).

## Decisions and things I was unsure about

- **Opener's word "measured" (for the chapter editor; opener not edited).** The opener says "two
  measured numbers and one assumption". Franklin's two numbers are his own guesses ("not more than a
  tea spoonful", "perhaps half an acre"), and the Worked example says so. Suggest "two rough numbers"
  or "two guesses".
- **Registry check N1:** the text names the 5 mL food-label teaspoon it assumes, prints 2.5 nm and "a
  few nanometers", never 1 nm, and says why the result is an upper bound (at most a teaspoon; a film
  more than one molecule thick makes the molecule smaller; the area can err either way). P0.1
  compares the U.S. teaspoon (4.929 mL): 2.44 against 2.47 nm, 1.4 percent.
- **N4:** the script computes RT0/(Mg) with CODATA R (8434.66 m, asserted) and prints 8.43 km.
- **N9:** the amount of air is printed to three figures, 1.78 × 10²⁰ mol (total mass over the dry-air
  molar mass, as the registry derives it).
- **N10:** P0.2 recomputes Rayleigh's worked case, 1.62 × 10⁻⁷ cm, and the solution says that his
  printed 1.63 differs only in the last digit. The text uses his printed 1.6 nm as his result.
- **N11:** the comparison is the official 21 kt; the 24.8 kt reassessment appears once in parentheses.
  Fermi's calculation is not reconstructed (the memo does not give it).
- **N8:** the acre-precision claim is not printed.
- **Misconception comparison.** Instead of an invented instrument accuracy, the ideal gas law's
  0.02 percent error for nitrogen at 1 bar and 300 K is compared with the drop in air pressure over a
  height of 1.5 m (0.02 percent of RT/(Mg), from the script). It uses the straight-line pressure of the
  last subsection before it is derived; I judged the everyday fact (air pressure falls with height)
  enough at that point. Please check that this reads well.
- **Barometric formula** (Eq. 0.n, `eq-ch00-est-baro`) is stated, not derived, with its condition
  (constant temperature) and one clause on where it comes from (the weight of the air above each layer
  and the ideal gas law). Section 6.3 uses pressures at altitude for boiling points; I computed no
  boiling point.
- **The 1 percent limits** are computed exactly (bisection) and printed beside the rough rule from the
  first dropped term: e^x 0.15 (positive) and 0.14 (negative), rough 0.14; ln(1 + x) 0.02 either
  sign; sin θ 0.24 rad (14°). Errors are relative to the exact value, and the text says so. The
  straight-line pressure is 1 percent low at 1.1 km and 2 percent low at 1600 m; the U.S. Standard
  Atmosphere at 1600 m lies 0.3 percent below the isothermal exponential. The altitude-from-pressure
  rule's 170 m is left to C0.1 (the text gives only "pressure drops up to about 2 percent").
- **Pendulum:** one paragraph, no data; the period is in words (no symbol).
- **Pockels:** the look back says only what her letter describes (sliding tin strip, 70 cm trough,
  6 mm disk on a balance, the surface tension followed as a contaminated surface is swept together;
  translated and printed in Nature, March 12, 1891). No molecular size, no "Pockels point", no
  definition of surface tension, and no claim that her trough is the ancestor of later troughs
  (no source). The registry's "not a professional physicist" quote is not used, because the
  registry's exact_wording field does not contain it.
- **Rayleigh's soap-film comparison** (12 nm, Reinold and Rücker, quoted by Rayleigh) is used in one
  sentence: the soap film is 7.5 times as thick as his oil film.
- **Caesar's breath** is Challenge C0.2 (with every assumption stated in the solution), and the glass
  of water is the Worked example's Your turn. No date for Caesar. The breath is taken at 37 °C, printed
  as 310 K (decimals of the input kept).
- **Dates in the text** ("November 7, 1773", "January 10, 1891", "March 12, 1891") come through `\val`
  as strings; the script asserts them against the registry history statements.
- **Choices made in the script** (input conditions, not data): the 1 percent threshold, the 100 m
  step, the 300 m and 600 m illustration of error growth, 500 m for P0.5, a 3.0 percent drop for C0.1.

## Notation (for the Chapter 0 batch in notation.md §9)

*d* film thickness (italic); *A*<sub>s</sub> area of the film (as Section 6.4 writes a surface area);
*h* altitude (Planck's *h* does not appear in this section); *M* molar mass of air, *g* acceleration of
gravity (Parts IV and V use *g* otherwise; different parts); the characteristic height is written
*RT*/(*Mg*), never *H*; *θ* angle of a pendulum in radians (notation.md lists *θ* provisionally as the
Celsius temperature; no Celsius temperature symbol appears in this section, so the two never meet);
*x* a small dimensionless quantity, *f*, *f*′, *f*″ and Δ*x* in the Taylor series; ≈ for approximately
equal and ≪ for the conditions. An angle in degrees uses `\SI{…}{\degree}` once (14°); the degree sign
of an angle is not the standard-state mark.

## Historical image (proposed, not added)

Downloading a file needs the editor-in-chief's permission in this environment, so I did not fetch one.
Proposal: page 437 of Pockels's letter in Nature 43 (1891), the paragraph describing the trough, from
the archive.org item https://archive.org/details/paper-doi-10_1038_043437c0. I read its item page on
2026-11-13: "This paper is in the public domain in USA", Usage "Public Domain Mark 1.0". Files:
`paper-doi-10_1038_043437c0.pdf` (381 KB) and a JP2 page-image ZIP (3.4 MB). It would go inside or next
to the A look back box with `\figphoto`, a long description transcribing the trough paragraph, and an
entry in `registry/images.json`; the scan still needs a check for watermarks and damage. The Franklin
page (https://archive.org/details/jstor-106023, `106023.pdf`, 1.1 MB) is the alternative, but its item
page states no rights or usage terms, so its license could not be verified there.

## Scaffolding

`src/ch00.tex` and `src/solutions.tex` in the sandbox already input `ch00_03_practice` and
`ch00_03_solutions`; nothing edited outside my files. Labels follow `work/practice_challenges_conversion.md`
(`\practicegroup`, `\practiceitem{prc-ch00-est-…}`, `\challengeitem{chl-ch00-est-…}`).

## Builds and checks

- `build_figures.ps1`: all compute scripts and TikZ figures built. Figure 0.1 rendered and inspected
  (labels clear of the lines; the "straight line" label moved once).
- `build_print.ps1` (final, 2026-11-13): no undefined references;
  `PASS …\sandboxes\s03\book_print.pdf ua2`. Chapter 0 numbers as 0: Eq. 0.1–0.5, Figure 0.1,
  Example 0.1, P0.1–P0.5, C0.1–C0.2, solutions under "Chapter 0". Pages 4–7 inspected by eye;
  `tools/column_gaps.py --pages 4-7`: 0 columns over 10 percent.
- HTML (scratch copy of `build_html.ps1` with `--timeout=2400`): "Conversion complete: No obvious
  problems". MathML reads ≈ (`<mo>≈</mo>`), ≪, upright e (`mathvariant="normal"`), f′ and f″, and the
  exponent −Mgh/RT as a fraction in a superscript.
- axe (`tools/axe/audit_all.js`, FILTER `/^(Ch0\.S3|Ch0|Ch0\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  17 pages, 68 runs, 0 violations, no page wider than 320 px. The first run found the Chapter 0
  solutions page 4 px too wide at 320 px (the C0.2 fraction); I split it into pV and RT and the second
  run was clean. axe.min.js removed afterward.
- One build was interrupted by me mid-run (I had edited a `\val` key into the text while it ran); the
  truncated `book_print.aux` was deleted and the build rerun.
