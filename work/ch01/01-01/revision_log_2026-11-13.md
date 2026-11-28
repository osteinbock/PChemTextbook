# Section 1.1 revision on the editor-in-chief's notes of 2026-11-13 (pilot)

Editor run, sandbox `sandboxes/e11`, input `work/ch01/os_notes_2026-11-13.md` items 1–6 (item 7,
Waterston, belongs to Section 1.2). Files edited: `src/ch01_01.tex`, `src/ch01_01_solutions.tex`,
`compute/ch01/ch01_01.py` (nothing else).

## Storyline (private map, written before editing)

- **Question.** What one equation describes every gas at low pressure, and what must its pressure
  and temperature mean for it to hold?
- **Answer.** The equation of state pV = nRT (per molecule pV = N k_B T, R = N_A k_B, exact since
  2019), a limiting law whose special cases are Boyle's, Charles's and Avogadro's laws; p is the
  absolute pressure, measured for instance by the height of a liquid column (p = ρgh), T is
  counted from absolute zero, and in a mixture each gas contributes the partial pressure x_B p.
- **Steps** (one subsection each, after the lead):
  0. Lead: the four quantities of a gas are tied together, and at low pressure the tie is the same
     for every gas (one mole of H2 and of CO2 fill the same 25 L); that tie is pV = nRT; it needs
     absolute p and T from absolute zero, and extends to mixtures.
  1. *The ideal gas law*: what an equation of state is, then pV = nRT and R, its per-molecule form,
     R exact since 2019 (history aside), then the general-chemistry laws as consequences
     (∝ explained), the limiting law, the ideal gas, the molar volume, examples.
  2. *Pressure*: what the p in the law is and how it is measured: force per area, the atmosphere as
     the weight of the air above (Guericke), a liquid column p = ρgh and the barometer (0.76 m of
     mercury, 10.4 m of water, mmHg and torr), absolute against gauge pressure, and hence which R.
  3. *Temperature*: why the T in the law starts at absolute zero: gas volumes at fixed pressure
     extrapolate to zero at −273.15 °C; kelvin, and Celsius in one equation; the misconception.
  4. *Mixtures and partial pressures*: each gas contributes x_B p (Dalton); air, Everest, a diver
     (ρgh returns: 10.2 m of water per bar).

**How 1.1 opens.** With a plain claim, not a puzzle and not the bare result: the pressure, volume,
temperature and amount of a gas are tied together, so fixing three fixes the fourth (the idea of an
equation of state). The striking number (H2 and CO2, a factor of 22 in mass, the same 25 L) comes
second as evidence that the tie is the same for every gas, and the lead names pV = nRT in its fourth
sentence; the equation is displayed in the first subsection, on the first printed page. The old
opening led with the number; Section 1.2's current opening also leads with a striking number (one
nitrogen molecule, fast but going nowhere), so 1.1 no longer opens like it.

## Checks before editing

Measured with a script that follows `tools/prose_stats.py` (key idea excluded, floats dropped);
the share counts words before the first pV = nRT outside the key idea.

First sentences of the paragraphs, in order (before):

