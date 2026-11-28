# Writer note: Section 2.4 Adiabatic changes

Writer draft, 2026-11-11, sandbox `sandboxes/s24`.

## Files

- `src/ch02_04.tex` (section), `src/ch02_04_exercises.tex` (E: 6, P: 2), `src/ch02_04_solutions.tex`
- `compute/ch02/ch02_04.py` writes `compute/out/ch02_04.tex` (all `s24-` keys) and
  `figures/ch02_04_adiabat.{pdf,svg,csv}`
- `registry/data.json`: three new entries under `materials` (below)

## Build results (final source)

- Print: `build_print.ps1`, no overfull boxes, veraPDF `PASS ... book_print.pdf ua2`.
- HTML: LaTeXML "Conversion complete: No obvious problems". axe-core (`audit_all.js`,
  FILTER `/^Ch2\./`, 8 pages, 32 runs at 320 and 1000 px, details closed and open): 0 violations,
  no page wider than 320 px. Earlier runs found one empty-table-header (a math-only γ header) and
  a 320 px overflow (an inline chain in the misconception box, then a three-part line in the
  derivation); all three fixed.
- Figure `ch02_04_adiabat` rendered and inspected; temperature labels at the curve ends were
  dropped because they touched the axis (the end temperature is in the text and long description).

## Contents and boxes

Key idea; lead (diesel hook); "Work without heat" (term *adiabatic process*, Eq. adi-w,
`w = n C_V,m ΔT` for any adiabatic change of an ideal gas); Common misconception (temperature
constant because no heat flows); "Reversible adiabatic change of an ideal gas" with two Math notes
(separating variables; number times log is log of a power, and undoing a log by exponentiating),
Derivation 2.x (assumptions first, dimensions checked) to `T_f/T_i = (V_i/V_f)^(R/C_V,m)`; term
*heat-capacity ratio*, γ; Table of measured γ (He, Ar, N2, CO2) against 5/3 and 7/5; limiting case
C_V,m → ∞ gives the isotherm; `pV^γ = constant` and `T_f/T_i = (p_f/p_i)^(R/C_p,m)` derived in the
text; "Adiabats and isotherms" (term *adiabat*, Figure, slopes −p/V and −γp/V, work comparison);
"Compression in a diesel engine" (Worked example; temperature-dependent C_V check); Quick example
on rising air (pressure at 1 km from the standard atmosphere) and a short cloud paragraph;
"Irreversible adiabatic changes" (argon example, closing consequence). Four boxes: misconception,
derivation, worked example, quick example.

∫dT/T is not explained again; the derivation cites Section 2.2. The power rule for derivatives
is used in one clause (2.3's Math note already states it implicitly).

## Registry values added (`materials`)

- `diesel_fuel_no2.autoignition_temperature`: 254–285 °C. ICSC 1561, Diesel fuel No. 2
  (October 2004), ILO/WHO, https://www.inchem.org/documents/icsc/icsc/eics1561.htm (fetched and read).
- `diesel_engine.compression_ratio_range`: 14–22, and `diesel_engine.compressed_air_temperature_min`:
  "in excess of 526 °C". Encyclopaedia Britannica, "Diesel engine",
  https://www.britannica.com/technology/diesel-engine (read in the browser pane; automated fetch
  returns 403). An encyclopedia, not a primary engineering source; a registry checker may prefer an
  engine textbook or SAE source.
- `us_standard_atmosphere`: T0 = 288.15 K, p0 = 101325 Pa, lapse rate −6.5 K/km (0–11 km),
  R* = 8.31432 J K⁻¹ mol⁻¹, g0' = 9.80665, from the U.S. Standard Atmosphere 1976 (NTRS 19770009539).
  **Not checked against the printed report**: the PDF exceeds the fetch size limit, so the table
  and section numbers in the `source` strings are from memory and flagged in the entry's `_note`.
  The values themselves reproduce the standard's tabulated 89 874.6 Pa at 1 km geopotential
  altitude (asserted in the script). M0 is the stored `dry_air.molar_mass`.

The orchestrator's numbers check (γ of air = 1.400, four significant figures; one convention for
the molar mass of air) is followed: only the stored M0 is used, and the normalized Shomate C_p,m of
air (temperature check of the diesel example) is never combined with a molar mass.

## Unsure / could not follow

- **No In practice box.** `formatting.md` §5 lists `\begin{practice}{title}`, but neither
  `opchem-print.sty` nor `opchemhtml.sty.ltxml` defines it, and the packet forbids editing the style
  files. The cloud case is therefore a Quick example plus a paragraph. Request: add the `practice`
  environment to both style files.
- **Chosen inputs.** The diesel compression ratio 18 and intake 300 K are chosen inside the
  registry range; γ = 1.400 for air throughout (registry). The Your turn uses the registry's low
  end, 14.
- **Constant heat capacity.** As the packet asks, the script checks the diesel example with C_p,m
  of air from the Shomate fits (mole-fraction-weighted N2, O2, Ar, CO2): T_f = 898 K instead of
  953 K. The text reports this (55 K lower) without showing the integral, since the polynomial
  symbols τ, c0 … c−2 are still pending.
- **Altitude.** "1 km" is the geopotential altitude of the standard atmosphere, written in words
  through `\val{s24-qe-alt}`; geometric and geopotential altitude differ by 0.2 m at 1 km, so the
  text does not mention the distinction. No altitude, density or gravity symbol is used.
- **Claims without numbers** (judgment calls, flagged for the checkers): "fair-weather clouds have
  flat bases"; the diesel stroke is "close to reversible because the piston moves slowly compared
  with the speed at which pressure evens out" (no piston-speed or sound-speed value given).
- **Real-gas table.** Measured C_p,m − C_V,m of CO2 at 1 bar is 8.507 J K⁻¹ mol⁻¹, not R; the
  table shows the measured values as stored, and γ is computed from them.
- **Word count**: prose_stats counts 2,220 words (median sentence 21 words, one short opener, the
  lead's "A diesel engine has no spark plug."; 0.5 colons per 1,000 words). That is below the
  2,560 lower edge; the outline's scope is covered, so I stopped rather than pad.
- **Table form**: the heat capacities are shown as C_p,m/R and C_V,m/R (dimensionless, so they
  compare directly with 3/2, 5/2, 7/2) and the gases as formulas, so that five columns fit one print
  column (the first version, in J K⁻¹ mol⁻¹ with names spelled out, ran 48 pt into the margin).
  A header holding only math ($\gamma$) failed axe's empty-table-header rule; every header now has
  some text ("γ, measured", "C_p,m/R" with the slash as text).
- **Reflow**: an inline chain in the misconception box was 8 px too wide at 320 px; split into
  short pieces.
- **Linear-molecule exponent**: the text prints γ − 1 for linear molecules with the key
  `s24-gm1-air` (air's adopted γ − 1, equal by assertion to 7/5 − 1).
