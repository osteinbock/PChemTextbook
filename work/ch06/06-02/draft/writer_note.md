# Writer note: Section 6.2 When two phases coexist

Writer, sandbox `sandboxes/s62`, 2026-11-12. Files: `src/ch06_02.tex`, `src/ch06_02_exercises.tex`,
`src/ch06_02_solutions.tex`, `compute/ch06/ch06_02.py` (writes `compute/out/ch06_02.tex`,
`figures/ch06_02_mu_t.{pdf,svg,csv}`, `figures/ch06_02_lowp.{pdf,svg,csv}`).

## Length

`tools/prose_stats.py` counts 3,006 words of running prose and boxes (math and figure captions not
counted; the two captions add about 230). Target 4 pages x 800 = 3,200 (2,560-3,840). It fills
about 3.6 printed pages in the sandbox PDF (pp. 77-80). Median sentence 23 words, 0 short
paragraph openers, 0.3 colons per 1,000 words, "hence" once, no "notice", "very" or "really".
The section ends about 6 percent below the target because the scope is covered: equal chemical potentials
(Derivation), both slopes, the mu-T plot with the Math note, why solids melt and liquids boil, the
pressure direction for ice/water and liquid/vapor, sublimation below the triple-point pressure,
Delta_trs G near a transition, and metastable phases. I added the curvature of the lines, the
"liquid window" between the two crossings and the low-pressure limit (every solid has a vapor
pressure) rather than padding.

## Figures

1. `fig-ch06-coe-mut`, two stacked panels (single column): mu of water at 1 atm near the normal
   melting point (ice, liquid) and near the normal boiling point (liquid, vapor), one zero
   (liquid at 273.15 K). Not one panel over 240-410 K: over that range the ice and liquid lines
   differ by only about 2 percent of the axis and their crossing cannot be seen; zooming on each
   crossing keeps the true slopes and shows both crossings clearly.
2. `fig-ch06-coe-lowp`: the same at 100 Pa, below the triple-point pressure (packet's optional
   panel b, made a separate figure so each panel has one message).

Model: constant heat capacity per phase, curves anchored at the measured transitions; the liquid's
constant C_p (75.50 J K-1 mol-1) is the value that reproduces its measured third-law entropies at
the melting and boiling points; ice C_p from IAPWS R10 at the melting point; vapor ideal, JANAF C_p.
Checks in the script: mu_g - mu_l at 273.16 and 298.15 K agrees with RT ln(1 atm/p*) within
1 percent; the 100 Pa ice-vapor crossing (252.81 K) agrees with the IAPWS sublimation equation
(252.82 K); Delta_fus H at the triple point equals T Delta_fus S to 0.01 J mol-1.

**Stable/metastable marking.** The packet suggested stable stretches solid and metastable ones
dashed, but `figures_and_accessibility.md` §3 fixes one dash pattern per series. I kept the palette
(liquid garnet solid, ice steel blue dashed, vapor dark gold dash-dot) and marked the stable phase
with a wide pale-gold band under the lowest line (gold as a fill, which §3 allows); the band adds
no information that the lines do not carry. Please look at both figures.

## Registry values

No registry value added. All values come from the Chapter 6 fill and earlier entries (water:
S_298_l, S_298_g, liquid_states_1bar, saturation_states_vs, ice_R10_check_values,
ice_R10_density_gibbs, ice_enthalpy_triple_point, saturation_enthalpies, cp_liquid_triple_point,
janaf_table_gas, p_triple, sublimation_curve_iapws; benzene: saturation_1atm_vs,
liquid_states_1bar, S_298_l, dHfus; CO2: T_triple, p_triple, saturation_at_triple_point,
T_sublimation_1atm; carbon: dHf_298_s_diamond, S_298_s_diamond, S_298_s; standards). The
registry findings N1-N6 do not touch the values used here. The missing benzene solid volume is why
the "solid denser than liquid" contrast stays qualitative (carbon dioxide named, Section 6.1).

## Notation (for the Chapter 6 batch)

- T_trs as in Section 4.2; Delta_trs G = mu(new) - mu(old), molar, written for named phases
  (Delta_fus G = mu_B(l) - mu_B(s)).
- p^* for vapor pressure, used only in Problem P (cloud), as p^*(l) and p^*(s).
- Phases 1 and 2 in the Derivation and Eq. eq-ch06-coe-equal, as Section 5.4 does for vessels.
  Risk: mu_B(1) and mu_B(l) look alike; I kept named phases (s, l, g) everywhere else.
- mu_H2O as the axis label of both figures; the zero is stated in each caption.

## Things to check

- The section has no density symbol (rho and g are not in notation.md); the glacier exercise
  states "density times the acceleration of gravity times thickness" in words.
- Delta_fus C_p (heat capacity of liquid minus ice) in Problem P (curvature), on the pattern of
  Delta_r C_p in Chapter 3.
- The worked example compares the 220 J mol-1 gap with RT and with an 11 percent rise of a vapor's
  pressure; the second comparison is my addition and can go if the editor finds it a detour.
- Unit identities typed in boxes and solutions (1 cm3 mol-1 x 1 bar = 0.1 J mol-1; 10^3 m per km;
  1 kg m-1 s-2 = 1 Pa) are definitions, not data.
- Chapter 5 is a placeholder in the sandbox. I cite sec-ch05-gibbs (G = H - TS; spontaneous change
  lowers G; crossover T = Delta H/Delta S), sec-ch05-gtp (dG = V dp - S dT and its two slopes) and
  sec-ch05-fugacity (mu_B = G_m; flow to lower mu; ideal-gas mu) by section label only.
- Forward pointers: Section 7.3 (sec-ch07-colligative) once, after the mu-T discussion; 6.1, 6.3,
  6.4 one or two each. Stopped before the Clapeyron equation: the text says which way the melting
  and boiling points move with pressure, never how far.
- Diamond as a metastable phase (2.9 kJ mol-1 above graphite at 298.15 K, 1 bar) uses the
  Chapter 5 registry keys, recomputed in my script.
- No historical image, no In practice box (packet). Boxes: Derivation, Worked example, Quick
  example, Common misconception, plus one Math note.

## Builds

- `build_figures.ps1`: both figures rendered and inspected (labels moved off the lines after the
  first render).
- `build_print.ps1`: the first run failed at Chapter 1's first \section ("Misplaced '=' in
  key-value input"), caused by `\hyphenpenalty=10000` in the heading definitions of
  opchem-print.sty. I did not edit the style file; the orchestrator replaced it with a fixed version.
  Final run in the sandbox: veraPDF `PASS ... book_print.pdf ua2`, no undefined references.
- `build_html.ps1`: "Conversion complete: No obvious problems" (two math-parse warnings in the
  solutions were fixed by splitting the fragments).
- axe-core (tools/axe/audit_all.js, FILTER for Ch6.S2, Ch6, Ch6.Sx*, Chx*, idx): 12 pages, 48 runs,
  0 violations, no 320 px overflow. The first audit found 320 px overflow on Ch6.S2 (a two-line
  align) and the Chapter 6 solutions page (long products); both fixed by splitting at relation and
  multiplication signs. axe.min.js removed afterward.
