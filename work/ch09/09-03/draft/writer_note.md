# Writer note: Section 9.3 Electrochemistry at work

Writer agent, 2026-11-13, sandbox `sandboxes/s93`. Files: `src/ch09_03.tex`, `src/ch09_03_exercises.tex`,
`src/ch09_03_solutions.tex`, `compute/ch09/ch09_03.py` (writes `compute/out/ch09_03.tex` and
`figures/ch09_03_nerve.{pdf,svg,csv}`), registry additions in `registry/data.json`.

## Length

## Builds (2026-11-13)

- Print: `build_print.ps1`, veraPDF `PASS ... book_print.pdf ua2`, no overfull boxes (a copper
  cell diagram in E9.6 was overfull by 31 pt and is now split into two math pieces).
- HTML: `build_html.ps1`, then axe-core over 15 pages (FILTER as given), 60 runs at 320 and
  1000 px with details closed and open: 0 violations, no 320 px overflow (after splitting five wide
  `align*` lines: the two lead–acid reactions, the oxygen-couple Nernst line, and the two worked-example
  lines). `axe.min.js` removed afterward. "mA h" and "W h" render in MathML as `mA`, `h` units with a
  thin space; ion charges are superscripts.
- Figure `ch09_03_nerve` rendered and checked (labels clear of each other and of the bars).

## Length

`tools/prose_stats.py`: 2,922 words against the target of 3,200 (range 2,560–3,840), median sentence
18 words, 0 short paragraph openers, 0.3 colons per 1,000 words, no paragraph over six sentences in
running text. I stopped about 9 percent below the target because the four topics are covered as the
packet scopes them, and the obvious ways to add words (the alkaline cell's chemistry, electrode
kinetics, the Goldman equation, more fuel-cell thermodynamics) are either outside the scope or already
in Section 5.1.

## Boxes and figure

Common misconception (voltage is not energy), Quick example (fuel-cell stack), In practice
(protecting steel), Worked example (the potentials of a nerve cell). One figure,
`fig-ch09-app-nerve` (computed equilibrium potentials as solid garnet bars, measured resting and peak
potentials as dashed blue bars, direct labels, CSV). No water-drop schematic: the packet made it
optional, every schematic needs a human review, and the text explains the drop in five sentences.
No history, no historical image.

## Registry: how I handled the check's findings

- **N2 (lead sulfate electrodes not in Bratsch).** The lead–acid E° is computed from formation values of
  every species in the whole cell reaction (CODATA; PbO2 from USGS), never as a row of the Bratsch
  table; the text says the two lead sulfate electrodes are "missing from the compilation of standard
  potentials that this chapter uses". I wrote the reaction with HSO4−, as the packet asks
  (Pb + PbO2 + 2 H+ + 2 HSO4− → 2 PbSO4 + 2 H2O). This gives E° = 1.925 V, not the 2.042 V of the
  registry note's SO4^2− form; the two differ by the second dissociation of sulfuric acid
  (2 × 11.31 kJ/mol). The chapter reader should check that 9.1/9.2 do not print 2.04 V for "the"
  lead–acid cell without naming the sulfate form.
- **N5 ("H2/air" not supported).** I use only the DOE rated-power voltage formula
  (77.6/(22.1 + t/°C)) at a chosen 80 °C, 0.760 V, and do not mention air or the 0.8 V performance point.
- **N6 (LiCoO2 "4 V" is vs Li+/Li).** Not used. The text gives only the NMC/graphite cell's 3.6 V.
- **N7 (Fe2+/Fe has two decimals).** All corrosion driving potentials are printed to 0.01 V
  (1.43 V at pH 7, 1.57 V at pH 4.5); the oxygen couple alone keeps three decimals.
- **N1 (Sn2+/Sn dE/dT sign).** Not relevant here (I use only E°(Sn2+/Sn) = −0.141 V).
- **Bratsch's 1 atm basis.** The O2/H2O shift to 1 bar (0.25 mV) is below the three printed decimals;
  the script prints 1.229 V.
- **AgCl/Ag, AgBr/Ag, PbSO4 couples.** AgCl and AgBr are not used. The silver concentration cell in the
  text needs no standard potential.

## Registry values I added (sandbox `registry/data.json`, `added_by` "writer, Section 9.3")

All read on 2026-11-13; quoted sources in each entry.

