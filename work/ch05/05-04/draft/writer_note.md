# Writer note: Section 5.4 Chemical potential and fugacity

Writer agent, 2026-11-12. Sandbox `sandboxes/s54/`. Files: `src/ch05_04.tex`,
`src/ch05_04_exercises.tex`, `src/ch05_04_solutions.tex`, `compute/ch05/ch05_04.py` (writes
`compute/out/ch05_04.tex` and `figures/ch05_04_phi.{pdf,svg,csv}`).

## Length

2,892 words by `tools/prose_stats.py` (boxes included, exercises and solutions excluded), against a
target of 3,200 (4 pages x 800; range 2,560-3,840). That is 90 percent of the target. The outline's
scope is covered: the definition of the chemical potential, mu_B = G_m, the mu_B dn_B term, flow
toward lower mu_B, the ideal-gas form, fugacity and phi, the meaning of the standard state, the
integral for ln phi with Math note and Derivation, the virial and van der Waals forms with their
signs, one figure, a Worked example, a Common misconception and an In practice box. Getting closer
to 3,200 would have meant a second worked example or more history; the box limit (four) is
reached, and the packet rules out phase equilibrium, mixtures and K, so I stopped rather than pad.

## Which route gives which phi (registry flags, flags_registry.json)

- **Integral** (Eq. eq-ch05-fug-lnphi, trapezoids on the 25 bar grid, 0-1 bar from B'): nitrogen,
  methane, hydrogen (figure, Worked example, misconception, In practice, natural-gas cylinder,
  E6, P1). Checks in the script: for N2 the integral agrees with the G route to 8e-5 in ln phi at
  every grid point up to 600 bar; halving the grid (50 bar steps) changes ln phi(600 bar) by an
  estimated 1e-5 (CH4, H2) to 8e-5 (N2), Richardson estimate.
- **G route** (G_m = h - Ts from `isotherm_300K_hs`, referred to 0.01 bar): every carbon dioxide
  value (lead 38.1 bar at 50 bar, phi at 1 bar, P3). Flag N1 applied: the script adds
  ln phi(0.01 bar) = B'(0.01 bar) to the G route (5e-5 for CO2). For the record, the 25 bar
  integral would be 0.18 percent low for CO2 at 50 bar; not used. The text says which route the
  CO2 value uses and why (one clause on the vapor pressure, no phase transition treated).
- The point at 1.005 bar where CO2 reaches mu° and its molar volume 0.97 percent below RT/p° use the
  first-order virial form with B as printed in Table 1.x (the script asserts it matches the G route
  at 1 bar to 2e-4 in ln phi).

## Registry

No values added. Used: `species.<gas>.isotherm_300K` (N2, CH4, H2, He, CO2),
`species.N2.isotherm_300K_hs`, `species.CO2.isotherm_300K_hs`, `species.N2.low_pressure_isotherms`,
`species.Ar.Tc/pc`, `species.<gas>.eos.R` (each gas reduced with its own equation's R, per
eos_R_note), R from `gas_constant()` for everything a student computes. `sig()` imported from
`compute/registry.py`; no local copy.

**B values.** Recomputed in the script by Section 1.3's method and asserted to agree with Table 1.x
within 0.1 cm3 mol-1; student-facing numbers use the printed table values. Hydrogen recomputes to
14.54 (rounds to 14.5) against the printed 14.6, because Section 1.3 reduced the H2 and He densities
with the CODATA R and I used `species.H2.eos.R` (8.314472). Harmless here, but the Chapter 1 numbers
checker may want to know that the table's last digit for H2 depends on that choice.

**In practice box: missing tank data.** The registry has no rated tank pressure or hydrogen data
at a tank condition, so the box uses the 300 K isotherm at its highest pressure (600 bar) and says
"several hundred bar" in words. Proposal for the registry agent: the nominal working pressure of
vehicle hydrogen tanks (70 MPa, UN GTR No. 13 or SAE J2579, from the document itself) and WebBook
hydrogen at 288.15 K up to 700 bar; then the box could use the real condition. The sentence that
dissolved hydrogen in steel follows the fugacity (not the pressure) is a statement of physics
(equal chemical potentials), with no number; the part editor may want a registry source anyway.

## Packet points I did differently or am unsure about

- **Math note placement.** The packet puts the d ln p Math note inside the Derivation. No section
  so far nests a `mathnote` inside a `derivation` (tcolorbox inside tcolorbox, a tagging risk), so I
  state Eq. eq-ch05-fug-lnphi in the text, follow it at once with the Math note, and then give the
  Derivation. The Math note is still at the first appearance of the integral.
- **Dummy variable p'.** The integral uses p' for the pressure along the path (the upper limit is
  p). Not a new symbol, but notation.md does not list it; the prime is the same mark as in B', C'.
  The alternative is the common but sloppy ∫(Z - 1)/p dp. Editor's choice.
- **mu_B(1), mu_B(2)** for the two regions in the flow argument (region in parentheses, species
  label kept). **mu_B^id** for the ideal-gas value (notation.md §1 superscript id); no superscript *.
  Named gases: mu_N2, mu_H2, mu_CO2.
- **Collision B (species label vs coefficient).** Checked every display: no display contains both
  mu_B and the coefficient B. The derivation uses mu_B but no virial coefficient; Eq.
  eq-ch05-fug-virial and the van der Waals form contain B but no mu_B.
- **Forward pointers.** One outside Chapter 5: Chapter 8 (high-pressure gas reactions) in the
  misconception box. The sentence on mixtures (mu_B is no longer a molar Gibbs energy there) names no
  chapter. Section 5.1-5.3 are cited by label: 5.2 for dG = V dp - S dT, 5.3 for G_m(p) and the
  slopes, 5.1 for the criterion dG <= 0, for Delta_f G° and the fuel cell. Chapter 4 only by label
  (4.1 second law, 4.4 trapezoids).
- **mu° and Delta_f G°.** The text says tables give mu_B° = G_m° relative to the elements, "which makes
  it the standard Gibbs energy of formation of Section 5.1". Please check that this agrees with how
  5.1 words the convention.
- **No equation of 5.3 cited**, only `sec-ch05-gtp`; ∫dp/p is not re-derived (G_m(p) is quoted from
  5.3), so there is no duplicate Math note for the chapter reader to remove.
- **Figure style.** Three series in garnet, steel blue and dark gold, each a solid line with its own
  marker (circle, square, triangle) and a direct label; the dashed pattern is reserved for the
  "from B alone" approximation, drawn thin in the series color. This departs from the palette rule
  that pairs each series with its own dash pattern, because the packet asks for dashed virial lines;
  the series are still told apart without color (markers and labels). Rendered and checked: no
  label overlaps.
- **Problem reference.** `Problem~\ref{exr-ch05-fug-co2table}` worked in print (P5.3) but came out
  as "LABEL:exr-ch05-fug-co2table" in the HTML edition (LaTeXML attaches the label to the heading, as
  formatting.md warns for exercises), so the text now says "as the last problem of this chapter
  shows". A working link from a section to an exercise would need a style-file change (orchestrator).
- **Words checked:** "hence" once, no "notice", "very", "really", "simply"; no paragraph over six
  sentences (the Derivation box aside); no sentence over 40 words outside displays; one short
  paragraph opener (the Your turn line); 0.7 colons per 1,000 words; numbers of 10,000 or more
  carry commas (24,943; 20,568.7).
- **History.** No Lewis attribution (no checked source in the registry) and no image, as the
  packet says.

## Build results (final source, 2026-11-12)

- `build_figures.ps1`: all compute scripts and TikZ figures built; `ch05_04_phi` rendered and checked
  (labels clear of curves; first version had the nitrogen and methane labels on lines, moved).
- `build_print.ps1`: three LuaLaTeX passes, no undefined references or warnings reported for the
  section; veraPDF: `PASS ... book_print.pdf ua2`. Pages of 5.4 rendered and read; the curly phi
  appears in print and HTML (U+03C6 in the MathML).
- `build_html.ps1`: Ch5.S4.html, 4 box titles, no leftovers.
- axe-core (tools/axe/audit_all.js, FILTER for Ch5.S4, Ch5, Ch5.Sx*, Chx*, idx; 11 pages at 320 and
  1000 px, details closed and open): see the report line below.
  Result: 44 runs, 0 violations, no horizontal overflow at 320 px. axe.min.js removed afterward.

No Python other than the compute script was left in the sandbox; scratch scripts lived in the
session scratchpad.
