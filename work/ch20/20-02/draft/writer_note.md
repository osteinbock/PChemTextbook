# Writer note: Section 20.2 π electrons: delocalization and aromaticity

Writer agent, 2026-11-14. Sandbox `sandboxes/s202`. Files: `src/ch20_02.tex`, `src/ch20_02_practice.tex`,
`src/ch20_02_solutions.tex`, `compute/ch20/ch20_02.py` (writes `compute/out/ch20_02.tex`, 92 values),
`figures/ch20_02_det.{pdf,svg,csv}`, `figures/ch20_02_rings.{pdf,svg,csv}`.

## Storyline (written before drafting)

- **Question:** Why does benzene lie 150 kJ/mol below three ordinary double bonds (Section 3.2), and why
  are rings of six π electrons special?
- **Answer:** In the Hückel model, spreading the six π electrons over the ring lowers their energy by
  2|β|, which fixes |β| from Section 3.2's number; rings with 2, 6, 10, … π electrons fill closed shells of
  degenerate pairs, while four leave two electrons in a half-filled nonbonding pair. The same matrix
  arithmetic orders the HOMO–LUMO gaps of chains, but one fixed β gives patterns, not absolute energies.
- **Entry:** Section 3.2's number (recomputed) and its unanswered "neither single nor double", plus
  Hückel's 1931 treatment in a clause. By the end of the first printed page (it ends inside the first
  subsection) the reader knows the section explains that number with a matrix of α and β.
- **Steps (one subsection each):**
  1. One p orbital per carbon (the approximations, as approximations).
  2. Energies as the eigenvalues of a matrix (matrix times column, eigenvalue equation, determinant,
     ethene; Math note on matrix times column).
  3. Four carbons in a row (butadiene's quartic as a quadratic in x², Math note on expanding a
     determinant, Figure 1 and sign changes, the listing, the delocalization energy).
  4. Six carbons in a ring (ring formula, Worked example fixing |β|, equal bonds, the misconception).
  5. Rings that close a shell (4n + 2, cyclobutadiene, Figure 2, rings of eight and ten).
  6. Longer chains, smaller gaps (chain formula, Table 1, box model of 15.1, β-carotene, the caution).

## Length