1. A mole of hydrogen and a mole of carbon dioxide differ in mass by a factor of 22, yet at 300 K and 1.00 bar each fills about 25 L.
2. A gas pushes on every surface it touches, and the force on a piece of wall divided by the area of that piece is the pressure p.
3. The pascal is a small unit for gas pressures, so this book uses the bar, which is exactly 100,000 Pa.
4. Pressure gauges measure the bending of a diaphragm or of a curved metal tube, or the height of a liquid column.
5. When a warm body touches a cool one, energy flows from the warmer to the cooler until the flow stops and the two reach thermal equilibrium.
6. Gases make particularly good thermometers, because at low pressure they all respond to temperature in the same way.
7. The thermodynamic temperature T starts from absolute zero and is measured in kelvin.
8. (Math note) Two quantities are proportional, V ∝ T, when their ratio stays constant, so that V = constant × T and the graph of V against T is a straight line through the origin.
9. Accordingly, once the temperature is counted from absolute zero, the straight lines of Figure 1.2 become proportionalities, and this proportionality is Charles's law.
10. (Misconception) Many students expect that heating a gas from 20.0 °C to 40.0 °C at constant pressure doubles its volume, because the temperature has doubled.
11. General chemistry describes the behavior of gases at low pressure with three proportionalities, each found with two of the four variables held fixed.
12. We now combine the first two into a single statement for a fixed amount of gas.
13. The gas constant is the product of the Avogadro constant N_A and the Boltzmann constant k_B, which is the gas constant per molecule.
14. (Math note) To solve pV = nRT for one variable, apply the same operation to both sides.
15. The ideal gas law contains the gas laws of general chemistry as special cases.
16. Real gases obey Eq. 1.3 only approximately; the ideal gas law is a limiting law, which every gas approaches more closely the lower its pressure.
17. Dividing Eq. 1.3 by n removes the size of the sample and gives the molar volume V_m = V/n, which for an ideal gas is …
18. (Quick example) With R in liter-bar units, the product RT at 273.15 K is 22.711 L bar mol⁻¹.
19.–22. (Worked example) A cylinder in a welding shop has lost its label. / Method / Answer / Your turn
23. Air, natural gas, exhaled breath, and the gas in a reactor are all mixtures, and their composition is best stated by amount.
24. The definition in Eq. 1.7 holds for any gas mixture, and for a mixture of ideal gases it acquires a physical meaning.
25. The most familiar gas mixture is the atmosphere, whose main components at sea level are listed in Table 1.1 for dry air.
26. (Quick example) On the summit of Mount Everest the air pressure was measured as 253.0 Torr.
27. A climber on the summit therefore breathes air of normal composition at a much lower oxygen partial pressure, and the lungs respond to the partial pressure, not to the mole fraction.

Read as an argument, sentences 2–12 build pressure, temperature, absolute zero and a two-step
combination of Boyle and Charles without saying what they are for; the equation arrives at 13.

**Share before pV = nRT (before): 1,190 of 2,353 words = 51%.**
`prose_stats` (before): 2,447 words, 110 sentences, median 22, 1 colon (0.4 per 1k), 0 short
openers in running text.

## What changed, by note item

