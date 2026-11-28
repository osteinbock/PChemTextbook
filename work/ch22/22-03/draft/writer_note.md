# Writer note: Section 22.3 Vibrations of diatomic molecules

Writer, sandbox `sandboxes/s223`, 2026-11-15. Prompts: `writer_common_v4.md` and `writer_part4_2026-11-15.md`.
Files: `sandboxes/s223/src/ch22_03.tex`, `ch22_03_practice.tex`, `ch22_03_solutions.tex`,
`sandboxes/s223/compute/ch22/ch22_03.py` (writes `compute/out/ch22_03.tex`, `figures/ch22_03_morse.{pdf,svg,csv}`,
`figures/ch22_03_birge.{pdf,svg,csv}`), two entries added to `sandboxes/s223/registry/data.json`.

## Storyline (written before drafting)

- **Question:** Nitrogen and oxygen make up 99 percent of dry air and absorb no infrared light, while a trace of
  CO2 does; what decides whether a vibration absorbs, and what more do the bands tell about the bond?
- **Answer:** A vibration absorbs only if it changes the dipole, one step of the ladder at a time, so N2 and O2 are
  silent while HCl and CO absorb. Real wells are anharmonic: the ladder closes up, the fundamental sits below the
  harmonic wavenumber, weak overtones appear near two and three times it, and the shrinking spacings, summed to
  their end, give the dissociation energy.
