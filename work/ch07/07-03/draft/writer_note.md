# Writer note: Section 7.3 Colligative properties

Writer, 2026-11-12. Sandbox `sandboxes/s73/`. Files: `src/ch07_03.tex`, `src/ch07_03_exercises.tex`,
`src/ch07_03_solutions.tex`, `compute/ch07/ch07_03.py` (writes `compute/out/ch07_03.tex`,
`figures/ch07_03_freezing.{pdf,svg,csv}`), registry additions in `registry/data.json`.

## Length

3,096 words by `tools/prose_stats.py` (target 3,200; range 2,560–3,840; 3% below the target
because the outline's scope was covered and I did not pad), with one figure and
four boxes (Derivation, Worked example, Common misconception, In practice) plus one Math note. Close
to the target; I did not pad further. The outline's scope is covered: boiling-point elevation,
freezing-point depression, osmotic pressure and the van 't Hoff equation, reverse osmosis, dialysis,
and the Math note ln(1 − x) ≈ −x. Prose stats: median sentence 21 words (the parser merges displays
into the surrounding sentence, which inflates it; no real sentence over 40 words), 0 short paragraph
openers, 0.6 colons per 1,000 words, "hence" once, "accordingly" once, no "notice", "very" or
"really".

## Choices

- **Derivation route:** the vapor-pressure route (packet option a), using the integrated
  Clausius–Clapeyron equation of 6.3 (displayed unnumbered, cited by section label) and
  `eq-ch03-trn-sub`. The chemical-potential route with Gibbs–Helmholtz is P7.3
  (`exr-ch07-col-route`). The Derivation ends with the exact results (`eq-ch07-col-lnbp`,
  `eq-ch07-col-lnfp`); the three dilute-solution steps, the Math note and molality follow in the
  text, ending in `eq-ch07-col-bp`, `eq-ch07-col-fp` and `eq-ch07-col-k` (one numbered align for both
  constants). The osmotic derivation is in the text, as the packet allowed, so the box count stays
  at four.
- **Picture first:** the μ–T plot of 6.2 in words, with numbers: at x_B = 0.01 the liquid line drops
  22.8 J/mol at 273.15 K, and dividing by the slope difference (Δ_fus S = 22.0 J/K/mol) gives
  1.04 K; at boiling 31.2 J/mol over 109 J/K/mol gives 0.286 K. This also carries the "why K_f > K_b"
  argument, which the text then repeats in numbers once (ratio 3.63 = 6.77 × 0.536).
- **Normal freezing point of water:** I used 273.15 K (`standards.T_celsius_zero`, whose note says
  the ice point at 1 atm is 0.01 K below the triple point) with Δ_fus H taken at the triple point
  (6.007 kJ/mol, registry derive note). K_f = 1.8604 (1.86), K_b = 0.5130 (0.513), as in the
  registry notes.
- **Seawater:** total particle molality from Millero's Σm_B at S = 35 (1.161 mol/kg). The ideal count
  gives 2.16 K against the UNESCO −1.922 °C, 12% high, not "a few percent" as the packet guessed.
  The van 't Hoff osmotic pressure (28.7 bar, with c_B = b_B × 0.997 kg/L) is likewise 11% above the
  25.9 bar from Millero's osmotic coefficient (registry derivation; the In practice box says
  "measurements on seawater give 25.9 bar"). The 12% and 11% are consistent and point to 7.5.
- **Blood plasma:** 0.285 mol/kg, the middle of the MedlinePlus normal range 275–295 mmol/kg, at
  37 °C → 310 K (kept to the decimals of the input); c_B = 0.284 mol/L via the density of water at
  298.15 K (the 0.4% density change to 310 K is below the precision printed); Π = 7.32 bar.
- **Reverse osmosis:** least energy at zero recovery Π V with the measured 25.9 bar: 2.59 MJ =
  0.719 kWh per m³, against 3.5–4.5 kWh/m³ (best 3) for plants; brine Π at the 50% single-pass
  recovery, 51.8 bar, against the 55–70 bar pumps. P7.2 does the integral (1.00 kWh/m³ at 50%).
- **Dialysis:** qualitative only (no numbers were sourced), with the principle that only particles
  that cannot cross a membrane contribute to the osmotic pressure across it.
- **History:** three sentences on Pfeffer (1877, porous porcelain cell, copper ferrocyanide membrane,
  manometer, pressure proportional to concentration and rising with temperature) and van 't Hoff
  (1887; Nobel Prize 1901), from two new `history` entries. No Look back box.

## The figure and the misconception: data I had to find

The registry had no measured freezing points of glucose, sucrose or NaCl solutions. I added:

- **Glucose and sucrose:** the osmotic virial coefficients of Prickett, Elliott and McGann,
  Cryobiology 60, 30 (2010), Table 2a (B = 0.044 and 0.125 kg/mol), which they fitted to the CRC
  Handbook's measured freezing points (adjusted R² = 1.000), and their Eq. 1 with Table 1 constants
  to turn osmolality back into a freezing point. Open author version in the University of Alberta
  repository. The curves are hence smooth fits to measured data, and the caption says "from fits to
  measured freezing points". I could not check them against the CRC table itself (not open). An
  open ThermoML set for sugar SLE (Migliori et al. 2007, je700062x) exists
  but is unusable (10% glucose depressed by only 0.15 K); I did not store it.