| Item | Decision | What changed |
| --- | --- | --- |
| 1 The ∝ sign | done | The proportionality Math note now sits at the first use of ∝ (Boyle's law, p ∝ 1/V, in *The ideal gas law*) and reads the sign: "written V ∝ T, where the sign ∝ reads "is proportional to."" Three sentences; the old fifth sentence (V against θ is linear but not proportional) moved to the Temperature subsection, where the figure is. |
| 2 Opening of the ideal gas law | done, with a reorder | *The ideal gas law* is now the first subsection and opens with what an equation of state is, then displays pV = nRT (Eq. ideal-gas law), then derives Boyle's (with its i/f form), Charles's and Avogadro's laws, the gas thermometer and the combined form p_f V_f/T_f = p_i V_i/T_i as consequences. The two-step Boyle-then-Charles derivation and the paragraph "General chemistry describes … three proportionalities" are gone. History: a two-sentence aside on R, a measured constant until the SI revision of May 20, 2019, exact since (registry history `si-2019-defining-constants`; no new entry). Pressure and Temperature now follow as "what p and T in the law must mean". |
| 3 R = N_A k_B paragraph | done | Rewritten plainly: written for the number of molecules N, with N = n N_A, the law reads pV = N k_B T, where k_B is the Boltzmann constant and R = N_A k_B (k_B is the gas constant per molecule). The liter-bar derivation of R shrank to one clause ("a liter-bar is 100 J"). |
| 4 Which R | done | New paragraph closing *Pressure*, after atm is defined: 8.3145 J K⁻¹ mol⁻¹, 0.083145 L bar K⁻¹ mol⁻¹ and 0.082057 L atm K⁻¹ mol⁻¹ are one constant in different units; pick the one matching the units of p and V, or work in SI; this book uses the first two. The L atm value is new (`s11-R-latm`, 5 significant figures like the other two; OS's note wrote 0.08206). |
| 5 Mole fraction x_B | done | y_B → x_B in Eq. mole fraction, Eq. partial pressure, the sum, Table 1.1 header and note, the Everest Quick example, and the heliox solution (`ch01_01_solutions.tex`). Compute keys keep their old names (`s11-air-y-…`, not printed). Not touched: 7.4 and 8.4, and any 1.2–1.4 uses (other sections). |
| 6 Hydrostatic pressure | done | New paragraph in *Pressure*: a column of height h and density ρ presses on its base with p = ρgh (new label `eq-ch01-ide-hydrostatic`, for 6.3 and 6.4 to cite), the excess pressure at depth, the mercury barometer (ρ = 13,533 kg m⁻³ at 298 K from the registry's molar mass and molar volume, as in 6.4; 1 atm holds about 0.76 m), a water barometer would need 10.4 m, mmHg and the torr (760 Torr = 1 atm, close to 1 mmHg). The term "hydrostatic pressure" is \term-ed (index entry). It returns in the last Mixtures paragraph: every 10.2 m of fresh water adds 1 bar for a diver. All numbers through `\val` from the script (`s11-g`, `s11-hg-rho`, `s11-w-rho`, `s11-hg-h`, `s11-w-h`, `s11-w-hbar`, `s11-w-dp`), computed from the printed inputs. The column height is printed to two figures ("about 0.76 m") on purpose: with mercury at 298 K the column is 0.763 m, and the registry has no 0 °C mercury density, so the text does not claim that 760 mm follows from it. |

Other changes, for the pilot goals and the common brief:

- (c) Detours shrunk: the θ/°C passage lost the quantity-calculus explanation, the reverse
  conversion and the triple point in °C (Eq. Celsius and its label stay); pressure units now serve
  the barometer step (atm → mercury column → mmHg → torr). No box fits unit conventions under the
  fixed box types, so they shrank rather than moved.
- Misconception box opener "Many students expect" → "It is tempting to think that" (spec
  2026-11-13: never "Many students"; 1.2–1.4 boxes still open with "Many students", for their
  editors and the chapter editor).
- Molar volume is now defined (\term) in the limiting-law paragraph, where it is first used; the
  ideal-gas definition and Eq. molar volume follow it. The "small spread of the meeting points"
  clause went, because the figure now comes later.
- Compute script: the local `sig()` replaced by the shared one in `compute/registry.py` (output
  checked identical before the new values were added); new values listed above; docstring updated.
- Labels: every existing label kept (`sec-ch01-ideal`, `eq-ch01-ide-law/-boyle/-combined/-vm/
  -celsius/-molefrac/-partial/-dalton`, `fig-ch01-ide-hemispheres/-charles`, `tab-ch01-ide-air`,
  `ex-ch01-ide-density`); one added (`eq-ch01-ide-hydrostatic`). Equation numbers shift (the law
  is now Eq. 1.1), which only matters for printed references, all via \ref.
- Symbols ρ (density) and g (acceleration of free fall) are not in `spec/notation.md`; 6.3 and 6.4
  already use them the same way. Noted for the editor-in-chief, no spec change proposed (pilot rule).
- Length: 2,353 → 2,344 words by the arc script (prose_stats 2,447 → 2,438), within 1%.

## Checks after editing

First sentences of the paragraphs, in order (after):

1. The pressure, volume, temperature, and amount of a gas are tied to one another, so that fixing any three of them fixes the fourth.
2. *(The ideal gas law)* A relation that ties the pressure of a substance to its volume, temperature, and amount is an equation of state.
3. (Math note) To solve pV = nRT for one variable, apply the same operation to both sides.
4. The ideal gas law can also be written for the number of molecules N instead of the amount.
5. The gas laws of general chemistry follow from Eq. 1.1 when two of the four variables are held fixed.
6. (Math note) Two quantities are proportional when their ratio stays constant, written V ∝ T, where the sign ∝ reads "is proportional to."
7. Real gases obey Eq. 1.1 only approximately; the ideal gas law is a limiting law, which every gas approaches more closely the lower its pressure.
8. (Quick example) With R in liter-bar units, the product RT at 273.15 K is 22.711 L bar mol⁻¹.
9.–12. (Worked example) A cylinder in a welding shop has lost its label. / Method / Answer / Your turn
13. *(Pressure)* A gas pushes on every surface it touches, and the force on a piece of wall divided by the area of that piece is the pressure p that enters the ideal gas law.
14. Air at sea level is at a pressure close to the standard atmosphere, defined as 1 atm = 101,325 Pa, or 1.01325 bar.
15. A column of liquid presses on its base in the same way, by its weight.
16. Most other pressure gauges measure the bending of a diaphragm or of a curved metal tube.
17. Because pressure comes in several units, so does the gas constant.
18. *(Temperature)* When a warm body touches a cool one, energy flows from the warmer to the cooler until the flow stops and the two reach thermal equilibrium.
19. Gases make particularly good thermometers, because at low pressure they all respond to temperature in the same way, and they also show where the temperature in the ideal gas law must start.
20. The thermodynamic temperature T is counted from absolute zero and measured in kelvin, and on this scale the triple point of water, where ice, liquid water, and water vapor coexist, lies at 273.16 K.
21. (Misconception) It is tempting to think that heating a gas from 20.0 °C to 40.0 °C at constant pressure doubles its volume, because the temperature has doubled.
22. *(Mixtures)* Air, natural gas, exhaled breath, and the gas in a reactor are all mixtures, and their composition is best stated by amount.
23. The definition in Eq. 1.8 holds for any gas mixture, and for a mixture of ideal gases it acquires a physical meaning.
24. The most familiar gas mixture is the atmosphere, whose main components at sea level are listed in Table 1.1 for dry air.
25. (Quick example) On the summit of Mount Everest the air pressure was measured as 253.0 Torr.
26. A climber on the summit therefore breathes air of normal composition at a much lower oxygen partial pressure, and the lungs respond to the partial pressure, not to the mole fraction.

Read as an argument: the tie (1), the equation that is the tie (2–7), using it (8–12), what its p
is and how it is measured (13–17), why its T starts at absolute zero (18–21), mixtures (22–26).
Weakest link: 18, the thermal-equilibrium opener of *Temperature*, still reads as a definition
rather than a step; 19 carries the step ("show where the temperature in the ideal gas law must
start").

**Share before pV = nRT (after): 169 of 2,343 words = 7%** (before: 51%). The formula is displayed
as Eq. 1.1 on the first printed page (printed p. 4, left column); the key idea above the lead also
carries it, in both versions.
`prose_stats` (after): 2,437 words (before 2,447), 105 sentences, median 22, 7 short sentences
(2.9 per 1k), 1 colon (0.4 per 1k), 0 short openers in running text (the two it lists are the table
header and table note, as before).

## Builds and checks (2026-11-13/14)

- Compute script rerun; every `\val{s11-…}` in the three 1.1 files resolves.
- `build_figures.ps1`: done (6.1 min); the 1.1 figure is unchanged.
- `build_print.ps1`, first run (61.5 min): PASS PDF/UA-2. On the rendered pages the "which R"
  sentence (three long unit strings between paired em dashes) set as a loose line, and "The air
  around us" read oddly for a sea-level value; both reworded ("Its three common values, …";
  "Air at sea level …") and the print rebuilt (51.8 min): **veraPDF `PASS … book_print.pdf ua2`**.
  The one Overfull warning (1.3 pt, lines 261–272) is in another file, as before.
- Column gaps, printed pages 4–7 (Section 1.1 runs from the chapter's first page to page 7, where
  1.2 begins): **0 columns with a gap over 10%**. Equation 1.1 (pV = nRT) is in the left column of
  page 4, the first printed page.
- HTML: LaTeXML with --timeout=2400 from a scratch copy of `build_html.ps1` (the first HTML run
  started before the two rewordings and was rebuilt, 2 × about 32 min): "Conversion complete: No
  obvious problems".
- axe-core 4.14 (`tools/axe/audit_all.js`, FILTER `/^(Ch1\.S1|Ch1|Ch1\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  **17 pages, 68 runs, 0 violations, no overflow at 320 px**. axe.min.js removed afterward.
- Printed pages 4–7 rendered at 110 dpi: `work/ch01/01-01/revision_pages/ch01_01_p4.png` … `_p7.png`.

## For the editor-in-chief

- The section now runs the law first and its variables after: lead → the ideal gas law (with the
  general-chemistry laws as consequences) → Pressure → Temperature → Mixtures. That reverses the
  outline's "pressure and temperature as measured quantities; the gas laws combined" order; the
  scope is unchanged.
- ρ and g are used without a notation.md row (as in 6.3 and 6.4).
- "Before you start" of Chapter 1 and the misconception openers in 1.2–1.4 ("Many students") are
  outside this section.