| Path | Value | Source |
| --- | --- | --- |
| species.{H, O, S, Li, Mg, Al, Zn, Pb}.molar_mass | 1.0080, 15.999, 32.06, 6.94, 24.305, 26.982, 65.38, 207.2 g/mol | CIAAW Abridged Standard Atomic Weights 2024 (new species key Mg) |
| materials.alkaline_aa_cell.{nominal_voltage, capacity_25mA, mass} | 1.5 V; 3000 mA h ±100; 23.0 g | Energizer E91 datasheet, Form EBC-1102Q (copy on a uh.edu course page; the energizer.com URL is 404) |
| materials.lithium_coin_cell.{nominal_voltage, typical_capacity, mass} | 3.0 V; 254 mA h; 3.0 g | Energizer Ultimate Lithium CR2032 datasheet, Form UltimateCR2032EU0920 (copy on a retailer site) |
| materials.lithium_ion_cell.mass_nmc_graphite | 42.77 g | Li et al., Materials 14, 4740 (2021), Sec. 2.1 (same paper as the 3.6 V and 2250 mA h) |
| materials.lead_acid_battery.np7_12_{nominal_voltage, capacity_20h, mass} | 12 V; 7 A h; 2.2 kg | Yuasa NP7-12 technical data sheet (generated July 17, 2026; older sheets give 2.65 kg) |
| materials.neuron.specific_membrane_capacitance_gentet | 0.9 µF cm⁻² | Gentet, Stuart and Clements, Biophys. J. 79, 314 (2000), abstract |

Uncertain points for the numbers checker:
- **The AA capacity is read from a bar chart** (the datasheet prints no number); the 25 mA bar ends just
  below 3,000 mA h. Printed as "about 3.0 A h at a low current", 2 significant figures.
- The two Energizer datasheets were read from third-party copies because the manufacturer URLs
  returned 404. An older Energizer CR2032 sheet gives 235 mA h; I used the one I could read (254).
- Yuasa mass: the current sheet says 2.2 kg, older ones 2.65 kg; with 2.65 kg the specific energy
  would be 110 rather than 140 kJ/kg, and the misconception's factor 4.9 would become about 6.

## Choices the packet left open

- **Protection current.** No design current density or anode-alloy capacity could be read from an open
  source in reasonable time (the UFC tables found were superseded or not openable). The In practice box
  therefore uses a stated protection current of 1.00 A for 365 days and the ideal charge per kilogram
  from zF/M ("at least ... kg"), not an area times a design current density.
- **Fe2+ activity 10⁻⁶** is stated as the corrosion engineers' threshold, as the packet suggests.
- **Fuel-cell operating point** 80 °C (chosen), giving 0.760 V from the DOE formula; Exercise E9.3 uses
  a stated 0.700 V. Both use ΔrH° at 298.15 K, said in the text.
- **Membrane potentials at 310 K** (37 °C keeps its decimals); Nernst slope 61.5 mV per decade at 310 K;
  the concentration-cell slope 59.2 mV at 298.15 K is quoted from the same RT ln10/F as 9.2's 59.16 mV.
- **Problem P9.2 (pump):** no cellular ATP, ADP and Pi concentrations are in the registry, so instead of
  comparing with ΔrG′ at cellular concentrations, the problem asks for the largest [ADP][Pi]/[ATP]
  that lets one ATP drive one cycle (8.1 × 10⁻³), using ΔrG′° = −32.5 kJ/mol at 298.15 K as an
  approximation at 310 K. It cites Section 8.1 for ΔrG = ΔrG° + RT ln Q and 8.3 for the transformed
  values. Section 8.3's own numbers were not read.
- **P9.1 (capacitance)** prints one significant figure throughout, following the 0.9 µF cm⁻² input; the
  cell radius of 10.0 µm is a stated input.

## Notation used that is not in notation.md (for the chapter batch)

E°(Ox/Red) (for example E°(Zn²⁺/Zn)); cell diagrams in 9.1's form; z_J for an ion's charge number
(z_{K⁺}, z_{Cl⁻}); E_mem (membrane potential, inside relative to outside; V_m named once);
E_{K⁺}, E_{Na⁺}, E_{Cl⁻} and the general E_J (equilibrium potential); [J]_in and [J]_out;
a_left and a_right for the two activities of a concentration cell (Eq. 9.x, eq-ch09-app-conc);
a_{J,in}, a_{J,out} once in the derivation. Battery quantities are written in words (capacity, energy,
specific energy), as the packet asks; no η and no φ.

## Other notes

- "Hence" appears twice in the running text (lead paragraph and the water drop), "accordingly" twice.
- The opener's promise of "a number" for each application is met: 1.925 V and 680 vs 140 kJ/kg
  (batteries), 0.760 V and 139.1 kJ heat per mole (fuel cells), 1.43 V and 10.7 kg of zinc per year
  (corrosion), −98, +67 and −91 mV (nerve).
- No forward pointers (the section is the last of Part I); within the section the lithium-ion
  paragraph says once that the 1.229 V of water is computed "for fuel cells below".
- I did not edit the chapter file, the opener, the placeholders for 9.1 and 9.2, or any style file.