- **NaCl:** Hamer and Wu's osmotic coefficients at 25 °C (already in the registry), converted with the
  same Eq. 1, ln a_w = −2 b M_w φ. These are 25 °C values used at the freezing point; for NaCl the
  temperature dependence of φ between 0 and 25 °C is small, but the caption says "computed from
  measurements on its solutions at 25 °C", and the chapter reader may prefer measured freezing
  points (CRC) if the registry agent can source them. Prickett's NaCl fit was not used: its form
  (k_diss = 1.678) is about 8% low below 0.5 mol/kg.
- Misconception numbers at 0.300 mol/kg: glucose 0.564 K, sucrose 0.578 K (2.5% apart), NaCl
  1.02 K (1.81 times glucose).
- The sentence that sugars bend above K_f b "mainly because each sugar molecule binds several water
  molecules" is the standard hydration explanation, hedged with "mainly"; 7.5 may want to own it.

## Builds

- Print: `build_print.ps1`, veraPDF `PASS ... book_print.pdf ua2` (final build, 2026-11-12).
- HTML: `build_html.ps1`, Ch7.S3.html with 4 box titles, no leftovers; LaTeXML math-parser warnings
  on two inline chains were fixed by splitting them.
- axe-core (audit_all.js, FILTER for Ch7.S3, Ch7, Ch7.Sx*, Chx*, idx): 13 pages, 52 runs,
  0 violations, no page wider than 320 px. The first two runs found the Worked example's and the
  blood-plasma displays too wide at 320 px; both are now split over three lines. axe.min.js removed
  afterward.
- Figure rendered and inspected (labels moved twice to avoid crowding); fonts Arial TrueType
  (pdffonts).

## Registry values added (sandbox `registry/data.json`, all with `added_by: writer, Section 7.3`)

| Path | Value | Source |
| --- | --- | --- |
| species.C6H12O6.osmotic_virial_prickett | B 0.044 kg/mol, max 2.379 mol/kg | Prickett et al. 2010, Table 2a |
| species.C12H22O11.osmotic_virial_prickett | B 0.125 kg/mol, max 2.115 mol/kg | same |
| species.H2O.freezing_point_osmolality_prickett | T0 273.15 K, W1 0.01802, Δs 22.00, R 8.314 | same, Eq. 1, Table 1 |
| species.lysozyme.molar_mass | 14331.2 g/mol | PDBj entry 2HUB, polymer formula weight |
| materials.seawater.swro_specific_energy | 3.5–4.5, best 3 kWh/m³ | Schunke et al. 2020 (the registry's SWRO source) |
| materials.seawater.swro_recovery_single_pass | 50% | same, Table 1 |
| materials.blood_plasma.osmolality_normal | 275–295 mmol/kg | MedlinePlus, "Osmolality blood test" |
| materials.human_body.temperature_normal | 37 °C | MedlinePlus, "Body temperature norms" |
| materials.isotonic_saline.nacl_mass_concentration, osmolarity_calc | 9.0 g/L; 308 mOsmol/L (calc.) | Pfizer label, 0.9% Sodium Chloride Injection, USP |
| history.pfeffer-osmometer-1877, history.vanthoff-osmotic-1887 | | Embryo Project Encyclopedia (Arizona State University), two articles by S. Parker |

The Embryo Project pages are secondary sources; a primary check (Pfeffer 1877, van 't Hoff,
Z. physik. Chem. 1887) would be better if the history checker wants one. The 1887 date comes from
the reference list of the Pfeffer article.

## Registry check (work/ch07/flags_registry.json)

Read in full. N4 concerns me: cyclohexane Δ_fus H is stored as 2.68 kJ/mol (three figures), so
K_f(cyclohexane) is printed to three figures, 20.4 K kg/mol (E7.2 and the text). If the registry
agent stores the Ruehrwein–Huffman row, only the precision of E7.2 changes. N1, N2, N3 and N5 do not
touch this section.

## Notation (for the chapter batch)

Used as the packet prescribes: A solvent, B solute; b_B, c_B, x_A, x_B, Π; μ_A*(l), p_A*(T),
p_A*(s, T) and p_A*(l, T) (phase first, as the packet suggested, in the Derivation);
V_m,A* (`V_{\mathrm{m,A}}^*`); T_A* for the pure solvent's boiling or freezing point; ΔT positive
for both; K_b and K_f (K_b is also general chemistry's base ionization constant, which Chapter 8 may
use; they never meet in one section). Also M_A (molar mass, the Chapter 1 proposal) and m_A (mass
of the solvent). No van 't Hoff factor symbol; the text counts ions in words.

## Not done, or for the editor

- **Historical image:** Pfeffer's osmometer drawing, Wikimedia Commons
  `File:Pfeffer_Osmotische_Untersuchungen-1-3.jpg` (Fig. 1 of *Osmotische Untersuchungen*; the file
  page cites the 1921 edition; tagged PD-old and Public Domain Mark, 1,028 × 2,000 px). I did not add
  it: the file page carries no US public-domain tag (the work was published before 1931, so it is
  PD in the US, but the rule asks for the tag on the page), it is a "Fotowerkstatt" rework of another
  scan, and I did not inspect the image for damage. Proposed for the editor.
- No osmosis-cell schematic: the text describes the cell in words; one data figure only.
- Cross-references: 6.2, 6.3 and 6.1 are cited by section label only (placeholders in the sandbox);
  7.2, 7.4 and 7.5 by label only. `eq-ch05-gtp-cond`, `eq-ch05-gtp-gh`, `eq-ch03-trn-sub`,
  `eq-ch01-ide-law` exist in the sandbox.
- The text says the Derivation's exact results hold "at any composition for which Raoult's law
  holds"; P7.1 shows the dilute results stay within 1% of the exact ones up to about 1.3 mol/kg.
