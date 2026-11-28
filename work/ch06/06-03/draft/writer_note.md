# Writer note: Section 6.3 Phase boundaries

Writer, Chapter 6 wave, 2026-11-12. Sandbox `sandboxes/s63/`. Files: `src/ch06_03.tex`,
`src/ch06_03_exercises.tex`, `src/ch06_03_solutions.tex`, `compute/ch06/ch06_03.py`,
`figures/ch06_03_vapor.{pdf,svg,csv}`, four new registry entries in `registry/data.json`.

## Length

3,073 words of running text and boxes (`tools/prose_stats.py`), against a target of 3,200
(4 pages × 800; band 2,560–3,840), so 4% below the target. Median sentence 23 words, one short
paragraph opener, 0.3 colons per 1,000 words, one "hence", no "notice", "very" or "really".

The section covers the whole scope of the outline row and the packet's ownership list: the
Clapeyron equation (Derivation, physical reading, sign and size, limiting cases), the three lines of
water at the triple point in numbers (table), the Clausius–Clapeyron equation with its three
approximations each checked against water data, the Math note, the integrated form, the
ln p* against 1/T test (figure), dry ice, boiling at altitude and in a pressure canner (Worked
example with Your turn), freeze-drying (In practice), skating (misconception), frozen water in a
sealed container, and the base of the Antarctic ice sheet. I stopped short of the target rather
than add a fifth box or a second figure: the box limit is reached (Derivation, Worked example,
In practice, Common misconception), and the packet's optional second figure is the table.

## Registry values added (sandbox registry only; merge needed)

All with source, conditions, `added_by` and `retrieved: 2026-11-12`; written with
`tools/registry_json.py dump()` (round trip of the existing file byte-identical before the edit).

| Path | Value | Source |
| --- | --- | --- |
| `standards.psi` | 6894.757 Pa | NIST SP 811 (2008), Appendix B.8, row psi to Pa, printed 6.894 757 E+03 (web page read) |
| `standards.fahrenheit` | value 459.67, divisor 1.8 (T/K = (t/°F + 459.67)/1.8) | NIST SP 811, Appendix B.8 (web page read) |
| `materials.pressure_canner` | 10.5 psi gauge at sea level gives 240 °F; 10 to 15 PSIG gives 240 to 250 °F (15 psi, 250 °F row) | USDA Complete Guide to Home Canning (2015 revision), Guide 1, pp. 1-19 and 1-8 (PDF read with PyMuPDF; public domain) |
| `materials.antarctic_ice_sheet.mean_thickness_grounded` | 2126 m | Fretwell et al. 2013, Bedmap2, The Cryosphere 7, 375, Table 7, p. 390 (PDF read) |
| `materials.antarctic_ice_sheet.max_thickness` | 4897 m (Astrolabe Subglacial Basin) | same, Table 7 |

Checks: 240 °F = 388.71 K; the Clausius–Clapeyron estimate for 10.5 psi gives 389.1 K and the
IAPWS-95 curve 389.0 K; for 15 psi 394.3 K against 250 °F = 394.3 K. The USDA PDF came from the
URL `https://nchfp.uga.edu/publications/usda-publications`, which served the Guide 1 PDF
directly; a numbers checker may want a stable PDF URL.

## Chosen conditions (not registry data, stated as such in the script and text)

Skater 70 kg on 1.0 cm² of blade ("typical round values" in the text), 0.50 cm² on an edge (P2);
freeze-dryer product at −25 °C and condenser at −60 °C; a pond at −10 °C; a sealed container
at −5 °C; E1 at 100 bar; E2 at 300.0 and 340.0 K (inside the ethanol Antoine range 292.77–366.63 K,
registry flag N5). The altitudes are the registry's round US Standard Atmosphere rows, and the
text says "about" and "close to the altitude of La Paz" / "near that of Denver" (flag N3 concerns
only a page offset; the values are confirmed).

## Notation (for the chapter's batch)

