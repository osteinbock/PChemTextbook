# Editor log, Section 4.2 Entropy changes in physical processes

Editor agent (Claude Opus 5.5, claude-opus-5-5), 2026-11-12. Sandbox `sandboxes/s42`. Files edited:
`src/ch04_02.tex`, `src/ch04_02_exercises.tex`, `src/ch04_02_solutions.tex`,
`compute/ch04/ch04_02.py` (figures regenerated from it). No registry entry changed.

## Flags

| Flag | Decision | Reason | Change |
| --- | --- | --- | --- |
| science S1 | accept | Diethyl ether is polar; what the group shares is the absence of hydrogen bonds | Group renamed "liquids without hydrogen bonds" in text, caption, long description, CSV group name and figure label ("no hydrogen bonds"; mean line "mean of the circles"); later references say "the liquids that follow the rule" |
| science S2 | accept | "Whatever the liquid" contradicts the low-boiling explanation | Picture restricted to liquids that boil at similar temperatures; sentence split |
| science S3 | accept | The extra term is nR ln(Tf/Ti), not R | Sentence corrected as suggested |
| science S4 | accept | Ideal-gas condition missing for real nitrogen | "treated as an ideal gas" added; "whatever the temperature" dropped (with style S3) |
| science S5 | accept | ΔS = q/T needs a constant temperature | "a system large enough to stay at 300 K" |
| science S6 | accept | 18.1 mL is the liquid volume at 298 K, not at the boiling point | Text says "near room temperature" (no saturated-liquid density in the registry; the point, a factor of about 1,700, is unchanged) |
| science S7 | accept | Heat does not become a state function | "into the change of a state function" |
| numbers N1 | accept | Local sig() never rounded values of 10^n or more | Local copy replaced by `from registry import sig`. Swapping the helper alone changed one printed value (s42-cf-C 1045 to 1050); all others identical. Coffee: heat capacity now printed as 250 g x 4.181 J K-1 g-1 = 1.045 kJ K-1 (one guard digit, so the products check on the page), results to three figures: ΔS = -195, ΔS_sur = +214, ΔS_tot = +19 J K-1 (was -194.6, 213.9, 19.3) |
| numbers N2 | accept | -20.57 + 21.38 does not give 0.80 | s42-p1-Ssys and s42-p1-Ssur to three decimals (-20.573, 21.377); total 0.80 unchanged |
| numbers N3 | accept | -6007 + 381 does not give -5.627 | Addends printed 6007.1 and 380.6; ΔH and heat released to five figures (5.6265 kJ mol-1) so that 5.6265/263.2 also reproduces the printed 21.377 |
| numbers N4 | accept | 72.13 + 12.6 does not round to 84.8 | Corrections printed with two decimals (12.63) |
| numbers N5 | accept | Same as science S6 | See science S6 |
| numbers N6 | accept | 4.184 carries kJ per kcal | Solution writes 110 kcal mol-1 x 4.184 kJ kcal-1 = 460 kJ mol-1 |
| numbers N7 | reject | One-decimal rounding would break the printed arithmetic: the steps 2.60 + 21.99 + 6.56 sum to 31.15, while the true total 31.148 rounds to 31.1; steps at one decimal (2.6 + 22.0 + 6.6) give 31.2. The guard digit is deliberate | None (comment in the script) |
| numbers N8 | accept | Derived strings typed into the script | mx-Tfc, e2-Vf, e2-ratio, p2-mW now computed from their inputs (same printed values) |
| numbers N9 | accept | The surroundings receive the heat released by freezing, not the enthalpy of fusion (registry N1) | "the heat released by the freezing" (with style S18) |
| style S1 | accept | 49-word lead sentence | Split in two |
| style S2 | accept | 54-word sentence, "vastly" | Split; "far more" (with science S6) |
| style S3 | accept | 43 words; repeat of "whatever the temperature" | Split, repeat dropped (with science S4) |
| style S4 | accept in part | Median 22 is above target | Split the baths sentence and the Trouton-picture sentence; the other 41-45-word sentences kept (no rewrite of unflagged passages) |
| style S5 | accept | Third sentence restated the second | Merged into one sentence, "hence" dropped |
| style S6 | accept | Sentence started with a cross-reference | Joined to the previous sentence with "because" |
| style S7 | accept | Same | "The entropy of transition of Eq. … holds only …" |
| style S8 | accept | "Standard sign"; "the difference" without antecedent | "carry no superscript °"; the 1 atm to p° change named and tied to the pressure form of Eq. ent-iso (with pedagogy P12) |
| style S9 | accept | Awkward clause chain | Rewritten in two sentences as suggested |
| style S10 | accept | Runs of four and ten measured values | Hydrogen-bonded liquids: water and ethanol only, with a pointer to the figure; low-boiling liquids: nitrogen with its correction, argon and methane in words. Note: the suggested "water highest" was wrong (ethanol 109.7 > water 108.9) and was not used |
| style S11 | accept in part | The list of examples is a summary | List removed; the closing coffee line kept, because it closes on the section's consequence (voice §2) rather than on a forward pointer |
| style S12 | accept | Announced the next subsection | Clause deleted |
| style S13 | accept | "Hence" 6 times, "accordingly" none | Two "hence" became "accordingly", one dropped (S5) |
| style S14 | accept | Derivation's final display repeated the numbered equation | Derivation ends with ΔS = ΔS1 + ΔS2; the numbered Eq. after the box carries the result |
| style S15 | accept | Imperative in running text | "We take one mole of argon" |
| style S16 | accept | "quite" | Dropped; the opener became "The same doubling of the volume can happen in a different way." (11 words, so not a short opener) |
| style S17 | accept | "very many", "enormous" | "hundreds of its bonds", "a great many chain shapes" |
| style S18 | accept | Same as numbers N9 | See numbers N9 |
| style S19 | accept | Repeat of the paragraph's opening claim | ", although no heat leaves the cup" deleted |
| style S20 | accept | Key idea wording | "A system's entropy change is the sum of the heat it takes up along a reversible path, each portion divided by the system's temperature, and every such path between two states gives the same sum." (35 words; with pedagogy P13) |
| style S21 | accept in part | "Heating" alone matches an Atkins subsection heading and says less than it could; "Phase transitions" is a standard name, which the title principle of 2026-11-12 keeps | "Heating" renamed "Heating at constant pressure or volume"; "Phase transitions" kept |
| pedagogy P1 | accept | mol-1 vanished without a step | Worked example states C_p = nC_p,m for the sample and ΔS2 = nΔfusH/T_trs; E4 solution states C_V = nC_V,m and C_p for one mole |
| pedagogy P2 | accept | Same as science S2 | See science S2 |
| pedagogy P3 | accept | "Stores more heat" implies a body contains heat | "because the liquid has the larger heat capacity" |
| pedagogy P4 | accept | The "although" contrast was not one a student holds | "(c) Explain why the fall in the entropy of the air does not violate the second law." |
| pedagogy P5 | accept | 1045 J K-1 and the mixing temperature appeared without their steps | Product 250 g x 4.181 J K-1 g-1 printed; "the two equal portions meet at the mean temperature" |
| pedagogy P6 | accept | One-step heat given without its expression | q = -w = p_f(V_f - V_i) = nRT/2, with the reason |
| pedagogy P7 | accept | Sign of a logarithm first used before the Math note; 4.1 is a placeholder, so its coverage cannot be checked | Half sentence: "because the logarithm of a ratio above 1 is positive" |
| pedagogy P8 | accept | 298-1000 K crosses the two nitrogen coefficient sets | "with the two sets of coefficients of Table … joined at 500 K" (500 from the registry through \val) |
| pedagogy P9 | accept | Text printed benzene's ΔfusS, half of E5's answer | Text now contrasts water (already printed above) with n-heptane; E5 unchanged |
| pedagogy P10 | accept | Water's molar mass missing in E3 and P4.2 | M = 18.0153 g mol-1 added to both (through \val) |
| pedagogy P11 | accept | Change of variable asserted | Reason added: dτ = dT/(1000 K), the factor cancels |
| pedagogy P12 | accept | Origin of R ln 1.01325 implicit | See style S8 |
| pedagogy P13 | accept | "Its temperature" ambiguous in the Key idea | See style S20 |
| build B1 | accept | Exponent outside math mode gave an italic hyphen in HTML | `\val{s42-e7-Hkcal}~$\mathrm{kcal\,mol^{-1}}$` |
| build B2 | accept | "vapor" label touched the top frame | Vertical axis raised to 180 (long description follows through YMAX) |
| build B3 | accept | N2 and CH4 labels touched markers; N2 and Ar diamonds overlapped | Labels moved (dx -9, +10); diamonds ms 3.2 and no marker edge; rendered and checked |
| build B4 | accept | Alt texts 165 and 161 characters | Shortened to 150 and 134; the script now asserts at most 150 characters for every alt text |
| build B5 | accept | Three inline math pieces near 320 px | Split at relation and minus signs (E1, P4.1 b, P4.3 b) |

