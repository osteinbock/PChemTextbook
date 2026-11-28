# Editor log: Section 7.3 Colligative properties

Editor, 2026-11-12 (prompt `work/prompts/editor_common_v2.md` plus the orchestrator's root points).
Files edited in `sandboxes/s73/`: `src/ch07_03.tex`, `src/ch07_03_exercises.tex`,
`src/ch07_03_solutions.tex`, `compute/ch07/ch07_03.py` (and its outputs), and one registry entry
added (`species.H2O.liquid_density_body_temperature`, WebBook IAPWS-95, 310.15 K, 1 bar,
55.138185 mol/L, `added_by: editor, Section 7.3`). Nothing else touched.

## Decisions

| Flag | Decision | Reason | What changed |
| --- | --- | --- | --- |
| S1 | accept | "Pressure to reverse osmosis" is the osmotic pressure again; vapor-pressure lowering, which 7.3 owns, was missing | Lead now lists the four colligative properties: vapor-pressure lowering, freezing-point depression, boiling-point elevation, osmotic pressure; first subsection names the vapor-pressure lowering, $p_A^* - p_A = x_B p_A^*$, from Raoult's law (applied, not derived); heading "One term, three effects" became "One term, four effects" to match |
| S2 | accept | The NaCl curve is computed from Hamer–Wu 25 °C osmotic coefficients, not measured freezing points; the registry has no 0 °C coefficients, and by the numbers checker's reading Archer's Table 9 gives 273 K values at only five molalities (0.1, 0.5, 1, 3, 6 mol/kg; not reopened by me), too coarse for a curve over 0–2 mol/kg; the orchestrator allowed the plain-statement route | Text, caption, long description and E7.4 now say plainly that the salt curve is an estimate from measurements at 25 °C taken as unchanged at the freezing point; "measured curves" became "sugar curves" |
| S3 | accept | The salt's shortfall shows from the lowest molalities | "Sodium chloride falls a little below the upper line already at the lowest molalities shown, because its ions do not act as fully independent particles" (pointer to 7.5); dropped "all three curves leave their lines" and "The salt stays below twice the sugar value" |
| S4 | accept | Box dismissed the water binding the text invokes and contradicted the figure | Dropped "and more hydroxyl groups to bind water"; box now says "In a dilute solution the solute enters only through the number of its particles" and that sucrose's small excess is the water binding described above, vanishing on dilution |
| S5 | accept | Dialysis removes excess water by ultrafiltration; matching the ions keeps the blood's electrolytes | Rewrote the artificial-kidney paragraph: ions matched so the blood keeps sodium and chloride; urea diffuses out; only proteins set an osmotic pressure across the membrane, and it is small; excess water drawn off by a pressure on the blood side that filters it through the membrane |
| S6 | accept | Osmometry is no longer "the method of choice" | "Among the colligative properties, only the osmotic pressure is large enough to give the molar masses of large molecules." |
| S7 | accept | Exact results also assume constant transition enthalpy | Added "and the transition enthalpy stays constant" |
| S8 | accept | Isotonic requires solutes that cannot cross the cell membrane | Isotonic now defined by the solutes that cannot cross the cell membrane |
| S9 | accept | 51.8 bar is the van 't Hoff proportionality, not a measured brine value | "its osmotic pressure, by the van 't Hoff proportionality, is about 51.8 bar" |
| S10 | accept | 1877 is the publication date | "Pfeffer published osmotic pressures in 1877, measured with a cell ..." |
| S11 | accept | Dotted line lay between the glucose label and its curve | Sugar labels moved to the right-hand ends of their curves, outside the axes; figure re-rendered and inspected (3.28 in wide) |
| N1 | accept | Same as S2 | E7.4 rewritten (see P9); no printed value now presents the salt curve as measured; the curve is used only as a stated estimate (E7.4(b) prints its molality to two figures) |
| N2 | accept | Benzene's vaporization enthalpy must print as Sections 3.1 and 4.2 print it | Script takes it from `species.C6H6.saturation_enthalpies` at the 1 atm row (asserted to be at the same T as the boiling point): 30.75 kJ/mol; K_b of benzene stays 2.64 |
| N3 | accept | Water's transition entropies must print as Section 6.2 prints them | 21.99 and 108.9 J K⁻¹ mol⁻¹ (sig 4); the crossing shift at boiling becomes 0.287 K |
| N4 | accept | Plasma converted with water's density at 298 K | Registry entry added (density at 310.15 K, 0.993 kg/L); c_B = 0.283 mol/L, Π = 7.29 bar, column height from the same density; E7.5 ratio becomes 9% |
| N5 | accept | One in a hundred molecules, not per hundred solvent molecules | "one solute particle in every hundred molecules of the solution" |
| N6 | accept | NaCl data temperature printed through the seawater key | Own key `s73-hw-TC`; both 25 °C values asserted against the registry entries' conditions strings (neither entry has a numeric T field; the registry agent could add one) |
| N7 | reject | No change needed while the registry holds 2.68 kJ/mol | none |
| Y1 | accept | US spelling | "canceling" |
| Y2 | accept | Bare K is Chapter 8's equilibrium constant | "so that $K_b b_B$ and $K_f b_B$ are temperatures" |
| Y3 | accept (as S1) | Duplicate of S1; resolved with vapor-pressure lowering instead of a list of three | see S1 |
| Y4 | accept | Osmosis described twice | Removed the two osmosis sentences from the particle-counting paragraph; the Section 5.4 citation moved into the osmotic-pressure subsection |
| Y5 | accept | Unclear sentence and idiom | "Counting particles is also what separates a salt from a sugar in Figure 7.x." |
| Y6 | accept | Run-on | Semicolon and "the weighed masses then give the molar mass" |
| Y7 | accept (as S6) | Same sentence | see S6 |
| Y8 | accept | "such a plant" had no antecedent | "Reverse osmosis separates fresh water from seawater without boiling it, and the osmotic pressure of the seawater sets the least pressure a desalination plant must apply ..." |
| Y9 | accept | Dialysis rule stated twice | Second clause deleted |
| Y10 | accept | Nine-sentence blood paragraph | Split at the red blood cell |
| Y11 | accept (orchestrator's form) | 8.2 also has a "van 't Hoff equation" | `\opchemterm{van 't Hoff equation}\index{van 't Hoff equation!osmotic pressure}` (no style-file change needed) |
| Y12 | reject | Headings are standard quantity names, kept under the title rule | none |
| Y13 | accept (as S5) | Same contradiction | see S5 |
| Y14 | accept | Packet asks to name the van 't Hoff factor once in words; "nearly twice" blurred the ideal count | "in the ideal count it counts twice, the number that general chemistry calls the van 't Hoff factor" |
| Y15 | accept | Awkward phrasing, undefined label | "is 6.77 times ..."; "These numbers restate the nearly parallel liquid and solid lines of the μ–T plot." |
| Y16 | accept | "drips" is British usage; participle needs commas | "intravenous infusions ... which, counted as ions, is ..." |
| Y17 | accept | Nobel clause read as an aside | Sentence ends at "as gases" |
| Y18 | accept | Imperative in body text | "We place pure water and an aqueous solution ..." |
| Y19 | accept | Mixed unit symbol and words in the long description | "kelvin kilograms per mole" |
| Y20 | accept | IUPAC term | "the amount of water is 1/M_A" |
| P1 | accept | Math note needed integration a struggling student cannot do | Math note leads with the tangent line at x = 0: the curve passes through 0 with slope −1/(1 − x) = −1 (chain rule named), so ln(1 − x) ≈ −x; next series term −x²/2 (series as in Section 1.3) gives the relative error x/2; number at x = 0.01 kept. Four sentences |
| P2 | accept | Skipped algebra | Shown: multiplying both sides by −R(T_A*)²/Δ_fus H gives ΔT = R(T_A*)² x_B/Δ_fus H; and x_B ≈ n_B/n_A = n_B/(m_A/M_A) = (n_B/m_A)M_A = b_B M_A (dividing by a fraction is multiplying by its inverse); then inserting gives Eq. bp/fp |
| P3 | accept | Logarithm rule unnamed at the subtraction | Rule ln a − ln b = ln(a/b) named; the regrouped difference displayed; the second ratio is 1 (ln 1 = 0), the first is x_A |
| P4 | accept | x_A = 1 − x_B and the particle count unstated | Stated where the vapor-pressure lowering is introduced: "because the mole fractions add to 1, x_A = 1 − x_B, where x_B counts every dissolved particle" |
| P5 | accept (as S1) | Same | see S1 |
| P6 | accept (as S4) | Same | see S4 |
| P7 | accept | Text answered E7.1 (benzene) | Benzene's K_f and the molar-mass reason removed from the text; E7.1 unchanged except 30.75 (N2) |
| P8 | accept | Text printed E7.2(a)'s answer | Text now says only that cyclohexane's constant is about 11 times water's |
| P9 | accept | E7.4 repeated the Worked example | E7.4 turned around: NaCl molality and mass per kilogram for a brine liquid to 5.00 K below 273.15 K (1.34 mol/kg, 78.3 g); (b) more or less salt given the salt curve, with the curve's molality (about 1.4 mol/kg) in the solution |
| P10 | accept | E7.5(b) could not be answered | Text says the plasma value is a measured osmolality counting particles by their actual effect; E7.5(b) says the plasma value rests on it; solution gives the salt curve's 7% shortfall at that concentration |
| P11 | accept | Text printed P7.1's threshold | Text now gives one row only (0.77% at 1.0 mol/kg); the 1% threshold stays with the problem |
| P12 | accept | Molality-to-concentration step only in words | c_B = b_B ρ displayed with numbers (density at body temperature, N4) |
| P13 | accept | Molality and mole fraction unconnected by a number | "for water x_B = 0.01 corresponds to a molality of about 0.555 mol/kg" |
| P14 | accept (as N5) | Same | see N5 |
| P15 | accept | Key idea 34 words | Now 31 words |
| P16 | accept | No pointer to the integral in P7.2 | "(the integral is the one of isothermal expansion work, Section 2.2)" |
| P17 | reject | Seven exercises already; the dialysis subsection is qualitative and has no sourced numbers for a quantitative item | none |
| P18 | accept | Equal μ to equal vapor pressure asserted without reason | One clause added |
| B1 | reject | Column gap is sandbox pagination (placeholders for 7.1, 7.2); the Math note was rewritten anyway; recheck after the chapter merge | none |
| B2 | reject | Same, sandbox pagination; recheck after merge | none |
| B3 | accept | Underfull line in E7.5 | Molar mass moved after "per liter" |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 11 | 0 | 0 |
| numbers | 6 | 1 | 0 |
| style | 19 | 1 | 0 |
| pedagogy | 17 | 1 | 0 |
| build | 1 | 2 | 0 |

## Builds and checks (after all edits)

- `compute/ch07/ch07_03.py` rerun: every `\val` key used is defined; figure re-rendered and inspected.
- `build_figures.ps1`, `build_print.ps1`: veraPDF `PASS ... book_print.pdf ua2`; index shows
  "van 't Hoff equation, osmotic pressure" as a subentry. `build_html.ps1`: Ch7.S3.html with 4 box
  titles, no leftovers.
- axe-core (`audit_all.js`, FILTER for Ch7.S3, Ch7, Ch7.Sx*, Chx*, idx): 13 pages, 52 runs,
  0 violations, no page wider than 320 px; `axe.min.js` removed afterward.
- prose_stats: 3,347 words (target 3,200, range 2,560–3,840), median sentence 22, 0 short
  openers, 0.3 colons per 1,000 words.

## Sandbox sync

The sandbox's `opchem-print.sty` predated commit 106af91 (`\opchemterm` in print), so the first print
build stopped at `\opchemterm` (undefined control sequence). I copied `book/opchem-print.sty` into the
sandbox; the diff was exactly that commit (four lines). The HTML binding already had it. No style file
was changed in `book/`.

## Other root points from the orchestrator

- **Pfeffer osmometer image:** stays a proposal (no verified license); not added.
- **Heading rename:** "One term, three effects" → "One term, four effects" (consistency with S1, not a
  commercial-title rename). No commercial-title renames.
- **Notes for the registry agent:** `species.NaCl.activity_osmotic_hamer_wu` and
  `materials.seawater.osmotic_coefficient_millero` carry their temperature only in a conditions
  string; a numeric `T` would let the script read it. Archer 1992 Table 9 (273 K) could replace the
  25 °C estimate if enough molalities were stored.