- **Steps** (one subsection each):
  1. Vibrational levels in wavenumbers (G(v) = (v + 1/2) nu_e; 15.3's force constant cited, not redone).
  2. A changing dipole, one step at a time (gross rule from the transition dipole and orthogonality; Delta v = +-1
     from x psi_0 ~ psi_1; N2 and O2 answered; HCl's dipole in v = 0, 1, 2 as the number).
  3. Real bonds are anharmonic (Morse potential, its levels, x_e, the spacing; Figure 1, HCl's Morse levels; the
     Morse depth checked against thermochemistry for HCl and against Example 19.1 for HF).
  4. Overtones (positions, hot band; Worked example: HCl's nu_e and x_e from two bands; Table 1; misconception).
  5. Dissociation energy from the levels (Birge-Sponer; Cl2 from the Dunham fit to its measured levels; Figure 2;
     Math note; the check against D_0 from 0 K enthalpies; Derivation).
- **Entry:** the packet's puzzle (dry-air mole fractions, CO2 in 2025), with the one forward pointer to 22.5. By the
  end of the first page the lead says that the bands give the stiffness and, through the closing ladder, the
  dissociation energy.

## Length

3,001 words of running text and boxes by `prose_stats.py` (target 3,200; range 2,560–3,840), 6 percent below the
target. Every item of the outline row and the packet's structure is covered; I kept the boxes short, as the Part IV
brief asks ("Proportion"), and did not pad. Median sentence 19 words, 0 short paragraph openers, 4 colons
(1.3 per 1,000 words), "hence" once, no "notice", "very" or "really". 20 percent of the words come before the main
result (the gross selection rule).

## Paragraph first sentences, in order

- (entry) Nitrogen and oxygen make up 78.08% and 20.95% of the molecules in dry air, together 99.03%, and neither absorbs infrared light.
- A diatomic molecule that does absorb takes up infrared light one step of its vibrational ladder at a time.
- *Vibrational levels in wavenumbers.* Spectroscopists record vibrational energies as wavenumbers, in reciprocal centimeters, and divide each energy by hc to match.
- The harmonic wavenumber of H35Cl is 2990.9463 cm⁻¹, and the molecule absorbs strongly near this value, at about 3.465 µm in the mid-infrared.
- A molecule in the gas also rotates, and each vibrational band splits into a series of lines, with the rotation riding on the vibration.
- *A changing dipole, one step at a time.* Whether light can drive a step depends on the transition dipole moment of Section 22.1.
- Inserting the expansion into the transition dipole splits the integral into two terms, and the first vanishes whenever the two levels differ.
- A homonuclear molecule such as N2 or O2 has no dipole at any bond length, because its two ends are identical.
- Which steps are allowed follows from the integral of psi_f x psi_i.
- The specific selection rule of the harmonic oscillator is accordingly Delta v = ±1.
- The absorption from v = 0 to v = 1 is the fundamental, and in the harmonic model it lies exactly at nu_e.
- *Real bonds are anharmonic.* The well of a real bond is a parabola only near its bottom.
- The bracket is zero at r = r_e, so V is measured from the bottom of the well, while Eq. 19.2 measures it from the separated atoms.
- The Schrödinger equation for the Morse potential can be solved exactly, and its levels are the standard result (Eq. 22.3).
- (Math note) The terms of Eq. 22.3 form a quadratic in v + 1/2 whose second term is small and negative, so the levels rise ever more slowly.
- Subtracting the terms of v and v + 1 gives the spacing (Eq. 22.4).
- The Morse well of HCl in Figure 22.1 is drawn from nu_e and x_e nu_e.
- The lopsided well also stretches the bond as the molecule climbs.
- The Morse form fixes the depth of the well from the two constants.
- *Overtones.* The rule Delta v = ±1 rests on two approximations, a dipole that changes in proportion to the stretch and a parabolic well.
- Starting from v = 0, Eq. 22.3 places the first overtone at 2 nu_e(1 − 3x_e) and the second at 3 nu_e(1 − 4x_e).
- A molecule already in v = 1 can absorb as well, by stepping to v = 2.
- (Example 22.1, How anharmonic is the bond of HCl?)
- The constants and bands of seven molecules are collected in Table 22.1.
- (Misconception) A weak overtone is sometimes taken as a sign that the bond behind it is weak.
- *Dissociation energy from the levels.* The spacings keep shrinking until they reach zero at the dissociation limit, where the ladder ends.
- Chlorine, silent in the infrared like nitrogen, offers a test of the method on measured levels.
- (Math note) A straight line y = b + mx with a negative slope m crosses zero at x = −b/m.
- The fitted line starts at b = 589.79 cm⁻¹, has the slope −8.932 cm⁻¹, and reaches zero at v + 1/2 = 66.03.
- The close agreement owes something to luck, because two errors of opposite sign meet in it.
- (Derivation 22.1, The spacings add up to the dissociation energy.)

## Changes to the packet, kept and new

- Kept the packet's four changes (Worked example on HCl's anharmonicity; Table 1 without force constants, citing
  Table 15.3; Figure 1 with HCl's levels; the Morse potential written and termed here).
- **Birge–Sponer molecule: Cl2, not H2** (as the orchestrator's note to me says): the registry has no measured H2
  levels (registry note, "Missing items"). Figure 2 and the text say "computed from a fit (Dunham coefficients) to
  the measured levels up to v = 40"; the script never evaluates the polynomial past v = 40 (assert).
- **Check against 19.1:** 19.1 owns D_0 of H2, HF and N2, none of which has stored levels. I compare the Birge–Sponer
  area for Cl2 with D_0 = 2 dHf(0 K, Cl) by 19.1's method (stated in a clause), and I check the Morse depth of HF
  against Example 19.1's D_e (591.1 kJ/mol, recomputed from the same keys with 19.1's rounding): the Morse estimate
  is 3.6% too shallow for HF and 14% too deep for HCl. This also answers the registry note's warning that "the Morse
  curve is not a reliable source of D_0".
- **Figure 1** shows the Morse well built from nu_e and x_e nu_e (so that its levels are exactly those of Eq. 22.3)
  and marks that well's own D_e and D_0 (5.250 and 5.066 eV). The real well is shallower (D_e = 4.618 eV); the
  caption says the curve is a model, and the text gives the comparison right after the figure.
- **Misconception opener:** the packet's "A common reading of …" is also 22.5's opener (and 15.3's), so I used "A weak
  overtone is sometimes taken as a sign that …", which differs from all four other Chapter 22 openers.
- **Turning points paragraph** (not in the packet): the Morse turning points of HCl in v = 0 and v = 10 show the
  bond lengthening on average, which ties Figure 1 to the rising dipole moment of HCl in v = 0, 1, 2 (hedged:
  "probably in large part").
- **Hot band** is termed (optional in the packet), because P22.3 uses it.
- No In practice, no Look back, no historical image (none of the section's history is told).

## Registry

- **Added to the sandbox registry** (finding N5 of the Chapters 21–22 check; both values read again on the CCCBDB pages
  today, Release 22, reference CODATA): `species.HBr.dHf_0_g_cccbdb` = −28.44 ± 0.16 kJ/mol
  (https://cccbdb.nist.gov/exp2x.asp?casno=10035106&charge=0) and `species.Br.dHf_0_g_cccbdb` = 117.93 ± 0.12 kJ/mol
  (https://cccbdb.nist.gov/exp2x.asp?casno=10097322&charge=0). Used in P22.5 (D_0(HBr) = 362.41 kJ/mol). HI's
  enthalpy was not needed and not added. A script check confirmed that nothing else in `data.json` changed.
- **Findings of `work/ch21/flags_registry.json`:** N1 handled in the script and stated in the Derivation (the area
  is the sum of the fitted spacings from v = 0, i.e. the area under the line against v + 1/2 from 0; reproduced
  19471 cm⁻¹, 2.6% below D_0; the text prints 19,470 cm⁻¹ and 2.7%, computed from the printed intercept and zero
  crossing, 232.9 against 239.3 kJ/mol). N5 used as above. N2, N3, N4, N6, N7 do not touch this section.
- **Weakness I could not remove: no measured band origins.** The registry stores HCl's and CO's constants, not their
  measured band centers, so the Worked example's inputs (2885.98 and 5667.98 cm⁻¹) are computed from the full set of
  Huber–Herzberg constants (with omega_e y_e and omega_e z_e) and say so. The example is then not circular: the
  two-term model recovers nu_e = 2989.96 cm⁻¹, 0.99 cm⁻¹ below the fitted 2990.9463 cm⁻¹. **Request to the registry
  agent:** measured band origins of the H35Cl 1–0 and 2–0 bands and of the 12C16O 1–0 and 2–0 bands from an open
  source (HITRAN needs an account; the IUPAC calibration tables or a CC BY line list), so that the example can quote
  measured values. CO's Your turn uses only omega_e and omega_e x_e (no y_e stored), so it returns the stored values.
- Dry air: N2 and O2 from `materials.dry_air` (USSA 1976); CO2 from `co2_mole_fraction_2025_noaa` (425.62 ppm, 2025),
  not from the 1976 value in Table 1.1.

## Notation (proposals for spec/notation.md §9)

| Proposed | Meaning | Note |
| --- | --- | --- |
| *ν̃*<sub>e</sub> | harmonic wavenumber (15.3's *ν̃*; the *ω*<sub>e</sub> of data tables) | said once in a clause |
| *x*<sub>e</sub>*ν̃*<sub>e</sub> | anharmonic constant in cm⁻¹ | |
| *G̃*(*v*), Δ*G̃*(*v* + ½) | vibrational term in cm⁻¹ and level spacing | Eqs. 22.1, 22.3, 22.4 |
| *a* | Morse range parameter | collides with the van der Waals *a* (Part I) only across parts |
| **μ**<sub>fi</sub> with upright f, i | transition dipole moment | notation.md lists **μ**<sub>fi</sub>; I set f and i upright as labels, and ψ<sub>i</sub>, ψ<sub>f</sub> likewise |

## Things I was unsure about

- The statement that the dipole of HCl rises with v "probably in large part because" the average bond length grows:
  the second derivative of the dipole function also contributes; I hedged rather than quantify.
- "Its ground-state levels are known up to v = 40 from its ultraviolet spectrum": the registry note says the Dunham
  fit comes from "a high-resolution analysis of the resonance series excited by the Cl I lines at 1351.7 and
  1363.5 Å" (WebBook note 17); "ultraviolet spectrum" is my plain-language reading of that.
- "The spacings probably tail off slowly toward zero" near the limit: hedged; the registry check showed the line
  misses 530 cm⁻¹, and the measured levels above v = 40 (Douglas and Hoy tabulate to v = 59) are not stored.
- P22.3 uses the harmonic factor 2 for the 2 ← 1 against the 1 ← 0 intensity per molecule, from the y psi_v relation
  stated in the text; this is a harmonic estimate and the item says so.

## Interactive (not added)

A Morse well whose x_e the student changes while the levels, the fundamental, the overtones and the Birge–Sponer
line move would go after Figure 22.1; Figures 22.1 and 22.2 are its static equivalent.

## Builds and checks (final, 2026-11-15)

- `build_figures.ps1`: compute script runs clean (204 values, all asserts pass); both figures rendered and inspected
  (labels moved twice to clear the curves).
- `build_print.ps1`: veraPDF **PASS** (PDF/UA-2), no overfull boxes, no undefined references. Table 22.1 is a
  `table*` (six columns overflowed one column by 56 pt). `column_gaps.py --pages 10-14`: 0 columns short.
- `build_html.ps1`: no MathParser warnings after setting the transition-dipole display on one line.
- Headless axe (`sandboxes/s223/axe_audit.js`, FILTER as in the packet): 19 pages, 76 runs, **0 violations, no page
  wider than 320 px**. Fixed on the way: an empty-table-header (the x_e column heading was math only; now
  "Anharmonicity x_e") and two displays wider than 320 px (Eq. 22.4 and the Worked example's subtraction, now split or
  inline). `axe.min.js` removed afterward; my helper `sandboxes/s223/axe_detail_s223.js` lists the offending nodes.
- `si_comma_check.py`: 0 hits. `prose_stats.py`: 3,001 words, median 19, 0 short openers, 1.3 colons per 1,000.
- A PowerShell read-and-write of the .tex once turned "Schrödinger" into mojibake; found in the PDF and fixed
  (all later edits with the Edit tool).
