# Writer note: Section 1.3 Real gases and the compression factor

Writer agent (claude-opus-5-5), sandbox `sandboxes/s13`, 2026-11-11.

## Files

- `src/ch01_03.tex`, `src/ch01_03_exercises.tex`, `src/ch01_03_solutions.tex`
- `compute/ch01/ch01_03.py` (writes `compute/out/ch01_03.tex`, both plots and their CSV)
- `figures/ch01_03_z_p.{pdf,svg,csv}`, `figures/ch01_03_b_t.{pdf,svg,csv}`,
  `figures/src/ch01_03_potential.tex` (TikZ schematic, no numbers) and its PDF/SVG
- `registry/data.json`: two entries added (below)

## Content decisions

- Three figures: Z against p (CO2 at 320 K, CH4, N2, He at 300 K; values from the WebBook
  reference equations of state, symbols every 25 bar because the CO2 curve is sharp near its
  minimum and straight segments between sparse points would otherwise look like a smooth model);
  a qualitative potential-energy schematic (no symbols on the axes, so no new notation); B
  against T for N2 and Ar with the Boyle temperatures marked. One table of B at 300 K for six
  gases.
- Boxes: Derivation (pressure form of the virial expansion, B' = B/RT and C' = (C - B^2)/(RT)^2,
  using the geometric series), Worked example (methane in a 40.0 L cylinder at 50.0 bar), Common
  misconception (Z = 1 at one pressure is not ideal behavior; methane near 370 bar). Math note on
  series expansions in the exact form the packet asks for (1/(1 - x) = 1 + x + x^2 + ... for
  |x| < 1; two terms accurate when x << 1), so Section 1.4 can refer to it.
- **No In practice box: the `practice` environment is not defined** in `opchem-print.sty` or
  `book_html.tex` (only derivation, example, quick, misconception, lookback exist). The cylinder
  comparison (methane at 200 bar holds 21% more, hydrogen at 600 bar 28% less than the ideal
  estimate) is therefore a plain paragraph after the worked example. If the box is wanted, the
  environment must be added to both wrappers (orchestrator's call; I did not edit style files).
- The sentence that natural-gas and fuel-cell vehicles store fuel "at hundreds of bar" has no
  registry source; it is deliberately vague. Cut it or source it if a checker objects.
- All Z curves and B values come from measured-data reference equations (registry isotherms);
  nothing is computed from the van der Waals equation, and a, b, critical constants and reduced
  variables are not used. Critical temperature is not mentioned; the caption only says that CO2
  condenses at 300 K (67 bar, from the coexisting vapor and liquid in the registry isotherm).
  The NIST phase column is not printed anywhere.
- Methods for B: least-squares line of (Z - 1)/rho against rho, from the 1, 25 and 50 bar points
  (300 K and 320 K isotherms) or the five 2-10 bar points (low-pressure isotherms). The text
  explains this plot and the first problem (exr-ch01-rea-fit) makes the student do it.
- Symbols: only notation.md symbols (p, V_m, V_m^id, R, T, Z, B, C, B', C', T_B). sigma and
  epsilon are not used. The amount density is written as 1/V_m throughout (notation.md has no
  symbol for it; the compute script uses rho internally only).
- Word count (tools/prose_stats.py): see the end of this note. It is below the 2,560-word lower
  bound; I judged the outline scope covered and did not pad (style_guide.md §13).

## Registry values added (sandbox registry only)

Following the orchestrator's registry check (linear interpolation across the 50 K grid put both
Boyle temperatures too high):

- `species.N2.boyle_isotherms`: densities at T = 320, 325, 330 K and p = 2-10 bar (step 2), NIST
  WebBook fluid, Span et al. (2000), query URL in the entry.
- `species.Ar.boyle_isotherms`: the same at T = 405, 410 K, Tegeler et al. (1999).

Values were read from the WebBook pages through a web-fetch tool that summarizes pages; the
numbers were requested verbatim, and they are smooth and consistent with the 300/350 K and 400 K
entries (B = -0.93, -0.12, +0.66 cm3/mol at 320/325/330 K for N2; -0.25, +0.24 at 405/410 K for
Ar), but a registry agent should re-check them digit for digit against the URLs.

**Result: T_B = 326 K (N2) and 408 K (Ar)**, by linear interpolation across 5 K with the same
2-10 bar fit used for all B values. This differs from the orchestrator's 324.8 K and 405.6 K
("NIST's equation of state on a 1 K grid"). With the new data, B(405 K) of argon is clearly
negative (-0.25 cm3/mol), so 405.6 K cannot be where this B vanishes; a quadratic fit of
(Z - 1)/rho instead of a straight line moves both values by only about 0.4 K (325.5, 407.1 K).
The difference probably lies in how B is extracted (for example the EOS's analytic B, or Z = 1 at
a given pressure); the orchestrator should say which definition the book uses. Literature values
I recall (not used, no source checked): N2 about 327 K, Ar about 410 K.

## Other things a checker may question

- Worked example (ex-ch01-rea-methane): the mass, 1.40 kg, is computed from the unrounded amount (87.57 mol); from the
  printed 87.6 mol and 16.04 g/mol a student gets 1.405 kg, which may round to 1.41.
- "Hydrogen and helium have small electron clouds that are hard to distort" stands in for low
  polarizability at the general-chemistry level.
- "B reflects encounters between two molecules, and C encounters among three" is stated without
  derivation (statistical mechanics, Part V); no forward pointer, as the voice file asks.
- The closing paragraph points once to Section 1.4 (the next section), the one allowed forward
  pointer.

## Pipeline problems found (not fixed: style files are off limits)

- **`\ref` to a derivation gives the wrong number in HTML.** `Derivation~\ref{der-...}` renders
  as the enclosing subsection's number (here "Derivation 1.3" for Derivation 1.1; Section 2.3's
  `Derivation~\ref{der-ch02-cap-cpcv}` shows "2.3" too). The label inside the LaTeXML
  `opchembox` attaches to the subsection. I reworded my one reference to "as the derivation
  below shows"; the binding in `book_html.tex`/`opchemhtml.sty.ltxml` needs a fix (probably the
  same treatment as exercises, or a label on the box element), and Example refs may share it.
- `practice` environment missing (above).
- First axe run: zero violations, but Ch1.S3 overflowed at 320 px, from a long inline chain in
  the worked example and a wide line in the derivation's `align*`. Both rewritten (the example
  now states B'p = Bp/RT = -0.0844 with the values given just before; the align has four lines).

## Build results (final, 2026-11-11)

- Print: veraPDF `PASS book_print.pdf ua2`; no undefined references or overfull boxes.
- HTML: LaTeXML "Conversion complete: No obvious problems". axe audit (audit_all.js logic, pages
  Ch1.*, plus the Chapter 1 solutions page Chx1.Sx1): 8 pages, 32 runs, 0 violations, no
  overflow at 320 px.
- All three figures rendered and inspected; labels moved until nothing overlapped.

## Measures

- tools/prose_stats.py: 2,012 words, median sentence 20 words, 0 short paragraph openers, 3 colons
  (1.5 per 1,000 words), no short pairs.
- Boxes: 3 (Derivation, Worked example, Common misconception) plus one Math note; 3 figures, 1
  table; 5 exercises and 2 problems with full solutions.
