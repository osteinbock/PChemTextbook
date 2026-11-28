# Writer note: Section 7.5 Real solutions and activities

Writer, 2026-11-12. Sandbox `sandboxes/s75`. Files: `src/ch07_05.tex`, `src/ch07_05_exercises.tex`,
`src/ch07_05_solutions.tex`, `compute/ch07/ch07_05.py` (writes `compute/out/ch07_05.tex`),
figures `figures/ch07_05_dh.{pdf,svg,csv}` and `figures/ch07_05_ethw.{pdf,svg,csv}`.

## Length

`tools/prose_stats.py`: 2,883 words of running text and boxes (it skips captions and displays),
150 sentences, median 19 words, 4 short sentences (1.4 per 1,000), no short paragraph openers,
1 colon (0.3 per 1,000). The two captions add about 170 words, so about 3,050 words against the
target of 3,200 (inside 2,560–3,840, about 5% below the target). The outline's scope is covered;
the shortfall is in the solute part (about 600 words against the packet's 700), where the packet's
remaining items (standard state, link to Gibbs–Duhem, the molality scale) were complete and more
would have meant re-teaching Henry's law (7.2) or adding a solute example without registry data.
Exercises: 6, problems: 3 (not counted).

## Registry values added (sandbox registry, `sandboxes/s75/registry/data.json`, with sources)

1. `species.CaCl2` (new species key, `_name` "calcium chloride (CAS 10043-52-4)"),
   property `activity_osmotic_goldberg_nuttall`: m, gamma_pm, phi, a_w for 32 rows,
   0.001–2.000 mol kg-1, 298.15 K. Source: R. N. Goldberg and R. L. Nuttall, J. Phys. Chem. Ref.
   Data 7, 263 (1978), doi:10.1063/1.555569, open NIST reprint
   https://srd.nist.gov/jpcrdreprint/1.555569.pdf, Table 20, printed p. 291 (PDF page 30); read
   from the page image rendered at 250 dpi. The script checks every row: the a_w column follows
   from ln a_w = −3 m M_w phi within the rounding of phi (transcription check). The registry agent
   had found no salt with doubly charged ions (Hamer and Wu cover 1:1 salts only), so this was
   needed for the figure, the Worked example and the misconception.
2. `materials.food_water_activity` (new materials key, `_name` "water activity of foods and the
   limits for microbial growth"):
   - `growth_minimum_manitoba`: minimum a_w for growth (most gram-negative bacteria 0.97, most
     gram-positive bacteria 0.90, most yeasts 0.88, S. aureus 0.86, most molds 0.80, halophilic
     bacteria 0.75, xerophilic molds and osmophilic yeasts 0.60–0.62, toxin production 0.93);
   - `foods_manitoba`: six rows of typical a_w (fresh meat and fish 0.99, salami 0.82, soy sauce
     0.80, jams 0.75–0.80, peanut butter 0.70, dried fruits 0.60–0.65).
   Source: Government of Manitoba, Manitoba Agriculture, "Water Content and Water Activity: Two
   Factors That Affect Food Safety" (undated), Tables 1 and 2,
   https://www.gov.mb.ca/agriculture/food-safety/education-resources/water-content-water-activity.html.
   The page was read through a web-fetch summary; a numbers checker should look at the page itself.
   I first tried FDA Inspection Technical Guide 39 (1984), which gives only C. botulinum (about
   0.93) and a food table without jams; it is mentioned in the `note` but not stored.

Merge: both are new top-level items (`species.CaCl2`, `materials.food_water_activity`); a diff
against the sandbox registry before the edit shows 84 inserted lines and no changed line. Written
with `tools/registry_json.py` `dump()`.

## Registry check (`work/ch07/flags_registry.json`)

Read in its final form (numbers checker, 2026-11-12). N1–N5 concern benzene–toluene, the
benzene and toluene vapor pressures, cyclohexane ΔfusH, the OIML formula range and the count in
`registry_values.md`; none touches the data this section uses (Hamer–Wu Table 16, Fernández
Tables 12 and 17, CODATA ε0 and the Kamihama set were all confirmed). The registry note's
remark that Hamer and Wu's A = 0.5108 rests on older constants is followed: the script computes
A_DH from CODATA e, ε0, k_B, N_A and Fernández's ε_r and density at 298.144 K (0.50977, equal to
3A_φ/ln 10 of Table 17) and prints 0.510; every student-facing limiting-law value uses the printed
0.510 (the figure line uses 0.50977; the difference is invisible).

## Derived values and choices

- Saturated NaCl water activity 0.753 is derived from Hamer and Wu's osmotic coefficient at
  6.144 mol kg-1 (ln a_w = −2 m M_w phi, the registry's derive note). The text calls it measured,
  as it is a measured quantity re-expressed (Greenspan's humidity fixed point is 75.29%, not stored).
  NaCl's a_w at 1.00 mol kg-1 in P2 comes the same way.
- Ethanol–water activity coefficients from the isobaric Kamihama data (only isobaric data are in
  the registry; the packet expected 298.15 K data). Water p* by ln p–1/T interpolation in the
  IAPWS table, ethanol p* from the WebBook Antoine fit; the x = 0.018 point lies 1.5 K above the
  Antoine range. The caption says the boiling temperature changes along the curve and that the
  most dilute value is uncertain by about 30% (TRC uncertainty 0.056 in y, parsed from the registry).
  The script reproduces the registry note's 1.259 and 1.464 at x = 0.488.
- Coulomb energy at the mean ion spacing and the thickness of the ionic atmosphere (Debye length,
  named only as the distance over which the excess charge spreads, no symbol) are computed from
  CODATA constants, ε_r and the registry density of water; the solution volume is taken as that of
  its water.
- The limiting law in the text and figure: NaCl rows up to 0.3 mol kg-1, CaCl2 rows up to
  0.1 mol kg-1 (both to (I/b°)^1/2 ≈ 0.55).

## Notation used that is not in `spec/notation.md` (for the chapter batch)

All as the packet prescribes: species labels A (solvent) and B (solute), upright; formula labels
(γ_H2O, γ_C2H5OH, x_C2H5OH); superscript * for a pure substance (μ_A*, p_A*); b° = 1 mol kg-1 and
c° = 1 mol L-1 (one clause); γ+, γ−, γ±; ν+, ν−, ν (never bare ν in the text: ν appears only as
ν = ν+ + ν− and in νRT ln γ±, defined there; report as a collision candidate with the frequency of
Parts III–IV); z+, z−, z_J with running label J; I (ionic strength, molality scale); A_DH
(dimensionless, written with I/b°); ε_r for the relative permittivity (proposed); r for the
distance between two ions (local); μ+, μ−, μ+°, μ−° for the ions' chemical potentials (labels + and
−, following the γ+ convention); M_A for the molar mass of the solvent (M with a species label).
log10 written `\log_{10}`, with ln x = (ln 10) log10 x in one clause.

## Labels

Equations: eq-ch07-act-solvent, eq-ch07-act-solute, eq-ch07-act-mean, eq-ch07-act-salt (the
chemical potential of a salt, numbered because Chapters 8 and 9 may cite it), eq-ch07-act-ionic,
eq-ch07-act-dh. Figures: fig-ch07-act-ethw, fig-ch07-act-dh. Example: ex-ch07-act-cacl2.
Exercises: exr-ch07-act-ethanol, -strength, -single, -saline, -jam, -share; problems
exr-ch07-act-fivepct, -humidity, -spacing. Terms: activity, activity coefficient, water activity
(In practice), hypothetical ideal-dilute solution, mean activity coefficient, ionic strength,
ionic atmosphere, Debye–Hückel limiting law.

## Things I was unsure about

- Cross-references to 7.1–7.4 are by section label only. The sentence that the ideal-gas chemical
  potential of a mixture component is μ° + RT ln(p_A/p°) cites Section 7.2, which owns it (the
  packet's table); if 7.2 does not state it, cite Section 5.4 instead.
- "the vapor pressure p* of Chapter 6": written as plain "Chapter~6" (no chapter label used).
- The packet's 7.3 seawater sentence was not taken up: in dilute solution the Raoult-based γ_H2O
  with ions counted lies slightly above 1 (1.0017 for NaCl at 1.00 mol kg-1, P2), the opposite of
  the saturated solution, and explaining the sign change would need more than one sentence.
- Sucrose is said in words to be nearly ideal in dilute solution (no registry data).
- The misconception's "dies away roughly as the sixth power of their distance" has no earlier
  section to cite (Chapter 1 does not state the r^−6 law).
- The In practice box's claim that saturated brine (0.753) lies below the limits of most bacteria,
  yeasts and molds is true for the stored rows; halophilic bacteria (0.75) and xerophilic molds are
  the exceptions and are not mentioned in the box (the jam exercise mentions the latter).
- P1(c) mentions physiological saline without a number of its own (its molality lies above
  0.100 mol kg-1); no registry value was added.
- The solute's activity equation (eq-ch07-act-solute) and the limiting law (eq-ch07-act-dh) are
  set as two-line aligns: on one line each widened the page at 320 px.

## Builds and audit (final source)

- `build_figures.ps1`: all compute scripts and TikZ figures ran; both figures rendered and
  inspected (labels moved twice to clear the data).
- `build_print.ps1`: 123 pages, no undefined references, no overfull boxes;
  veraPDF: `PASS ...\sandboxes\s75\book_print.pdf ua2`.
- `build_html.ps1`: Ch7.S5.html h1 1, box titles 4, leftovers 0.
- axe-core (`audit_all.js` logic, FILTER `/^(Ch7\.S5|Ch7|Ch7\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  13 pages, 52 runs, 0 violations, no overflow at 320 px. The first run found overflow on
  Ch7.S5 (two display equations, one inline chain) and on the solutions page (two inline chains);
  fixed by splitting, then re-audited. MathML reads γ± as msub(γ, ±) and the absolute-value bars
  as a pair of `|` operators. axe.min.js removed afterward.
- prose_stats: 2,883 words, median 19, 0 short openers, 0.3 colons per 1,000; "hence" 1,
  "notice" 1, "very"/"really" 0; no paragraph over six sentences by the tool's count.