3,155 words by `tools/prose_stats.py` (inline math counts as one word; displays, the listing and the table
are excluded), against the target of 3,200 (4 pages × 800). Practice items and solutions not counted.
Below the target by about 45 words: the scope is covered, and padding would not help. Prose stats: median
sentence 21 words, 12 sentences under 10 words (3.8 per 1k), 1 short paragraph opener
("The energies themselves, however, come out far too small."), 3 colons (1.0 per 1k), no short pairs.
"hence" once, "Accordingly" twice, no "notice", "very", "really". Share of words before the main result
(|β| = 75.2 kJ/mol from benzene's 2|β|, in the Worked example): 56 percent; the delocalization energy as
a concept first appears at about 45 percent (butadiene).

## Paragraph first sentences, in order

- Adding hydrogen to gaseous benzene releases 206.0 kJ/mol, while three ordinary double bonds, counted as three molecules of cyclohexene, would release 356.4 kJ/mol.
- The model uses one p orbital on each carbon and two numbers, the Coulomb integral α and the resonance integral β of Section 19.2.
- Ethene, butadiene, benzene and the other conjugated hydrocarbons are planar.
- The method then makes four further approximations, each of which a better calculation removes.
- For a linear combination, the variation principle leads to one secular equation per coefficient (Section 18.1).
- [Math note] A matrix multiplies a column one row at a time, and each row gives one entry of the result.
- For a molecule with N carbons the matrix has N rows and N columns.
- To find the eigenvalues we move Ec to the left side.
- Dividing every row of the determinant by β leaves entries of 0, 1 and (α − E)/β, so the arithmetic is simpler in the reduced energy x = (E − α)/β.
- Butadiene has a chain of four carbons with three bonds, between carbons 1 and 2, 2 and 3, and 3 and 4.
- [Math note] A determinant is expanded along its first row by multiplying each entry by the smaller determinant left when that entry's row and column are struck out, and adding the products with alternating signs.
- The polynomial contains only even powers, so it is a quadratic in x².
- For a larger molecule nobody expands the determinant by hand, but every method must find what Figure 20.1 shows, the values of x at which the determinant changes sign.
- The routine returns the same four values of x, and changing N, or adding a bond between the first and the last carbon, treats any chain or ring.
- The four π electrons of butadiene fill the two bonding orbitals, so E_π = 4α + 4.472β.
- Benzene's Hückel matrix has the same pattern as a chain of six, with α on the diagonal and β for each neighbor.
- [Example] Section 3.2 found benzene 150.4 kJ/mol lower in enthalpy than three isolated double bonds. / Method / Answer / A student might ask whether this is the resonance integral of H₂⁺ in Section 19.2. / Your turn.
- The lowest orbital of benzene has the same coefficient on all six carbons, and every occupied pair of orbitals together spreads its electrons evenly as well, so the model gives all six bonds the same π bonding.
- [Misconception] Some students picture benzene as flipping back and forth between its two Kekulé structures, with single and double bonds trading places.
- Every ring has the same pattern of levels in Eq. 20.4.
- Cyclobutadiene, treated as the model treats it, a planar square ring of four carbons, shows what happens with four electrons (Figure 20.2).
- In the model, larger rings show that the closed shell, not the size of the delocalization energy, decides which rings stand out.
- Chains have a level formula of their own, which for a chain of N carbons gives the Hückel levels (Eq. 20.5).
- A neutral chain with an even number N of carbons fills its levels up to n = N/2, the HOMO (Section 19.3).
- [Table 20.1] Delocalization stabilizes chains a little and benzene a lot, and the HOMO–LUMO gap of a chain shrinks as it grows.
- Accordingly, longer conjugated chains absorb light of longer wavelengths, the ordering behind the colors of carotenoids.
- The energies themselves, however, come out far too small.
- Two lessons follow from these factors, one about the parameter and one about the chain.

## Registry numbers check (work/ch19/flags_registry.json) and other registry decisions

- **N10 (mine, polyene maxima):** I did not add the diphenylpolyenes. Their phenyl groups extend the π
  system, so a Hückel chain would have to include them (heteroatom-free but branched, and in two
  solvents), and the comparison would stay qualitative; one measured polyene (β-carotene, 451.0 nm in
  hexane) carries the section's point, which is that the uniform chain's gap is about 13 times too small
  with the thermochemical |β|. Short chains are compared with the box model in relative terms only (no
  measured value printed). No OpenStax values were used.
- **N1–N9:** concern values this script does not read (O2+, N2+ IEs, H2O frequencies and dipoles, Morse
  constants, electronegativities, Pohl labels, H2+ notes, history entries other than Hückel's). N6 does
  not touch `history.huckel-benzene-1931`; the text attributes to Hückel only that he "published a
  quantum-theoretical treatment of benzene" in 1931, the origin of the model that carries his name (the
  entry's statement and title).
- **Benzene's stabilization:** recomputed exactly as `book/compute/ch03/ch03_02.py` does (formation
  enthalpies first rounded to 0.1 kJ/mol, as in 3.2's table), so the section prints 206.0, 356.4 and
  **150.4** kJ/mol, the numbers 3.2 prints. The packet and the registry derive say 150.3 (from the
  unrounded −4.32 kJ/mol of cyclohexene); the difference is far below the stated uncertainties (±0.9 and
  ±0.98 kJ/mol). Hence |β| = 75.2 kJ/mol, as the packet expects.
- **Benzene's C–C bond length (1.397 Å):** checked by me on the CCCBDB page
  (https://cccbdb.nist.gov/expgeom2x.asp?casno=71432&charge=0, row "rCC 1.397", reference 1966Herzberg)
  on 2026-11-14. It agrees with the registry; the registry entry could record that check.
- No registry values added.

## Decisions and things I was unsure about

- **Sign of the reduced energy.** The packet proposed x = (α − E)/β but gave check values "with
  E = α + xβ". I use **x = (E − α)/β, E = α + xβ**: then bonding orbitals have positive x, the x values
  are exactly the eigenvalues of the matrix with 1 for each bonded pair (the listing's `M`), and the ring
  and chain formulas read x = 2cos(…). The determinant then has −x on its diagonal; butadiene's polynomial
  x⁴ − 3x² + 1 is the same either way. 20.3 should cite the matrix equation, not x.
- **Matrix typography: bold italic through the new `\vect` macro** (coordinator, 2026-11-14): `\vect{H}`,
  `\vect{c}` print as 𝑯, 𝒄 in the PDF and MathML. A first test had shown that `\boldsymbol` gives no bold
  in print with unicode-math, so the draft used `\mathbf`; it was switched to `\vect` before the final
  builds. The **unit matrix stays `\mathbf{1}`** (bold upright one): `\vect{1}` printed a regular-weight 1
  in the PDF, because Unicode has no bold italic digits, so the unit matrix would not have looked bold.
  The editor may want a note on this in `spec/notation.md`.
- **The static listing** (eight lines of Python with numpy, in `verbatim` inside `{\small …}`) is kept: the
  print build has no overfull line from it and passes PDF/UA-2; see the build section for the HTML checks.
  It shows no output, because typed numbers in a listing would bypass `\val`; the text says the routine
  returns the same four x values.
- **Heading:** `\section{\texorpdfstring{$\pi$}{π} electrons: …}`. The PDF bookmark reads
  "π electrons: delocalization and aromaticity"; the contents line and running head print the math π.
- **Box model comparison:** my box is N + 1 bond lengths long (half a bond beyond each end carbon),
  chosen because the Hückel chain coefficients sin(njπ/(N+1)) are then exactly the box's standing waves
  sampled at the atoms. The box gaps are given only relative to ethene's, 3/(N + 1), so no box length in
  picometers is printed. The text says that 15.1 may choose another length.
- **Spectroscopic |β|.** The caution paragraph adds two numbers the packet did not ask for: the |β| that
  benzene's 254.8 nm band would require (235 kJ/mol) and the |β| that β-carotene would require with the
  uniform chain (971 kJ/mol, 4.1 times more). They make the two lessons (one β cannot serve thermochemistry
  and spectra; the uniform chain closes its gap too fast) concrete. The benzene band itself is cited to
  16.1; no ring-model calculation is repeated.
- **Rings of eight and ten** (one paragraph, delocalization 1.657|β| with an open shell against
  2.944|β| with a closed one) were added to show that the closed shell, not the delocalization energy,
  sorts the rings. The real cyclooctatetraene is not discussed (no source stored for its tub shape).
- **Cyclobutadiene** is described only as "a planar square ring of four carbons, as the model treats
  it"; the claim about the real molecule is hedged ("the model suggests … would rather distort or
  react").
- **Ferrocene** is named in P20.3 as the context for the cyclopentadienyl anion (general chemistry, no
  number attached). Remove it if the editor wants every such fact sourced.
- **Forward pointer:** one, to Section 20.3 ("removes the fixed parameters by computing the field that
  each electron feels"), as the packet proposes; it is not the section's last sentence.
- **Approximations stated in the Worked example:** the whole enthalpy difference is attributed to the π
  electrons (σ bonds and ring strain ignored).

## Notation to propose (`spec/notation.md` §9 format)

| Proposed | Meaning | From | Status |
| --- | --- | --- | --- |
| *α*, *β* | Coulomb and resonance integrals (19.2's forms); *β* < 0, its size written \|*β*\| | 20.2 | proposed (with 19.2) |
| ***H***, ***c*** (bold italic, `\vect`), **1** (bold upright) | Hückel matrix, column of coefficients, unit matrix | 20.2 | proposed |
| *H*<sub>*jk*</sub>, *c*<sub>*j*</sub> | matrix elements and coefficients, atom indices *j*, *k* | 20.2 | proposed |
| *χ*<sub>*j*</sub> | atomic (2p) orbital on atom *j* in an LCAO | 20.2 | proposed (check 19.2's symbol) |
| *x* = (*E* − *α*)/*β* | reduced energy of a Hückel determinant, *E* = *α* + *xβ* | 20.2 | proposed |
| *E*<sub>π</sub> | total π-electron energy | 20.2 | proposed |
| *N* | number of carbon atoms in a π system | 20.2 | proposed |
| *n*, *m* | chain level index (*n* = 1 … *N*, as 15.1's box) and ring index (*m* = 0, ±1, …, in the role of 16.1's *m*<sub>*l*</sub>); the *n* of the 4*n* + 2 rule is defined in the text as the number of filled degenerate pairs | 20.2 | proposed |

The delocalization energy and the HOMO–LUMO gap are written in words, with no symbol.

## Interactive (for the interactives pass)

A Hückel solver: the student draws a chain or ring of up to about twelve carbons (or picks ethene,
butadiene, benzene, cyclobutadiene), sets the number of π electrons, and sees the levels, the electrons,
E_π and the delocalization energy. Figures 20.1 and 20.2 and the listing are its static equivalent.

## Builds

- **Print:** veraPDF `PASS …\sandboxes\s202\book_print.pdf ua2` (final build). No overfull box from this
  section (the two remaining overfull lines come from the chapter-opener stubs). Section pages 16–19 of
  the short book: `column_gaps.py` reports 0 columns with a gap over 10 percent. PDF bookmark reads
  "π electrons: delocalization and aromaticity".
- **HTML:** LaTeXML build clean for Ch20.S2 (no `ltx_ERROR`). The HTML `<title>` carries the math π as
  U+1D70B (mathematical italic pi), because LaTeXML takes the TeX branch of `\texorpdfstring`; screen
  readers read it as "pi". The 4 × 4 determinant renders as an `mtable` between `|` fences.
- **Axe** (FILTER `/^(Ch20\.S2|Ch20|Ch20\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`, 19 pages, 76 runs at 320 and
  1000 px, details closed and open): **0 violations**; 320 px overflow only on Chx1.html (known front-matter
  issue). Earlier rounds found and fixed: two empty table headers (Table 20.1 headers were pure math, now
  "Carbons" and "Total π energy"), and four displays and several solution chains too wide at 320 px
  (butadiene's determinant and E_π, the |β| display, Eq. 20.5's "n = 1, …, N", now in the text; long inline
  chains in the solutions split at relation signs).
- **Static listing:** kept. Print: tagged as text, PDF/UA-2 passes, no overfull line. HTML: a
  `<pre class="ltx_verbatim">` at 90 percent size, no axe violation, no overflow at 320 px (its longest line
  is 31 characters).
- **Figures** rendered and inspected (labels moved off the curve in Figure 20.1); CSV files written.