- p* for the vapor pressure of the pure liquid and the sublimation pressure of the solid, written
  p*(T_1), p*(T_2), as the packet asks; the Clapeyron equation uses plain p.
- Phases labeled 1 and 2 in parentheses: μ_B(1), V_m(1), S_m(1); Δ_trs V = V_m(2) − V_m(1).
- ρ (mass density of ice), g (acceleration of free fall), h (thickness of ice) in ρgh, as the
  packet allows (shared with 6.4). The skater's mass and area are written in words, not m and A.
- T_trs appears once (E4 solution, Trouton's rule, as Section 4.2 writes it).

## Packet items I changed or could not follow

- **Print build blocker (fixed by the orchestrator during this run).** The first print build
  failed at Chapter 1's first `\section` ("Misplaced '=' in key-value input"), caused by
  `\hyphenpenalty=10000` in the heading definitions of `opchem-print.sty`. I did not edit the
  style file; the orchestrator replaced it in the sandbox (14:16), and the final build below uses
  that file.
- Pressure **canner** instead of a kitchen pressure cooker: the USDA guide is the one open,
  primary statement of a gauge pressure with its steam temperature that I could find and read.
- In practice is freeze-drying; the canner is the Worked example's Your turn and E6.
- The packet's benzene melting-slope exercise was replaced by carbon dioxide (E1): the benzene
  solid molar volume is missing from the registry (registry_values.md). Problem 3 (CO2 triple
  point from crossing lines) was not written: the registry has no enthalpy of vaporization of liquid
  CO2.
- Dry ice uses `CO2.dHsub` = 25.2 kJ/mol (Chapter 3's entry, at 195 K); the registry agent notes
  that the Span–Wagner slope gives 25.87 near 194.7 K. With 25.2 the estimate is 194.0 K against
  the measured 194.69 K.
- Δ_fus H, Δ_vap H and Δ_sub H at the triple point are recomputed from the registry by Chapter 3's
  method (6.007, 45.05, 51.06 kJ/mol); the Trouton mean (85.7) is recomputed by Section 4.2's
  method. Nothing is read from other sections' `\val` keys.
- No historical image (the packet assigns the chapter's candidate to 6.1).

## Things I was unsure about

- The skating box states the alternative explanations (frictional melting, a liquid-like surface
  layer) without a registry source and with the hedge "whose relative weight is still debated".
  A science checker should confirm the wording is not stronger than the literature.
- "Frozen water splits rock and bursts pipes" and "food cooks faster in a pressure cooker" are
  stated without numbers; the numbers next to them (60.0 MPa; 16.0 K hotter, 12.4 K cooler) are
  computed.
- Figure 6.x panel (b): the departure is not exactly zero at its maximum near 390 K (+0.6%),
  because the measured slope includes the vapor's nonideality; the caption and long description
  describe the curve without claiming tangency.
- The melting-line slope of the table (triple point) is used at 1 atm and above (skater, ice
  sheet, pipe); the IAPWS curve is quoted beside each linear estimate where they differ.

## Build results

- `build_figures.ps1`: all compute scripts and TikZ figures built; `ch06_03_vapor` rendered and
  inspected (labels moved twice to clear the points).
- `build_print.ps1` (fixed style file): no LaTeX warnings, undefined references or overfull boxes;
  veraPDF: `PASS ... sandboxes\s63\book_print.pdf ua2`. Table 6.1 is a `table*` (full width),
  because its four quantity-calculus headings overfilled a column by 27 pt.
- `build_html.ps1`: "Conversion complete: No obvious problems".
- axe audit (`tools/axe/audit_all.js`, FILTER for Ch6.S3, Ch6, Ch6.Sx*, Chx*, idx): first run
  12 pages, 48 runs, 0 violations, but 320 px overflow on Ch6.S3 (a two-column `align*` in the
  Derivation and one long inline fraction) and the Chapter 6 solutions page (three long inline
  expressions). After splitting them: 12 pages, 48 runs, 0 violations, no overflow.
  `axe.min.js` removed afterward.