## Counts

| Checker | Accepted | Rejected | Deferred |
| --- | --- | --- | --- |
| science | 7 | 0 | 0 |
| numbers | 8 | 1 | 0 |
| style | 21 (3 in part) | 0 | 0 |
| pedagogy | 13 | 0 | 0 |
| build | 5 | 0 | 0 |

## Registry check (work/ch04/flags_registry.json) and Chapter 3 consistency

- Registry N1 (sign of the heat released by supercooled water): the script computes
  ΔH = -ΔfusH + (Cp,l - Cp,s)(Tm - T) and asserts the heat released is smaller than ΔfusH; P4.1 now
  prints -6007.1 + 380.6 = -5.6265 kJ mol-1, ΔS_sur = +21.377, ΔS_tot = +0.80 J K-1 mol-1. The text's
  closing paragraph no longer says "heat of fusion" (N9). N10 does not affect any value used.
- Section 3.1 states water's enthalpy of fusion at the triple point (6.01 kJ mol-1 at 273.16 K) and
  says every transition enthalpy belongs to a temperature; 4.2 prints the same registry value as
  6.007 kJ mol-1 at the 1 atm melting point, 273.15 K. The shift between the two points is about
  0.3 J mol-1 (Kirchhoff and pressure terms), far below the last printed digit, so the two agree.
  Dry ice (195 K, 25.2 kJ mol-1) matches 3.1's In practice box. Section 3.3's Kirchhoff's law is the
  two-route argument that P4.1 b applies to the freezing; its lysozyme values (62 °C, 335 K,
  460 kJ mol-1, 110 kcal mol-1) match E7.

## Deferred to the editor-in-chief (not flags)

- Notation proposals from the writer note for notation.md §9: ΔS_sur, ΔS_tot (`\Delta S_\mathrm{sur}`,
  `\Delta S_\mathrm{tot}`) and T_trs (`T_\mathrm{trs}`; Chapter 3 does not use it).

## Builds and checks

- Compute script rerun (python -I): all asserts pass, every \val key used in the three files exists.
- build_figures.ps1: clean (MiKTeX update notices only); both figures rendered and inspected.
- build_print.ps1: veraPDF `PASS ...\sandboxes\s42\book_print.pdf ua2`.
- build_html.ps1: "Conversion complete: No obvious problems"; Ch4.S2.html h1 1, box titles 4, leftovers 0.
- axe-core (audit_all.js, FILTER `/^(Ch4\.S2|Ch4|Ch4\.Sx\d+|Chx\d+(\.Sx\d+)?|idx)\.html$/`):
  `{"pages":10,"runs":40,"viol":[],"overflow":[]}`; axe.min.js removed afterward.
- prose_stats: 3,816 words (target 4,000, band 3,200–4,800), median sentence 22, short openers 0,
  colons 0.3 per 1,000 words.
